"""Construye (o actualiza) los nodos del Master Roadmap a partir de la taxonomía y de los datos extraídos de las fuentes.

Reglas (ADR 0012):
- Crea las notas que no existen. En las que existen SOLO reescribe los bloques entre `%% gen:inicio %%` y `%% gen:fin %%`;
  todo lo demás (preguntas propias, mi trabajo, estado) pertenece al usuario y no se toca.
- Las unidades usan datos literales de la fuente (temas, resultados de aprendizaje) con su código.
- Uso: python3 tools/curriculo/construir_vault.py [--check]   (--check: informa de lo que cambiaría sin escribir)
"""
import json
import os
import re
import sys
import unicodedata
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
DATOS = ROOT / "investigacion" / "datos"
VAULT = Path(os.environ.get("MR_VAULT", ROOT / "computing-atlas" / "es"))
RM = VAULT / "roadmap"
GEN_A, GEN_B = "%% gen:inicio %%", "%% gen:fin %%"
MSF_AREA = {"MSF-Discrete": "matematicas-discretas", "MSF-Linear": "algebra-lineal", "MSF-Probability": "probabilidad-y-estadistica",
            "MSF-Statistics": "probabilidad-y-estadistica", "MSF-Calculus": "calculo-y-analisis"}
ARXIV = {  # líneas de investigación actuales: categoría de arXiv por área (correspondencia de diseño, procedencia `decision`)
    "logica-y-demostracion": ["cs.LO", "math.LO"], "matematicas-discretas": ["math.CO", "cs.DM"], "algebra-lineal": ["math.RA", "math.NA"],
    "calculo-y-analisis": ["math.CA", "math.OC"], "probabilidad-y-estadistica": ["math.PR", "stat.ML"], "analisis-numerico": ["math.NA"],
    "fisica-para-computacion": ["physics.app-ph", "quant-ph"], "circuitos-y-electronica": ["eess.SY"], "diseno-digital": ["cs.AR"],
    "senales-y-sistemas": ["eess.SP"], "sistemas-embebidos": ["eess.SY", "cs.RO"], "fundamentos-de-programacion": ["cs.CY"],
    "algoritmos-y-estructuras-de-datos": ["cs.DS"], "teoria-de-la-computacion": ["cs.CC", "cs.FL"], "paradigmas-y-lenguajes": ["cs.PL"],
    "compiladores-e-implementacion": ["cs.PL"], "arquitectura-de-computadores": ["cs.AR"], "fundamentos-de-sistemas": ["cs.PF", "cs.OS"],
    "sistemas-operativos": ["cs.OS"], "redes-y-comunicaciones": ["cs.NI"], "computacion-paralela-y-distribuida": ["cs.DC"], "gestion-de-datos": ["cs.DB"],
    "inteligencia-artificial": ["cs.AI", "cs.LG", "cs.CL"], "graficos-y-tecnicas-interactivas": ["cs.GR", "cs.CV"], "interaccion-persona-computador": ["cs.HC"],
    "seguridad": ["cs.CR"], "plataformas-especializadas": ["cs.SE"], "requisitos": ["cs.SE"], "arquitectura-y-diseno-de-software": ["cs.SE"],
    "construccion-de-software": ["cs.SE"], "pruebas-y-calidad": ["cs.SE", "cs.LO"], "operaciones-y-mantenimiento": ["cs.SE"],
    "gestion-procesos-y-modelos": ["cs.SE"], "economia-de-la-ingenieria": ["cs.SE"], "seguridad-del-software": ["cs.CR", "cs.SE"],
    "practica-profesional": ["cs.CY"], "historia-de-la-computacion": ["cs.GL", "physics.hist-ph"], "etica-sociedad-y-derecho": ["cs.CY"],
    "metodo-cientifico-y-empirico": ["cs.SE", "stat.ME"], "ingenieria-como-disciplina": ["cs.SE"], "aprender-a-aprender": ["cs.CY"],
    "lectura-escritura-y-registro": ["cs.DL"], "matematicas-elementales": ["math.HO"],
    "telecomunicaciones-e-informacion": ["cs.IT", "eess.SP"], "control-y-automatizacion": ["eess.SY", "math.OC"], "robotica": ["cs.RO"],
    "computacion-cientifica": ["cs.CE", "physics.comp-ph"], "computacion-cuantica": ["quant-ph", "cs.ET"], "ciencia-de-datos": ["stat.ML", "stat.ME"],
    "bioinformatica": ["q-bio.QM", "q-bio.GN"], "ingenieria-de-sistemas": ["eess.SY"], "filosofia-de-la-ciencia": ["physics.hist-ph", "math.HO"],
    "quimica": ["physics.chem-ph"], "biologia": ["q-bio.GN"], "ciencias-cognitivas": ["q-bio.NC", "cs.NE"],
}
# Claves del frontmatter que pertenecen al SISTEMA: se reescriben desde los datos en cada ejecución (ADR 0014).
# Todas las demás (estado, titulo, aliases, tags, cualquier clave que añadas) son tuyas y nunca se sobrescriben.
SYSTEM_KEYS = ("id", "tipo", "orden", "procedencia", "codigo", "correspondencias", "relacionados", "prerrequisitos",
               "requiere", "recomienda", "completa_con", "cobertura", "titulo_original", "pasos", "entrada_requiere", "entrada_recomienda")
