#!/usr/bin/env python3
"""Builds the ENGLISH vault of Computing Atlas (computing-atlas/en) from the SAME research data as the Spanish vault.

- Data: investigacion/datos/{taxonomia,rutas,capitulos,candidatas}.yaml, cs2023/swebok4/ce2016.json, indices/ (shared with Spanish).
- English text of own content: investigacion/datos/en.yaml (keyed by id). Missing entries are an ERROR (no fallback to Spanish).
- Framework units use their original English title (CS2023, SWEBOK, CE2016); topics, objectives, OpenStax sections and library titles are
  already English in the sources.
- Ids, topic/objective anchors and path references are identical to the Spanish vault.
- Engine: Study Atlas's bilingual engine (study-atlas/en/base/vault/sistema/motor), installed into computing-atlas/en/system/motor.
- Library cards are rendered from the already-verified Spanish cards' metadata (no second network pass); `consulta_ia` is identical.
- Same ownership rules as the Spanish builder: only the `%% gen %%` block and system keys are rewritten.
Usage: python3 herramientas/en/construir_en.py [--check]
"""
import json
import re
import shutil
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "herramientas" / "curriculo"))
import construir_vault as cv  # noqa: E402  (Spanish builder: shared constants and data loaders)

DATOS = ROOT / "investigacion" / "datos"
EN = yaml.safe_load((DATOS / "en.yaml").read_text(encoding="utf-8"))
ES_VAULT = ROOT / "computing-atlas" / "es"
VAULT = ROOT / "computing-atlas" / "en"
ENGINE_SRC = ROOT / "study-atlas" / "en" / "base" / "vault" / "sistema" / "motor"
C = {"base": "knowledge", "rutas": "paths", "mapas": "maps", "biblioteca": "library", "trabajo": "work", "sistema": "system",
     "metodo": "method", "plantillas": "templates", "actualidad": "news"}
MOTOR = VAULT / C["sistema"] / "motor"
GEN_A, GEN_B = "%% gen:inicio %%", "%% gen:fin %%"
SYSTEM_KEYS = cv.SYSTEM_KEYS
FALTAN = []


def tr(section, key, field=None):
    v = EN.get(section, {}).get(key)
    if v is not None and field:
        v = v.get(field) if isinstance(v, dict) else None
    if v in (None, "", []):
        FALTAN.append(f"en.yaml: {section}.{key}" + (f".{field}" if field else ""))
        return f"[MISSING {key}]"
    return v


def safe(name):
    return cv.safe(name)


def corr_en(c):
    """Mapping strings are data; the few with a Spanish annotation are translated in en.yaml (corr)."""
    return EN.get("corr", {}).get(c, c)


def alias(s):
    return re.sub(r"\s+", " ", str(s).replace("|", "–").replace("[", "(").replace("]", ")")).strip()


def fm_dump(d):
    return cv.fm_dump(d)


def install_engine():
    if not ENGINE_SRC.exists():                 # repositorio publicado sin Study Atlas: se usa el motor ya instalado en el vault
        return
    MOTOR.mkdir(parents=True, exist_ok=True)
    for f in ("roadmap.py", "validar.py", "recorridos.py", "textos.json"):
        s, d = ENGINE_SRC / f, MOTOR / f
        if not d.exists() or d.read_bytes() != s.read_bytes():
            shutil.copy2(s, d)


def T():
    src = ENGINE_SRC if ENGINE_SRC.exists() else MOTOR
    return json.loads((src / "textos.json").read_text(encoding="utf-8"))["en"]


