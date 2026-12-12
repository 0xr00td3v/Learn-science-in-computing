#!/usr/bin/env python3
"""Motor de mapas del Master Roadmap (sin dependencias externas; Python 3.10+).

Lee la estructura REAL del vault (carpetas de `roadmap/` y `rutas/`, y el frontmatter de cada nota) y genera de forma determinista:
  - mapas/Mapa maestro.svg            árbol completo hasta unidades (blanco y negro)
  - mapas/Mapa maestro completo.svg   igual, incluyendo los temas de cada unidad
  - mapas/Mapa maestro.md             índice en esquema con enlaces (navegable en Obsidian)
  - mapas/Prerrequisitos.svg|.canvas  grafo de prerrequisitos entre áreas, por capas (vista aparte del árbol)
  - <rama>/mapa - <id>.svg|.canvas    submapa de cada rama (hasta unidades)
  - <área>/mapa - <id>.svg|.canvas    submapa de cada área (unidades y temas; el canvas enlaza las notas)
  - rutas/…/mapa - <id>.svg|.canvas   mapa progresivo de cada ruta (sus pasos y un nivel más) y mapas/Rutas.svg (todas las rutas)

Uso:
  python3 sistema/motor/roadmap.py [CARPETA] [--check] [--prune] [--instalar]
    CARPETA     raíz del vault (por defecto) o una carpeta de rama/área para regenerar solo ese submapa
    --check     no escribe; informa de mapas desactualizados, ausentes u obsoletos (código 1 si hay alguno)
    --prune     elimina mapas generados cuyo nodo ya no existe
    --instalar  crea el `_mapa.py` de 3 líneas en cada carpeta de rama y de área
Nunca modifica un archivo que no lleve la marca de generado (protege los diagramas personales).
"""
import hashlib
import html
import json
import re
import sys
from pathlib import Path

MARK = "generado por sistema/motor/roadmap.py"
FONT = "DejaVu Sans Mono, Menlo, Consolas, monospace"
CHAR_W = {0: 9.0, 1: 8.4, 2: 7.2, 3: 6.6, 4: 6.0}       # ancho aproximado por carácter (px) por profundidad
FONT_SZ = {0: 15, 1: 14, 2: 12, 3: 11, 4: 10}
ROW_H, GAP_X, PAD = 22, 46, 24
STUB = 'import runpy, pathlib, sys\np = pathlib.Path(__file__).resolve(); m = next(d / "sistema/motor/roadmap.py" for d in p.parents if (d / "sistema/motor/roadmap.py").exists())\nsys.argv = [str(m), str(p.parent)] + sys.argv[1:]; runpy.run_path(str(m), run_name="__main__")\n'


# ---------------------------------------------------------------- lectura del vault
def frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return {}, text
    data, key = {}, None
    for line in m.group(1).splitlines():        # YAML mínimo: claves escalares y listas "- x" (lo que escribe el constructor)
        if re.match(r"^[A-Za-z_][\w-]*:", line):
            key, _, val = line.partition(":")
            key, val = key.strip(), val.strip()
            data[key] = [] if val == "" else val.strip("'\"")
            if val.startswith("[") and val.endswith("]"):
                data[key] = [v.strip().strip("'\"") for v in val[1:-1].split(",") if v.strip()]
        elif line.startswith("- ") and key is not None and isinstance(data.get(key), list):
            data[key].append(line[2:].strip().strip("'\""))
    return data, text[m.end():]


TEMA = re.compile(r"^- (.+?)(?: · \*(CS Core|KA Core|Non-core)\*)? \^(t\d+)$")


