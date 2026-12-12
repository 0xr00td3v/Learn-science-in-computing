#!/usr/bin/env python3
"""Validación del vault y matriz de trazabilidad (sin dependencias). / Vault validation and traceability matrix (no dependencies).

Comprueba frontmatter, ids y nombres únicos, caracteres no válidos, enlaces wiki (y anclas ^tNN / ^oNN, con el texto del tema enlazado),
prerrequisitos (todos y solo `requiere`) sin ciclos, áreas sin unidades sin `cobertura: esqueleto`, nodos citados por la biblioteca,
JSON Canvas, mapas al día y rutas con recorridos simulados. Escribe el informe de validación y las secciones generadas de trazabilidad.
Uso / Usage: python3 <sistema>/motor/validar.py     (código 1 si hay errores / exit 1 on errors)
"""
import json
import re
import sys
import time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parent))
import roadmap  # noqa: E402
import recorridos  # noqa: E402
from roadmap import VAULT, T, t, DIR  # noqa: E402

SIS = HERE.parents[1]
NIVELES = json.loads((HERE.parent / "niveles.json").read_text(encoding="utf-8")) if (HERE.parent / "niveles.json").exists() else {}
LINK = re.compile(r"(!?)\[\[([^\]|#]+)(#[^\]|]*)?(\|[^\]]*)?\]\]")
CODE = re.compile(r"```.*?```|`[^`\n]*`", re.S)
BAD_NAME = re.compile(r'[#|^:\[\]%]')
GEN_A, GEN_B = "%% gen:inicio %%", "%% gen:fin %%"


def nivel(c):
    return NIVELES.get(c.split()[0].strip(","), "F" if re.search(r"(19|20)\d\d", c) else "?")


def resolve(target, by_stem, by_name):
    x = target.strip()
    if "/" in x:
        p = VAULT / x
        return p if p.exists() else (VAULT / (x + ".md") if (VAULT / (x + ".md")).exists() else None)
    return (by_name.get(x) or by_stem.get(x) or [None])[0]