# Tipos de prerrequisito entre áreas (ADR 0014). `prerrequisitos` conserva su significado de la v1: la unión de todos.
KINDS = {"requiere": "necesaria para empezar", "recomienda": "recomendable antes de profundizar",
         "completa": "necesaria para completar el área (no para empezar)"}
BAD = re.compile(r'[#|^:\[\]%\\/*"<>?]')


LEVEL = {"CS2023": "P", "SWEBOK": "P", "CE2016": "P", "PhySH": "P", "OSSU": "P", "CSEC2017": "S", "CCS2012": "S", "MSC2020": "S", "FORD": "S",
         "TYCS": "S", "MIT": "S", "ETH": "S", "Computer": "S",
         "OpenStax": "P", "arXiv": "F"}   # OpenStax: índice descargado y usado literalmente; arXiv: existencia de la categoría comprobada


def nivel(corr):
    """Nivel de lectura de una correspondencia: P (fuente primaria leída), S (resúmenes que la citan), F (estudio con metadatos verificados), ? (pendiente)."""
    tok = corr.split()[0].strip(",")
    return LEVEL.get(tok, "F" if re.search(r"(19|20)\d\d", corr) else "?")


def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def safe(name):
    return re.sub(r"\s+", " ", BAD.sub("", name)).strip()


def fm_dump(d):
    return "---\n" + yaml.safe_dump(d, allow_unicode=True, sort_keys=False, width=1000) + "---\n"


def merge_fm(fm, old_fm):
    """Frontmatter final: claves del sistema desde los datos; claves del usuario intactas; claves nuevas añadidas al final."""
    merged = dict(old_fm)
    for k, v in fm.items():
        if k in SYSTEM_KEYS or k not in merged:
            merged[k] = v
    return merged


def indice(clave):
    p = DATOS / "indices" / f"{clave}.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def lecturas():
    p = DATOS / "capitulos.yaml"
    return (yaml.safe_load(p.read_text(encoding="utf-8")) or {}).get("lecturas", {}) if p.exists() else {}


def load():
    tax = yaml.safe_load((DATOS / "taxonomia.yaml").read_text(encoding="utf-8"))
    cs = {u["codigo"]: {**u, "area": a["codigo"], "area_nombre": a["nombre"]} for a in json.loads((DATOS / "cs2023.json").read_text())["areas"] for u in a["unidades"]}
    cs_req = {a["codigo"]: a.get("requisitos_matematicos", "") for a in json.loads((DATOS / "cs2023.json").read_text())["areas"]}
    sw = {f"{c['capitulo']}.{s['n']}": {**s, "cap": c["capitulo"], "cap_titulo": c["titulo"]} for c in json.loads((DATOS / "swebok4.json").read_text())["capitulos"] for s in c["secciones"]}
    ce = {u["codigo"]: {**u, "area": a["codigo"], "area_nombre": a["nombre"]} for a in json.loads((DATOS / "ce2016.json").read_text())["areas"] for u in a["unidades"] if u.get("nombre")}
    return tax, cs, cs_req, sw, ce


def unit_meta(u, cs, sw, ce):
    """id, código visible, título original, procedencia, temas, resultados, correspondencia y fuente de la unidad."""
    if "cs" in u:
        k = cs[u["cs"]]
        return {"id": "cs-" + slug(u["cs"]), "code": u["cs"], "original": k["nombre"], "base": "fuente",
                "temas": [{"texto": t["texto"], "nivel": t["nivel"], "n": t["n"]} for t in k["temas"]],
                "resultados": [r["texto"] for r in k["resultados"]], "corr": f"CS2023 {u['cs']}",
                "origen": f"CS2023, área {k['area']} ({k['area_nombre']}), unidad {u['cs']} \"{k['nombre']}\"", "ver": k.get("ver_tambien", [])}
    if "swe" in u:
        k = sw[u["swe"]]
        return {"id": "swe-" + u["swe"].replace(".", "-"), "code": f"SWE {u['swe']}", "original": k["titulo"], "base": "fuente",
                "temas": [{"texto": re.sub(r"^\d+\.\d+\s*", "", t), "nivel": None, "n": t.split(" ")[0]} for t in k["temas"]],
                "resultados": [], "corr": f"SWEBOK v4 {u['swe']}",
                "origen": f"SWEBOK v4.0, capítulo {k['cap']} ({k['cap_titulo']}), sección {u['swe']} \"{k['titulo']}\"", "ver": []}
    if "ce" in u:
        k = ce[u["ce"]]
        return {"id": slug(u["ce"]), "code": u["ce"], "original": k["nombre"], "base": "fuente", "temas": [],
                "resultados": k.get("resultados", []), "corr": f"CE2016 {u['ce']}",
                "origen": f"CE2016, área {k['area']} ({k['area_nombre']}), unidad {u['ce']} \"{k['nombre']}\"", "ver": []}
    temas = [{"texto": t, "nivel": None, "n": i + 1} for i, t in enumerate(u.get("temas", []))]
    for ref in u.get("idx", []):                 # temas = secciones literales de un libro abierto (índice descargado)
        ix = indice(ref["f"])
        if ix is None:
            raise SystemExit(f"{u['own']}: falta el índice {ref['f']} (ejecuta herramientas/biblioteca/indices.py)")
        corto = ix["titulo"].replace(" 2e", "")
        for c in ix["capitulos"]:
            if int(c["n"]) in ref["caps"]:
                temas += [{"texto": f"{sec['t']} ({corto} §{sec['n']})", "nivel": None, "n": sec["n"]} for sec in c.get("secciones", [])]
    return {"id": "own-" + slug(u["own"]), "code": u["own"], "original": None, "base": u.get("base", "sintesis"),
            "temas": temas, "resultados": [],
            "corr": None, "origen": "Unidad propia (" + u.get("base", "sintesis") + ") a partir de: " + ", ".join(u.get("fuentes", [])), "ver": []}


