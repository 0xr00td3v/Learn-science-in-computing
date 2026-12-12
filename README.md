# Learn science in computing — Computing Atlas (español)

Sistema de rutas para aprender ciencias de la computación **como un científico**, desde las matemáticas elementales hasta la lectura de
investigación, en Obsidian. No son apuntes que te explican las cosas: son **rutas, mapas, preguntas, objetivos, capítulos concretos de
fuentes reales y espacio para tu propio trabajo**.

*English version: rama / branch [`en`](../../tree/en).*

## Cómo empezar
1. Clona el repositorio y abre la carpeta **`computing-atlas/es`** en Obsidian (o crea tu vault personal, abajo).
2. Empieza por **`Inicio.md`** → *Ruta - Empezar aquí*.
3. Activa en Obsidian los plugins principales **Plantillas** (carpeta `plantillas`), **Bases** (Obsidian ≥ 1.9) y **Canvas**.

## Qué contiene
| | |
|---|---|
| **Rutas** (`rutas/`) | 34 rutas recursivas: por dónde empezar, qué capítulo leer, cómo comprobar sin ayuda que lo dominas y qué viene después. Desde cero (álgebra y Python intercalados) hasta sistemas operativos y paginación |
| **Base científica** (`roadmap/`) | 7 ramas, 55 áreas, 290 unidades, ~1.800 temas, con correspondencias a CS2023, SWEBOK v4, CE2016 y otros marcos; prerrequisitos de tipo *requiere / recomienda / completa* |
| **Biblioteca** (`biblioteca/`) | 149 fuentes con metadatos verificados (Crossref, Open Library, arXiv) y qué consultó realmente la IA de cada una |
| **Mapas** (`mapas/`) | Mapas deterministas en blanco y negro (SVG y JSON Canvas), uno por rama, área y ruta |
| **Método** (`metodo/`) | Guía de uso, metodología de aprendizaje con IA basada en evidencia, prácticas de científicos e ingenieros |

## Tu vault personal (recomendado)
```
pip install pyyaml
python3 herramientas/sincronizar.py        # crea mi-master-roadmap/ (ignorado por git) a partir de computing-atlas/es
```
Estudia en `mi-master-roadmap/`. Cuando el repositorio se actualice, vuelve a ejecutar `sincronizar.py`: lleva las mejoras **sin tocar tu
trabajo** (tu `estado`, tus notas y tu texto fuera de los bloques generados).

## Regenerar y comprobar
```
python3 herramientas/curriculo/construir_vault.py        # nodos y rutas desde investigacion/datos/
python3 computing-atlas/es/sistema/motor/roadmap.py      # mapas
python3 computing-atlas/es/sistema/motor/validar.py      # validación y recorridos simulados
python3 -m unittest discover -s tests -t .               # pruebas
```

## Cómo se hizo
Investigación, decisiones y limitaciones: `investigacion/registro-investigacion.md`, `docs/adr/`, `computing-atlas/es/sistema/`. La misma
estructura, generalizada para cualquier tema, está en el proyecto hermano **Study Atlas**.

## Licencias
Código: **MIT** ([`LICENSE`](LICENSE)). Contenido propio: **CC BY-NC-SA 4.0** ([`LICENSE-CONTENT.txt`](LICENSE-CONTENT.txt)). El material de
terceros (CS2023, SWEBOK, CE2016, OpenStax y otros) conserva sus condiciones: [`THIRD-PARTY-NOTICES.md`](THIRD-PARTY-NOTICES.md) ·
[`LICENSING.md`](LICENSING.md).