def main():
    errors, warnings = [], []
    nodes, root = roadmap.scan(VAULT)
    # rutas primero: escribe el informe de recorridos, que otras notas enlazan
    try:
        r_err, r_warn, rutas = recorridos.comprobar(nodes)
    except SystemExit as e:
        r_err, r_warn, rutas = [str(e)], [], {}
    errors += [f"{t('rutas')}: {e}" for e in r_err]
    for name in ("informe_validacion", "trazabilidad"):     # existen antes de indexar: otras notas los enlazan
        if not (SIS / f"{T['nombres'][name]}.md").exists():
            gen_write(SIS / f"{T['nombres'][name]}.md", T["nombres"][name], "")
    files = [p for p in VAULT.rglob("*") if p.is_file() and ".obsidian" not in p.parts]
    by_stem, by_name = {}, {}
    for p in files:
        by_name.setdefault(p.name, []).append(p)
        if p.suffix == ".md":
            by_stem.setdefault(p.stem, []).append(p)
    for stem, ps in by_stem.items():
        if len(ps) > 1:
            errors.append(t("v_nombre_rep", s=stem, ps=[str(x.relative_to(VAULT)) for x in ps]))
    for p in files:
        if BAD_NAME.search(p.name):
            errors.append(t("v_caracter", p=p.relative_to(VAULT).as_posix()))
    for n in nodes.values():
        txt = n["path"].read_text(encoding="utf-8")
        fm, _ = roadmap.frontmatter(txt)
        rel = n["path"].relative_to(VAULT).as_posix()
        for k in ("id", "tipo", "titulo", "orden"):
            if k not in fm:
                errors.append(t("v_falta", p=rel, k=k))
        if GEN_A not in txt or GEN_B not in txt:
            warnings.append(t("v_sin_gen", p=rel))
        for p in n["prerrequisitos"]:
            if p not in nodes:
                errors.append(t("v_pre_inexistente", id=n["id"], p=p))
        for r in fm.get("relacionados") or []:
            if r not in nodes:
                errors.append(t("v_rel_inexistente", id=n["id"], p=r))
        if n["tipo"] == "area" and not n["hijos"] and n.get("cobertura") != "esqueleto":
            errors.append(t("v_area_vacia", id=n["id"]))
        if n["tipo"] == "unidad" and not n["temas"]:
            warnings.append(t("v_unidad_sin_temas", id=n["id"]))
    for key in ("prerrequisitos", "requiere"):
        try:
            roadmap.prereq_graph(nodes, key)
        except SystemExit as e:
            errors.append(str(e))
    bib_dir = VAULT / DIR.get("biblioteca", "biblioteca")
    bib = sorted(bib_dir.glob("*.md")) if bib_dir.exists() else []
    acceso, consulta = Counter(), Counter()
    for p in bib:
        fm, _ = roadmap.frontmatter(p.read_text(encoding="utf-8"))
        acceso[fm.get("acceso", "?")] += 1
        consulta[fm.get("consulta_ia", "?")] += 1
        for nid in fm.get("nodos") or []:
            if nid not in nodes:
                errors.append(t("v_bib_nodo", p=p.name, n=nid))
    n_links, block_ids = 0, {}
    plantillas = DIR.get("plantillas", "plantillas")
    for p in sorted(x for x in files if x.suffix == ".md"):
        if plantillas in p.relative_to(VAULT).parts[:1]:
            continue
        txt = CODE.sub("", p.read_text(encoding="utf-8"))
        for emb, target, anchor, alias in LINK.findall(txt):
            if not target.strip():
                continue
            n_links += 1
            if alias and "|" in alias[1:]:                      # alias_roto: «|» dentro del alias parte el enlace
                errors.append(t("v_alias", p=p.relative_to(VAULT).as_posix(), l=f"[[{target}{alias}]]"))
            dest = resolve(target, by_stem, by_name)
            rel = p.relative_to(VAULT).as_posix()
            if dest is None:
                errors.append(t("v_enlace_roto", p=rel, l=f"[[{target}{anchor or ''}]]"))
                continue
            if anchor and anchor.startswith("#^") and dest.suffix == ".md":
                ids = block_ids.setdefault(dest, set(re.findall(r"\^([A-Za-z0-9-]+)\s*$", dest.read_text(encoding="utf-8"), re.M)))
                if anchor[2:] not in ids:
                    errors.append(t("v_bloque", p=rel, l=f"[[{target}{anchor}]]"))
                elif alias and re.match(r"#\^t\d+$", anchor):
                    line = next((x for x in dest.read_text(encoding="utf-8").splitlines() if x.rstrip().endswith(" ^" + anchor[2:])), "")
                    norm = re.sub(r"\s+", " ", line.replace("|", "–").replace("[", "(").replace("]", ")"))   # misma limpieza que el alias
                    if alias[1:].strip() not in norm:
                        errors.append(t("v_tema_cambiado", p=rel, l=f"[[{target}{anchor}{alias}]]"))
    for c in VAULT.rglob("*.canvas"):
        try:
            d = json.loads(c.read_text(encoding="utf-8"))
            ids = {x["id"] for x in d.get("nodes", [])}
            if len(ids) != len(d.get("nodes", [])):
                errors.append(t("v_canvas_ids", p=c.relative_to(VAULT).as_posix()))
            for e in d.get("edges", []):
                if e["fromNode"] not in ids or e["toNode"] not in ids:
                    errors.append(t("v_canvas_arista", p=c.relative_to(VAULT).as_posix()))
            for x in d.get("nodes", []):
                if x.get("type") == "file" and not (VAULT / x["file"]).exists():
                    errors.append(t("v_canvas_archivo", p=c.relative_to(VAULT).as_posix(), f=x["file"]))
        except (ValueError, KeyError) as e:
            errors.append(t("v_canvas_invalido", p=c.relative_to(VAULT).as_posix(), e=e))
    want = roadmap.outputs(VAULT, nodes, root)
    for p, cont in want.items():
        if not p.exists() or p.read_text(encoding="utf-8") != cont:
            errors.append(t("v_mapa", p=p.relative_to(VAULT).as_posix()))
    stats = {
        t("s_ramas"): sum(n["tipo"] == "rama" for n in nodes.values()), t("s_areas"): sum(n["tipo"] == "area" for n in nodes.values()),
        t("s_unidades"): sum(n["tipo"] == "unidad" for n in nodes.values()), t("s_temas"): sum(len(n["temas"]) for n in nodes.values()),
        t("s_cobertura"): dict(Counter(n.get("cobertura") or "?" for n in nodes.values() if n["tipo"] == "area")),
        t("rutas"): len(rutas), t("s_fuentes"): len(bib), t("s_acceso"): dict(acceso), t("s_consulta"): dict(consulta),
        t("s_enlaces"): n_links, t("s_mapas"): len(want)}
    write_report(errors, warnings, stats)
    write_traceability(nodes)
    print(t("v_resumen", e=len(errors), w=len(warnings)) + " | " + ", ".join(f"{k}={v}" for k, v in stats.items() if not isinstance(v, dict)))
    for e in errors[:30]:
        print("  ✗", e)
    return 1 if errors else 0