# ---------------------------------------------------------------- knowledge base
def plan(tax, cs, cs_req, sw, ce):
    RM = VAULT / C["base"]
    nodes, cs2unit = [], {}
    for bi, b in enumerate(tax["ramas"], 1):
        bt = tr("ramas", b["id"], "t")
        bdir = RM / f"{bi:02d} {safe(bt)}"
        nodes.append({"tipo": "rama", "id": b["id"], "titulo": bt, "orden": bi, "dir": bdir, "file": bdir / f"{safe(bt)}.md", "raw": b})
        seq = 0
        for a in b["areas"]:
            if "orden" in a:
                ai = a["orden"]
            else:
                seq += 1
                ai = seq
            at = tr("areas", a["id"], "t")
            adir = bdir / f"{ai:02d} {safe(at)}"
            nodes.append({"tipo": "area", "id": a["id"], "titulo": at, "orden": ai, "dir": adir, "file": adir / f"{safe(at)}.md", "raw": a, "rama": b})
            for ui, u in enumerate(a["u"], 1):
                m = cv.unit_meta(u, cs, sw, ce)            # same ids, codes, topics and objectives as the Spanish vault
                if "own" in u:
                    title = tr("own", u["own"], "t")
                    fuentes = EN.get("own", {}).get(u["own"], {}).get("fuentes") or u.get("fuentes", [])
                    m["origen"] = f"Own unit ({m['base']}) based on: " + ", ".join(fuentes)
                else:
                    title = m["original"]
                    if "cs" in u:
                        k = cs[u["cs"]]
                        m["origen"] = f"CS2023, area {k['area']} ({k['area_nombre']}), unit {u['cs']} '{k['nombre']}'"
                    elif "swe" in u:
                        k = sw[u["swe"]]
                        m["origen"] = f"SWEBOK v4.0, chapter {k['cap']} ({k['cap_titulo']}), section {u['swe']} '{k['titulo']}'"
                    else:
                        k = ce[u["ce"]]
                        m["origen"] = f"CE2016, area {k['area']} ({k['area_nombre']}), unit {u['ce']} '{k['nombre']}'"
                n = {"tipo": "unidad", "id": m["id"], "titulo": title, "orden": ui, "dir": adir, "file": adir / f"{safe(m['code'] + ' - ' + title)}.md",
                     "raw": u, "meta": m, "area": a, "rama": b}
                nodes.append(n)
                if "cs" in u:
                    cs2unit[u["cs"]] = n
    area_of_cs = {}
    for n in nodes:
        if n["tipo"] == "unidad" and "cs" in n["raw"]:
            area_of_cs.setdefault(n["raw"]["cs"].split("-")[0], set()).add(n["area"]["id"])
    auto = {}
    for code, req in cs_req.items():
        for msf in sorted(set(re.findall(r"MSF-\w+", req.split("Desired")[0]))):
            for aid in area_of_cs.get(code, ()):
                if cv.MSF_AREA.get(msf) and cv.MSF_AREA[msf] != aid:
                    auto.setdefault(aid, []).append({"a": cv.MSF_AREA[msf], "base": "fuente", "k": "completa",
                                                     "ref": f"CS2023 {code}, Mathematics Requirements: {msf} (required for the whole area)"})
    return nodes, cs2unit, auto


def bib_for(node_id):
    out, bdir = [], VAULT / C["biblioteca"]
    for p in sorted(bdir.glob("*.md")) if bdir.exists() else []:
        m = re.match(r"^---\n(.*?)\n---", p.read_text(encoding="utf-8"), re.S)
        fm = (yaml.safe_load(m.group(1)) or {}) if m else {}
        if node_id in (fm.get("nodos") or []):
            out.append((p.stem, fm.get("titulo", p.stem), fm.get("acceso", "?")))
    return out


def chapters(refs, t):
    out, atrib = [], set()
    for ref in refs:
        ix = cv.indice(ref["f"])
        if ix is None:
            out.append((None, f"{ref['f']}: {t['indice_no_descargado']}"))
            continue
        for c in ix["capitulos"]:
            if str(c["n"]) in {str(x) for x in ref["caps"]}:
                url = c.get("url") or (c["secciones"][0]["url"] if c.get("secciones") else ix["url"])
                out.append((ix, f"*{ix['titulo']}*, {t['cap']} {c['n']}: [{c['t']}]({url})"))
        if ix.get("licencia_verificada"):
            atrib.add(f"*{ix['titulo']}* — {ix['licencia']}")
    return out, atrib


def donde_leer(node_id, raw, t):
    refs = list((raw or {}).get("idx", [])) + list(cv.lecturas().get(node_id, []))
    if not refs:
        return []
    items, atrib = chapters(refs, t)
    L = ["", f"## {t['h_donde_leer']}", "", f"*{t['donde_leer_nota']}*", ""] + [f"- {x}" for _, x in items]
    if atrib:
        L += ["", t["atribucion"] + " " + "; ".join(sorted(atrib)) + "."]
    return L


