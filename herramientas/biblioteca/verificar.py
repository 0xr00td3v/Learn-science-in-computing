"""Verifica las fuentes candidatas contra servicios de metadatos y crea la biblioteca del vault.

- doi:   Crossref REST API  (https://api.crossref.org/works/{doi})
- isbn:  Open Library       (https://openlibrary.org/isbn/{isbn}.json y /authors/{key}.json)
- arxiv: arXiv API          (https://export.arxiv.org/api/query?id_list=...)
- url:   descarga de la página (título y texto)
Solo se crea la ficha si el título registrado coincide con el esperado (≥60 % de sus palabras). Lo rechazado va a
master-roadmap/sistema/validacion-biblioteca.md. La biblioteca se exporta también en CSL-JSON (biblioteca.json) para Zotero/Pandoc.
No se envían datos personales a ningún servicio. Uso: python3 tools/biblioteca/verificar.py
"""
import json
import os
import re
import sys
import time
import unicodedata
import urllib.parse
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "herramientas"))
from lib import webcheck  # noqa: E402

VAULT = Path(os.environ.get("MR_VAULT", ROOT / "computing-atlas" / "es"))
BIB = VAULT / "biblioteca"
GEN_A, GEN_B = "%% gen:inicio %%", "%% gen:fin %%"
HOY = time.strftime("%Y-%m-%d")
_DECL_P = ROOT / "investigacion" / "datos" / "declarados.yaml"
DECL = (yaml.safe_load(_DECL_P.read_text(encoding="utf-8")) or {}).get("declarados", {}) if _DECL_P.exists() else {}


def words(s):
    s = re.sub(r"[^\w]+", " ", unicodedata.normalize("NFKD", s or "")).encode("ascii", "ignore").decode().lower()
    return [w for w in re.findall(r"[a-z0-9]+", s) if len(w) > 2]


def match(expected, got):
    e, g = words(expected), set(words(got))
    return (sum(w in g for w in e) / len(e)) if e else 0.0


def get_json(url):
    data, ct, final = webcheck.fetch(url, accept="application/json")
    return json.loads(data.decode("utf-8"))


def by_doi(doi):
    m = get_json("https://api.crossref.org/works/" + urllib.parse.quote(doi, safe="/"))["message"]
    year = (m.get("issued", {}).get("date-parts") or [[None]])[0][0]
    return {"titulo": " ".join(m.get("title") or [""]) + ((": " + m["subtitle"][0]) if m.get("subtitle") else ""),
            "autores": [f"{a.get('family', '')}, {a.get('given', '')}".strip(", ") for a in m.get("author", [])][:12] or [a.get("name") for a in m.get("editor", [])][:6],
            "anio": year, "publicacion": " ".join(m.get("container-title") or []) or m.get("publisher", ""), "editorial": m.get("publisher", ""),
            "doi": doi, "url": f"https://doi.org/{doi}", "metodo": "Crossref", "csl_type": m.get("type", "")}


def by_isbn(isbn):
    b = get_json(f"https://openlibrary.org/isbn/{isbn}.json")
    autores = []
    for a in b.get("authors", [])[:8]:
        try:
            autores.append(get_json(f"https://openlibrary.org{a['key']}.json").get("name", ""))
        except (webcheck.FetchError, ValueError):
            pass
    if not autores and b.get("by_statement"):
        autores = [b["by_statement"]]
    year = re.search(r"(1[5-9]\d\d|20\d\d)", b.get("publish_date", ""))
    return {"titulo": b.get("title", "") + ((": " + b["subtitle"]) if b.get("subtitle") else ""), "autores": autores,
            "anio": int(year.group(1)) if year else None, "editorial": ", ".join(b.get("publishers", [])), "edicion": b.get("edition_name", ""),
            "isbn": isbn, "url": f"https://openlibrary.org/isbn/{isbn}", "metodo": "Open Library", "csl_type": "book"}


def by_arxiv(aid):
    data, ct, final = webcheck.fetch(f"https://export.arxiv.org/api/query?id_list={aid}")
    x = data.decode("utf-8")
    entry = x.split("<entry>", 1)[1] if "<entry>" in x else ""
    t = re.search(r"<title>(.*?)</title>", entry, re.S)
    pub = re.search(r"<published>(\d{4})", entry)
    autores = [re.sub(r"\s+", " ", a).strip() for a in re.findall(r"<name>(.*?)</name>", entry, re.S)][:12]
    return {"titulo": re.sub(r"\s+", " ", t.group(1)).strip() if t else "", "autores": autores, "anio": int(pub.group(1)) if pub else None,
            "publicacion": "arXiv", "arxiv": aid, "url": f"https://arxiv.org/abs/{aid}", "metodo": "arXiv API", "csl_type": "article"}


