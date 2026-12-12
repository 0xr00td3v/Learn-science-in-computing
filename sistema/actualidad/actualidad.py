#!/usr/bin/env python3
"""Bandeja de actualidad (ejecución MANUAL; no hay temporizadores ni servicios).

Lee `actualidad/fuentes.opml`, descarga los feeds, descarta lo ya visto y escribe `actualidad/bandeja/AAAA-MM-DD.md` con los
titulares agrupados por área del roadmap y marcados por TIPO DE EVIDENCIA (noticia, preprint, revisado, estándar, lanzamiento).
Un titular no es conocimiento: la bandeja sirve para decidir qué investigar, con la plantilla "Noticia o avance".
Uso: python3 sistema/actualidad/actualidad.py [--max 8]
"""
import html
import re
import sys
import time
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

VAULT = Path(__file__).resolve().parents[2]
OPML = VAULT / "actualidad" / "fuentes.opml"
BANDEJA = VAULT / "actualidad" / "bandeja"
UA = "Mozilla/5.0 (compatible; master-roadmap-actualidad/1.0)"
CLASE = {"noticia": "noticia (periodismo o agregador: contrastar)", "preprint": "preprint (sin revisión por pares)",
         "revisado": "artículo revisado por pares", "estandar": "estándar o especificación publicada", "lanzamiento": "lanzamiento o versión de software"}


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/rss+xml, application/atom+xml, application/xml"})
    with urllib.request.urlopen(req, timeout=25) as r:
        return r.read(4_000_000)


def items(xml_bytes, n):
    root = ET.fromstring(xml_bytes)
    out = []
    for it in root.iter():
        tag = it.tag.split("}")[-1]
        if tag not in ("item", "entry"):
            continue
        title = link = date = ""
        for ch in it:
            t = ch.tag.split("}")[-1]
            if t == "title":
                title = "".join(ch.itertext())
            elif t == "link":
                link = ch.get("href") or (ch.text or "")
            elif t in ("pubDate", "updated", "published", "date") and not date:
                date = (ch.text or "")[:25]
        title = re.sub(r"\s+", " ", html.unescape(title)).strip()
        if title and link:
            out.append((title, link.strip(), date))
        if len(out) >= n:
            break
    return out


def main(argv):
    n = int(argv[argv.index("--max") + 1]) if "--max" in argv else 8
    feeds = [(o.get("text"), o.get("xmlUrl"), o.get("clase"), o.get("area")) for o in ET.parse(OPML).iter("outline") if o.get("xmlUrl")]
    BANDEJA.mkdir(parents=True, exist_ok=True)
    seen = set(re.findall(r"\]\((https?://[^)]+)\)", "".join(p.read_text(encoding="utf-8") for p in BANDEJA.glob("*.md"))))
    by_area, errors = {}, []
    for name, url, clase, area in feeds:
        try:
            for title, link, date in items(fetch(url), n):
                if link not in seen:
                    by_area.setdefault(area or "general", []).append((name, clase, title, link, date))
                    seen.add(link)
        except Exception as e:  # noqa: BLE001
            errors.append(f"{name}: {type(e).__name__}")
        time.sleep(0.3)
    hoy = time.strftime("%Y-%m-%d")
    L = ["---", "tipo: actualidad-bandeja", f"fecha: {hoy}", "---", "", f"# Bandeja de actualidad {hoy}", "",
         "*Titulares nuevos desde la última ejecución. Elige lo que merezca investigarse y crea una nota con la plantilla **Noticia o avance**,"
         " indicando qué nodos del roadmap necesitas para entenderlo. Tipo de evidencia entre corchetes.*", ""]
    for area in sorted(by_area):
        L += [f"## {'[[' + area + ']]' if area != 'general' else 'General'}", ""]
        for name, clase, title, link, date in by_area[area]:
            L.append(f"- [{title}]({link}) — {name} [{CLASE.get(clase, clase)}]{' · ' + date if date else ''}")
        L.append("")
    if errors:
        L += ["## Fuentes que fallaron hoy", ""] + [f"- {e}" for e in errors]
    out = BANDEJA / f"{hoy}.md"
    out.write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"{sum(len(v) for v in by_area.values())} titulares nuevos -> {out.relative_to(VAULT)}; fallos: {len(errors)}")


if __name__ == "__main__":
    main(sys.argv[1:])
