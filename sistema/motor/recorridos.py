#!/usr/bin/env python3
"""Recorridos simulados de estudiantes por las rutas de aprendizaje (ADR 0014). Sin dependencias.

Lee el vault REAL (notas de `rutas/` y de `roadmap/`) y recorre las rutas como lo haría cada perfil, con su conocimiento de partida.
Falla (errores) si:
  - el primer paso de estudio del perfil necesita (`requiere`) un área que el perfil no tiene;
  - un paso pertenece a un área cuyos prerrequisitos de tipo `requiere` no se han cubierto antes en el recorrido ni los trae el perfil;
  - una ruta exige (`entrada_requiere`) otra ruta que no se ha recorrido antes y que el perfil no declara;
  - un nivel muestra más de MAX_PASOS pasos (divulgación progresiva);
  - un paso de estudio no tiene lectura accesible o no tiene comprobación sin ayuda;
  - hay ciclos entre rutas por `entrada_requiere`.
Esto prueba la coherencia de los datos con el uso previsto; no sustituye a leer las rutas como estudiante (lectura propia documentada en
«Limitaciones y mejoras», punto 16). Granularidad gruesa: un paso cualquiera de un área la da por cubierta para `requiere`.
Uso: python3 sistema/motor/recorridos.py   (escribe sistema/Recorridos simulados.md; código 1 si hay errores)
"""
import re
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve()
VAULT = HERE.parents[2]
sys.path.insert(0, str(HERE.parent))
import roadmap  # noqa: E402

MAX_PASOS = 9
PERFILES = {
    "cero": {"desc": "No domina el álgebra escolar, no programa y no ha estudiado razonamiento formal.",
             "sabe": set(), "rutas_hechas": set(), "secuencia": ["ruta-empezar", "ruta-fundamentos", "ruta-computacion"]},
    "programa-sin-matematicas": {"desc": "Programa con soltura (scripts, funciones, listas) pero no domina el álgebra ni el precálculo.",
                                 "sabe": {"fundamentos-de-programacion"}, "rutas_hechas": {"ruta-primeros-programas", "ruta-programar-con-metodo"},
                                 "secuencia": ["ruta-empezar", "ruta-numeros-y-algebra-1", "ruta-algebra-2", "ruta-funciones-y-trigonometria",
                                               "ruta-razonar-y-demostrar", "ruta-computacion"]},
    "base-universitaria": {"desc": "Ha cursado matemáticas de primer año (cálculo, álgebra lineal, discretas, probabilidad) y programación; quiere especializarse en sistemas.",
                           "sabe": {"matematicas-elementales", "logica-y-demostracion", "fundamentos-de-programacion", "matematicas-discretas",
                                    "algebra-lineal", "calculo-y-analisis", "probabilidad-y-estadistica"},
                           "rutas_hechas": {"ruta-empezar", "ruta-fundamentos", "ruta-numeros-y-algebra-1", "ruta-primeros-programas", "ruta-algebra-2",
                                            "ruta-programar-con-metodo", "ruta-funciones-y-trigonometria", "ruta-razonar-y-demostrar",
                                            "ruta-matematicas-computacion"},
                           "secuencia": ["ruta-sistemas-computacionales", "ruta-esp-sistemas"]},
}


def area_of(ref, nodes):
    nid = ref.split("#")[0]
    n = nodes.get(nid)
    if n is None:
        return None
    return n["id"] if n["tipo"] == "area" else n.get("padre")


def pasos_md(r):
    """Bloques de cada paso numerado en la sección «Pasos» de la nota de la ruta."""
    txt = r["path"].read_text(encoding="utf-8")
    sec = txt.split("## Pasos", 1)[1].split("\n## ", 1)[0] if "## Pasos" in txt else ""
    blocks, cur = [], None
    for line in sec.splitlines():
        if re.match(r"^\d+\. ", line):
            cur = [line]
            blocks.append(cur)
        elif cur is not None and line.startswith("   "):
            cur.append(line)
    return blocks


def simular(nombre, perfil, nodes, rutas):
    errores, avisos, traza = [], [], []
    known = set(perfil["sabe"])
    hechas = set(perfil["rutas_hechas"])
    primer = [True]
    prof_max = [0]

    def visitar(r, depth):
        prof_max[0] = max(prof_max[0], depth)
        for req in r.get("entrada_requiere", []):
            if req not in hechas and req not in r["_anc"]:
                errores.append(f"[{nombre}] «{r['titulo']}» requiere la ruta `{req}`, que no se ha recorrido antes")
        traza.append(("  " * depth) + f"- {r['titulo']} ({len(r['pasos'])} pasos)")
        for p in r["pasos"]:
            if p["tipo"] == "ruta":
                visitar(p, depth + 1)
                continue
            a = area_of(p["id"], nodes)
            if a is None:
                errores.append(f"[{nombre}] «{r['titulo']}»: referencia inexistente `{p['id']}`")
                continue
            falta = [x for x in nodes[a]["requiere"] if x not in known]
            if falta:
                tipo = "primer paso" if primer[0] else "paso"
                errores.append(f"[{nombre}] {tipo} `{p['id']}` en «{r['titulo']}»: su área `{a}` requiere {falta}, no cubierto antes")
            primer[0] = False
            known.add(a)
        hechas.add(r["id"])

    def cierre():
        """Una ruta cuenta como hecha si todas sus subrutas lo están (aunque se recorrieran por separado)."""
        cambio = True
        while cambio:
            cambio = False
            for r in rutas.values():
                hijas = [h["id"] for h in r["hijos"]]
                if r["id"] not in hechas and hijas and all(h in hechas for h in hijas):
                    hechas.add(r["id"])
                    cambio = True

    cierre()
    for rid in perfil["secuencia"]:
        cierre()
        if rid not in rutas:
            errores.append(f"[{nombre}] ruta inicial inexistente `{rid}`")
            continue
        visitar(rutas[rid], 0)
    return errores, avisos, traza, prof_max[0], known


