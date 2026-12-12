"""Descarga segura de páginas y utilidades de texto para las herramientas del Master Roadmap (copia independiente de
legado/orchestrator/webcheck.py, sin dependencias del sistema anterior).

Verificación determinista de fuentes web.

Un agente investigador propone, en un archivo `fuentes/web/<concepto>.md`, fuentes con URL y extractos literales cortos.
Aquí se descarga cada URL desde el ORQUESTADOR (no desde el agente) y se comprueba que cada extracto aparece
literalmente en la página. Solo entonces la fuente pasa a estado `verificada`.

Seguridad: solo https, solo GET, tope de tamaño y tiempo, y el host debe resolver a direcciones públicas en cada
salto (se rechazan loopback, privadas y link-local) para que un agente no pueda apuntar al propio servidor.
Residual: entre la comprobación DNS y la conexión podría cambiar la resolución (DNS rebinding); se acepta y se documenta.
"""
import hashlib
import ipaddress
import json
import time
import re
import shutil
import socket
import subprocess
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

import yaml


MAX_BYTES = 6_000_000
MAX_EXCERPT = 300
MAX_REDIRECTS = 3
TIMEOUT = 25
UA = "Mozilla/5.0 (compatible; vault-research-verifier/1.0)"


class FetchError(RuntimeError):
    pass


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


