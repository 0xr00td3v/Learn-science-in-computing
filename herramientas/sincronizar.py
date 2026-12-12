#!/usr/bin/env python3
"""Crea tu vault personal a partir del vault generado y, después, lleva a él sus mejoras SIN tocar tu trabajo.

  computing-atlas/es/    vault generado por las herramientas (no se edita a mano; se regenera)
  mi-master-roadmap/          tu vault: lo abres en Obsidian, escribes y estudias

Uso:
  python3 herramientas/sincronizar.py            crea mi-master-roadmap/ si no existe; si existe, lo actualiza
  python3 herramientas/sincronizar.py --check    muestra qué haría, sin escribir nada
  python3 herramientas/sincronizar.py --vault RUTA --generado RUTA

Reglas, según quién es dueño de cada archivo:
  - código del sistema (sistema/motor, sistema/actualidad)          → se reemplaza por la versión del vault generado
  - nodos, rutas y fichas de la biblioteca                          → se reescriben el bloque generado (%% gen %%) y las claves del
                                                                       sistema; tus claves (estado, titulo, lectura y las que añadas),
                                                                       tu nombre de archivo y tus secciones se conservan
  - documentos (Inicio, metodo/, plantillas/, informes, vistas .base) → se actualizan solo si NO los has editado desde la
                                                                       última sincronización; si los editaste, se avisa y se conservan
  - trabajo/ y actualidad/bandeja/                                  → nunca se tocan (solo se crean carpetas que falten)
  - mapas                                                            → se regeneran desde la estructura de TU vault
"""
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GEN_A, GEN_B = "%% gen:inicio %%", "%% gen:fin %%"
ESTADO = "sistema/.sincronizacion.json"
SISTEMA = ["sistema/motor/roadmap.py", "sistema/motor/validar.py", "sistema/motor/recorridos.py", "sistema/actualidad/actualidad.py"]
DOCS = ["Inicio.md", "metodo/*.md", "plantillas/*.md", "sistema/*.base", "sistema/Arquitectura.md", "sistema/Informe de investigación.md",
        "sistema/Limitaciones y mejoras.md", "sistema/Trazabilidad.md", "sistema/Informe de validación.md", "sistema/validacion-biblioteca.md",
        "roadmap/Campos de la ciencia (FORD).md", "actualidad/fuentes.opml", "biblioteca/biblioteca.json"]
NUNCA = ("trabajo/", "actualidad/bandeja/")