def plan_nodes(tax, cs, cs_req, sw, ce):
    nodes, cs2unit = [], {}
    for bi, b in enumerate(tax["ramas"], 1):
        bdir = RM / f"{bi:02d} {safe(b['t'])}"
        nodes.append({"tipo": "rama", "id": b["id"], "titulo": b["t"], "orden": bi, "dir": bdir, "file": bdir / f"{safe(b['t'])}.md", "raw": b})
        seq = 0
        for a in b["areas"]:
            if "orden" in a:                    # un área insertada delante declara su orden (p. ej. 0) y no desplaza a las existentes
                ai = a["orden"]
            else:
                seq += 1
                ai = seq
            adir = bdir / f"{ai:02d} {safe(a['t'])}"
            nodes.append({"tipo": "area", "id": a["id"], "titulo": a["t"], "orden": ai, "dir": adir, "file": adir / f"{safe(a['t'])}.md",
                          "raw": a, "rama": b})
            for ui, u in enumerate(a["u"], 1):
                m = unit_meta(u, cs, sw, ce)
                f = adir / f"{safe(m['code'] + ' - ' + u['t'])}.md"
                n = {"tipo": "unidad", "id": m["id"], "titulo": u["t"], "orden": ui, "dir": adir, "file": f, "raw": u, "meta": m, "area": a, "rama": b}
                nodes.append(n)
                if "cs" in u:
                    cs2unit[u["cs"]] = n
    # requisitos matemáticos de CS2023 -> aristas de área con fuente
    area_of_cs = {}
    for n in nodes:
        if n["tipo"] == "unidad" and "cs" in n["raw"]:
            area_of_cs.setdefault(n["raw"]["cs"].split("-")[0], set()).add(n["area"]["id"])
    auto = {}
    for code, req in cs_req.items():
        required = req.split("Desired")[0]
        for msf in sorted(set(re.findall(r"MSF-\w+", required))):
            for aid in area_of_cs.get(code, ()):
                if MSF_AREA.get(msf) and MSF_AREA[msf] != aid:
                    auto.setdefault(aid, []).append({"a": MSF_AREA[msf], "base": "fuente", "k": "completa",
                                                     "ref": f"CS2023 {code}, Mathematics Requirements: {msf} (requerido para el área completa)"})
    return nodes, cs2unit, auto


def link(n):
    return f"[[{n['file'].stem}]]"


def gen_block(text):
    return f"{GEN_A}\n{text.rstrip()}\n{GEN_B}"


def replace_gen(old, new_block):
    if GEN_A in old and GEN_B in old:
        a, b = old.index(GEN_A), old.index(GEN_B) + len(GEN_B)
        return old[:a] + new_block + old[b:]
    return None


def alias(s):
    """Texto seguro como alias de un enlace wiki: «|», «[» y «]» rompen el enlace en Obsidian. / Safe wikilink alias."""
    return re.sub(r"\s+", " ", str(s).replace("|", "–").replace("[", "(").replace("]", ")")).strip()


def bib_for(node_id):
    """Fuentes de la biblioteca que declaran este nodo en `nodos`."""
    out = []
    bdir = VAULT / "biblioteca"
    if not bdir.exists():
        return out
    for p in sorted(bdir.glob("*.md")):
        txt = p.read_text(encoding="utf-8")
        m = re.match(r"^---\n(.*?)\n---", txt, re.S)
        if not m:
            continue
        fm = yaml.safe_load(m.group(1)) or {}
        if node_id in (fm.get("nodos") or []):
            out.append((p.stem, fm.get("titulo", p.stem), fm.get("acceso", "?")))
    return out


def dónde_leer(node_id, u=None):
    """Capítulos y secciones concretas para investigar un nodo: de su `idx` (unidades construidas desde un índice) y de capitulos.yaml."""
    refs = list((u or {}).get("idx", [])) + list(lecturas().get(node_id, []))
    if not refs:
        return []
    L, atrib = ["", "## Dónde leer", "", "*Capítulos concretos según el índice descargado de cada libro. La correspondencia capítulo → nodo es una decisión propia"
                " (`decision`); los capítulos no se han resumido: léelos en la fuente.*", ""], set()
    for ref in refs:
        ix = indice(ref["f"])
        if ix is None:
            L.append(f"- {ref['f']}: índice no descargado")
            continue
        for c in ix["capitulos"]:
            if str(c["n"]) in {str(x) for x in ref["caps"]}:
                url = c.get("url") or (c["secciones"][0]["url"] if c.get("secciones") else ix["url"])
                L.append(f"- *{ix['titulo']}*, cap. {c['n']}: [{c['t']}]({url})")
        if "OpenStax" in ix.get("metodo", "") or ix["clave"].startswith("openstax"):
            atrib.add(f"*{ix['titulo']}* © OpenStax (Rice University), {ix['licencia']} ({ix.get('licencia_url', '')})")
    if atrib:
        L += ["", "Títulos de capítulos y secciones tomados de: " + "; ".join(sorted(atrib)) + "."]
    return L