def scan(vault):
    """Devuelve (nodos, raíz). Cada nodo: id, tipo, titulo, orden, path, dir, hijos, temas, prerrequisitos."""
    rm = vault / "roadmap"
    nodes, by_dir = {}, {}
    for p in sorted(rm.rglob("*.md")):
        fm, body = frontmatter(p.read_text(encoding="utf-8"))
        if fm.get("tipo") not in ("rama", "area", "unidad") or not fm.get("id"):
            continue
        temas = []
        if fm["tipo"] == "unidad" and "## Temas" in body:
            sec = body.split("## Temas", 1)[1].split("\n## ", 1)[0]
            for line in sec.splitlines():
                mt = TEMA.match(line.strip())
                if mt:
                    temas.append({"id": mt.group(3), "titulo": mt.group(1), "nivel": mt.group(2)})
        n = {"id": fm["id"], "tipo": fm["tipo"], "titulo": fm.get("titulo", p.stem), "orden": int(fm.get("orden") or 0),
             "path": p, "dir": p.parent, "hijos": [], "temas": temas, "codigo": fm.get("codigo", ""),
             "prerrequisitos": fm.get("prerrequisitos") or [], "procedencia": fm.get("procedencia", ""),
             "requiere": fm.get("requiere") or [], "recomienda": fm.get("recomienda") or [], "completa_con": fm.get("completa_con") or [],
             "cobertura": fm.get("cobertura", "")}
        if n["id"] in nodes:
            raise SystemExit(f"id duplicado: {n['id']} ({p} y {nodes[n['id']]['path']})")
        nodes[n["id"]] = n
        if fm["tipo"] in ("rama", "area"):
            by_dir[p.parent] = n
    root = {"id": "master-roadmap", "tipo": "raiz", "titulo": "Master Roadmap", "orden": 0, "path": None, "dir": rm, "hijos": [], "temas": [], "codigo": ""}
    for n in nodes.values():
        parent_dir = n["dir"] if n["tipo"] == "unidad" else n["dir"].parent
        parent = by_dir.get(parent_dir) if parent_dir != rm else root
        if parent is None or parent is n:
            parent = root
        n["padre"] = parent["id"]
        parent["hijos"].append(n)
    for n in list(nodes.values()) + [root]:
        n["hijos"].sort(key=lambda c: (c["orden"], c["titulo"]))
    return nodes, root


# ---------------------------------------------------------------- rutas de aprendizaje (estructura pedagógica, ADR 0014)
REF = re.compile(r"^([a-z0-9-]+)(?:#\^(t\d+|o\d+))?$")


def scan_rutas(vault, nodes):
    """Rutas = notas con `tipo: ruta` dentro de `rutas/`. La jerarquía sale de las CARPETAS (una ruta hija vive en una subcarpeta de la
    carpeta de su madre), así que una subruta creada a mano aparece sola en los mapas. El orden de los pasos sale de la lista `pasos`
    (identificadores de rutas hijas o referencias a la base científica `id` / `id#^tNN`); las rutas hijas no listadas van al final."""
    rd = vault / "rutas"
    rutas, by_dir = {}, {}
    if not rd.exists():
        return rutas, []
    for p in sorted(rd.rglob("*.md")):
        fm, _ = frontmatter(p.read_text(encoding="utf-8"))
        if fm.get("tipo") != "ruta" or not fm.get("id"):
            continue
        if fm["id"] in rutas or fm["id"] in nodes:
            raise SystemExit(f"id de ruta duplicado: {fm['id']} ({p})")
        r = {"id": fm["id"], "tipo": "ruta", "titulo": fm.get("titulo", p.stem), "orden": int(fm.get("orden") or 0), "path": p, "dir": p.parent,
             "pasos_ref": fm.get("pasos") or [], "hijos": [], "temas": [], "codigo": "", "cobertura": fm.get("cobertura", ""), "padre": None}
        rutas[r["id"]] = r
        by_dir[p.parent] = r
    tops = []
    for r in rutas.values():
        madre = by_dir.get(r["dir"].parent)
        (madre["hijos"] if madre else tops).append(r)
        r["padre"] = madre["id"] if madre else None
    for r in list(rutas.values()):
        sub = {h["id"]: h for h in r["hijos"]}
        pasos, usados = [], set()
        for ref in r["pasos_ref"]:
            if ref in sub:
                pasos.append(sub[ref]); usados.add(ref)
                continue
            m = REF.match(ref)
            base = nodes.get(m.group(1)) if m else None
            if base is None:
                pasos.append({"id": ref, "tipo": "roto", "titulo": f"⚠ referencia inexistente: {ref}", "hijos": [], "temas": [], "codigo": ""})
                continue
            if m.group(2) and m.group(2).startswith("t"):
                t = next((x for x in base["temas"] if x["id"] == m.group(2)), None)
                pasos.append({"id": ref, "tipo": "paso-tema", "titulo": (t["titulo"] if t else f"⚠ tema {m.group(2)} inexistente"), "hijos": [], "temas": [],
                              "codigo": "", "base": base})
            else:
                pasos.append({"id": ref, "tipo": "paso", "titulo": base["titulo"], "codigo": base.get("codigo", ""), "hijos": [], "temas": [], "base": base,
                              "path": base["path"]})
        pasos += sorted((h for h in r["hijos"] if h["id"] not in usados), key=lambda h: (h["orden"], h["titulo"]))
        r["pasos"] = pasos
    tops.sort(key=lambda h: (h["orden"], h["titulo"]))
    return rutas, tops