def body_unit(n, cs2unit, t):
    m, a, b = n["meta"], n["area"], n["rama"]
    at, bt = tr("areas", a["id"], "t"), tr("ramas", b["id"], "t")
    L = [f"> [!info] {t['ficha']}", f"> **{t['rama']}:** [[{safe(bt)}]] · **{t['area']}:** [[{safe(at)}]] · **{t['procedencia']}:** `{m['base']}`",
         f"> **{t['origen']}:** {m['origen']}", ""]
    if m["resultados"]:
        L += [f"## {t['h_objetivos']}", "", f"*{t['objetivos_nota']}*", ""] + [f"{i}. {r} ^o{i:02d}" for i, r in enumerate(m["resultados"], 1)] + [""]
    L += [f"## {t['h_temas']}", ""]
    if m["temas"]:
        if n["raw"].get("idx"):
            L += [f"*{t['temas_idx']}*", ""]
        elif m["base"] != "fuente":
            L += [f"*{t['temas_sintesis']}*", ""]
        L += [f"- {x['texto']}" + (f" · *{x['nivel']}*" if x.get("nivel") else "") + f" ^t{i:02d}" for i, x in enumerate(m["temas"], 1)]
    else:
        L.append(f"- *{t['sin_temas']}*")
    rel = list({r["id"]: r for r in (cs2unit[c] for c in m["ver"] if c in cs2unit and cs2unit[c]["id"] != n["id"])}.values())
    if rel:
        L += ["", f"## {t['h_relaciones']}", "", t["ver_tambien_nota"].format(m="CS2023"), ""] + [f"- [[{r['file'].stem}]]" for r in rel]
    L += donde_leer(n["id"], n["raw"], t)
    bib = bib_for(n["id"]) + bib_for(a["id"])
    if bib:
        L += ["", f"## {t['h_fuentes']}", ""] + [f"- [[{s}|{alias(x)}]] · {t['acceso']}: {acc}" for s, x, acc in dict.fromkeys(bib)]
    return "\n".join(L), [r["id"] for r in rel]


def cobertura(children):
    if not children:
        return "esqueleto"
    return "profunda" if any(c["meta"]["base"] == "fuente" or c["raw"].get("idx") for c in children) else "basica"


def body_area(n, by_id, children, pres, unlocks, t):
    a, b = n["raw"], n["rama"]
    cob = cobertura(children)
    L = [f"> [!info] {t['ficha']}", f"> **{t['rama']}:** [[{safe(tr('ramas', b['id'], 't'))}]] · **{t['procedencia']}:** `{a.get('base', 'sintesis')}` · "
         f"**{t['cobertura']}:** `{cob}` — {t['cob_' + cob]}", ""]
    corr = [corr_en(c) for c in a.get("corr", [])]
    if corr:
        L += [f"## {t['h_correspondencias']}", "", f"*{t['niveles_nota']}*", "", f"| {t['marco']} | {t['elemento']} | {t['nivel']} |", "|---|---|---|"]
        for c in corr:
            parts = c.split(" ", 1)
            L.append(f"| {parts[0]} | {parts[1] if len(parts) > 1 else ''} | {cv.nivel(c)} |")
        L.append("")
    if pres:
        L += [f"## {t['h_prerrequisitos']}", "", f"*{t['pre_nota']}*", "", f"| {t['area_previa']} | {t['tipo']} | {t['base']} | {t['justificacion']} |", "|---|---|---|---|"]
        L += [f"| [[{by_id[p['a']]['file'].stem}]] | {p.get('k', 'recomienda')} | `{p['base']}` | {p['ref']} |" for p in pres]
        L.append("")
    if unlocks:
        L += [f"## {t['h_desbloquea']}", ""] + [f"- [[{by_id[u]['file'].stem}]]" for u in unlocks] + [""]
    L += [f"## {t['h_unidades']}", ""] + ([f"- [[{c['file'].stem}]] · `{c['meta']['code']}`" for c in children] if children else [f"*{t['area_esqueleto']}*"])
    L += donde_leer(a["id"], a, t)
    qs = tr("areas", a["id"], "q") if a.get("q") else []
    if qs:
        L += ["", f"## {t['h_preguntas']}", "", f"*{t['preguntas_nota']}*", ""] + [f"- {q}" for q in qs]
    bib = bib_for(a["id"])
    if bib:
        L += ["", f"## {t['h_fuentes']}", ""] + [f"- [[{s}|{alias(x)}]] · {t['acceso']}: {acc}" for s, x, acc in bib]
    cats = cv.ARXIV.get(a["id"], [])
    if cats:
        L += ["", f"## {t['h_investigacion']}", "", f"*{t['investigacion_nota']}*", ""] + [f"- [arXiv {c} — recent](https://arxiv.org/list/{c}/recent)" for c in cats]
    L += ["", f"## {t['h_mapa']}", "", f"![[map - {a['id']}.svg]]", "", f"{t['canvas_editable']}: [[map - {a['id']}.canvas]]"]
    return "\n".join(L)