def by_url(url):
    data, ct, final = webcheck.fetch(url)
    raw = data.decode("utf-8", "replace")
    t = re.search(r"<title[^>]*>(.*?)</title>", raw, re.S | re.I)
    import html as _html
    title = webcheck.norm_keep(_html.unescape(re.sub(r"<[^>]+>", "", t.group(1)))) if t else ""
    body = webcheck.norm_keep(webcheck.to_text(data, ct, final))[:6000]
    return {"titulo": title or body[:120], "autores": [], "anio": None, "url": url, "metodo": "descarga de la página", "csl_type": "webpage",
            "_texto": body}


def verify(c):
    kind, _, val = c["id"].partition(":")
    meta = {"doi": by_doi, "isbn": by_isbn, "arxiv": by_arxiv, "url": by_url}[kind](val)
    score = match(c["t"], meta["titulo"])
    if kind == "url" and score < 0.6:
        score = max(score, match(c["t"], meta.pop("_texto", "")))
    meta.pop("_texto", None)
    return meta, round(score, 2)


CONSULTA = {"completo": "texto completo consultado (y extraído)", "indice": "índice de capítulos descargado; capítulos no leídos",
            "resumen": "resumen de los propios autores leído", "metadatos": "solo metadatos verificados"}


def consulta(c):
    """Qué consultó realmente la IA de esta fuente (ADR 0014): declarado en la candidata o deducido de los archivos de investigación."""
    if c.get("consulta"):
        return c["consulta"]
    if c.get("indice") and (ROOT / "investigacion" / "datos" / "indices" / f"{c['indice']}.json").exists():
        return "indice"
    if c["id"].startswith("doi:"):
        f = ROOT / "investigacion" / "datos" / "resumenes" / (re.sub(r"[^a-z0-9._-]", "_", c["id"][4:].lower()) + ".json")
        if f.exists() and json.loads(f.read_text(encoding="utf-8")).get("resumen", "").strip()[:40].count(" ") > 3:
            return "resumen"
    return "metadatos"


def ficha(c, m, score):
    fm = {"id": c["k"], "tipo": c["tipo"], "titulo": m["titulo"], "autores": m.get("autores") or [], "anio": m.get("anio"),
          "publicacion": m.get("publicacion") or m.get("editorial") or "", "edicion": m.get("edicion") or None,
          "doi": m.get("doi"), "isbn": m.get("isbn"), "arxiv": m.get("arxiv"), "url": m.get("url"),
          "acceso": c["acceso"], "enlace_abierto": c["id"][4:] if c["id"].startswith("url:") and c["acceso"] == "abierto" else None,
          "verificacion": {"metodo": m["metodo"], "fecha": HOY, "coincidencia_titulo": score},
          "nodos": c.get("nodos", []), "consulta_ia": consulta(c), "lectura": "sin-leer"}
    decl = DECL.get(c["k"], {})
    if decl:   # metadatos que la API no da (páginas web, informes): declarados por el autor del vault, NO verificados por API
        fm["declarado_no_verificado"] = decl
        if not fm["autores"] and decl.get("autores"):
            pass
    fm = {k: v for k, v in fm.items() if v not in (None, "", [])}
    d = fm.get("declarado_no_verificado", {})
    autores = fm.get("autores") or d.get("autores") or ([d["institucion"]] if d.get("institucion") else [])
    aut = ("; ".join(autores[:4]) + (" et al." if len(autores) > 4 else "")).rstrip(".")
    if not fm.get("anio") and d.get("anio"):
        fm_anio_decl = d["anio"]
    else:
        fm_anio_decl = None
    year = fm.get("anio") or fm_anio_decl
    cita = f"{aut + '. ' if aut else ''}{fm['titulo']}{(' (' + str(year) + ')') if year else ''}. {fm.get('publicacion', '') or d.get('institucion', '')}".strip()
    gen = [f"> [!quote] Referencia", f"> {cita}", f"> {fm.get('url', '')}", "",
           f"**Verificación:** metadatos comprobados con {m['metodo']} el {HOY} (coincidencia de título {int(score * 100)} %). "
           "Esto confirma que la fuente existe y cómo citarla; **no** que alguien la haya leído."
           + (" Autores, institución o año marcados como `declarado_no_verificado` proceden del autor del vault y no de la API." if d else ""), "",
           f"**Consultado por la IA:** {CONSULTA[consulta(c)]}. Tu campo `lectura` es independiente y solo lo cambias tú.", "",
           f"**Acceso:** {c['acceso']}" + (f" — {fm['enlace_abierto']}" if fm.get("enlace_abierto") else ""), "",
           f"**Por qué está en la biblioteca** (recomendación, procedencia `decision`): {c.get('por', '')}", "",
           "**Nodos relacionados:** " + ", ".join(f"`{n}`" for n in c.get("nodos", []))]
    personal = "\n## Mis notas de lectura\n\n*Qué busqué, qué encontré, qué no entendí. Cambia `lectura` a `leyendo` o `leida` cuando proceda.*\n\n- \n"
    return "---\n" + yaml.safe_dump(fm, allow_unicode=True, sort_keys=False, width=1000) + "---\n\n# " + fm["titulo"] + "\n\n" + GEN_A + "\n" + "\n".join(gen) + "\n" + GEN_B + "\n" + personal, fm