def ruta_tree(r, max_depth=99, depth=0, num=""):
    kids = []
    if depth < max_depth:
        for i, c in enumerate(r.get("pasos", []), 1):
            n = f"{num}{i}."
            if c["tipo"] == "ruta":
                kids.append(ruta_tree(c, max_depth, depth + 1, n))
            else:
                lab = f"{n} {c['codigo'] + '  ' if c.get('codigo') else ''}{c['titulo']}"
                kids.append({"id": f"{r['id']}>{c['id']}", "tipo": "tema" if c["tipo"] == "paso-tema" else "unidad", "label": lab[:110], "kids": [],
                             "src": {"path": c.get("path"), "procedencia": "fuente"}})
    elif r.get("pasos"):
        kids.append({"id": f"{r['id']}>mas", "tipo": "tema", "label": f"… {len(r['pasos'])} pasos: abre la ruta", "kids": [], "src": {}})
    lab = f"{num} {r['titulo']}".strip() if num else r["titulo"]
    return {"id": r["id"], "tipo": "area" if depth else "rama", "label": lab + (" (esqueleto)" if r.get("cobertura") == "esqueleto" else ""), "kids": kids,
            "src": {"path": r.get("path"), "cobertura": r.get("cobertura"), "procedencia": "fuente"}}


# ---------------------------------------------------------------- disposición de árbol (tidy tree por contornos)
def label(n):
    return f"{n['codigo']}  {n['titulo']}" if n.get("codigo") else n["titulo"]


def tree_of(n, with_topics, max_depth=99, depth=0):
    kids = [] if depth >= max_depth else [tree_of(c, with_topics, max_depth, depth + 1) for c in n["hijos"]]
    if with_topics and n.get("temas") and depth < max_depth:
        kids += [{"id": f"{n['id']}#{t['id']}", "tipo": "tema", "label": t["titulo"], "kids": [], "nivel": t["nivel"]} for t in n["temas"]]
    return {"id": n["id"], "tipo": n["tipo"], "label": label(n) if n["tipo"] != "tema" else n["titulo"], "kids": kids,
            "src": n}


def layout(t):
    """Reingold-Tilford para árboles n-arios en horizontal (profundidad = columna). Cada subárbol se coloca lo más cerca posible
    del anterior respetando sus contornos por nivel; el padre se centra entre sus hijos. Coste O(n·h). Orden de hijos conservado,
    sin cruces de aristas, subárboles idénticos se dibujan igual."""
    def place(node, depth):
        node["depth"] = depth
        if not node["kids"]:
            node["y"] = 0.0
            return {depth: (0.0, 0.0)}
        contour = None
        for k in node["kids"]:
            c = place(k, depth + 1)
            if contour is None:
                contour, k["shift"] = dict(c), 0.0
                continue
            shift = max(contour[d][1] - c[d][0] + 1.0 for d in c if d in contour)
            k["shift"] = shift
            for d, (lo, hi) in c.items():
                lo2, hi2 = lo + shift, hi + shift
                contour[d] = (min(contour[d][0], lo2), max(contour[d][1], hi2)) if d in contour else (lo2, hi2)
        first, last = node["kids"][0], node["kids"][-1]
        mid = (first["y"] + first["shift"] + last["y"] + last["shift"]) / 2
        for k in node["kids"]:
            k["rel"] = k["shift"] - mid
        node["y"] = 0.0
        contour = {d: (lo - mid, hi - mid) for d, (lo, hi) in contour.items()}
        contour[depth] = (0.0, 0.0)
        return contour

    def absolute(node, y0):
        node["y"] = y0
        for k in node["kids"]:
            absolute(k, y0 + k["rel"])

    place(t, 0)
    absolute(t, 0.0)
    flat = []

    def walk(n):
        flat.append(n)
        for k in n["kids"]:
            walk(k)
    walk(t)
    miny = min(n["y"] for n in flat)
    widths = {}
    for n in flat:
        d = min(n["depth"], 4)
        widths[n["depth"]] = max(widths.get(n["depth"], 0), len(n["label"]) * CHAR_W[d] + 14)
    xs, acc = {}, PAD
    for d in sorted(widths):
        xs[d] = acc
        acc += widths[d] + GAP_X
    for n in flat:
        n["px"], n["py"] = xs[n["depth"]], PAD + (n["y"] - miny) * ROW_H
        n["w"] = len(n["label"]) * CHAR_W[min(n["depth"], 4)] + 14
    return flat, acc, PAD * 2 + (max(n["y"] for n in flat) - miny + 1) * ROW_H


