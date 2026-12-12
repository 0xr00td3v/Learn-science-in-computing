#!/usr/bin/env python3
"""Descarga los índices (capítulos y secciones) de libros de acceso abierto y los guarda en investigacion/datos/indices/<clave>.json.

Solo se guarda la estructura: número, título y enlace de cada capítulo o sección. Nunca el contenido del libro.
Los índices permiten relacionar unidades del roadmap con capítulos concretos (investigacion/datos/capitulos.yaml).

Uso: python3 herramientas/biblioteca/indices.py [clave ...]     (sin claves: todos)
"""
import html
import json
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "herramientas"))
from lib import webcheck  # noqa: E402

OUT = ROOT / "investigacion" / "datos" / "indices"

# OpenStax: índice estructurado del archivo público (rex/release.json → apps/archive/<ver>/contents/<uuid>@<ver>.json)
OPENSTAX = {
    "openstax-prealgebra2e": ("f0fa90be-fca8-43c9-9aad-715c0a2cee2b", "prealgebra-2e"),
    "openstax-elemalgebra2e": ("55931856-c627-418b-a56f-1dd0007683a8", "elementary-algebra-2e"),
    "openstax-intalgebra2e": ("4664c267-cd62-4a99-8b28-1cb9b3aee347", "intermediate-algebra-2e"),
    "openstax-algtrig2e": ("eaefdaf1-bda0-4ada-a9fe-f1c065bfcc4e", "algebra-and-trigonometry-2e"),
    "openstax-precalc2e": ("f021395f-fd63-46cd-ab95-037c6f051730", "precalculus-2e"),
    "openstax-calc1": ("8b89d172-2927-466f-8661-01abc7ccdba4", "calculus-volume-1"),
    "openstax-calc2": ("1d39a348-071f-4537-85b6-c98912458c3c", "calculus-volume-2"),
    "openstax-calc3": ("a31cd793-2162-4e9e-acb5-6e6bbd76a5fa", "calculus-volume-3"),
    "openstax-uphys1": ("d50f6e32-0fda-46ef-a362-9bd36ca7c97d", "university-physics-volume-1"),
    "openstax-uphys2": ("7a0f9770-1c44-4acd-9920-1cd9a99f2a1e", "university-physics-volume-2"),
    "openstax-uphys3": ("af275420-6050-4707-995c-57b9cc13c358", "university-physics-volume-3"),
    "openstax-introstats2e": ("c4b474e4-4e3b-4232-b35c-2c3535bfae73", "introductory-statistics-2e"),
}
SKIP = re.compile(r"^(Introduction|Chapter Review|Exercises|Key Terms|Key Equations|Summary|Review Exercises|Practice Test|"
                  r"Conceptual Questions|Problems|Additional Problems|Challenge Problems|Answer Key|Index|Preface|Formula Review|"
                  r"Homework|Bringing It Together|Solutions|References|Chapter Practice|Practice|Appendix)", re.I)


def get(url, accept="text/html"):
    data, ct, final = webcheck.fetch(url, accept=accept)
    return data.decode("utf-8", "replace"), final


def clean(t):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", t))).strip()


def openstax(uid, slug):
    rel = json.loads(get("https://openstax.org/rex/release.json", "application/json")[0])
    ver = rel["books"][uid]["defaultVersion"]
    j = json.loads(get(f"https://openstax.org{rel['archiveUrl']}/contents/{uid}@{ver}.json", "application/json")[0])
    caps = []
    chapters = []
    for ch in j["tree"]["contents"]:
        if re.match(r"(Unit\s+\d+|Mechanics|Waves and Acoustics|Thermodynamics|Electricity|Magnetism|Optics|Modern Physics)", clean(ch["title"])) and ch.get("contents"):
            chapters += ch["contents"]
        else:
            chapters.append(ch)
    for ch in chapters:
        m = re.match(r"(?:Chapter\s+)?(\d+)\s+(.*)", clean(ch["title"]))
        if not m:
            continue
        secs = []
        for s in ch.get("contents", []):
            t = clean(s["title"])
            ms = re.match(r"(\d+\.\d+)\s+(.*)", t)
            if ms:                          # las secciones numeradas son contenido (incluidas las «Introduction to …»)
                secs.append({"n": ms.group(1), "t": ms.group(2), "url": f"https://openstax.org/books/{slug}/pages/{s['slug']}"})
        caps.append({"n": m.group(1), "t": m.group(2), "secciones": secs})
    return {"titulo": j["title"], "licencia": j.get("license", {}).get("name"), "licencia_url": j.get("license", {}).get("url"),
            "url": f"https://openstax.org/details/books/{slug}", "metodo": f"archivo OpenStax {rel['archiveUrl']} {uid}@{ver}", "capitulos": caps}


def ostep():
    page, url = get("https://pages.cs.wisc.edu/~remzi/OSTEP/")
    caps = {}
    # celdas de la tabla: "<small>18</small> <a href=vm-paging.pdf ...>Introduction to Paging</a>"
    for n, href, t in re.findall(r"<small>(\d+)</small>\s*<a href=\"?([^\" >]+\.pdf)\"?[^>]*>(.*?)</a>", page, re.S):
        caps.setdefault(n, {"n": n, "t": clean(t), "url": "https://pages.cs.wisc.edu/~remzi/OSTEP/" + href})
    lic = "lectura libre: «This book is and will always be free in PDF form» (página oficial); sin licencia de redistribución" if "always be free in PDF form" in clean(page) else None
    return {"titulo": "Operating Systems: Three Easy Pieces", "licencia": lic, "url": url, "metodo": "tabla de capítulos de la página oficial",
            "capitulos": sorted(caps.values(), key=lambda c: int(c["n"]))}


