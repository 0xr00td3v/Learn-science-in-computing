#!/usr/bin/env python3
"""Validación del vault y generación de la matriz de trazabilidad (sin dependencias).

Comprueba: frontmatter de nodos, ids y nombres únicos, caracteres no válidos, enlaces wiki (incluidas referencias a bloques ^tNN),
prerrequisitos y relaciones existentes y sin ciclos, nodos citados por la biblioteca, bloques generados presentes, Canvas conformes
a JSON Canvas 1.0 y mapas al día. Escribe `sistema/Informe de validación.md` y `sistema/Trazabilidad.md` (secciones generadas).
Uso: python3 sistema/motor/validar.py            (código 1 si hay errores)
"""
import json
import re
import sys
import time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve()
VAULT = HERE.parents[2]
sys.path.insert(0, str(HERE.parent))
import roadmap  # noqa: E402
import recorridos  # noqa: E402

LEVEL = {"CS2023": "P", "SWEBOK": "P", "CE2016": "P", "PhySH": "P", "OSSU": "P", "CSEC2017": "S", "CCS2012": "S", "MSC2020": "S", "FORD": "S",
         "TYCS": "S", "MIT": "S", "ETH": "S", "Computer": "S",
         "OpenStax": "P", "arXiv": "F"}   # OpenStax: índice descargado y usado literalmente; arXiv: existencia de la categoría comprobada


def nivel(c):
    tok = c.split()[0].strip(",")
    return LEVEL.get(tok, "F" if re.search(r"(19|20)\d\d", c) else "?")

LINK = re.compile(r"(!?)\[\[([^\]|#]+)(#[^\]|]*)?(\|[^\]]*)?\]\]")
CODE = re.compile(r"```.*?```|`[^`\n]*`", re.S)
BAD_NAME = re.compile(r'[#|^:\[\]%]')
GEN_A, GEN_B = "%% gen:inicio %%", "%% gen:fin %%"


def all_md():
    return sorted(p for p in VAULT.rglob("*.md") if ".obsidian" not in p.parts)


def resolve(target, files_by_stem, files_by_name):
    t = target.strip()
    if "/" in t:
        p = VAULT / t
        return p if p.exists() else (VAULT / (t + ".md") if (VAULT / (t + ".md")).exists() else None)
    if t in files_by_name:
        return files_by_name[t][0]
    if t in files_by_stem:
        return files_by_stem[t][0]
    return None