# ---------------------------------------------------------------- salida SVG (monocromo)
def esc(s):
    return html.escape(str(s), quote=True)


def svg_tree(t, title, subtitle=None):
    flat, W, H = layout(t)
    off = 40 if subtitle else 0
    for n in flat:
        n["py"] += off
    H += off
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W:.0f}" height="{H:.0f}" viewBox="0 0 {W:.0f} {H:.0f}" font-family="{FONT}">',
           f"<!-- {MARK} — no editar a mano: se regenera desde la estructura del vault -->",
           f"<title>{esc(title)}</title>", '<rect width="100%" height="100%" fill="#ffffff"/>']
    if subtitle:
        out.append(f'<text x="{PAD}" y="{PAD + 6}" font-size="12">{esc(subtitle)}</text>')
    out.append('<g fill="none" stroke="#000000" stroke-width="1">')
    for n in flat:
        for k in n["kids"]:
            x1, y1, x2, y2 = n["px"] + n["w"], n["py"], k["px"], k["py"]
            xm = x1 + (x2 - x1) / 2
            out.append(f'<path d="M{x1:.1f},{y1:.1f} H{xm:.1f} V{y2:.1f} H{x2:.1f}"/>')
    out.append("</g>")
    for n in flat:
        d = min(n["depth"], 4)
        weight = "bold" if n["tipo"] in ("raiz", "rama", "area") else "normal"
        style = ' font-style="italic"' if n["tipo"] == "tema" else ""
        box = "" if n["tipo"] == "tema" else f'<rect x="{n["px"]:.1f}" y="{n["py"] - 9:.1f}" width="{n["w"]:.1f}" height="18" fill="#ffffff" stroke="#000000" stroke-width="{1.6 if n["tipo"] in ("raiz", "rama") else 0.8}"/>'
        src = n.get("src", {})
        dash = ' stroke-dasharray="3,2"' if (n["tipo"] == "unidad" and src.get("procedencia") not in ("fuente", "")) or src.get("cobertura") == "esqueleto" else ""
        if dash:
            box = box.replace("/>", dash + "/>")
        out.append(f'<g data-id="{esc(n["id"])}">{box}<text x="{n["px"] + 7:.1f}" y="{n["py"] + 4:.1f}" font-size="{FONT_SZ[d]}" font-weight="{weight}"{style}>{esc(n["label"])}</text></g>')
    out.append("</svg>")
    return "\n".join(out) + "\n"


# ---------------------------------------------------------------- salida JSON Canvas 1.0
def cid(s):
    return hashlib.sha1(s.encode()).hexdigest()[:16]


def canvas_tree(t, vault):
    flat, W, H = layout(t)
    nodes = [{"id": "gen-aviso", "type": "text", "x": int(PAD), "y": int(-80), "width": 560, "height": 60,
              "text": f"Mapa {MARK}. Para un diagrama propio, duplica este archivo en `trabajo/diagramas/`."}]
    edges = []
    for n in flat:
        x, y, w = int(n["px"] * 1.6), int(n["py"] * 3), int(max(160, n["w"] * 1.5))
        src = n.get("src") or {}
        if src.get("path"):
            nodes.append({"id": cid(n["id"]), "type": "file", "file": src["path"].relative_to(vault).as_posix(), "x": x, "y": y, "width": w, "height": 50})
        else:
            nodes.append({"id": cid(n["id"]), "type": "text", "text": n["label"], "x": x, "y": y, "width": w, "height": 50})
        for k in n["kids"]:
            edges.append({"id": cid(n["id"] + ">" + k["id"]), "fromNode": cid(n["id"]), "fromSide": "right", "toNode": cid(k["id"]), "toSide": "left", "toEnd": "none"})
    return json.dumps({"nodes": nodes, "edges": edges}, ensure_ascii=False, indent=1) + "\n"


