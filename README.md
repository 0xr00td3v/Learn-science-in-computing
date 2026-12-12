# Learn science in computing — Computing Atlas (español)

Sistema de rutas para aprender ciencias de la computación **como un científico**, desde las matemáticas elementales hasta la lectura de
investigación, en Obsidian. No son apuntes que te explican las cosas: son **rutas, mapas, preguntas, objetivos, capítulos concretos de
fuentes reales y espacio para tu propio trabajo**.

*English version: rama / branch [`en`](../../tree/en).*

## Cómo empezar
1. Clona el repositorio (`git clone -b es https://github.com/0xr00td3v/Learn-science-in-computing.git`) y abre la carpeta en Obsidian como vault.
2. Empieza por **`Inicio.md`** → *Ruta - Empezar aquí*.
3. En Obsidian, activa los plugins principales **Plantillas** (carpeta `plantillas`), **Bases** (Obsidian ≥ 1.9) y **Canvas**.

## Qué contiene
| Carpeta | |
|---|---|
| `rutas/` | 34 rutas recursivas: por dónde empezar, qué capítulo leer, cómo comprobar sin ayuda que lo dominas y qué viene después. Desde cero (álgebra y Python intercalados) hasta sistemas operativos y paginación |
| `roadmap/` | Base científica: 7 ramas, 55 áreas, 290 unidades y unos 1.800 temas, con correspondencias a CS2023, SWEBOK v4, CE2016 y otros marcos |
| `biblioteca/` | 149 fuentes con metadatos verificados y qué consultó realmente la IA de cada una |
| `mapas/` | Mapas en blanco y negro (SVG y JSON Canvas) |
| `metodo/` | Guía de uso, metodología de aprendizaje con IA basada en evidencia y prácticas de científicos e ingenieros |
| `plantillas/` · `trabajo/` | Plantillas de notas y tu espacio de trabajo |
| `sistema/` | Motor de mapas, validador, informes, trazabilidad y avisos legales |

Mapas y validación (Python 3.10+, sin dependencias): `python3 sistema/motor/roadmap.py` · `python3 sistema/motor/validar.py`.

## Licencias
Código **MIT** y contenido propio **CC BY-NC-SA 4.0**. El material de terceros (CS2023, SWEBOK, CE2016, OpenStax y otros) conserva sus
condiciones. Detalle en [`sistema/legal/`](sistema/legal/LICENSING.md).