def body_unit(n, by_id, cs2unit):
    m, a, b = n["meta"], n["area"], n["rama"]
    L = [f"> [!info] Ficha", f"> **Rama:** [[{safe(b['t'])}]] · **Área:** [[{safe(a['t'])}]] · **Procedencia:** `{m['base']}`",
         f"> **Origen:** {m['origen']}" + (f" · **Título original:** {m['original']}" if m["original"] else ""), ""]
    if m["resultados"]:
        L += ["## Objetivos de comprensión", "", "*Literales de la fuente (en inglés). Son metas, no respuestas: compruébalas sin ayuda.*", ""]
        L += [f"{i}. {r} ^o{i:02d}" for i, r in enumerate(m["resultados"], 1)] + [""]
    L += ["## Temas", ""]
    if m["temas"]:
        if n["raw"].get("idx"):
            L += ["*Temas = títulos literales de las secciones del libro abierto indicado (agrupación en unidades: síntesis propia).*", ""]
        elif m["base"] != "fuente":
            L += ["*Temas propuestos como síntesis (no proceden literalmente de un marco curricular).*", ""]
        for i, t in enumerate(m["temas"], 1):
            nivel = f" · *{t['nivel']}*" if t.get("nivel") else ""
            L.append(f"- {t['texto']}{nivel} ^t{i:02d}")
    else:
        L.append("- *La fuente no publica temas para esta unidad; consulta los objetivos y las fuentes.*")
    rel = []
    for code in m["ver"]:
        t = cs2unit.get(code)
        if t and t["id"] != n["id"]:
            rel.append(t)
    rel = list({r["id"]: r for r in rel}.values())
    if rel:
        L += ["", "## Relaciones", "", "Ver también (relación citada por CS2023 en los temas de esta unidad):", ""]
        L += [f"- {link(r)}" for r in rel]
    L += dónde_leer(n["id"], n["raw"])
    bib = bib_for(n["id"]) + bib_for(a["id"])
    if bib:
        L += ["", "## Fuentes para investigar", ""] + [f"- [[{s}|{alias(t)}]] · acceso: {acc}" for s, t, acc in dict.fromkeys(bib)]
    return "\n".join(L), [r["id"] for r in rel]


def body_area(n, by_id, children, auto_pre, all_nodes, unlocks=()):
    a, b = n["raw"], n["rama"]
    corr = a.get("corr", [])
    indep = {c.split()[0] for c in corr}
    cob = cobertura(a, children)
    L = ["> [!info] Ficha", f"> **Rama:** [[{safe(b['t'])}]] · **Procedencia:** `{a.get('base', 'sintesis')}` · **Cobertura:** `{cob}` — {COBERTURA[cob]}", "",
         "## Correspondencias", "", "*Nivel de lectura: **P** fuente primaria leída · **S** solo resúmenes que la citan · **F** estudio con metadatos verificados ·"
         " **?** pendiente. El número de correspondencias no mide la calidad del área.*", "", "| Marco | Elemento | Nivel |", "|---|---|---|"]
    for c in corr:
        parts = c.split(" ", 1)
        L.append(f"| {parts[0]} | {parts[1] if len(parts) > 1 else ''} | {nivel(c)} |")
    pres = list(a.get("pre", [])) + auto_pre.get(a["id"], [])
    seen, uniq = set(), []
    for p in pres:
        key = (p["a"], p["base"])
        if key not in seen:
            seen.add(key)
            uniq.append(p)
    if uniq:
        L += ["", "## Prerrequisitos", "", "*Tipo: **requiere** = necesaria para empezar · **recomienda** = conviene antes de profundizar ·"
              " **completa** = necesaria para completar el área, no para empezar. Base = de dónde sale la relación; el tipo es una decisión propia salvo"
              " cuando la fuente lo dice. Las relaciones «ver también» nunca son prerrequisitos.*", "",
              "| Área previa | Tipo | Base | Justificación |", "|---|---|---|---|"]
        for p in uniq:
            t = by_id.get(p["a"])
            L.append(f"| {link(t) if t else p['a']} | {p.get('k', 'recomienda')} | `{p['base']}` | {p['ref']} |")
    if unlocks:
        L += ["", "## Desbloquea", "", "Áreas que tienen esta como prerrequisito:", ""] + [f"- {link(by_id[u])}" for u in unlocks if u in by_id]
    if children:
        L += ["", "## Unidades", ""] + [f"- {link(c)}" + (f" · `{c['meta']['code']}`" if c['tipo'] == 'unidad' else "") for c in children]
    else:
        L += ["", "## Unidades", "", "*Área en **esqueleto**: todavía no tiene unidades investigadas. Las correspondencias, la línea de investigación y las"
              " fuentes de abajo son el punto de partida para desarrollarla.*"]
    L += dónde_leer(a["id"])
    if a.get("q"):
        L += ["", "## Preguntas para empezar a investigar", "", "*Propuesta de la IA (procedencia `decision`): descártalas o reescríbelas. No tienen respuesta aquí a propósito.*", ""]
        L += [f"- {q}" for q in a["q"]]
    bib = bib_for(a["id"])
    if bib:
        L += ["", "## Fuentes para investigar", ""] + [f"- [[{s}|{alias(t)}]] · acceso: {acc}" for s, t, acc in bib]
    cats = ARXIV.get(a["id"], [])
    if cats:
        L += ["", "## Investigación actual", "", "*Dónde se publican hoy avances de esta área (preprints sin revisión por pares; categorías de arXiv elegidas por diseño)."
              " Usa la plantilla **Noticia o avance** para lo que leas.*", ""] + [f"- [arXiv {c} — recientes](https://arxiv.org/list/{c}/recent)" for c in cats]
    L += ["", "## Mapa", "", f"![[mapa - {a['id']}.svg]]", "", f"Versión editable en Canvas: [[mapa - {a['id']}.canvas]]"]
    return "\n".join(L), [p["a"] for p in uniq]