# ---------------------------------------------------------------- prerrequisitos: grafo por capas (Sugiyama simplificado)
def prereq_graph(nodes, key="prerrequisitos"):
    """Capas por prerrequisitos. key="prerrequisitos": todas las relaciones (vista completa); key="requiere": solo lo necesario para empezar."""
    areas = {k: n for k, n in nodes.items() if n["tipo"] == "area"}
    edges = sorted({(p, a) for a, n in areas.items() for p in n[key] if p in areas})
    layer = {}

    def depth(a, stack=()):
        if a in layer:
            return layer[a]
        if a in stack:
            raise SystemExit(f"ciclo de prerrequisitos ({key}) en {a}")
        ps = [p for p, b in edges if b == a]
        layer[a] = 0 if not ps else 1 + max(depth(p, stack + (a,)) for p in ps)
        return layer[a]
    for a in sorted(areas):
        depth(a)
    layers = {}
    for a in sorted(areas, key=lambda x: (areas[x]["path"].as_posix())):
        layers.setdefault(layer[a], []).append(a)
    for _ in range(4):                                    # baricentro: reduce cruces (Sugiyama, Tagawa y Toda 1981)
        for L in sorted(layers)[1:]:
            pos = {a: i for i, a in enumerate(layers[L - 1])} if L - 1 in layers else {}
            def bary(a):
                ps = [pos[p] for p, b in edges if b == a and p in pos]
                return sum(ps) / len(ps) if ps else 1e9
            layers[L].sort(key=lambda a: (bary(a), a))
    return areas, edges, layers


def svg_prereq(nodes):
    areas, edges, layers = prereq_graph(nodes)
    colw, rowh, bw = 360, 48, 300
    coords = {a: (PAD + L * colw, PAD + 50 + i * rowh) for L, items in layers.items() for i, a in enumerate(items)}
    W = PAD * 2 + (max(layers) + 1) * colw
    H = PAD * 2 + 70 + max(len(v) for v in layers.values()) * rowh
    kind = {}
    for a, n in areas.items():
        for k in ("completa_con", "recomienda", "requiere"):         # si una pareja tuviera varios tipos, gana el más fuerte
            for p_ in n.get(k) or []:
                kind[(p_, a)] = k
    base = kind
    # puertos repartidos: cada arista sale y entra en un punto distinto del lado del nodo (menos convergencia visual)
    outs, ins = {}, {}
    for p_, a_ in edges:
        outs.setdefault(p_, []).append(a_)
        ins.setdefault(a_, []).append(p_)
    def port(lst, k, y):
        lst = sorted(lst, key=lambda z: coords[z][1])
        i, n = lst.index(k), len(lst)
        return y + (0 if n == 1 else -8 + 16 * i / (n - 1))
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{FONT}">',
           f"<!-- {MARK} — no editar a mano -->", "<title>Prerrequisitos entre áreas</title>", '<rect width="100%" height="100%" fill="#ffffff"/>',
           f'<text x="{PAD}" y="{PAD + 4}" font-size="12">Prerrequisitos entre áreas (izquierda → derecha). Continua gruesa: requiere (para empezar) · discontinua: recomienda · punteada: completa el área.</text>',
           '<defs><marker id="f" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#000"/></marker></defs>',
           '<g fill="none" stroke="#000" stroke-width="0.8">']
    for p, a in edges:
        (x1, y1), (x2, y2) = coords[p], coords[a]
        y1, y2 = port(outs[p], a, y1), port(ins[a], p, y2)
        b = base.get((p, a), "recomienda")
        dash = ' stroke-width="1.6"' if b == "requiere" else (' stroke-dasharray="5,3"' if b == "recomienda" else ' stroke-dasharray="1,3"')
        out.append(f'<path d="M{x1 + bw:.1f},{y1:.1f} C{x1 + bw + 30:.1f},{y1:.1f} {x2 - 30:.1f},{y2:.1f} {x2:.1f},{y2:.1f}"{dash} marker-end="url(#f)"/>')
    out.append("</g>")
    for a, (x, y) in coords.items():
        t = areas[a]["titulo"]
        sk = ' stroke-dasharray="4,3"' if areas[a].get("cobertura") == "esqueleto" else ""
        out.append(f'<g data-id="{esc(a)}"><rect x="{x}" y="{y - 12}" width="{bw}" height="24" fill="#fff" stroke="#000"{sk}/><text x="{x + 6}" y="{y + 4}" font-size="10.5">{esc(t[:46])}</text></g>')
    out.append("</svg>")
    return "\n".join(out) + "\n", areas, edges, coords, base