def body_rama(n, children, t):
    b = n["raw"]
    L = [f"> [!info] {t['ficha']}", f"> **{t['clasificacion']}:** OECD FORD {tr('ramas', b['id'], 'clasificacion')} · **{t['procedencia']}:** `sintesis`", "",
         tr("ramas", b["id"], "desc"), ""]
    if b.get("corr"):
        L += [f"## {t['h_correspondencias']}", "", ", ".join(corr_en(c) for c in b["corr"]), ""]
    L += [f"## {t['h_areas']}", ""] + [f"- [[{c['file'].stem}]] · {t['cobertura']} `{cobertura(c['_units'])}`" for c in children]
    L += ["", f"## {t['h_mapa']}", "", f"![[map - {b['id']}.svg]]", "", f"{t['canvas_editable']}: [[map - {b['id']}.canvas]]"]
    return "\n".join(L)


def write_node(f, fm, titulo, gen, personal, check):
    block = f"{GEN_A}\n{gen.rstrip()}\n{GEN_B}"
    if f.exists():
        old = f.read_text(encoding="utf-8")
        if GEN_A not in old or GEN_B not in old:
            return 0, 0, 1
        new = old[:old.index(GEN_A)] + block + old[old.index(GEN_B) + len(GEN_B):]
        mo = re.match(r"^---\n(.*?)\n---\n", new, re.S)
        if mo:
            new = fm_dump(cv.merge_fm(fm, yaml.safe_load(mo.group(1)) or {})) + new[mo.end():]
        if new == old:
            return 0, 0, 1
        if not check:
            f.write_text(new, encoding="utf-8")
        return 0, 1, 0
    if not check:
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(fm_dump(fm) + f"\n# {titulo}\n\n" + block + "\n" + personal, encoding="utf-8")
    return 1, 0, 0


# ---------------------------------------------------------------- paths
def plan_rutas(data):
    out = []

    def walk(r, parent_dir, orden, madre, chain):
        title = tr("rutas", r["id"], "t")
        name = safe(f"Path - {title}")
        d = parent_dir / f"{orden:02d} {name}"
        x = {"r": r, "id": r["id"], "t": title, "dir": d, "file": d / f"{name}.md", "orden": orden, "madre": madre, "chain": chain, "hijas": []}
        out.append(x)
        k = 0
        for p in r.get("pasos", []):
            if "pasos" in p:
                k += 1
                x["hijas"].append(walk(p, d, k, x, chain + [x]))
        return x
    tops = [walk(r, VAULT / C["rutas"], i, None, []) for i, r in enumerate(data["rutas"], 1)]
    return out, tops


def cob_of(x):
    while x is not None:
        if x["r"].get("cobertura"):
            return x["r"]["cobertura"]
        x = x["madre"]
    return "basica"


