# ADR 0012: Arquitectura del vault Master Roadmap
Estado: aceptado (2026-12-11). Evidencia: `investigacion/registro-investigacion.md`.

## Problema
Representar desde las grandes ramas de la ciencia y la ingeniería hasta conceptos concretos, con procedencia rastreable, de forma que
el usuario pueda recorrerlo, investigar y registrar su propio trabajo durante años. Sin dependencia de plugins ni de proveedores, sin
miles de documentos generados y sin que la IA sustituya su razonamiento.

## Decisiones y fundamentos

| # | Decisión | Fundamento | Tipo |
|---|---|---|---|
| 1 | **Árbol canónico de carpetas** (rama → área → unidad) donde cada nodo tiene **un único padre**. Las pertenencias múltiples son **relaciones** (`relacionados`, `prerrequisitos`), nunca copias | SKOS separa relaciones jerárquicas (broader/narrower) y asociativas (related); PhySH muestra que un concepto pertenece a varias facetas; la duplicación rompe la referencia canónica | síntesis |
| 2 | **Taxonomía propia por convergencia**: cada área declara sus correspondencias con CS2023, SWEBOK v4, CE2016, CSEC2017, ACM CCS 2012, MSC2020, FORD, OSSU, TYCS, MIT y ETH. Cada correspondencia indica su nivel de lectura (P leída en la fuente primaria, S resúmenes, F metadatos, ? pendiente); el número de marcos no se usa como medida de calidad (corregido tras revisión, 2026-12-11) | Requisito del usuario de no copiar un único currículo; los marcos convergen en el núcleo (registro, ronda 2) | decisión + síntesis |
| 3 | **Raíz**: las grandes ramas siguen los campos de la OCDE (FORD, Manual de Frascati 2015). La v1 desarrolla en profundidad las ramas que sustentan la computación; las demás aparecen como contexto sin subárbol | FORD es la clasificación de referencia internacional para I+D (usada por Finlandia, Canadá, UNESCO-UIS) | fuente (S) + decisión de alcance |
| 4 | **Granularidad**: archivo por rama, área y unidad (~350 notas). Los **temas** son hojas dentro de la nota de la unidad, con el texto original en inglés y su código de fuente, enlazables por bloque (`[[unidad#^id]]`). Un tema se convierte en nota propia solo cuando el usuario lo estudia (plantilla) | Evitar miles de documentos artificiales (directiva); Obsidian permite enlazar a bloques (ayuda oficial) | decisión |
| 5 | **Nodos que invitan a investigar**: objetivos de comprensión **literales** de la fuente cuando existen (802 de CS2023), temas, correspondencias, prerrequisitos con su base, fuentes de la biblioteca y un espacio "Mi trabajo". Las preguntas de investigación propuestas por la IA se marcan como *propuesta*; nunca hay respuestas | Directiva §12; el riesgo de descarga cognitiva (Risko y Gilbert 2016; Bastani et al. 2025; Shen y Tamkin 2026) | síntesis |
| 6 | **Metadatos mínimos** en el frontmatter: `id` (estable), `tipo`, `titulo`, `orden`, `prerrequisitos`, `relacionados`, `correspondencias`, `procedencia`, `estado` (del usuario). Todo lo demás vive en el cuerpo | Propiedades tipadas de Obsidian; evitar propiedades inútiles (directiva §12) | decisión |
| 7 | **Procedencia en 5 niveles** (`fuente`, `sintesis`, `inferencia`, `decision`, `hipotesis`) en nodos, aristas y decisiones | Directiva §14 | requisito |
| 8 | **Separación generado / personal**: el generador solo escribe archivos con cabecera `generado` y bloques entre `%% gen:inicio %%` y `%% gen:fin %%`; nunca toca `trabajo/` ni los diagramas personales. Las notas de nodo, una vez creadas, son del usuario | Directiva §15 ("evitar modificar mis diagramas personales") | decisión |
| 9 | **Diagramas deterministas**: motor Python único (sin dependencias) con disposición de árbol en tiempo lineal (Buchheim, Jünger y Leipert 2002, mejora de Walker 1990 y Reingold-Tilford 1981). Salidas: **SVG monocromo** (mapa maestro hasta unidades y mapa completo con temas), **JSON Canvas** por área (formato abierto nativo de Obsidian), y un índice Markdown en esquema. Los prerrequisitos van en una **vista aparte** para no cruzar aristas sobre el árbol | Purchase 1997: los cruces son la estética que más dañan la comprensión; JSON Canvas 1.0; Graphviz y D2 no están instalados y no hay benchmark neutral que los haga necesarios | síntesis + decisión |
| 10 | `_mapa.py` de 3 líneas **solo en carpetas de rama y área** (unas 50), no en cada unidad | Una unidad es una hoja: su mapa sería trivial; evita cientos de scripts idénticos | decisión |
| 11 | **Biblioteca**: una nota por fuente con estados separados: *metadatos verificados por API* (Crossref, OpenAlex, Open Library), *acceso* (abierto / restringido / desconocido) y *lectura* (solo la escribe el usuario). Exportación CSL-JSON para Zotero y Pandoc | CSL-JSON es el formato de intercambio de Zotero/citeproc; no inventar DOI/ISBN (directiva §13) | fuente + decisión |
| 12 | **Actualidad** sin servicios recurrentes: lista OPML de fuentes clasificadas por tipo (noticia, preprint, revisado, estándar, lanzamiento) y un script manual que vuelca titulares a una bandeja sugiriendo el área relacionada | Directiva §18 (sin procesos recurrentes sin autorización) | decisión |
| 13 | **Vault en carpeta propia**, separado del orquestador (hoy `plantilla-master-roadmap/` y `mi-master-roadmap/`, ADR 0013) | El usuario abre solo esa carpeta en Obsidian | decisión |

## Alternativas descartadas
- **PARA / Zettelkasten / MOC como columna vertebral**: no se encontró evidencia controlada de que mejoren el aprendizaje; se toman solo piezas útiles (notas propias atómicas en `trabajo/`, mapas generados).
- **Un único currículo** (copiar CS2023 o roadmap.sh): prohibido por la directiva y deja fuera matemáticas continuas, física, electrónica e investigación.
- **Grafo plano sin árbol**: dificulta la navegación por niveles y la existencia de submapas independientes.
- **Mermaid para el mapa maestro**: no escala a cientos de nodos con buena disposición; se mantiene para diagramas personales pequeños.
- **Base de datos o servidor**: innecesario; los archivos Markdown y JSON son portables y propiedad del usuario.

## Consecuencias
Renombrar o mover un archivo no rompe nada: el motor usa `id`, Obsidian actualiza los enlaces y el constructor adopta la nueva ruta sin duplicarla ni sobrescribir el frontmatter del usuario (corregido tras revisión del asesor el 2026-12-11). La taxonomía se puede ampliar añadiendo carpetas y notas a mano: el motor las incorpora. Lo que no tenga fuente queda marcado y puede revisarse.