def comprobar(nodes=None):
    if nodes is None:
        nodes, _ = roadmap.scan(VAULT)
    rutas, tops = roadmap.scan_rutas(VAULT, nodes)
    for r in rutas.values():
        fm, _ = roadmap.frontmatter(r["path"].read_text(encoding="utf-8"))
        r["entrada_requiere"] = fm.get("entrada_requiere") or []
        anc, x = set(), r.get("padre")
        while x:
            anc.add(x)
            x = rutas[x].get("padre")
        r["_anc"] = anc
    errores, avisos = [], []
    # estructura: anchura, lecturas y comprobaciones, referencias
    for r in rutas.values():
        if len(r["pasos"]) > MAX_PASOS:
            errores.append(f"«{r['titulo']}» muestra {len(r['pasos'])} pasos en un nivel (máximo {MAX_PASOS}): divídela en subrutas")
        for p in r["pasos"]:
            if p["tipo"] == "roto":
                errores.append(f"«{r['titulo']}»: {p['titulo']}")
        for b in pasos_md(r):
            if "**Estudia**" not in b[0]:
                continue
            body = "\n".join(b)
            if "**Lee:**" not in body or "sin lectura asignada" in body or "⚠" in body:
                errores.append(f"«{r['titulo']}»: paso sin lectura accesible: {b[0][:90]}")
            if "**Comprueba sin ayuda:**" not in body:
                errores.append(f"«{r['titulo']}»: paso sin comprobación de dominio: {b[0][:90]}")
    # ciclos entre rutas
    def ciclo(rid, pila):
        if rid in pila:
            return pila[pila.index(rid):] + [rid]
        for q in rutas.get(rid, {}).get("entrada_requiere", []):
            c = ciclo(q, pila + [rid])
            if c:
                return c
        return None
    for rid in rutas:
        c = ciclo(rid, [])
        if c:
            errores.append("ciclo de rutas por `entrada_requiere`: " + " → ".join(c))
            break
    informe = []
    for nombre, perfil in PERFILES.items():
        e, a, traza, prof, known = simular(nombre, perfil, nodes, rutas)
        errores += e
        avisos += a
        informe.append((nombre, perfil, traza, prof, e, known))
    write(informe, errores, avisos, rutas)
    return errores, avisos, rutas


def write(informe, errores, avisos, rutas):
    L = [f"*Sección generada por `sistema/motor/recorridos.py` el {time.strftime('%Y-%m-%d %H:%M')}. Recorre las rutas reales del vault con cada"
         " perfil y comprueba condiciones concretas (ver el encabezado del script). Prueba la coherencia de las rutas con su uso previsto; la"
         " lectura humana de las notas está en [[Limitaciones y mejoras]] (punto 16). Granularidad gruesa: un paso de un área la da por cubierta.*", "",
         f"**Resultado:** {'SIN ERRORES' if not errores else f'{len(errores)} ERRORES'} · rutas={len(rutas)} · máximo de pasos por nivel={MAX_PASOS}", ""]
    for nombre, perfil, traza, prof, e, known in informe:
        L += [f"## Perfil «{nombre}»", "", perfil["desc"], "", f"- Áreas que trae: {', '.join(sorted(perfil['sabe'])) or 'ninguna'}",
              f"- Profundidad máxima alcanzada: {prof} niveles de subruta", f"- Áreas cubiertas al terminar: {len(known)}",
              f"- Problemas: {len(e)}", "", "Recorrido:", ""] + traza + [""]
        if e:
            L += ["Problemas detectados:", ""] + [f"- `{x}`" for x in e] + [""]
    if errores:
        L += ["## Todos los errores", ""] + [f"- `{x}`" for x in errores]
    path = VAULT / "sistema" / "Recorridos simulados.md"
    block = f"%% gen:inicio %%\n" + "\n".join(L).rstrip() + "\n%% gen:fin %%"
    if path.exists() and "%% gen:inicio %%" in (old := path.read_text(encoding="utf-8")) and "%% gen:fin %%" in old:
        new = old[:old.index("%% gen:inicio %%")] + block + old[old.index("%% gen:fin %%") + len("%% gen:fin %%"):]
    else:
        new = f"---\ntipo: informe\n---\n\n# Recorridos simulados\n\n{block}\n"
    if not path.exists() or path.read_text(encoding="utf-8") != new:
        path.write_text(new, encoding="utf-8")


if __name__ == "__main__":
    errs, _, rs = comprobar()
    print(f"recorridos: errores={len(errs)} rutas={len(rs)}")
    for x in errs[:40]:
        print("  ✗", x)
    sys.exit(1 if errs else 0)