def paso_md(i, rid, p, by_id, rutas_by_id, t):
    if "pasos" in p:
        h = rutas_by_id[p["id"]]
        return [f"{i}. **{t['subruta']}:** [[{h['file'].stem}]] — {tr('rutas', p['id'], 'meta')}" + (f" *({t['esqueleto']})*" if p.get("cobertura") == "esqueleto" else "")]
    nid, _, anchor = p["n"].partition("#^")
    node = by_id[nid]
    stem = node["file"].stem
    if anchor:
        temas = node["meta"]["temas"]
        j = int(anchor[1:])
        L = [f"{i}. **{t['estudia']}** {t['el_tema']} [[{stem}#^{anchor}|{alias(temas[j - 1]['texto'])}]] {t['de_la_unidad']} [[{stem}]]"]
    else:
        code = node.get("meta", {}).get("code") if node["tipo"] == "unidad" else None
        L = [f"{i}. **{t['estudia']}** [[{stem}]]" + (f" · `{code}`" if code else "") + (f" ({t['area_completa']})" if node["tipo"] == "area" else "")]
    refs = p.get("leer") or cv.lecturas().get(nid) or node["raw"].get("idx") or []
    lect = []
    for ref in refs:
        ix = cv.indice(ref["f"])
        caps = [c for c in ix["capitulos"] if str(c["n"]) in {str(x) for x in ref["caps"]}] if ix else []
        if caps:
            lect.append(f"*{ix['titulo']}*: " + ", ".join(f"{t['cap']} {c['n']} [{c['t']}]({c.get('url') or (c['secciones'][0]['url'] if c.get('secciones') else ix['url'])})" for c in caps))
    for k in p.get("fuentes", []):
        f = VAULT / C["biblioteca"] / f"{k}.md"
        fm = yaml.safe_load(re.match(r"^---\n(.*?)\n---", f.read_text(encoding="utf-8"), re.S).group(1)) if f.exists() else None
        lect.append(f"[[{k}|{alias(fm.get('titulo', k))}]] ({t['acceso']} {fm.get('acceso', '?')})" if fm else f"⚠ {t['fuente_no_biblioteca'].format(k=k)}")
    if not lect:
        bib = bib_for(nid) or (bib_for(node["area"]["id"]) if node["tipo"] == "unidad" else [])
        lect = [f"[[{k}|{alias(x)}]] ({t['acceso']} {a})" for k, x, a in bib[:3]]
    L.append(f"   - **{t['lee']}:** " + (" · ".join(lect) if lect else f"⚠ {t['sin_lectura']}"))
    objs = node.get("meta", {}).get("resultados", []) if node["tipo"] == "unidad" else []
    if objs:
        sel = [int(o[1:]) for o in p["comprueba"]] if p.get("comprueba") else list(range(1, len(objs) + 1))
        L.append(f"   - **{t['comprueba']}:** " + " · ".join(f"[[{stem}#^o{k:02d}|{t['objetivo']} {k}]]" for k in sel if k <= len(objs)))
    else:
        L.append(f"   - **{t['comprueba']}:** {t['comprueba_generico']}")
    if p.get("nota"):
        notas = EN.get("rutas", {}).get(rid, {}).get("notas") or {}
        if p["n"] not in notas:
            FALTAN.append(f"en.yaml: rutas.{rid}.notas.{p['n']}")
        L.append(f"   - *{t['orientacion']}:* {notas.get(p['n'], '[MISSING]')}")
    return L


def body_ruta(x, by_id, rutas_by_id, plan, t):
    r = x["r"]
    miga = " › ".join(["[[Paths]]"] + [f"[[{c['file'].stem}]]" for c in x["chain"]] + [f"**{x['t']}**"])
    L = [f"> [!info] {t['ruta_de_aprendizaje']}", f"> **{t['estas_en']}:** {miga}",
         f"> **{t['procedencia_orden']}:** `{r.get('base', 'decision')}` — {tr('rutas', r['id'], 'ref')}", f"> **{t['cobertura']}:** `{cob_of(x)}`", "",
         f"**{t['para_quien']}:** {tr('rutas', r['id'], 'para')}", "", f"**{t['al_terminar']}:** {tr('rutas', r['id'], 'meta')}", "", f"## {t['h_antes']}", ""]
    ent = r.get("entrada", [])
    if not ent:
        L.append(t["nada_antes"])
    for k, lab in (("requiere", t["necesitas_antes"]), ("recomienda", t["conviene_antes"])):
        items = [e["r"] for e in ent if e["k"] == k]
        if items:
            L.append(f"- **{lab}**: " + " · ".join(f"[[{(rutas_by_id.get(i) or by_id[i])['file'].stem}]]" for i in items))
    L += ["", f"## {t['h_pasos']}", "", f"*{t['pasos_nota']}*", ""]
    for i, p in enumerate(r.get("pasos", []), 1):
        L += paso_md(i, r["id"], p, by_id, rutas_by_id, t)
    L += ["", f"## {t['h_dominio']}", "", tr("rutas", r["id"], "dominio"), "", f"## {t['h_mapa']}", "", f"![[map - {r['id']}.svg]]", "",
          f"{t['canvas_editable']}: [[map - {r['id']}.canvas]]"]
    sib = x["madre"]["hijas"] if x["madre"] else [y for y in plan if y["madre"] is None]
    i = sib.index(x)
    L += ["", f"## {t['h_despues']}", ""] + ([f"- **{t['siguiente']}:** [[{sib[i + 1]['file'].stem}]]"] if i + 1 < len(sib) else []) \
        + [f"- **{t['vuelve_a']}:** [[{x['madre']['file'].stem if x['madre'] else 'Paths'}]]"]
    return "\n".join(L)