class _Text(HTMLParser):
    SKIP = {"script", "style", "noscript", "template"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self.skip = [], 0

    def handle_starttag(self, tag, attrs):
        if tag in self.SKIP:
            self.skip += 1

    def handle_endtag(self, tag):
        if tag in self.SKIP and self.skip:
            self.skip -= 1

    def handle_data(self, data):
        if not self.skip:
            self.out.append(data)


def check_public_host(host):
    try:
        infos = socket.getaddrinfo(host, 443, proto=socket.IPPROTO_TCP)
    except socket.gaierror as e:
        raise FetchError(f"no resuelve: {host} ({e})")
    for info in infos:
        ip = ipaddress.ip_address(info[4][0])
        if not ip.is_global:
            raise FetchError(f"host no público rechazado: {host} -> {ip}")


def _fetch_net(url, accept="text/html,text/plain,application/pdf"):
    """Descarga real. Devuelve (bytes, content_type, url_final). Lanza FetchError."""
    opener = urllib.request.build_opener(_NoRedirect)
    for _ in range(MAX_REDIRECTS + 1):
        u = urllib.parse.urlparse(url)
        if u.scheme != "https" or not u.hostname:
            raise FetchError(f"solo https: {url}")
        check_public_host(u.hostname)
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": accept})
        try:
            with opener.open(req, timeout=TIMEOUT) as r:
                data = r.read(MAX_BYTES + 1)
                if len(data) > MAX_BYTES:
                    raise FetchError(f"respuesta mayor de {MAX_BYTES} bytes")
                return data, r.headers.get("Content-Type", ""), url
        except urllib.error.HTTPError as e:
            if e.code in (301, 302, 303, 307, 308) and e.headers.get("Location"):
                url = urllib.parse.urljoin(url, e.headers["Location"])
                continue
            raise FetchError(f"HTTP {e.code} en {url}")
        except (urllib.error.URLError, TimeoutError, OSError) as e:
            raise FetchError(f"error de red en {url}: {e}")
    raise FetchError("demasiadas redirecciones")


CACHE_TTL = 6 * 3600
CACHE_DIR = Path(__file__).resolve().parents[2] / "investigacion" / ".cache-web"


def fetch(url, accept="text/html,text/plain,application/pdf"):
    """Como _fetch_net pero con caché en disco (6 h): resolver y verificar descargan la misma página varias veces por tarea."""
    key = hashlib.sha256(url.encode()).hexdigest()[:32]
    meta, blob = CACHE_DIR / (key + ".json"), CACHE_DIR / (key + ".bin")
    try:
        m = json.loads(meta.read_text())
        if time.time() - m["ts"] < CACHE_TTL and m["url"] == url:
            return blob.read_bytes(), m["ctype"], m["final"]
    except (FileNotFoundError, ValueError, KeyError):
        pass
    data, ctype, final = _fetch_net(url, accept)
    meta.parent.mkdir(parents=True, exist_ok=True)
    blob.write_bytes(data)
    meta.write_text(json.dumps({"url": url, "ts": time.time(), "ctype": ctype, "final": final}))
    return data, ctype, final


def to_text(data, ctype, url):
    ctype = ctype.lower()
    if "pdf" in ctype or url.lower().endswith(".pdf"):
        if not shutil.which("pdftotext"):
            raise FetchError("PDF sin pdftotext instalado: fuente no verificable aquí")
        r = subprocess.run(["pdftotext", "-q", "-", "-"], input=data, capture_output=True, timeout=60)
        return r.stdout.decode("utf-8", "replace")
    raw = data.decode("utf-8", "replace")
    if "html" in ctype or raw.lstrip()[:15].lower().startswith(("<!doctype", "<html")):
        p = _Text()
        p.feed(raw)
        return " ".join(p.out)
    return raw


def norm(s):
    s = unicodedata.normalize("NFKC", s)
    s = s.replace("­", "").replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    s = s.replace("–", "-").replace("—", "-").replace(" ", " ")
    return re.sub(r"\s+", " ", s).strip().lower()


MIN_RUN = 6          # palabras consecutivas que deben coincidir para reparar un extracto
MIN_SOURCES, MIN_EXTRACTS = 3, 6


def norm_keep(s):
    """Igual que norm pero conservando mayúsculas (misma longitud: los índices coinciden)."""
    return re.sub(r"\s+", " ", norm_raw(s)).strip()


def norm_raw(s):
    s = unicodedata.normalize("NFKC", s)
    s = s.replace("\u00ad", "").replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')
    return s.replace("\u2013", "-").replace("\u2014", "-").replace("\u00a0", " ")


def passage_at(page_keep, idx, limit=MAX_EXCERPT):
    """Pasaje literal de hasta `limit` caracteres desde idx, terminado en fin de oración si es posible."""
    chunk = page_keep[idx: idx + limit]
    ends = [m.end() for m in re.finditer(r"[.!?](?=\s|$)", chunk)]
    long_enough = [e for e in ends if e >= 80]
    ends = long_enough[:1] or [e for e in ends if e >= 40][-1:]     # primera oración completa suficiente
    if ends:
        return chunk[: ends[0]].strip()
    return chunk.strip() if len(page_keep) - idx <= limit else chunk.rsplit(" ", 1)[0].strip()


def sentence_start(page_keep, idx):
    """Retrocede al inicio de la oración que contiene idx (máx. 200 caracteres)."""
    lo = max(0, idx - 200)
    prev = [m.end() for m in re.finditer(r"[.!?]\s+(?=[A-Z0-9\"'(])", page_keep[lo:idx])]
    return lo + prev[-1] if prev else idx


def resolve_source_file(path, fetcher=None, log=None):
    """Hace literales los extractos ANTES de verificar, sin gastar una llamada de IA:
    - `ancla` (primeras palabras del pasaje) -> el orquestador copia el pasaje completo de la página;
    - `texto` casi correcto (≥6 palabras seguidas coinciden) -> se sustituye por el pasaje literal de la página;
    - `texto` sin ninguna coincidencia -> se descarta.
    Devuelve un informe; reescribe el archivo solo si algo cambió."""
    fetcher = fetcher or fetch
    path = Path(path)
    fm = load_source_file(path)
    rep = {"resueltos": 0, "reparados": 0, "descartados": 0, "inaccesibles": []}
    srcs = fm.get("fuentes_web")
    if not isinstance(srcs, list):
        return rep
    keep = []
    for s in srcs:
        if not isinstance(s, dict) or not isinstance(s.get("extractos"), list) or not s.get("url"):
            keep.append(s)
            continue
        try:
            data, ctype, final = fetcher(s["url"])
            page = norm_keep(to_text(data, ctype, final))
        except FetchError as err:
            rep["inaccesibles"].append(f"{s['url']}: {err}")
            keep.append(s)
            continue
        low = page.lower()
        new = []
        for e in s["extractos"]:
            if not isinstance(e, dict):
                new.append(e)
                continue
            texto, ancla = e.get("texto"), e.get("ancla")
            if isinstance(texto, str) and norm(texto) in low and len(texto) <= MAX_EXCERPT:
                new.append({k: v for k, v in e.items() if k != "ancla"})
                continue
            idx = None
            if isinstance(ancla, str) and ancla.strip():
                idx = low.find(norm(ancla))
                how = "resueltos"
            elif isinstance(texto, str):
                words = norm(texto).split()
                for k in range(len(words), MIN_RUN - 1, -1):
                    for i in range(len(words) - k + 1):
                        j = low.find(" ".join(words[i:i + k]))
                        if j >= 0:
                            idx = sentence_start(page, j)
                            break
                    if idx is not None:
                        break
                how = "reparados"
            if idx is None or idx < 0:
                rep["descartados"] += 1
                continue
            e2 = {k: v for k, v in e.items() if k not in ("ancla", "texto")}
            e2["texto"] = passage_at(page, idx)
            if how == "reparados":
                e2["reparado"] = True
            rep[how] += 1
            new.append(e2)
        if new:
            keep.append({**s, "extractos": new})
    changed = rep["resueltos"] or rep["reparados"] or rep["descartados"] or len(keep) != len(srcs)
    if changed:
        fm["fuentes_web"] = keep
        path.write_text("---\n" + yaml.safe_dump(fm, allow_unicode=True, sort_keys=False, width=10000) + "---\n", encoding="utf-8")
    if log:
        log(rep)
    return rep


def nearest_passage(page, excerpt):
    """Pasaje de la página (normalizado) que comparte la secuencia de palabras más larga con el extracto fallido."""
    words = norm(excerpt).split()
    for k in range(len(words), 3, -1):
        for i in range(len(words) - k + 1):
            frag = " ".join(words[i:i + k])
            idx = page.find(frag)
            if idx >= 0:
                return page[max(0, idx - 60): idx + len(frag) + 160]
    return None


def load_source_file(path):
    text = Path(path).read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n?", text, re.S)
    if not m:
        raise ValueError("falta frontmatter YAML")
    return yaml.safe_load(m.group(1)) or {}


def validate_source_file(path, fetcher=fetch, min_sources=MIN_SOURCES, min_extracts=MIN_EXTRACTS):
    """Devuelve lista de problemas. `fetcher` se inyecta en pruebas."""
    issues = []

    def bad(code, msg):
        issues.append({"level": "error", "code": code, "msg": msg})

    try:
        fm = load_source_file(path)
    except Exception as e:  # noqa: BLE001
        return [{"level": "error", "code": "frontmatter_invalido", "msg": str(e)}]
    srcs = fm.get("fuentes_web")
    if not isinstance(srcs, list) or not srcs:
        return [{"level": "error", "code": "sin_fuentes", "msg": "fuentes_web debe ser una lista no vacía"}]
    seen = set()
    for i, s in enumerate(srcs):
        tag = f"fuente #{i + 1}"
        if not isinstance(s, dict):
            bad("estructura", f"{tag}: debe ser un mapa")
            continue
        for k in ("url", "titulo", "tipo", "fecha_acceso", "extractos"):
            if k not in s:
                bad("campo", f"{tag}: falta {k}")
        ex = s.get("extractos")
        if not isinstance(ex, list) or not ex:
            bad("extractos", f"{tag}: extractos debe ser lista no vacía")
            continue
        for e in ex:
            if not isinstance(e, dict) or not isinstance(e.get("id"), str) or not isinstance(e.get("texto"), str):
                bad("extracto", f"{tag}: cada extracto necesita id y texto")
                continue
            if e["id"] in seen:
                bad("extracto_duplicado", f"id de extracto repetido: {e['id']}")
            seen.add(e["id"])
            if len(e["texto"]) > MAX_EXCERPT:
                bad("extracto_largo", f"{tag}/{e['id']}: más de {MAX_EXCERPT} caracteres (derechos de autor)")
        if issues and any(i["code"] in ("campo",) for i in issues):
            continue
        try:
            data, ctype, final = fetcher(s["url"])
            page = norm(to_text(data, ctype, final))
        except FetchError as err:
            bad("inaccesible", f"{tag} {s.get('url')}: {err}")
            continue
        for e in ex:
            if isinstance(e, dict) and isinstance(e.get("texto"), str) and norm(e["texto"]) not in page:
                hint = nearest_passage(page, e["texto"])
                extra = (f" Pasaje más parecido de la página (en minúsculas; cópialo tal cual): «{hint}»" if hint
                         else " Ninguna parte del extracto aparece en la página: quítalo o busca otro pasaje real.")
                bad("extracto_no_encontrado", f"{tag}/{e.get('id')}: el extracto NO aparece literalmente en {s['url']}.{extra}")
    if not issues:
        hosts = {urllib.parse.urlparse(s["url"]).hostname for s in srcs}
        total = sum(len(s["extractos"]) for s in srcs)
        if len(srcs) < min_sources or len(hosts) < min(2, min_sources):
            bad("cobertura_fuentes", f"se piden ≥{min_sources} fuentes de ≥2 dominios distintos (hay {len(srcs)} fuentes, {len(hosts)} dominios)")
        if total < min_extracts:
            bad("cobertura_extractos", f"se piden ≥{min_extracts} extractos en total (hay {total})")
    return issues