COBERTURA = {"profunda": "unidades con temas u objetivos literales de una fuente",
             "basica": "unidades propias (síntesis) con fuentes, sin marco curricular literal",
             "esqueleto": "solo correspondencias, preguntas y líneas de investigación; pendiente de desarrollo"}


def cobertura(a, children):
    if not children:
        return "esqueleto"
    return "profunda" if any(c["meta"]["base"] == "fuente" or c["raw"].get("idx") for c in children) else "basica"


def body_rama(n, children):
    b = n["raw"]
    L = ["> [!info] Ficha", f"> **Campo OCDE (FORD):** {b.get('ford', '—')} · **Procedencia:** `sintesis`", "", b.get("desc", ""), "",
         "## Correspondencias", "", ", ".join(b.get("corr", [])), "", "## Áreas", ""]
    L += [f"- {link(c)} · cobertura `{cobertura(c['raw'], c['_units'])}`" for c in children]
    L += ["", "## Mapa", "", f"![[mapa - {b['id']}.svg]]", "", f"Versión editable en Canvas: [[mapa - {b['id']}.canvas]]"]
    return "\n".join(L)


PERSONAL = {
    "unidad": "\n## Mis preguntas\n\n- \n\n## Mi trabajo\n\n*Enlaza aquí tus notas, diagramas, experimentos y evidencias de aprendizaje (carpeta `trabajo/`).*\n\n- \n",
    "area": "\n## Mi recorrido por esta área\n\n- \n",
    "rama": "\n## Notas sobre esta rama\n\n- \n",
}


def render(n, frontmatter, gen_text):
    return fm_dump(frontmatter) + f"\n# {n['titulo']}\n\n" + gen_block(gen_text) + "\n" + PERSONAL[n["tipo"]]


# ---------------------------------------------------------------- rutas de aprendizaje (ADR 0014)
RD = VAULT / "rutas"


def ruta_name(r):
    return safe(f"Ruta - {r['t']}")


def plan_rutas(data):
    out = []

    def walk(r, parent_dir, orden, madre, chain):
        d = parent_dir / f"{orden:02d} {ruta_name(r)}"
        n = {"r": r, "dir": d, "file": d / f"{ruta_name(r)}.md", "orden": orden, "madre": madre, "chain": chain, "hijas": []}
        out.append(n)
        k = 0
        for paso in r.get("pasos", []):
            if "pasos" in paso:
                k += 1
                n["hijas"].append(walk(paso, d, k, n, chain + [n]))
        return n
    tops = [walk(r, RD, i, None, []) for i, r in enumerate(data.get("rutas", []), 1)]
    return out, tops


def cob_of(x):
    """Cobertura de una ruta: la suya o, si no la declara, la de su madre más cercana que la declare."""
    while x is not None:
        if x["r"].get("cobertura"):
            return x["r"]["cobertura"]
        x = x["madre"]
    return "basica"


def lectura_md(refs):
    parts = []
    for ref in refs:
        ix = indice(ref["f"])
        if ix is None:
            continue
        caps = [c for c in ix["capitulos"] if str(c["n"]) in {str(x) for x in ref["caps"]}]
        if caps:
            parts.append(f"*{ix['titulo']}*: " + ", ".join(f"cap. {c['n']} [{c['t']}]({c.get('url') or (c['secciones'][0]['url'] if c.get('secciones') else ix['url'])})" for c in caps))
    return parts


