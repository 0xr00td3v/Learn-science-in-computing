#!/usr/bin/env python3
"""Recorridos simulados de estudiantes por las rutas (sin dependencias). / Simulated learner walks through the paths (no dependencies).

Lee el vault REAL y recorre las rutas con cada perfil de `perfiles.json` (generado desde `rutas.yaml`, sección `perfiles`).
Errores / errors:
  - un paso pertenece a un área cuyos prerrequisitos `requiere` no se han cubierto antes ni los trae el perfil;
  - una ruta exige (`entrada_requiere`) otra ruta que no se ha recorrido antes y que el perfil no declara;
  - un nivel muestra más de MAX_PASOS pasos (divulgación progresiva);
  - un paso de estudio no tiene lectura accesible o no tiene comprobación sin ayuda;
  - hay ciclos entre rutas por `entrada_requiere`.
Granularidad gruesa: un paso cualquiera de un área la da por cubierta para `requiere`. No sustituye a leer las rutas como estudiante.
Coarse granularity: any step in an area marks it as covered. It does not replace reading the paths as a learner.
"""
import json
import re
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parent))
import roadmap  # noqa: E402
from roadmap import VAULT, T, t, MAX_PASOS  # noqa: E402


def perfiles():
    p = HERE.parent / "perfiles.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


def area_of(ref, nodes):
    n = nodes.get(ref.split("#")[0])
    if n is None:
        return None
    return n["id"] if n["tipo"] == "area" else n.get("padre")


def pasos_md(r):
    txt = r["path"].read_text(encoding="utf-8")
    h = "## " + t("h_pasos")
    sec = txt.split(h, 1)[1].split("\n## ", 1)[0] if h in txt else ""
    blocks, cur = [], None
    for line in sec.splitlines():
        if re.match(r"^\d+\. ", line):
            cur = [line]
            blocks.append(cur)
        elif cur is not None and line.startswith("   "):
            cur.append(line)
    return blocks


def simular(nombre, perfil, nodes, rutas):
    errores, traza = [], []
    known, hechas = set(perfil.get("sabe", [])), set(perfil.get("rutas_hechas", []))
    prof = [0]

    def cierre():
        cambio = True
        while cambio:
            cambio = False
            for r in rutas.values():
                hijas = [h["id"] for h in r["hijos"]]
                if r["id"] not in hechas and hijas and all(h in hechas for h in hijas):
                    hechas.add(r["id"])
                    cambio = True

    def visitar(r, depth):
        prof[0] = max(prof[0], depth)
        for req in r["entrada_requiere"]:
            if req not in hechas and req not in r["_anc"]:
                errores.append(t("r_entrada", p=nombre, r=r["titulo"], req=req))
        traza.append("  " * depth + f"- {r['titulo']} ({len(r['pasos'])} {t('pasos')})")
        for p in r["pasos"]:
            if p["tipo"] == "ruta":
                visitar(p, depth + 1)
                continue
            a = area_of(p["id"], nodes)
            if a is None:
                errores.append(t("r_ref", p=nombre, r=r["titulo"], ref=p["id"]))
                continue
            falta = [x for x in nodes[a]["requiere"] if x not in known]
            if falta:
                errores.append(t("r_requiere", p=nombre, ref=p["id"], r=r["titulo"], a=a, falta=", ".join(falta)))
            known.add(a)
        hechas.add(r["id"])

    cierre()
    for rid in perfil.get("secuencia", []):
        cierre()
        if rid not in rutas:
            errores.append(t("r_inicio", p=nombre, ref=rid))
            continue
        visitar(rutas[rid], 0)
    return errores, traza, prof[0], known


def comprobar(nodes=None):
    if nodes is None:
        nodes, _ = roadmap.scan(VAULT)
    rutas, tops = roadmap.scan_rutas(VAULT, nodes)
    for r in rutas.values():
        anc, x = set(), r.get("padre")
        while x:
            anc.add(x)
            x = rutas[x].get("padre")
        r["_anc"] = anc
    errores = []
    for r in rutas.values():
        if len(r["pasos"]) > MAX_PASOS:
            errores.append(t("r_anchura", r=r["titulo"], n=len(r["pasos"]), m=MAX_PASOS))
        for p in r["pasos"]:
            if p["tipo"] == "roto":
                errores.append(f"«{r['titulo']}»: {p['titulo']}")
        for b in pasos_md(r):
            if f"**{t('estudia')}**" not in b[0]:
                continue
            body = "\n".join(b)
            if f"**{t('lee')}:**" not in body or t("sin_lectura") in body or "⚠" in body:
                errores.append(t("r_sin_lectura", r=r["titulo"], paso=b[0][:90]))
            if f"**{t('comprueba')}:**" not in body:
                errores.append(t("r_sin_comprobacion", r=r["titulo"], paso=b[0][:90]))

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
            errores.append(t("r_ciclo", c=" → ".join(c)))
            break
    informe = []
    for nombre, perfil in perfiles().items():
        e, traza, prof, known = simular(nombre, perfil, nodes, rutas)
        errores += e
        informe.append((nombre, perfil, traza, prof, e, known))
    write(informe, errores, rutas)
    return errores, [], rutas


def write(informe, errores, rutas):
    L = [f"*{t('rec_intro', fecha=time.strftime('%Y-%m-%d %H:%M'))}*", "",
         f"**{t('resultado')}:** {t('sin_errores') if not errores else t('n_errores', n=len(errores))} · {t('rutas')}={len(rutas)} · {t('max_pasos')}={MAX_PASOS}", ""]
    if not informe:
        L += [t("rec_sin_perfiles"), ""]
    for nombre, perfil, traza, prof, e, known in informe:
        L += [f"## {t('perfil')} «{nombre}»", "", perfil.get("desc", ""), "", f"- {t('rec_trae')}: {', '.join(sorted(perfil.get('sabe', []))) or '—'}",
              f"- {t('rec_profundidad')}: {prof}", f"- {t('rec_cubiertas')}: {len(known)}", f"- {t('rec_problemas')}: {len(e)}", "", f"{t('rec_recorrido')}:", ""] + traza + [""]
        if e:
            L += [f"{t('rec_problemas')}:", ""] + [f"- `{x}`" for x in e] + [""]
    path = HERE.parents[1] / f"{T['nombres']['recorridos']}.md"          # carpeta del sistema, se llame como se llame
    a, b = "%% gen:inicio %%", "%% gen:fin %%"
    block = a + "\n" + "\n".join(L).rstrip() + "\n" + b
    old = path.read_text(encoding="utf-8") if path.exists() else ""
    if a in old and b in old:
        new = old[:old.index(a)] + block + old[old.index(b) + len(b):]
    else:
        new = f"---\ntipo: informe\n---\n\n# {T['nombres']['recorridos']}\n\n{block}\n"
    if new != old:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(new, encoding="utf-8")


if __name__ == "__main__":
    errs, _, rs = comprobar()
    print(t("rec_resumen", e=len(errs), n=len(rs)))
    for x in errs[:40]:
        print("  ✗", x)
    sys.exit(1 if errs else 0)