def gen_write(path, title, body):
    block = f"{GEN_A}\n{body.rstrip()}\n{GEN_B}"
    old = path.read_text(encoding="utf-8") if path.exists() else ""
    if GEN_A in old and GEN_B in old:
        new = old[:old.index(GEN_A)] + block + old[old.index(GEN_B) + len(GEN_B):]
    else:
        new = f"---\ntipo: informe\n---\n\n# {title}\n\n{block}\n"
    if new != old:
        path.write_text(new, encoding="utf-8")


def write_report(errors, warnings, stats):
    L = [f"*{t('v_generado', fecha=time.strftime('%Y-%m-%d %H:%M'))}*", "",
         f"**{t('resultado')}:** {t('sin_errores') if not errors else t('n_errores', n=len(errors))} · {len(warnings)} {t('avisos')}", "",
         f"## {t('h_estructura')}", "", f"| {t('medida')} | {t('valor')} |", "|---|---|"] + [f"| {k} | {v} |" for k, v in stats.items()]
    if errors:
        L += ["", f"## {t('h_errores')}", ""] + [f"- `{e}`" for e in errors]
    if warnings:
        L += ["", f"## {t('h_avisos')}", ""] + [f"- `{w}`" for w in warnings]
    gen_write(SIS / f"{T['nombres']['informe_validacion']}.md", T["nombres"]["informe_validacion"], "\n".join(L))


def write_traceability(nodes):
    areas = sorted((n for n in nodes.values() if n["tipo"] == "area"), key=lambda x: x["path"].as_posix())
    L = [f"*{t('tr_generado', fecha=time.strftime('%Y-%m-%d'))}*", "", f"## B. {t('tr_b')}", "", t("tr_b_nota"), "",
         f"| {t('rama')} | {t('area')} | {t('procedencia')} | P | S | F/? | {t('correspondencias')} |", "|---|---|---|---|---|---|---|"]
    for a in areas:
        fm, _ = roadmap.frontmatter(a["path"].read_text(encoding="utf-8"))
        corr = fm.get("correspondencias") or []
        lv = [nivel(c) for c in corr]
        L.append(f"| {nodes.get(a['padre'], {}).get('titulo', '')} | [[{a['path'].stem}]] | `{a['procedencia']}` | {lv.count('P')} | {lv.count('S')} | "
                 f"{lv.count('F') + lv.count('?')} | " + "; ".join(f"{c} ({nivel(c)})" for c in corr) + " |")
    L += ["", f"## C. {t('tr_c')}", "", f"| {t('area_previa')} | {t('area')} | {t('tipo')} | {t('base')} | {t('justificacion')} |", "|---|---|---|---|---|"]
    h = "## " + t("h_prerrequisitos")
    for a in areas:
        txt = a["path"].read_text(encoding="utf-8")
        if h in txt:
            rows = txt.split(h, 1)[1].split("\n## ", 1)[0]
            for prev, kind, base, why in re.findall(r"\| \[\[([^\]]+)\]\] \| (\w+) \| `(\w+)` \| (.+?) \|", rows):
                L.append(f"| [[{prev}]] | [[{a['path'].stem}]] | {kind} | `{base}` | {why} |")
    L += ["", f"## D. {t('tr_d')}", "", t("tr_d_nota"), "", f"| {t('unidad')} | {t('procedencia')} | {t('origen')} |", "|---|---|---|"]
    for n in sorted(nodes.values(), key=lambda x: x["path"].as_posix()):
        if n["tipo"] == "unidad" and n["procedencia"] != "fuente":
            m = re.search(r"\*\*" + re.escape(t("origen")) + r":\*\* (.+?)(?: · |\n)", n["path"].read_text(encoding="utf-8"))
            L.append(f"| [[{n['path'].stem}]] | `{n['procedencia']}` | {m.group(1) if m else ''} |")
    gen_write(SIS / f"{T['nombres']['trazabilidad']}.md", T["nombres"]["trazabilidad"], "\n".join(L))


if __name__ == "__main__":
    sys.exit(main())