def paso_md(i, paso, by_id, hijas, rutas_by_id):
    if "pasos" in paso:
        h = rutas_by_id[paso["id"]]
        cob = paso.get("cobertura")
        return [f"{i}. **Subruta:** [[{h['file'].stem}]] — {paso.get('meta', '')}" + (f" *(cobertura: {cob})*" if cob == "esqueleto" else "")]
    ref = paso["n"]
    nid, _, anchor = ref.partition("#^")
    node = by_id.get(nid)
    if node is None:
        return [f"{i}. ⚠ referencia inexistente `{ref}`"]
    if anchor:
        tema = next((t for j, t in enumerate(node["meta"]["temas"], 1) if f"t{j:02d}" == anchor), None) if node["tipo"] == "unidad" else None
        texto = tema["texto"] if tema else anchor
        L = [f"{i}. **Estudia** el tema [[{node['file'].stem}#^{anchor}|{alias(texto)}]] de la unidad [[{node['file'].stem}]]"]
    else:
        code = node.get("meta", {}).get("code") if node["tipo"] == "unidad" else None
        L = [f"{i}. **Estudia** [[{node['file'].stem}]]" + (f" · `{code}`" if code else "") + (" (área completa)" if node["tipo"] == "area" else "")]
    refs = paso.get("leer") or lecturas().get(nid) or node.get("raw", {}).get("idx") or []
    lect = lectura_md(refs)
    for k in paso.get("fuentes", []):             # fuentes de la biblioteca elegidas para este paso
        f = VAULT / "biblioteca" / f"{k}.md"
        if f.exists():
            fm_ = yaml.safe_load(re.match(r"^---\n(.*?)\n---", f.read_text(encoding="utf-8"), re.S).group(1)) or {}
            lect.append(f"[[{k}|{alias(fm_.get('titulo', k))}]] (acceso {fm_.get('acceso', '?')})")
        else:
            lect.append(f"⚠ fuente `{k}` no está en la biblioteca")
    if not lect:
        bib = bib_for(nid) or (bib_for(node["area"]["id"]) if node["tipo"] == "unidad" else [])
        lect = [f"[[{k}|{alias(t)}]] (acceso {a})" for k, t, a in bib[:3]]
    L.append("   - **Lee:** " + (" · ".join(lect) if lect else "⚠ sin lectura asignada"))
    objs = node.get("meta", {}).get("resultados", []) if node["tipo"] == "unidad" else []
    want = paso.get("comprueba")
    if objs:
        sel = [int(o[1:]) for o in want] if want else list(range(1, len(objs) + 1))
        L.append("   - **Comprueba sin ayuda:** " + " · ".join(f"[[{node['file'].stem}#^o{k:02d}|objetivo {k}]]" for k in sel if k <= len(objs)))
    else:
        L.append("   - **Comprueba sin ayuda:** explica de memoria los temas del paso y responde sin IA a los ejercicios o preguntas de las lecturas indicadas (plantilla «Evidencia de aprendizaje»).")
    if paso.get("nota"):
        L.append(f"   - *Orientación:* {paso['nota']}")
    return L


def body_ruta(n, by_id, rutas_by_id, plan):
    r = n["r"]
    miga = " › ".join(["[[Rutas]]"] + [f"[[{c['file'].stem}]]" for c in n["chain"]] + [f"**{r['t']}**"])
    cob = cob_of(n)
    L = ["> [!info] Ruta de aprendizaje", f"> **Estás en:** {miga}",
         f"> **Procedencia del orden:** `{r.get('base', 'decision')}` — {r.get('ref', '')}", f"> **Cobertura:** `{cob}`", "",
         f"**Para quién:** {r.get('para', '')}", "", f"**Al terminar podrás:** {r.get('meta', '')}", "", "## Antes de empezar", ""]
    ent = r.get("entrada", [])
    if not ent:
        L.append("Nada: puedes empezar por aquí.")
    for k, txt in (("requiere", "**Necesitas antes** (requiere)"), ("recomienda", "**Conviene antes** (recomienda)")):
        items = [e["r"] for e in ent if e["k"] == k]
        if items:
            links = []
            for x in items:
                t = rutas_by_id.get(x) or by_id.get(x)
                links.append(f"[[{t['file'].stem}]]" if t else f"⚠ `{x}`")
            L.append(f"- {txt}: " + " · ".join(links))
    L += ["", "## Pasos", "", "*Sigue el orden; los pasos son enlaces a la base científica (no copias). Cada uno indica qué leer y cómo comprobar, sin ayuda, que lo dominas.*", ""]
    for i, paso in enumerate(r.get("pasos", []), 1):
        L += paso_md(i, paso, by_id, n["hijas"], rutas_by_id)
    L += ["", "## Cómo saber que dominas esta ruta", "", r.get("dominio", "Pendiente de definir."), "", "## Mapa", "",
          f"![[mapa - {r['id']}.svg]]", "", f"Versión editable: [[mapa - {r['id']}.canvas]]"]
    sib = n["madre"]["hijas"] if n["madre"] else [x for x in plan if x["madre"] is None]
    i = sib.index(n)
    nxt = [f"- **Siguiente:** [[{sib[i + 1]['file'].stem}]]"] if i + 1 < len(sib) else []
    up = [f"- **Vuelve a:** [[{n['madre']['file'].stem}]]"] if n["madre"] else ["- **Vuelve a:** [[Rutas]]"]
    L += ["", "## Después", ""] + nxt + up
    return "\n".join(L)