def sha(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def sin_gen(text):
    """Contenido 'propio' de un archivo: lo que queda fuera del bloque generado (para detectar si el usuario lo editó)."""
    if GEN_A in text and GEN_B in text:
        return text[:text.index(GEN_A)] + text[text.index(GEN_B) + len(GEN_B):]
    return text


def frontmatter(text):
    import yaml
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    return (yaml.safe_load(m.group(1)) or {}, text[m.end():]) if m else ({}, text)


USUARIO_FICHA = ("lectura",)    # claves de una ficha que pertenecen al usuario (además de las que él añada); el resto es del sistema (ADR 0014)


def fusionar_ficha(src, dst):
    """Ficha de biblioteca: bloque generado y claves del sistema desde el vault generado; `lectura`, claves añadidas y texto propio del usuario."""
    import yaml
    sfm, _ = frontmatter(src)
    dfm, dbody = frontmatter(dst)
    merged = dict(dfm)
    for k, v in sfm.items():
        if k not in USUARIO_FICHA or k not in merged:
            merged[k] = v
    body = dbody
    if GEN_A in src and GEN_B in src and GEN_A in body and GEN_B in body:
        block = src[src.index(GEN_A): src.index(GEN_B) + len(GEN_B)]
        body = body[:body.index(GEN_A)] + block + body[body.index(GEN_B) + len(GEN_B):]
    return "---\n" + yaml.safe_dump(merged, allow_unicode=True, sort_keys=False, width=1000) + "---\n" + body


def run(cmd, env=None):
    r = subprocess.run(cmd, capture_output=True, text=True, env={**os.environ, **(env or {})})
    out = (r.stdout + r.stderr).strip().splitlines()
    return r.returncode, out[-1] if out else ""


def main(argv):
    check = "--check" in argv
    vault = Path(argv[argv.index("--vault") + 1]).resolve() if "--vault" in argv else ROOT / "mi-master-roadmap"
    flag = "--generado" if "--generado" in argv else ("--plantilla" if "--plantilla" in argv else None)   # --plantilla: nombre antiguo, se admite
    plantilla = Path(argv[argv.index(flag) + 1]).resolve() if flag else ROOT / "computing-atlas" / "es"
    if not plantilla.exists():
        raise SystemExit(f"no existe el vault generado: {plantilla}")
    acciones, avisos = [], []

    # 1) creación inicial
    if not vault.exists():
        acciones.append(f"crear {vault.name}/ como copia de {plantilla.name}/")
        if not check:
            shutil.copytree(plantilla, vault, ignore=shutil.ignore_patterns(".obsidian", "__pycache__", "bandeja"))
            estado = {"hashes": {}}
            for pat in DOCS:
                for p in plantilla.glob(pat):
                    rel = p.relative_to(plantilla).as_posix()
                    estado["hashes"][rel] = sha(sin_gen(p.read_text(encoding="utf-8")))
            (vault / ESTADO).write_text(json.dumps(estado, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print("\n".join(acciones) + ("\n[--check: no se escribió nada]" if check else f"\nTu vault está listo: {vault}"))
        return 0

    estado_p = vault / ESTADO
    estado = json.loads(estado_p.read_text(encoding="utf-8")) if estado_p.exists() else {"hashes": {}}
    hashes = estado.setdefault("hashes", {})

    # 2) código del sistema: siempre la versión del vault generado
    for rel in SISTEMA:
        s, d = plantilla / rel, vault / rel
        if s.exists() and (not d.exists() or d.read_text(encoding="utf-8") != s.read_text(encoding="utf-8")):
            acciones.append(f"sistema actualizado: {rel}")
            if not check:
                d.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(s, d)

    # 3) documentos: solo si el usuario no los ha editado desde la última sincronización
    for pat in DOCS:
        for s in sorted(plantilla.glob(pat)):
            rel = s.relative_to(plantilla).as_posix()
            d = vault / rel
            src = s.read_text(encoding="utf-8")
            if not d.exists():
                acciones.append(f"documento nuevo: {rel}")
                if not check:
                    d.parent.mkdir(parents=True, exist_ok=True)
                    d.write_text(src, encoding="utf-8")
                    hashes[rel] = sha(sin_gen(src))
                continue
            dst = d.read_text(encoding="utf-8")
            if sin_gen(dst) == sin_gen(src):
                hashes[rel] = sha(sin_gen(src))
                continue
            if hashes.get(rel) == sha(sin_gen(dst)):          # no lo has tocado: se actualiza
                acciones.append(f"documento actualizado: {rel}")
                if not check:
                    d.write_text(src, encoding="utf-8")
                    hashes[rel] = sha(sin_gen(src))
            else:
                avisos.append(f"lo has editado y el vault generado cambió; se conserva tu versión: {rel} (compara con {plantilla.name}/{rel})")

    # 4) biblioteca: fichas nuevas y bloque generado de las existentes
    for s in sorted((plantilla / "biblioteca").glob("*.md")):
        d = vault / "biblioteca" / s.name
        src = s.read_text(encoding="utf-8")
        if not d.exists():
            acciones.append(f"ficha nueva: biblioteca/{s.name}")
            if not check:
                d.parent.mkdir(parents=True, exist_ok=True)
                d.write_text(src, encoding="utf-8")
            continue
        new = fusionar_ficha(src, d.read_text(encoding="utf-8"))
        if new != d.read_text(encoding="utf-8"):
            acciones.append(f"ficha actualizada (solo bloque generado y claves nuevas): biblioteca/{s.name}")
            if not check:
                d.write_text(new, encoding="utf-8")

    # 5) trabajo/: solo carpetas que falten (y su nota "Sobre ...")
    for s in sorted((plantilla / "trabajo").glob("*/")):
        d = vault / "trabajo" / s.name
        if not d.exists():
            acciones.append(f"carpeta de trabajo nueva: trabajo/{s.name}")
            if not check:
                shutil.copytree(s, d)

    if check:
        code, out = run([sys.executable, str(ROOT / "herramientas/curriculo/construir_vault.py"), "--check"], {"MR_VAULT": str(vault)})
        print("\n".join(f"- {a}" for a in acciones) or "- (documentos, sistema y biblioteca al día)")
        print(f"- nodos del roadmap: {out}")
        for a in avisos:
            print("AVISO:", a)
        print("[--check: no se escribió nada]")
        return 0

    # 6) nodos del roadmap (bloques generados; respeta tus nombres, frontmatter y secciones), mapas y validación de TU vault
    pasos = [([sys.executable, str(ROOT / "herramientas/curriculo/construir_vault.py")], {"MR_VAULT": str(vault)}),
             ([sys.executable, str(vault / "sistema/motor/roadmap.py"), "--instalar", "--prune"], None),
             ([sys.executable, str(vault / "sistema/motor/validar.py")], None)]
    resultados = [run(c, e) for c, e in pasos]
    estado_p.parent.mkdir(parents=True, exist_ok=True)
    estado_p.write_text(json.dumps(estado, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("\n".join(f"- {a}" for a in acciones) or "- documentos, sistema y biblioteca ya estaban al día")
    for (cmd, _), (code, out) in zip(pasos, resultados):
        print(f"- {Path(cmd[1]).name}: {out}")
    for a in avisos:
        print("AVISO:", a)
    return 1 if any(code for code, _ in resultados) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