def canvas_prereq(nodes, vault):
    _, areas, edges, coords, base = svg_prereq(nodes)
    ns = [{"id": "gen-aviso", "type": "text", "x": 0, "y": -120, "width": 620, "height": 80,
           "text": f"Prerrequisitos entre áreas — {MARK}. Etiqueta de cada arista: tipo (requiere / recomienda / completa_con)."}]
    for a, (x, y) in coords.items():
        ns.append({"id": cid(a), "type": "file", "file": areas[a]["path"].relative_to(vault).as_posix(), "x": int(x * 1.6), "y": int(y * 3), "width": 380, "height": 60})
    es = [{"id": cid(p + ">" + a), "fromNode": cid(p), "fromSide": "right", "toNode": cid(a), "toSide": "left", "label": base.get((p, a), "recomienda")} for p, a in edges]
    return json.dumps({"nodes": ns, "edges": es}, ensure_ascii=False, indent=1) + "\n"


# ---------------------------------------------------------------- índice Markdown
def outline(root, nodes=None):
    L = ["---", "id: mapa-maestro-indice", "tipo: indice", "generado: true", "---", "", "# Mapa maestro (índice)", "",
         f"*Índice {MARK}. Refleja la estructura de carpetas: si añades o mueves nodos, vuelve a ejecutar el motor.*", "",
         "Raíz y alcance: [[Campos de la ciencia (FORD)]].", "", "![[Mapa maestro.svg]]", "", "Versión con todos los temas: [[Mapa maestro completo.svg]] · Prerrequisitos: [[Prerrequisitos.svg]] ([[Prerrequisitos.canvas]])", ""]

    def walk(n, d):
        for c in n["hijos"]:
            temas = f" — {len(c['temas'])} temas" if c.get("temas") else ""
            L.append("  " * d + f"- [[{c['path'].stem}|{label(c)}]]{temas}")
            walk(c, d + 1)
    if nodes:
        areas, edges, layers = prereq_graph(nodes, "requiere")
        L += ["", "## Qué puedes empezar", "",
              "> [!tip] ¿Quieres aprender en orden? Usa las [[Rutas]]: deciden por dónde empezar y cuándo profundizar. Este árbol es la base de consulta.", "",
              "*Capas calculadas solo con los prerrequisitos de tipo **requiere** (lo necesario para empezar). Los de tipo *recomienda* y *completa*"
              " (por ejemplo, los requisitos matemáticos de CS2023 para el área completa) no bloquean el inicio: consulta cada área. Áreas con borde"
              " discontinuo en los mapas = cobertura en esqueleto.*", ""]
        for i in sorted(layers):
            L.append(f"**Capa {i}:** " + " · ".join(f"[[{areas[a]['path'].stem}]]" + (" *(esqueleto)*" if areas[a].get("cobertura") == "esqueleto" else "") for a in layers[i]))
            L.append("")
    walk(root, 0)
    return "\n".join(L) + "\n"