def main():
    errors, warnings = [], []
    nodes, root = roadmap.scan(VAULT)
    # rutas de aprendizaje (antes de indexar archivos: escribe «Recorridos simulados», que otras notas enlazan): referencias, anchura, lecturas, comprobaciones, ciclos y recorridos por perfiles
    try:
        r_err, r_warn, rutas = recorridos.comprobar(nodes)
    except SystemExit as e:
        r_err, r_warn, rutas = [str(e)], [], {}
    errors += [f"rutas: {e}" for e in r_err]
    warnings += [f"rutas: {w}" for w in r_warn]
    files = [p for p in VAULT.rglob("*") if p.is_file() and ".obsidian" not in p.parts]
    by_stem, by_name = {}, {}
    for p in files:
        by_name.setdefault(p.name, []).append(p)
        if p.suffix == ".md":
            by_stem.setdefault(p.stem, []).append(p)
    for stem, ps in by_stem.items():
        if len(ps) > 1:
            errors.append(f"nombre de nota repetido (enlaces ambiguos): {stem} -> {[str(x.relative_to(VAULT)) for x in ps]}")
    for p in files:
        if BAD_NAME.search(p.name):
            errors.append(f"carácter no válido para enlaces en el nombre: {p.relative_to(VAULT)}")
    # nodos
    for n in nodes.values():
        txt = n["path"].read_text(encoding="utf-8")
        fm, _ = roadmap.frontmatter(txt)
        for k in ("id", "tipo", "titulo", "orden"):
            if k not in fm:
                errors.append(f"{n['path'].relative_to(VAULT)}: falta `{k}` en el frontmatter")
        if GEN_A not in txt or GEN_B not in txt:
            warnings.append(f"{n['path'].relative_to(VAULT)}: sin bloque generado (el constructor no lo actualizará)")
        for p in n.get("prerrequisitos") or []:
            if p not in nodes:
                errors.append(f"{n['id']}: prerrequisito inexistente `{p}`")
        for r in fm.get("relacionados") or []:
            if r not in nodes:
                errors.append(f"{n['id']}: relacionado inexistente `{r}`")
        if n["tipo"] == "area" and not n["hijos"] and n.get("cobertura") != "esqueleto":
            errors.append(f"área sin unidades y sin `cobertura: esqueleto`: {n['id']}")
        if n["tipo"] == "unidad" and not n["temas"]:
            warnings.append(f"unidad sin temas extraíbles: {n['id']} ({n['codigo']})")
    for key in ("prerrequisitos", "requiere"):
        try:
            roadmap.prereq_graph(nodes, key)
        except SystemExit as e:
            errors.append(str(e))
    # biblioteca
    bib = sorted((VAULT / "biblioteca").glob("*.md"))
    acceso = Counter()
    for p in bib:
        fm, _ = roadmap.frontmatter(p.read_text(encoding="utf-8"))
        acceso[fm.get("acceso", "?")] += 1
        for nid in fm.get("nodos") or []:
            if nid not in nodes:
                errors.append(f"biblioteca/{p.name}: nodo inexistente `{nid}`")
    # enlaces
    n_links = 0
    block_ids = {}
    for p in all_md():
        if "plantillas" in p.parts:
            continue
        txt = CODE.sub("", p.read_text(encoding="utf-8"))
        for emb, target, anchor, alias in LINK.findall(txt):
            if not target.strip():
                continue
            n_links += 1
            if alias and "|" in alias[1:]:                      # alias_roto: «|» dentro del alias parte el enlace
                errors.append(f"alias con «|» (rompe el enlace en Obsidian) en {p.relative_to(VAULT)}: [[{target}{alias}]]")
            dest = resolve(target, by_stem, by_name)
            if dest is None:
                errors.append(f"enlace roto en {p.relative_to(VAULT)}: [[{target}{anchor or ''}]]")
                continue
            if anchor and anchor.startswith("#^") and dest.suffix == ".md":
                ids = block_ids.setdefault(dest, set(re.findall(r"\^([A-Za-z0-9-]+)\s*$", dest.read_text(encoding="utf-8"), re.M)))
                if anchor[2:] not in ids:
                    errors.append(f"referencia a bloque inexistente en {p.relative_to(VAULT)}: [[{target}{anchor}]]")
                elif alias and re.match(r"#\^t\d+$", anchor):
                    # las anclas de temas son posicionales: si una reextracción cambia el orden, el texto del enlace deja de coincidir
                    line = next((l for l in dest.read_text(encoding="utf-8").splitlines() if l.rstrip().endswith(" ^" + anchor[2:])), "")
                    norm = re.sub(r"\s+", " ", line.replace("|", "–").replace("[", "(").replace("]", ")"))   # misma limpieza que el alias
                    if alias[1:].strip() not in norm:
                        errors.append(f"el tema enlazado cambió de texto en {p.relative_to(VAULT)}: [[{target}{anchor}{alias}]]")
    # canvas
    for c in VAULT.rglob("*.canvas"):
        try:
            d = json.loads(c.read_text(encoding="utf-8"))
            ids = {x["id"] for x in d.get("nodes", [])}
            if len(ids) != len(d.get("nodes", [])):
                errors.append(f"canvas con ids repetidos: {c.relative_to(VAULT)}")
            for e in d.get("edges", []):
                if e["fromNode"] not in ids or e["toNode"] not in ids:
                    errors.append(f"canvas con arista a nodo inexistente: {c.relative_to(VAULT)}")
            for x in d.get("nodes", []):
                if x.get("type") == "file" and not (VAULT / x["file"]).exists():
                    errors.append(f"canvas apunta a archivo inexistente: {c.relative_to(VAULT)} -> {x['file']}")
        except (ValueError, KeyError) as e:
            errors.append(f"canvas inválido {c.relative_to(VAULT)}: {e}")
    # mapas al día
    want = roadmap.outputs(VAULT, nodes, root)
    stale = [p for p, cont in want.items() if not p.exists() or p.read_text(encoding="utf-8") != cont]
    for p in stale:
        errors.append(f"mapa ausente o desactualizado: {p.relative_to(VAULT)} (ejecuta sistema/motor/roadmap.py)")
    stats = {
        "ramas": sum(n["tipo"] == "rama" for n in nodes.values()), "areas": sum(n["tipo"] == "area" for n in nodes.values()),
        "unidades": sum(n["tipo"] == "unidad" for n in nodes.values()), "temas": sum(len(n["temas"]) for n in nodes.values()),
        "unidades_por_procedencia": dict(Counter(n["procedencia"] for n in nodes.values() if n["tipo"] == "unidad")),
        "areas_por_cobertura": dict(Counter(n.get("cobertura") or "?" for n in nodes.values() if n["tipo"] == "area")),
        "rutas": len(rutas), "fuentes": len(bib), "fuentes_por_acceso": dict(acceso), "enlaces_comprobados": n_links, "mapas": len(want),
        "prerrequisitos_entre_areas": len(roadmap.prereq_graph(nodes)[1]) if not any("ciclo" in e for e in errors) else "?",
    }
    write_report(errors, warnings, stats)
    write_traceability(nodes)
    print(f"errores={len(errors)} avisos={len(warnings)} | " + ", ".join(f"{k}={v}" for k, v in stats.items() if not isinstance(v, dict)))
    for e in errors[:30]:
        print("  ✗", e)
    return 1 if errors else 0


