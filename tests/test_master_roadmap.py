"""Pruebas del Master Roadmap: motor de mapas (determinismo, protección de diagramas personales, --check, JSON Canvas, SVG)
y constructor de nodos (bloques generados, contenido del usuario intacto, ids estables)."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
import xml.dom.minidom
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SRC = REPO / "computing-atlas" / "es"


def copy_vault():
    d = Path(tempfile.mkdtemp(prefix="mr-")) / "es"
    shutil.copytree(SRC, d, ignore=shutil.ignore_patterns(".obsidian", "__pycache__"))
    return d


def motor(vault, *args):
    return subprocess.run([sys.executable, str(vault / "sistema" / "motor" / "roadmap.py"), *args], capture_output=True, text=True, cwd=vault)


def snapshot(vault):
    return {p.relative_to(vault).as_posix(): p.read_bytes() for p in vault.rglob("*") if p.is_file()}


class MotorDeMapas(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.v = copy_vault()
        assert motor(cls.v).returncode == 0

    def test_regenerar_es_byte_a_byte_identico(self):
        a = snapshot(self.v)
        r = motor(self.v)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("mapas escritos=0", r.stdout)
        self.assertEqual(snapshot(self.v), a)

    def test_check_limpio_y_detecta_desactualizado_y_obsoleto(self):
        self.assertEqual(motor(self.v, "--check").returncode, 0)
        area = next(self.v.rglob("Sistemas operativos.md"))
        unit = next(area.parent.glob("OS-Scheduling*.md"))
        nuevo = unit.with_name("OS-Zzz - Unidad de prueba.md")
        nuevo.write_text(unit.read_text(encoding="utf-8").replace("id: cs-os-scheduling", "id: prueba-nueva").replace("titulo: Planificación", "titulo: Unidad de prueba").replace("orden: 5", "orden: 99"), encoding="utf-8")
        r = motor(self.v, "--check")
        self.assertEqual(r.returncode, 1)
        self.assertIn("desactualizado", r.stdout)
        motor(self.v)
        self.assertTrue("Unidad de prueba" in next(area.parent.glob("mapa - sistemas-operativos.svg")).read_text(encoding="utf-8"))
        nuevo.unlink()
        motor(self.v)
        self.assertFalse("Unidad de prueba" in next(area.parent.glob("mapa - sistemas-operativos.svg")).read_text(encoding="utf-8"))

    def test_no_toca_diagramas_personales_ni_archivos_sin_marca(self):
        personal = self.v / "trabajo" / "diagramas" / "mi-diagrama.canvas"
        personal.parent.mkdir(parents=True, exist_ok=True)
        personal.write_text('{"nodes":[],"edges":[]}', encoding="utf-8")
        area = next(self.v.rglob("Sistemas operativos.md")).parent
        sin_marca = area / "mapa - sistemas-operativos.svg"
        sin_marca.write_text("<svg>mío</svg>", encoding="utf-8")
        r = motor(self.v)
        self.assertIn("no se sobrescribe", r.stdout)
        self.assertEqual(sin_marca.read_text(encoding="utf-8"), "<svg>mío</svg>")
        self.assertEqual(personal.read_text(encoding="utf-8"), '{"nodes":[],"edges":[]}')
        sin_marca.unlink()
        motor(self.v)

    def test_canvas_cumple_json_canvas_1_0(self):
        canvases = list(self.v.rglob("*.canvas"))
        self.assertGreater(len(canvases), 40)
        for c in canvases:
            d = json.loads(c.read_text(encoding="utf-8"))
            ids = [n["id"] for n in d["nodes"]]
            self.assertEqual(len(ids), len(set(ids)), c)
            for n in d["nodes"]:
                for k in ("id", "type", "x", "y", "width", "height"):
                    self.assertIn(k, n, c)
                self.assertIn(n["type"], ("text", "file", "link", "group"))
                if n["type"] == "file":
                    self.assertTrue((self.v / n["file"]).exists(), n["file"])
            for e in d["edges"]:
                self.assertIn(e["fromNode"], ids)
                self.assertIn(e["toNode"], ids)
                self.assertTrue(e["id"])

    def test_svg_bien_formado_y_monocromo(self):
        svgs = list(self.v.rglob("*.svg"))
        self.assertGreater(len(svgs), 45)
        for s in svgs:
            xml.dom.minidom.parse(str(s))
            txt = s.read_text(encoding="utf-8")
            colores = set(__import__("re").findall(r'(?:fill|stroke)="(#[0-9a-fA-F]{3,6})"', txt))
            self.assertTrue(colores <= {"#000", "#000000", "#fff", "#ffffff"}, (s, colores))

    def test_submapa_por_carpeta_con_mapa_py(self):
        rama = next(p for p in self.v.glob("roadmap/*") if p.is_dir())
        self.assertTrue((rama / "_mapa.py").exists())
        r = subprocess.run([sys.executable, str(rama / "_mapa.py"), "--check"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_mapa_completo_incluye_temas(self):
        full = (self.v / "mapas" / "Mapa maestro completo.svg").read_text(encoding="utf-8")
        self.assertIn("Race conditions, critical regions", full)
        self.assertNotIn("Race conditions, critical regions", (self.v / "mapas" / "Mapa maestro.svg").read_text(encoding="utf-8"))


class Constructor(unittest.TestCase):
    def run_builder(self, v, *args):
        return subprocess.run([sys.executable, str(REPO / "herramientas" / "curriculo" / "construir_vault.py"), *args], capture_output=True,
                              text=True, env={**os.environ, "MR_VAULT": str(v)})

    def test_conserva_contenido_del_usuario_y_solo_reescribe_el_bloque_generado(self):
        v = copy_vault()
        f = next(v.rglob("OS-Concurrency*.md"))
        txt = f.read_text(encoding="utf-8").replace("## Mis preguntas\n\n- ", "## Mis preguntas\n\n- ¿Por qué falla mi spinlock?")
        txt = txt.replace("estado: sin-empezar", "estado: estudiando")
        txt = txt.replace("## Temas", "## Temas\n\nTEXTO INSERTADO EN EL BLOQUE GENERADO")
        f.write_text(txt, encoding="utf-8")
        r = self.run_builder(v)
        self.assertEqual(r.returncode, 0, r.stderr)
        out = f.read_text(encoding="utf-8")
        self.assertIn("¿Por qué falla mi spinlock?", out)
        self.assertIn("estado: estudiando", out)
        self.assertNotIn("TEXTO INSERTADO EN EL BLOQUE GENERADO", out)

    def test_respeta_renombrado_y_frontmatter_del_usuario(self):
        v = copy_vault()
        f = next(v.rglob("OS-Concurrency*.md"))
        renombrada = f.with_name("Mi nota de concurrencia.md")
        f.rename(renombrada)
        txt = renombrada.read_text(encoding="utf-8").replace("titulo: Concurrencia", "titulo: Concurrencia (mi título)")
        txt = txt.replace("relacionados:\n", "relacionados:\n- cs-os-scheduling\n", 1).replace("## Mis preguntas\n\n- ", "## Mis preguntas\n\n- marca")
        txt = txt.replace("estado: sin-empezar", "estado: estudiando\nmi_clave: valor propio")
        renombrada.write_text(txt, encoding="utf-8")
        area = next(v.rglob("Sistemas operativos.md"))
        a = area.read_text(encoding="utf-8").replace("prerrequisitos:\n", "prerrequisitos:\n- redes-y-comunicaciones\n", 1)
        area.write_text(a, encoding="utf-8")
        r = self.run_builder(v)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertTrue(renombrada.exists())                       # no se devuelve al nombre antiguo
        self.assertEqual(len(list(v.rglob("OS-Concurrency*.md"))), 0)   # ni se duplica
        out = renombrada.read_text(encoding="utf-8")
        self.assertIn("titulo: Concurrencia (mi título)", out)
        # ADR 0014: `relacionados` y `prerrequisitos` son claves del SISTEMA (vuelven al valor de los datos); `titulo`, `estado` y las claves
        # que añade el usuario son SUYAS y se conservan
        self.assertNotIn("- cs-os-scheduling", out)
        self.assertIn("estado: estudiando", out)
        self.assertIn("mi_clave: valor propio", out)
        self.assertIn("- marca", out)
        self.assertNotIn("- redes-y-comunicaciones", area.read_text(encoding="utf-8").split("---")[1])
        self.assertIn("[[Mi nota de concurrencia]]", area.read_text(encoding="utf-8"))   # los enlaces generados usan el nombre real

    def test_check_no_escribe(self):
        v = copy_vault()
        a = snapshot(v)
        self.assertEqual(self.run_builder(v, "--check").returncode, 0)
        self.assertEqual(snapshot(v), a)


class Rutas(unittest.TestCase):
    """Rutas de aprendizaje: estructura de carpetas recursiva leída del vault, mapas progresivos y validación de referencias."""

    def validar(self, vault):
        return subprocess.run([sys.executable, str(vault / "sistema" / "motor" / "validar.py")], capture_output=True, text=True, cwd=vault)

    def test_subruta_hecha_a_mano_aparece_en_los_mapas_y_se_poda(self):
        v = copy_vault()
        madre = next(v.rglob("Ruta - Memoria virtual y paginación.md")).parent
        sub = madre / "01 Ruta - Mi profundización en TLB"
        sub.mkdir()
        (sub / "Ruta - Mi profundización en TLB.md").write_text(
            "---\nid: ruta-mia-tlb\ntipo: ruta\ntitulo: Mi profundización en TLB\norden: 9\npasos:\n- cs-os-memory#^t02\n- cs-ar-memory\n---\n\n# Mi profundización en TLB\n", encoding="utf-8")
        r = motor(v, "--check")
        self.assertEqual(r.returncode, 1)
        self.assertIn("ausente: " + (sub / "mapa - ruta-mia-tlb.svg").relative_to(v).as_posix(), r.stdout)
        motor(v)
        self.assertIn("Mi profundización en TLB", next(madre.glob("mapa - ruta-memoria-virtual.svg")).read_text(encoding="utf-8"))
        self.assertTrue((sub / "mapa - ruta-mia-tlb.svg").exists())
        (sub / "Ruta - Mi profundización en TLB.md").unlink()
        r = motor(v, "--check")
        self.assertIn("obsoleto", r.stdout)
        motor(v, "--prune")
        self.assertFalse((sub / "mapa - ruta-mia-tlb.svg").exists())
        self.assertNotIn("Mi profundización en TLB", next(madre.glob("mapa - ruta-memoria-virtual.svg")).read_text(encoding="utf-8"))

    def test_mapa_de_ruta_muestra_solo_dos_niveles(self):
        v = copy_vault()
        svg = next(v.rglob("mapa - ruta-computacion.svg")).read_text(encoding="utf-8")
        self.assertIn("Sistemas operativos en profundidad", svg)           # nieta: visible
        self.assertNotIn("Memoria virtual y paginación", svg)              # bisnieta: oculta (divulgación progresiva)
        self.assertIn("Memoria virtual y paginación", (v / "mapas" / "Rutas.svg").read_text(encoding="utf-8"))

    def test_validador_detecta_referencia_rota_y_tema_cambiado(self):
        v = copy_vault()
        self.assertEqual(self.validar(v).returncode, 0)
        ruta = next(v.rglob("Ruta - Persistencia.md"))
        ruta.write_text(ruta.read_text(encoding="utf-8").replace("- cs-os-files\n", "- cs-os-no-existe\n"), encoding="utf-8")
        motor(v)
        r = self.validar(v)
        self.assertEqual(r.returncode, 1)
        self.assertIn("cs-os-no-existe", r.stdout)
        v2 = copy_vault()
        u = next(v2.rglob("OS-Memory - *.md"))
        u.write_text(u.read_text(encoding="utf-8").replace("Concepts of paging, page replacement", "Paginación (texto cambiado)"), encoding="utf-8")
        r = self.validar(v2)
        self.assertEqual(r.returncode, 1)
        self.assertIn("el tema enlazado cambió de texto", r.stdout)


class Sincronizacion(unittest.TestCase):
    """computing-atlas/es -> mi-master-roadmap: llegan las mejoras, nunca se pierde el trabajo del usuario."""

    def sync(self, plantilla, vault, *extra):
        return subprocess.run([sys.executable, str(REPO / "herramientas" / "sincronizar.py"), "--generado", str(plantilla), "--vault", str(vault), *extra],
                              capture_output=True, text=True)

    def test_crea_el_vault_y_es_idempotente(self):
        plantilla = copy_vault()
        vault = plantilla.parent / "mi-vault"
        r = self.sync(plantilla, vault)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertTrue((vault / "Inicio.md").exists())
        self.assertTrue((vault / "sistema" / ".sincronizacion.json").exists())
        r = self.sync(plantilla, vault)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("ya estaban al día", r.stdout)
        self.assertIn("creados=0 actualizados=0", r.stdout)

    def test_actualiza_la_plantilla_sin_perder_el_trabajo_del_usuario(self):
        plantilla = copy_vault()
        vault = plantilla.parent / "mi-vault"
        self.sync(plantilla, vault)
        # --- el usuario trabaja en su vault
        (vault / "trabajo" / "notas" / "mi-nota.md").write_text("# Mi nota\nlo que entendí", encoding="utf-8")
        unidad = next(vault.rglob("OS-Concurrency*.md"))
        renombrada = unidad.with_name("Concurrencia (mía).md")
        unidad.rename(renombrada)
        renombrada.write_text(renombrada.read_text(encoding="utf-8").replace("## Mis preguntas\n\n- ", "## Mis preguntas\n\n- ¿spinlock?")
                              .replace("estado: sin-empezar", "estado: estudiando"), encoding="utf-8")
        ficha = vault / "biblioteca" / "ostep.md"
        ficha.write_text(ficha.read_text(encoding="utf-8").replace("lectura: sin-leer", "lectura: leyendo")
                         .replace("## Mis notas de lectura\n", "## Mis notas de lectura\nCapítulo 26 leído.\n"), encoding="utf-8")
        inicio = vault / "Inicio.md"
        inicio.write_text(inicio.read_text(encoding="utf-8") + "\nMi propio índice.\n", encoding="utf-8")
        # --- la plantilla mejora
        (plantilla / "metodo" / "Guía de uso.md").write_text((plantilla / "metodo" / "Guía de uso.md").read_text(encoding="utf-8") + "\nNOVEDAD DE LA PLANTILLA\n", encoding="utf-8")
        (plantilla / "Inicio.md").write_text((plantilla / "Inicio.md").read_text(encoding="utf-8") + "\nCAMBIO EN INICIO\n", encoding="utf-8")
        pf = plantilla / "biblioteca" / "ostep.md"
        pf.write_text(pf.read_text(encoding="utf-8").replace("**Por qué está en la biblioteca**", "**Por qué está en la biblioteca (revisado)**"), encoding="utf-8")
        nueva = plantilla / "biblioteca" / "nueva-fuente.md"
        nueva.write_text(pf.read_text(encoding="utf-8").replace("id: ostep", "id: nueva-fuente"), encoding="utf-8")
        motor = plantilla / "sistema" / "motor" / "roadmap.py"
        motor.write_text(motor.read_text(encoding="utf-8") + "\n# mejora del motor\n", encoding="utf-8")
        r = self.sync(plantilla, vault)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        # --- el trabajo del usuario sigue intacto
        self.assertEqual((vault / "trabajo" / "notas" / "mi-nota.md").read_text(encoding="utf-8"), "# Mi nota\nlo que entendí")
        self.assertTrue(renombrada.exists())
        self.assertEqual(len(list(vault.rglob("OS-Concurrency*.md"))), 0)
        t = renombrada.read_text(encoding="utf-8")
        self.assertIn("¿spinlock?", t)
        self.assertIn("estado: estudiando", t)
        f = ficha.read_text(encoding="utf-8")
        self.assertIn("lectura: leyendo", f)
        self.assertIn("Capítulo 26 leído.", f)
        self.assertIn("Mi propio índice.", inicio.read_text(encoding="utf-8"))
        self.assertNotIn("CAMBIO EN INICIO", inicio.read_text(encoding="utf-8"))
        self.assertIn("se conserva tu versión: Inicio.md", r.stdout)
        # --- y las mejoras de la plantilla llegan a lo que no tocó
        self.assertIn("NOVEDAD DE LA PLANTILLA", (vault / "metodo" / "Guía de uso.md").read_text(encoding="utf-8"))
        self.assertIn("(revisado)", f)
        self.assertTrue((vault / "biblioteca" / "nueva-fuente.md").exists())
        self.assertIn("# mejora del motor", (vault / "sistema" / "motor" / "roadmap.py").read_text(encoding="utf-8"))

    def test_claves_del_sistema_llegan_al_usuario_y_su_estado_se_conserva(self):
        plantilla = copy_vault()
        vault = plantilla.parent / "mi-vault"
        self.sync(plantilla, vault)
        area = next(vault.rglob("Teoría de la computación.md"))
        area.write_text(area.read_text(encoding="utf-8").replace("estado: sin-empezar", "estado: estudiando"), encoding="utf-8")
        ruta = next(vault.rglob("Ruta - Memoria.md"))
        ruta.write_text(ruta.read_text(encoding="utf-8").replace("estado: sin-empezar", "estado: en-curso")
                        .replace("## Mi recorrido\n", "## Mi recorrido\nLlevo el capítulo 18.\n"), encoding="utf-8")
        # la plantilla cambia un prerrequisito en sus datos: se simula sobre el frontmatter generado del vault del usuario
        t = area.read_text(encoding="utf-8")
        area.write_text(t.replace("requiere:\n- logica-y-demostracion\n", "requiere: []\n"), encoding="utf-8")
        r = self.sync(plantilla, vault)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        t = area.read_text(encoding="utf-8")
        self.assertIn("requiere:\n- logica-y-demostracion", t)          # clave del sistema: vuelve al valor de los datos
        self.assertIn("estado: estudiando", t)                           # clave del usuario: intacta
        t = ruta.read_text(encoding="utf-8")
        self.assertIn("estado: en-curso", t)
        self.assertIn("Llevo el capítulo 18.", t)
        self.assertTrue(next(vault.rglob("Ruta - Memoria virtual y paginación.md")).exists())

    def test_fichas_reciben_claves_del_sistema_y_conservan_la_lectura(self):
        plantilla = copy_vault()
        vault = plantilla.parent / "mi-vault"
        self.sync(plantilla, vault)
        ficha = vault / "biblioteca" / "ostep.md"
        ficha.write_text(ficha.read_text(encoding="utf-8").replace("lectura: sin-leer", "lectura: leyendo\nmi_valoracion: 5"), encoding="utf-8")
        pf = plantilla / "biblioteca" / "ostep.md"
        t = pf.read_text(encoding="utf-8").replace("consulta_ia: indice", "consulta_ia: completo").replace("nodos:\n", "nodos:\n- cs-os-faults\n", 1)
        pf.write_text(t, encoding="utf-8")
        r = self.sync(plantilla, vault)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        f = ficha.read_text(encoding="utf-8")
        self.assertIn("consulta_ia: completo", f)          # corrección de la plantilla: llega
        self.assertIn("- cs-os-faults", f)
        self.assertIn("lectura: leyendo", f)               # del usuario: se conserva
        self.assertIn("mi_valoracion: 5", f)

    def test_repone_codigo_del_sistema_que_falte(self):
        plantilla = copy_vault()
        vault = plantilla.parent / "mi-vault"
        self.sync(plantilla, vault)
        (vault / "sistema" / "motor" / "recorridos.py").unlink()          # vault creado con una versión anterior del sistema
        r = self.sync(plantilla, vault)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertTrue((vault / "sistema" / "motor" / "recorridos.py").exists())
        self.assertIn("validar.py: errores=0", r.stdout)

    def test_check_no_escribe(self):
        plantilla = copy_vault()
        vault = plantilla.parent / "mi-vault"
        self.sync(plantilla, vault)
        (plantilla / "Inicio.md").write_text("cambio", encoding="utf-8")
        a = snapshot(vault)
        r = self.sync(plantilla, vault, "--check")
        self.assertIn("documento actualizado: Inicio.md", r.stdout)
        self.assertEqual(snapshot(vault), a)


if __name__ == "__main__":
    unittest.main()
