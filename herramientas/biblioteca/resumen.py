#!/usr/bin/env python3
"""Descarga metadatos (Crossref) y resumen (OpenAlex) de una lista de DOI para leer el hallazgo en la fuente antes de citarlo.

Uso: python3 herramientas/biblioteca/resumen.py DOI [DOI ...]
Guarda cada resultado en investigacion/datos/resumenes/<doi>.json (registro de lo leído) y lo muestra.
Un DOI que Crossref no resuelve se informa como NO ENCONTRADO y no se guarda: no se "repara" de memoria.
"""
import json
import re
import sys
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "herramientas"))
from lib import webcheck  # noqa: E402

OUT = ROOT / "investigacion" / "datos" / "resumenes"


def get_json(url):
    data, _, _ = webcheck.fetch(url, accept="application/json")
    return json.loads(data.decode("utf-8"))


def abstract(inv):
    if not inv:
        return ""
    pos = sorted((p, w) for w, ps in inv.items() for p in ps)
    return " ".join(w for _, w in pos)


def one(doi):
    doi = doi.lower().removeprefix("doi:").removeprefix("https://doi.org/")
    try:
        m = get_json("https://api.crossref.org/works/" + urllib.parse.quote(doi))["message"]
    except Exception as e:  # noqa: BLE001
        return {"doi": doi, "error": f"NO ENCONTRADO en Crossref ({type(e).__name__})"}
    rec = {"doi": doi, "titulo": " ".join(m.get("title") or []),
           "autores": [f"{a.get('given', '')} {a.get('family', '')}".strip() for a in m.get("author", [])][:8],
           "anio": (m.get("issued", {}).get("date-parts") or [[None]])[0][0],
           "publicacion": " ".join(m.get("container-title") or []), "tipo": m.get("type")}
    try:
        oa = get_json("https://api.openalex.org/works/doi:" + urllib.parse.quote(doi))
        rec["resumen"] = abstract(oa.get("abstract_inverted_index"))
        rec["acceso_abierto"] = (oa.get("open_access") or {}).get("oa_url")
        rec["citas_openalex"] = oa.get("cited_by_count")
    except Exception as e:  # noqa: BLE001
        rec["resumen"], rec["nota"] = "", f"OpenAlex sin datos ({type(e).__name__})"
    if not rec["resumen"]:
        try:
            s2 = get_json("https://api.semanticscholar.org/graph/v1/paper/DOI:" + urllib.parse.quote(doi) + "?fields=abstract,tldr")
            rec["resumen"] = s2.get("abstract") or ""
            if not rec["resumen"] and s2.get("tldr"):
                rec["resumen_tldr_s2"] = s2["tldr"].get("text", "")   # resumen automático de Semantic Scholar: NO es texto de los autores
        except Exception:  # noqa: BLE001
            pass
    if not rec["resumen"] and m.get("abstract"):
        rec["resumen"] = re.sub(r"<[^>]+>", " ", m["abstract"]).strip()
    return rec


def main(args):
    OUT.mkdir(parents=True, exist_ok=True)
    for doi in args:
        r = one(doi)
        if "error" not in r:
            (OUT / (re.sub(r"[^a-z0-9._-]", "_", r["doi"]) + ".json")).write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
        print(json.dumps(r, ensure_ascii=False)[:1800], "\n")


if __name__ == "__main__":
    main(sys.argv[1:])