def crafting():
    page, url = get("https://craftinginterpreters.com/contents.html")
    caps = []
    for n, href, t in re.findall(r'<span class="num">(\d+)\.</span><a href="([a-z-]+\.html)">([^<]+)</a>', page):
        caps.append({"n": n, "t": clean(t), "url": "https://craftinginterpreters.com/" + href})
    m = re.search(r"&copy;[^<]*", page)
    return {"titulo": "Crafting Interpreters", "licencia": ("© " + clean(m.group(0)).replace("©", "").strip() + " Robert Nystrom; lectura libre en línea (texto de la página)") if m else None,
            "url": url, "metodo": "página de contenidos oficial", "capitulos": caps}


def progit():
    page, url = get("https://git-scm.com/book/en/v2")
    caps = []
    for n, t in re.findall(r'<h2>\s*(\d+)\.\s*<a href="[^"]+">([^<]+)</a>', page):
        caps.append({"n": n, "t": clean(t)})
    for n, href, t in re.findall(r'<li>\s*(\d+\.\d+)\s*<a href="([^"]+)">([^<]+)</a>', page):
        for c in caps:
            if n.split(".")[0] == c["n"]:
                c.setdefault("secciones", []).append({"n": n, "t": clean(t), "url": "https://git-scm.com" + href})
    m = re.search(r"Creative Commons Attribution Non Commercial Share Alike 3\.0", page)
    return {"titulo": "Pro Git (2nd edition)", "licencia": m.group(0) if m else None,
            "url": url, "metodo": "índice de git-scm.com", "capitulos": caps}


def erickson():
    page, url = get("https://jeffe.cs.illinois.edu/teaching/algorithms/")
    caps = []
    # capítulos numerados por su archivo (00-intro.pdf, 01-recursion.pdf, ...): ese es el número del capítulo en el libro
    for href, num, t in re.findall(r'<a href="(book/(\d\d)-[^"]+\.pdf)">([^<]+)</a>', page):
        if not any(c["n"] == str(int(num)) for c in caps):
            caps.append({"n": str(int(num)), "t": clean(t), "url": "https://jeffe.cs.illinois.edu/teaching/algorithms/" + href})
    m = re.search(r"Creative Commons Attribution 4\.0 International license", page)
    return {"titulo": "Algorithms (Jeff Erickson)", "licencia": m.group(0) if m else None, "url": url,
            "metodo": "enlaces a capítulos de la página del autor (número tomado del nombre del archivo)", "capitulos": caps}


def missing():
    page, url = get("https://missing.csail.mit.edu/2020/")
    caps = []
    for href, t in re.findall(r'<a href="(/2020/[a-z-]+/)">([^<]+)</a>', page):
        if not any(c["url"].endswith(href) for c in caps):
            caps.append({"n": str(len(caps) + 1), "t": clean(t), "url": "https://missing.csail.mit.edu" + href})
    return {"titulo": "The Missing Semester of Your CS Education (MIT, 2020)", "licencia": None, "url": url,
            "metodo": "lista de clases de la página oficial", "capitulos": caps}


def thinkpython():
    page, url = get("https://allendowney.github.io/ThinkPython/")
    caps = [{"n": n, "t": clean(t), "url": "https://allendowney.github.io/ThinkPython/" + href}
            for href, n, t in re.findall(r'<a class="reference internal" href="(chap\d+\.html)">\s*(\d+)\.\s*([^<]+)</a>', page)]
    m = re.search(r"Creative Commons Attribution-NonCommercial-ShareAlike 4\.0", clean(page))
    return {"titulo": "Think Python, 3rd edition (Allen B. Downey)", "licencia": m.group(0) if m else None, "url": url,
            "metodo": "índice de la edición en línea", "capitulos": caps}


OTROS = {"thinkpython3": thinkpython, "ostep": ostep, "crafting-interpreters": crafting, "pro-git": progit, "erickson-algorithms": erickson, "missing-semester": missing}


def main(keys):
    OUT.mkdir(parents=True, exist_ok=True)
    keys = keys or list(OPENSTAX) + list(OTROS)
    for k in keys:
        try:
            r = openstax(*OPENSTAX[k]) if k in OPENSTAX else OTROS[k]()
        except Exception as e:  # noqa: BLE001
            print(f"{k}: ERROR {type(e).__name__}: {e}")
            continue
        r["clave"], r["fecha"] = k, date.today().isoformat()
        r["licencia_verificada"] = bool(r.get("licencia"))       # solo si el texto de la licencia se extrajo de la página descargada
        if not r["licencia"]:
            r["licencia"] = "no verificada (la página no declara licencia en el texto descargado)"
        n_sec = sum(len(c.get("secciones", [])) for c in r["capitulos"])
        if not r["capitulos"]:
            print(f"{k}: SIN CAPÍTULOS (no se guarda; revisar el formato de la página)")
            continue
        (OUT / f"{k}.json").write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"{k}: {len(r['capitulos'])} capítulos, {n_sec} secciones | {r['licencia']}")


if __name__ == "__main__":
    main(sys.argv[1:])