# ---------------------------------------------------------------- orquestación
def outputs(vault, nodes, root, scope=None):
    """Diccionario {ruta: contenido} de todo lo que debe existir (o solo del subárbol `scope`)."""
    out = {}
    def sub(n):
        t = tree_of(n, with_topics=(n["tipo"] == "area"))
        out[n["dir"] / f"mapa - {n['id']}.svg"] = svg_tree(t, n["titulo"])
        out[n["dir"] / f"mapa - {n['id']}.canvas"] = canvas_tree(tree_of(n, with_topics=False), vault)
    targets = [n for n in nodes.values() if n["tipo"] in ("rama", "area")]
    if scope is not None:
        targets = [n for n in targets if n["dir"] == scope or scope in n["dir"].parents]
    for n in targets:
        sub(n)
    rutas, tops = scan_rutas(vault, nodes)
    for r in rutas.values():
        if scope is None or r["dir"] == scope or scope in r["dir"].parents:
            t = ruta_tree(r, max_depth=2)             # divulgación progresiva: la ruta, sus pasos y un nivel más
            out[r["dir"] / f"mapa - {r['id']}.svg"] = svg_tree(t, r["titulo"], "Mapa de la ruta: sus pasos y un nivel más. Abre cada subruta para profundizar.")
            out[r["dir"] / f"mapa - {r['id']}.canvas"] = canvas_tree(t, vault)
    if scope is None and tops:
        allr = {"id": "rutas", "tipo": "raiz", "label": "Rutas de aprendizaje", "kids": [ruta_tree(r) for r in tops], "src": {}}
        out[vault / "mapas" / "Rutas.svg"] = svg_tree(allr, "Rutas de aprendizaje — mapa completo", "Todas las rutas y subrutas con sus pasos (referencias a la base científica). Para estudiar, usa el mapa de cada ruta.")
    if scope is None:
        m = vault / "mapas"
        sub = ("Raíz: campos FORD de la OCDE (ver «Campos de la ciencia (FORD)»). Desarrollo profundo: matemáticas, computación, ingeniería de software;"
               " básico: física y electrónica, historia, aprendizaje; esqueleto (borde discontinuo): áreas pendientes de desarrollo. Unidad con borde discontinuo = no literal de una fuente.")
        out[m / "Mapa maestro.svg"] = svg_tree(tree_of(root, with_topics=False), "Master Roadmap — mapa maestro", sub)
        out[m / "Mapa maestro completo.svg"] = svg_tree(tree_of(root, with_topics=True), "Master Roadmap — mapa maestro completo (con temas)", sub)
        out[m / "Mapa maestro.md"] = outline(root, nodes)
        out[m / "Prerrequisitos.svg"] = svg_prereq(nodes)[0]
        out[m / "Prerrequisitos.canvas"] = canvas_prereq(nodes, vault)
    return out


def is_generated(p):
    try:
        return MARK in p.read_text(encoding="utf-8")[:4000]
    except (FileNotFoundError, UnicodeDecodeError):
        return False


def main(argv):
    flags = {a for a in argv if a.startswith("--")}
    args = [a for a in argv if not a.startswith("--")]
    here = Path(__file__).resolve()
    vault = here.parents[2]
    scope = Path(args[0]).resolve() if args else None
    if scope == vault or scope == vault / "roadmap" or scope == vault / "rutas":
        scope = None
    nodes, root = scan(vault)
    if "--instalar" in flags:
        for n in nodes.values():
            if n["tipo"] in ("rama", "area"):
                (n["dir"] / "_mapa.py").write_text(STUB, encoding="utf-8")
        for r in scan_rutas(vault, nodes)[0].values():
            (r["dir"] / "_mapa.py").write_text(STUB, encoding="utf-8")
    want = outputs(vault, nodes, root, scope)
    stale, missing, protected = [], [], []
    for p, content in sorted(want.items()):
        if not p.exists():
            missing.append(p)
        elif p.read_text(encoding="utf-8") != content:
            if not is_generated(p):
                protected.append(p)
            else:
                stale.append(p)
    existing = [p for d in ("roadmap", "rutas") if (vault / d).exists() for p in (vault / d).rglob("mapa - *") if p.suffix in (".svg", ".canvas")]
    if scope is not None:
        existing = [p for p in existing if scope in p.parents]
    orphans = sorted(p for p in existing if p not in want and is_generated(p))
    if "--check" in flags:
        for label_, ps in (("ausente", missing), ("desactualizado", stale), ("obsoleto", orphans), ("protegido (no generado)", protected)):
            for p in ps:
                print(f"{label_}: {p.relative_to(vault)}")
        print(f"mapas esperados={len(want)} ausentes={len(missing)} desactualizados={len(stale)} obsoletos={len(orphans)}")
        return 1 if (missing or stale or orphans) else 0
    for p in missing + stale:
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(want[p], encoding="utf-8")
    if "--prune" in flags:
        for p in orphans:
            p.unlink()
    for p in protected:
        print(f"AVISO: no se sobrescribe {p.relative_to(vault)} (no lleva la marca de generado)")
    print(f"nodos={len(nodes)} mapas escritos={len(missing) + len(stale)} sin cambios={len(want) - len(missing) - len(stale) - len(protected)}"
          + (f" obsoletos eliminados={len(orphans)}" if "--prune" in flags else (f" obsoletos={len(orphans)} (usa --prune)" if orphans else "")))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