def csl(fm):
    t = {"libro": "book", "articulo": "article-journal", "estandar": "report", "informe": "report", "curso": "webpage", "web": "webpage", "documentacion": "webpage"}[fm["tipo"]]
    item = {"id": fm["id"], "type": t, "title": fm["titulo"], "URL": fm.get("url")}
    d = fm.get("declarado_no_verificado", {})
    if not fm.get("autores") and d.get("autores"):
        fm = {**fm, "autores": d["autores"]}
    if not fm.get("anio") and d.get("anio"):
        fm = {**fm, "anio": d["anio"]}
    if d.get("institucion") and not fm.get("publicacion"):
        item["publisher"] = d["institucion"]
    if fm.get("autores"):
        item["author"] = [{"family": a.split(",")[0].strip(), "given": a.split(",", 1)[1].strip()} if "," in a else {"literal": a} for a in fm["autores"]]
    if fm.get("anio"):
        item["issued"] = {"date-parts": [[fm["anio"]]]}
    for k, v in (("DOI", "doi"), ("ISBN", "isbn"), ("container-title", "publicacion")):
        if fm.get(v):
            item[k] = fm[v]
    return item


def main():
    cands = yaml.safe_load((ROOT / "investigacion" / "datos" / "candidatas.yaml").read_text(encoding="utf-8"))["fuentes"]
    BIB.mkdir(parents=True, exist_ok=True)
    ok, bad, items = [], [], []
    for c in cands:
        try:
            m, score = verify(c)
        except (webcheck.FetchError, ValueError, KeyError, IndexError) as e:
            bad.append((c, f"no verificable: {str(e)[:160]}"))
            continue
        if score < 0.6:
            bad.append((c, f"el título registrado no coincide ({int(score * 100)} %): «{m['titulo'][:120]}»"))
            continue
        text, fm = ficha(c, m, score)
        p = BIB / f"{c['k']}.md"
        if p.exists():
            old = p.read_text(encoding="utf-8")
            if GEN_A in old and GEN_B in old:
                personal = old[old.index(GEN_B) + len(GEN_B):]
                head = text[:text.index(GEN_B) + len(GEN_B)]
                mo = re.search(r"^lectura: (.+)$", old, re.M)
                if mo:
                    head = re.sub(r"^lectura: .+$", "lectura: " + mo.group(1), head, count=1, flags=re.M)
                text = head + personal
        p.write_text(text, encoding="utf-8")
        ok.append(c["k"])
        items.append(csl(fm))
        time.sleep(0.2)
    (BIB / "biblioteca.json").write_text(json.dumps(items, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    rep = [f"# Validación de la biblioteca ({HOY})", "", f"Candidatas: {len(cands)} · verificadas e incluidas: {len(ok)} · rechazadas: {len(bad)}", "",
           "Una fuente solo entra si su título registrado en Crossref / Open Library / arXiv / la propia página coincide con el esperado.", ""]
    if bad:
        rep += ["## Rechazadas o no verificables", "", "| Clave | Identificador | Motivo |", "|---|---|---|"]
        rep += [f"| {c['k']} | `{c['id']}` | {why.replace('|', '/')} |" for c, why in bad]
    (VAULT / "sistema").mkdir(exist_ok=True)
    (VAULT / "sistema" / "validacion-biblioteca.md").write_text("\n".join(rep) + "\n", encoding="utf-8")
    print(f"verificadas={len(ok)} rechazadas={len(bad)}")
    for c, why in bad:
        print("  ✗", c["k"], why[:150])


if __name__ == "__main__":
    main()