def body_indice_rutas(tops, plan):
    L = ["*Las rutas son la estructura **pedagógica**: dicen por dónde empezar, qué estudiar primero y cómo comprobar el dominio."
         " Reutilizan la base científica (`roadmap/`) mediante enlaces; no duplican conceptos. Cada ruta se divide en subrutas sin límite de"
         " profundidad, y cada nivel muestra solo sus pasos.*", "", "## ¿Desde dónde partes?", "",
         "| Si… | empieza por |", "|---|---|"]
    byid = {x["r"]["id"]: x for x in plan}
    def l(i):
        return f"[[{byid[i]['file'].stem}]]" if i in byid else i
    L += [f"| no dominas el álgebra escolar ni sabes programar | {l('ruta-empezar')} y después {l('ruta-fundamentos')} |",
          f"| sabes programar pero no dominas las matemáticas | {l('ruta-numeros-y-algebra-1')} (salta {l('ruta-primeros-programas')}) |",
          f"| dominas álgebra y precálculo pero no programas | {l('ruta-primeros-programas')} |",
          f"| tienes los fundamentos y quieres el núcleo de la computación | {l('ruta-computacion')} |",
          f"| quieres entender el hardware desde la física | {l('ruta-ingenieria-computadores')} |",
          f"| ya tienes una base universitaria | {l('ruta-especializaciones')} o {l('ruta-hacia-la-investigacion')} |",
          "", "## Todas las rutas", ""]
    def walk(n, d):
        cob = n["r"].get("cobertura", "")
        L.append("  " * d + f"- [[{n['file'].stem}]]" + (f" · *{cob}*" if cob else ""))
        for h in n["hijas"]:
            walk(h, d + 1)
    for t in tops:
        walk(t, 0)
    L += ["", "## Mapa completo", "", "![[Rutas.svg]]", "", "Para seguir donde lo dejaste: [[Rutas.base]] (rutas por estado)."]
    return "\n".join(L)


def build_rutas(by_id, check):
    p = DATOS / "rutas.yaml"
    if not p.exists():
        return 0, 0, 0
    plan, tops = plan_rutas(yaml.safe_load(p.read_text(encoding="utf-8")))
    ids = [x["r"]["id"] for x in plan]
    if len(set(ids)) != len(ids) or set(ids) & set(by_id):
        raise SystemExit("ids de ruta duplicados o en conflicto con la base científica")
    stems = [x["file"].stem for x in plan]
    if len(set(stems)) != len(stems):
        raise SystemExit("títulos de ruta repetidos: " + str({s_ for s_ in stems if stems.count(s_) > 1}))
    existing = {}
    for f in RD.rglob("*.md") if RD.exists() else []:
        mo = re.match(r"^---\n(.*?)\n---", f.read_text(encoding="utf-8"), re.S)
        if mo:
            fid = (yaml.safe_load(mo.group(1)) or {}).get("id")
            if fid:
                existing[fid] = f
    for x in plan:
        if x["r"]["id"] in existing and existing[x["r"]["id"]] != x["file"]:
            x["file"], x["dir"] = existing[x["r"]["id"]], existing[x["r"]["id"]].parent   # ruta movida o renombrada por el usuario: se respeta
    rutas_by_id = {x["r"]["id"]: x for x in plan}
    created = updated = same = 0
    docs = [(x, body_ruta(x, by_id, rutas_by_id, plan)) for x in plan]
    for x, gen in docs:
        r = x["r"]
        ent = r.get("entrada", [])
        fm = {"id": r["id"], "tipo": "ruta", "titulo": r["t"], "orden": x["orden"], "procedencia": r.get("base", "decision"),
              "cobertura": cob_of(x), "pasos": [pp["id"] if "pasos" in pp else pp["n"] for pp in r.get("pasos", [])],
              "entrada_requiere": [e["r"] for e in ent if e["k"] == "requiere"], "entrada_recomienda": [e["r"] for e in ent if e["k"] == "recomienda"],
              "estado": "sin-empezar"}
        c, u, sm = write_node(x["file"], fm, r["t"], gen, "\n## Mi recorrido\n\n*Notas, dudas y evidencias de esta ruta.*\n\n- \n", check)
        created, updated, same = created + c, updated + u, same + sm
    idx = RD / "Rutas.md"
    c, u, sm = write_node(idx, {"id": "rutas", "tipo": "indice", "titulo": "Rutas de aprendizaje"}, "Rutas de aprendizaje",
                          body_indice_rutas(tops, plan), "\n## Mis notas\n\n- \n", check)
    return created + c, updated + u, same + sm


def write_node(f, fm, titulo, gen, personal, check):
    new_block = gen_block(gen)
    if f.exists():
        old = f.read_text(encoding="utf-8")
        new = replace_gen(old, new_block)
        if new is None:
            print(f"AVISO: {f.relative_to(VAULT)} no tiene bloque generado; no se toca")
            return 0, 0, 1
        mo = re.match(r"^---\n(.*?)\n---\n", new, re.S)
        if mo:
            new = fm_dump(merge_fm(fm, yaml.safe_load(mo.group(1)) or {})) + new[mo.end():]
        if new == old:
            return 0, 0, 1
        if not check:
            f.write_text(new, encoding="utf-8")
        return 0, 1, 0
    if not check:
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(fm_dump(fm) + f"\n# {titulo}\n\n" + new_block + "\n" + personal, encoding="utf-8")
    return 1, 0, 0