def body_indice(tops, plan, perfiles, t):
    byid = {x["id"]: x for x in plan}
    L = [f"*{t['rutas_intro']}*", "", f"## {t['h_desde_donde']}", "", f"| {t['si']} | {t['empieza_por']} |", "|---|---|"]
    for name, p in perfiles.items():
        first = next((r for r in p["secuencia"] if r in byid), None)
        L.append(f"| {p['desc']} | [[{byid[first]['file'].stem}]] |")
    L += [f"| want to understand hardware from physics | [[{byid['ruta-ingenieria-computadores']['file'].stem}]] |",
          f"| already have a university background | [[{byid['ruta-especializaciones']['file'].stem}]] or [[{byid['ruta-hacia-la-investigacion']['file'].stem}]] |",
          "", f"## {t['h_todas_rutas']}", ""]

    def walk(x, d):
        cob = x["r"].get("cobertura", "")
        L.append("  " * d + f"- [[{x['file'].stem}]]" + (f" · *{cob}*" if cob else ""))
        for h in x["hijas"]:
            walk(h, d + 1)
    for x in tops:
        walk(x, 0)
    L += ["", f"## {t['h_mapa_completo']}", "", "![[Paths.svg]]", "", t["seguir_donde"].format(base="Paths.base")]
    return "\n".join(L)


# ---------------------------------------------------------------- library (from the verified Spanish cards, no network)
CONSULTA = {"completo": "full text consulted (and extracted)", "indice": "table of contents downloaded; chapters not read",
            "resumen": "the authors' own abstract read", "metadatos": "verified metadata only"}


def build_library(check):
    cands = {c["k"]: c for c in yaml.safe_load((DATOS / "candidatas.yaml").read_text(encoding="utf-8"))["fuentes"]}
    out = VAULT / C["biblioteca"]
    counts = [0, 0, 0]
    for p in sorted((ES_VAULT / "biblioteca").glob("*.md")):
        txt = p.read_text(encoding="utf-8")
        fm = yaml.safe_load(re.match(r"^---\n(.*?)\n---", txt, re.S).group(1))
        k = fm["id"]
        c = cands.get(k, {})
        fm = {**fm, "lectura": "sin-leer"}
        d = fm.get("declarado_no_verificado", {})
        autores = fm.get("autores") or d.get("autores") or ([d["institucion"]] if d.get("institucion") else [])
        aut = ("; ".join(autores[:4]) + (" et al." if len(autores) > 4 else "")).rstrip(".")
        year = fm.get("anio") or d.get("anio")
        cita = f"{aut + '. ' if aut else ''}{fm['titulo']}{(' (' + str(year) + ')') if year else ''}. {fm.get('publicacion', '') or d.get('institucion', '')}".strip()
        v = fm.get("verificacion", {})
        gen = ["> [!quote] Reference", f"> {cita}", f"> {fm.get('url', '')}", "",
               f"**Verification:** metadata checked with {v.get('metodo')} on {v.get('fecha')} (title match {int(float(v.get('coincidencia_titulo', 0)) * 100)} %). "
               "This confirms the source exists and how to cite it; **not** that anyone has read it."
               + (" Authors, institution or year marked `declarado_no_verificado` come from the vault author, not from the API." if d else ""), "",
               f"**Consulted by the AI:** {CONSULTA[fm.get('consulta_ia', 'metadatos')]}. Your `lectura` field is independent and only you change it.", "",
               f"**Access:** {fm.get('acceso')}" + (f" — {fm['enlace_abierto']}" if fm.get("enlace_abierto") else ""), "",
               f"**Why it is in the library** (recommendation, provenance `decision`): {tr('por', k)}", "",
               "**Related nodes:** " + ", ".join(f"`{n}`" for n in fm.get("nodos", []))]
        res = write_node(out / p.name, fm, fm["titulo"], "\n".join(gen),
                         "\n## My reading notes\n\n*What I looked for, what I found, what I did not understand. Change `lectura` to `leyendo` or `leida` when appropriate.*\n\n- \n", check)
        counts = [a + b for a, b in zip(counts, res)]
    src = ES_VAULT / "biblioteca" / "biblioteca.json"
    if not check and src.exists() and (not (out / "biblioteca.json").exists() or (out / "biblioteca.json").read_bytes() != src.read_bytes()):
        shutil.copy2(src, out / "biblioteca.json")       # CSL-JSON: language-independent metadata
    return counts