def gen_write(path, title, body):
    block = f"{GEN_A}\n{body.rstrip()}\n{GEN_B}"
    if path.exists():
        old = path.read_text(encoding="utf-8")
        if GEN_A in old and GEN_B in old:
            new = old[:old.index(GEN_A)] + block + old[old.index(GEN_B) + len(GEN_B):]
            if new != old:
                path.write_text(new, encoding="utf-8")
            return
    path.write_text(f"---\ntipo: informe\n---\n\n# {title}\n\n{block}\n", encoding="utf-8")


def write_report(errors, warnings, stats):
    L = [f"*Sección generada por `sistema/motor/validar.py` el {time.strftime('%Y-%m-%d %H:%M')}.*", "",
         f"**Resultado:** {'SIN ERRORES' if not errors else f'{len(errors)} ERRORES'} · {len(warnings)} avisos", "", "## Estructura medida", "",
         "| Medida | Valor |", "|---|---|"]
    for k, v in stats.items():
        L.append(f"| {k.replace('_', ' ')} | {v} |")
    if errors:
        L += ["", "## Errores", ""] + [f"- `{e}`" for e in errors]
    if warnings:
        L += ["", "## Avisos", ""] + [f"- `{w}`" for w in warnings]
    gen_write(VAULT / "sistema" / "Informe de validación.md", "Informe de validación", "\n".join(L))


def write_traceability(nodes):
    areas = [n for n in nodes.values() if n["tipo"] == "area"]
    L = [f"*Sección generada por `sistema/motor/validar.py` a partir del frontmatter real de los nodos ({time.strftime('%Y-%m-%d')}).*", "",
         "## B. Áreas → correspondencias y su nivel de lectura", "",
         "Nivel: **P** fuente primaria leída y extraída · **S** solo confirmada por resúmenes · **F** estudio con metadatos verificados (no leído completo) · **?** pendiente."
         " El número de correspondencias **no** se usa como medida de calidad: lo que pesa es que haya al menos una correspondencia P o una decisión explícita.", "",
         "| Rama | Área | Procedencia | P | S | F/? | Correspondencias |", "|---|---|---|---|---|---|---|"]
    for a in sorted(areas, key=lambda x: x["path"].as_posix()):
        fm, _ = roadmap.frontmatter(a["path"].read_text(encoding="utf-8"))
        corr = fm.get("correspondencias") or []
        marcos = {c.split()[0] for c in corr}
        rama = nodes.get(a["padre"], {}).get("titulo", "")
        lv = [nivel(c) for c in corr]
        L.append(f"| {rama} | [[{a['path'].stem}]] | `{a['procedencia']}` | {lv.count('P')} | {lv.count('S')} | {lv.count('F') + lv.count('?')} | "
                 + "; ".join(f"{c} ({nivel(c)})" for c in corr) + " |")
    L += ["", "## C. Prerrequisitos entre áreas → base", "", "| Área previa | Área | Base | Justificación |", "|---|---|---|---|"]
    for a in sorted(areas, key=lambda x: x["path"].as_posix()):
        txt = a["path"].read_text(encoding="utf-8")
        if "## Prerrequisitos" in txt:
            rows = txt.split("## Prerrequisitos", 1)[1].split("\n## ", 1)[0]
            for prev, base, why in re.findall(r"\| \[\[([^\]]+)\]\] \| `(\w+)` \| (.+?) \|", rows):
                L.append(f"| [[{prev}]] | [[{a['path'].stem}]] | `{base}` | {why} |")
    L += ["", "## D. Unidades que NO proceden literalmente de un marco curricular", "",
          "Son síntesis o decisiones propias; sus temas no son literales y deben contrastarse con las fuentes indicadas.", "",
          "| Unidad | Procedencia | Origen declarado |", "|---|---|---|"]
    for n in sorted(nodes.values(), key=lambda x: x["path"].as_posix()):
        if n["tipo"] == "unidad" and n["procedencia"] != "fuente":
            txt = n["path"].read_text(encoding="utf-8")
            m = re.search(r"\*\*Origen:\*\* (.+?)(?: · |\n)", txt)
            L.append(f"| [[{n['path'].stem}]] | `{n['procedencia']}` | {m.group(1) if m else ''} |")
    gen_write(VAULT / "sistema" / "Trazabilidad.md", "Trazabilidad", "\n".join(L))


if __name__ == "__main__":
    sys.exit(main())