def main(check=False):
    tax, cs, cs_req, sw, ce = load()
    nodes, cs2unit, auto_pre = plan_nodes(tax, cs, cs_req, sw, ce)
    by_id = {n["id"]: n for n in nodes}
    ids = [n["id"] for n in nodes]
    dup = {i for i in ids if ids.count(i) > 1}
    stems = [n["file"].stem for n in nodes]
    dup_stems = {s for s in stems if stems.count(s) > 1}
    if dup or dup_stems:
        raise SystemExit(f"ids o nombres duplicados: {dup or ''} {dup_stems or ''}")
    # identificadores estables: si un nodo ya existe con otra ruta (cambió su título o su carpeta), se MUEVE conservando su contenido
    existing = {}
    for f in RM.rglob("*.md") if RM.exists() else []:
        mo = re.match(r"^---\n(.*?)\n---", f.read_text(encoding="utf-8"), re.S)
        if mo:
            fid = (yaml.safe_load(mo.group(1)) or {}).get("id")
            if fid:
                existing.setdefault(fid, []).append(f)
    adopted = 0
    for n in nodes:
        olds = existing.get(n["id"], [])
        if olds and n["file"] not in olds:
            n["file"], n["dir"] = olds[0], olds[0].parent      # la nota del usuario es canónica: no se mueve ni se renombra
            adopted += 1
    if adopted:
        print(f"nodos con nombre o ubicación cambiados por el usuario (se respetan): {adopted}")
    for n in nodes:
        if n["tipo"] == "area":
            n["_units"] = [c for c in nodes if c["tipo"] == "unidad" and c["area"]["id"] == n["id"]]
    unlocks = {}
    for n in nodes:
        if n["tipo"] == "area":
            for p in list(n["raw"].get("pre", [])) + auto_pre.get(n["id"], []):
                unlocks.setdefault(p["a"], [])
                if n["id"] not in unlocks[p["a"]]:
                    unlocks[p["a"]].append(n["id"])
    created = updated = same = 0
    for n in nodes:
        if n["tipo"] == "rama":
            children = [c for c in nodes if c["tipo"] == "area" and c["rama"]["id"] == n["id"]]
            gen = body_rama(n, children)
            fm = {"id": n["id"], "tipo": "rama", "titulo": n["titulo"], "orden": n["orden"], "procedencia": "sintesis",
                  "correspondencias": n["raw"].get("corr", [])}
        elif n["tipo"] == "area":
            children = [c for c in nodes if c["tipo"] == "unidad" and c["area"]["id"] == n["id"]]
            gen, pre = body_area(n, by_id, children, auto_pre, nodes, unlocks.get(n["id"], []))
            allp = list(n["raw"].get("pre", [])) + auto_pre.get(n["id"], [])
            kind = {k: sorted({p["a"] for p in allp if p.get("k", "recomienda") == k}) for k in KINDS}
            fm = {"id": n["id"], "tipo": "area", "titulo": n["titulo"], "orden": n["orden"], "procedencia": n["raw"].get("base", "sintesis"),
                  "prerrequisitos": pre, "requiere": kind["requiere"], "recomienda": kind["recomienda"], "completa_con": kind["completa"],
                  "cobertura": cobertura(n["raw"], children), "correspondencias": n["raw"].get("corr", []), "estado": "sin-empezar"}
        else:
            gen, rel = body_unit(n, by_id, cs2unit)
            m = n["meta"]
            fm = {"id": n["id"], "tipo": "unidad", "titulo": n["titulo"], "orden": n["orden"], "procedencia": m["base"],
                  "codigo": m["code"], "correspondencias": [m["corr"]] if m["corr"] else [], "relacionados": rel, "estado": "sin-empezar"}
            if m["original"]:
                fm["titulo_original"] = m["original"]
        new_block = gen_block(gen)
        if n["file"].exists():
            old = n["file"].read_text(encoding="utf-8")
            new = replace_gen(old, new_block)
            if new is None:
                print(f"AVISO: {n['file'].relative_to(VAULT)} no tiene bloque generado; no se toca")
                continue
            # el frontmatter generado se actualiza conservando los campos que el usuario haya cambiado (estado, notas propias)
            mo = re.match(r"^---\n(.*?)\n---\n", new, re.S)
            if mo:
                old_fm = yaml.safe_load(mo.group(1)) or {}
                new = fm_dump(merge_fm(fm, old_fm)) + new[mo.end():]
            if new != old:
                updated += 1
                if not check:
                    n["file"].write_text(new, encoding="utf-8")
            else:
                same += 1
        else:
            created += 1
            if not check:
                n["dir"].mkdir(parents=True, exist_ok=True)
                n["file"].write_text(render(n, fm, gen), encoding="utf-8")
    rc, ru, rs = build_rutas(by_id, check)
    created, updated, same = created + rc, updated + ru, same + rs
    print(f"rutas: creadas={rc} actualizadas={ru} sin_cambios={rs}")
    print(f"nodos={len(nodes)} (ramas={sum(n['tipo'] == 'rama' for n in nodes)}, áreas={sum(n['tipo'] == 'area' for n in nodes)}, "
          f"unidades={sum(n['tipo'] == 'unidad' for n in nodes)}) creados={created} actualizados={updated} sin_cambios={same}"
          + (" [--check: no se escribió nada]" if check else ""))
    return 1 if (check and (created or updated)) else 0


if __name__ == "__main__":
    sys.exit(main("--check" in sys.argv))
