"""Pruebas del vault inglés de Computing Atlas (computing-atlas/en): mismo contenido que el español, sin texto de interfaz en español."""
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
EN = REPO / "computing-atlas" / "en"
ES = REPO / "computing-atlas" / "es"
SPANISH_UI = ["Estás en", "## Pasos", "## Temas", "## Prerrequisitos", "**Estudia**", "**Lee:**", "Comprueba sin ayuda", "**Origen:**",
              "Fuentes para investigar", "Mis preguntas", "Dónde leer", "Antes de empezar", "Cómo saber que dominas", "Preguntas para empezar"]


def copia():
    d = Path(tempfile.mkdtemp(prefix="ca-en-")) / "en"
    shutil.copytree(EN, d, ignore=shutil.ignore_patterns("__pycache__", ".obsidian"))
    return d


def run(*cmd, cwd=None):
    return subprocess.run([sys.executable, *map(str, cmd)], capture_output=True, text=True, cwd=cwd)


class VaultIngles(unittest.TestCase):
    def test_construccion_al_dia(self):
        r = run(REPO / "herramientas" / "en" / "construir_en.py", "--check")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("created=0 updated=0", r.stdout)

    def test_valida_con_las_mismas_cifras_que_el_espanol(self):
        d = copia()
        r = run(d / "system" / "motor" / "validar.py", cwd=d)
        self.assertEqual(r.returncode, 0, r.stdout)
        for k in ("branches=7", "areas=55", "units=290", "topics=1806", "paths=34", "sources=149", "maps=198", "warnings=15"):
            self.assertIn(k, r.stdout)

    def test_sin_texto_de_interfaz_en_espanol(self):
        for p in EN.rglob("*.md"):
            txt = p.read_text(encoding="utf-8")
            for s in SPANISH_UI:
                self.assertNotIn(s, txt, f"{p.relative_to(EN)}: «{s}»")

    @unittest.skipUnless(ES.exists(), "rama sin el vault español / branch without the Spanish vault")
    def test_mismos_ids_y_anclas_que_el_espanol(self):
        def ids(root):
            return {m.group(1) for p in root.rglob("*.md") for m in [re.search(r"^id: (.+)$", p.read_text(encoding="utf-8"), re.M)] if m}
        self.assertEqual(ids(EN / "knowledge") | ids(EN / "paths"), ids(ES / "roadmap") | ids(ES / "rutas"))

    def test_regenerar_mapas_es_identico(self):
        d = copia()
        a = {p.relative_to(d).as_posix(): p.read_bytes() for p in d.rglob("*") if p.is_file() and "map" in p.name}
        r = run(d / "system" / "motor" / "roadmap.py", "--check", cwd=d)
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertEqual({p.relative_to(d).as_posix(): p.read_bytes() for p in d.rglob("*") if p.is_file() and "map" in p.name}, a)


if __name__ == "__main__":
    unittest.main()