def main(check=False):
    if not check:
        install_engine()
    t = T()
    tax = yaml.safe_load((DATOS / "taxonomia.yaml").read_text(encoding="utf-8"))
    _, cs, cs_req, sw, ce = cv.load()
    nodes, cs2unit, auto = plan(tax, cs, cs_req, sw, ce)
    by_id = {n["id"]: n for n in nodes}
    stems = [n["file"].stem for n in nodes]
    if len(set(stems)) != len(stems):
        raise SystemExit("repeated English note names: " + str({s for s in stems if stems.count(s) > 1}))
    lib = build_library(check)
    for n in nodes:
        if n["tipo"] == "area":
            n["_units"] = [c for c in nodes if c["tipo"] == "unidad" and c["area"]["id"] == n["id"]]
    pres_of, unlocks = {}, {}
    for n in nodes:
        if n["tipo"] != "area":
            continue
        seen, uniq = set(), []
        for p in list(n["raw"].get("pre", [])) + auto.get(n["id"], []):
            if (p["a"], p["base"]) in seen:
                continue
            seen.add((p["a"], p["base"]))
            if p in auto.get(n["id"], []):
                ref = p["ref"]                                   # generated in English above (CS2023 Mathematics Requirements)
            else:
                refs = EN.get("areas", {}).get(n["id"], {}).get("pre") or {}
                if p["a"] not in refs:
                    FALTAN.append(f"en.yaml: areas.{n['id']}.pre.{p['a']}")
                ref = refs.get(p["a"], "[MISSING]")
            uniq.append({**p, "ref": ref})
        pres_of[n["id"]] = uniq
        for p in list(n["raw"].get("pre", [])) + auto.get(n["id"], []):
            unlocks.setdefault(p["a"], [])
            if n["id"] not in unlocks[p["a"]]:
                unlocks[p["a"]].append(n["id"])
    counts = [0, 0, 0]
    personal = {"unidad": f"\n## {t['h_mis_preguntas']}\n\n- \n\n## {t['h_mi_trabajo']}\n\n*{t['mi_trabajo_nota']}*\n\n- \n",
                "area": f"\n## {t['h_mi_recorrido']}\n\n- \n", "rama": f"\n## {t['h_mis_notas']}\n\n- \n"}
    for n in nodes:
        if n["tipo"] == "rama":
            gen = body_rama(n, [c for c in nodes if c["tipo"] == "area" and c["rama"]["id"] == n["id"]], t)
            fm = {"id": n["id"], "tipo": "rama", "titulo": n["titulo"], "orden": n["orden"], "procedencia": "sintesis", "correspondencias": [corr_en(c) for c in n["raw"].get("corr", [])]}
        elif n["tipo"] == "area":
            pres = pres_of[n["id"]]
            kind = {k: sorted({p["a"] for p in pres if p.get("k", "recomienda") == k}) for k in ("requiere", "recomienda", "completa")}
            gen = body_area(n, by_id, n["_units"], pres, unlocks.get(n["id"], []), t)
            fm = {"id": n["id"], "tipo": "area", "titulo": n["titulo"], "orden": n["orden"], "procedencia": n["raw"].get("base", "sintesis"),
                  "prerrequisitos": [p["a"] for p in pres], "requiere": kind["requiere"], "recomienda": kind["recomienda"], "completa_con": kind["completa"],
                  "cobertura": cobertura(n["_units"]), "correspondencias": [corr_en(c) for c in n["raw"].get("corr", [])], "estado": "sin-empezar"}
        else:
            gen, rel = body_unit(n, cs2unit, t)
            m = n["meta"]
            fm = {"id": n["id"], "tipo": "unidad", "titulo": n["titulo"], "orden": n["orden"], "procedencia": m["base"], "codigo": m["code"],
                  "correspondencias": [m["corr"]] if m["corr"] else [], "relacionados": rel, "estado": "sin-empezar"}
            if m["original"]:
                fm["titulo_original"] = m["original"]
        counts = [a + b for a, b in zip(counts, write_node(n["file"], fm, n["titulo"], gen, personal[n["tipo"]], check))]
    data = yaml.safe_load((DATOS / "rutas.yaml").read_text(encoding="utf-8"))
    rplan, tops = plan_rutas(data)
    rutas_by_id = {x["id"]: x for x in rplan}
    rstems = [x["file"].stem for x in rplan]
    if len(set(rstems)) != len(rstems):
        raise SystemExit("repeated English path names")
    for x in rplan:
        r, ent = x["r"], x["r"].get("entrada", [])
        fm = {"id": r["id"], "tipo": "ruta", "titulo": x["t"], "orden": x["orden"], "procedencia": r.get("base", "decision"), "cobertura": cob_of(x),
              "pasos": [p["id"] if "pasos" in p else p["n"] for p in r.get("pasos", [])],
              "entrada_requiere": [e["r"] for e in ent if e["k"] == "requiere"], "entrada_recomienda": [e["r"] for e in ent if e["k"] == "recomienda"],
              "estado": "sin-empezar"}
        counts = [a + b for a, b in zip(counts, write_node(x["file"], fm, x["t"], body_ruta(x, by_id, rutas_by_id, rplan, t), f"\n## {t['h_mi_recorrido']}\n\n- \n", check))]
    es_perfiles = json.loads((ROOT / "herramientas" / "en" / "perfiles.json").read_text(encoding="utf-8"))
    perfiles = {k: {**v, "desc": tr("perfiles", k)} for k, v in es_perfiles.items()}
    counts = [a + b for a, b in zip(counts, write_node(VAULT / C["rutas"] / "Paths.md", {"id": "rutas", "tipo": "indice", "titulo": "Paths"}, "Paths",
                                                       body_indice(tops, rplan, perfiles, t), f"\n## {t['h_mis_notas']}\n\n- \n", check))]
    if FALTAN:
        raise SystemExit("missing English text (no fallback to Spanish):\n  " + "\n  ".join(sorted(set(FALTAN))))
    if not check:
        cfg = {"nombre": "Computing Atlas", "idioma": "en", "carpetas": C,
               "subtitulo_mapa": "Root: OECD FORD fields. Deep: mathematics, computer science, software engineering; basic: physics and electronics, history, "
                                 "learning; skeleton (dashed border): areas still to be developed. Dashed unit = not verbatim from a source."}
        for name, d in (("config.json", cfg), ("niveles.json", cv.LEVEL), ("perfiles.json", perfiles)):
            s = json.dumps(d, ensure_ascii=False, indent=1) + "\n"
            if not (MOTOR / name).exists() or (MOTOR / name).read_text(encoding="utf-8") != s:
                (MOTOR / name).write_text(s, encoding="utf-8")
    print(f"nodes={len(nodes)} paths={len(rplan)} library={sum(lib)} created={counts[0] + lib[0]} updated={counts[1] + lib[1]} unchanged={counts[2] + lib[2]}"
          + (" [--check: nothing written]" if check else ""))
    return 1 if check and (counts[0] or counts[1] or lib[0] or lib[1]) else 0


if __name__ == "__main__":
    sys.exit(main("--check" in sys.argv))
