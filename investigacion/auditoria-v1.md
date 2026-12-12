# Auditoría crítica de la v1 frente a la directiva maestra

Fecha: 2026-12-11. Compara la v1 (commit `f72e20d`) con la *Directiva de investigación, diseño y construcción* (§1-23) y con su directiva
complementaria. Estados: **cumplido** · **parcial** · **pendiente**. La columna "v2" indica qué se hace en esta iteración. Las conclusiones
sobre la calidad son juicio propio (`inferencia`), apoyado en las rutas de evidencia indicadas.

## 1. Requisito por requisito

| § | Requisito | Estado v1 | Evidencia | Problema detectado | v2 |
|---|---|---|---|---|---|
| 1 | Infraestructura para adquirir conocimiento, no enciclopedia | cumplido | nodos sin artículos; `metodo/` | — | se mantiene |
| 2 | Detener la producción masiva, preservar, documentar | cumplido | ADR 0011, `state/STOP`, `legado/` | — | — |
| 3 | Megainvestigación extensa, recursiva, multilingüe | **parcial** | `registro-investigacion.md` (2 rondas) | La mayoría de hallazgos son de nivel S (resúmenes y búsquedas); pocas fuentes leídas completas; sin búsquedas en otros idiomas; no se siguieron referencias de forma sistemática | ronda 3 centrada en vacíos, con lectura de índices y resúmenes originales |
| 4 | Explorar semillas y más allá | parcial | registro §A-H | roadmap.sh, dblp, Semantic Scholar, USENIX, kernel.org, RFC solo se mencionan o se usan como feed | roadmaps profesionales y fuentes primarias de historia |
| 5 | Investigar organización del conocimiento antes de diseñar | cumplido | ADR 0012, registro §B | — | se añade la distinción taxonomía/ruta |
| 6 | Recorrido desde lo **más elemental** hasta investigación | **pendiente** | — | El árbol empieza en lógica y cálculo universitario. No hay aritmética, álgebra escolar, funciones ni trigonometría. Cálculo y álgebra lineal aparecen en la capa 0 sin base previa | área de matemáticas elementales y ruta "desde cero" |
| 6 | Contrastar roadmaps profesionales con currículos | **pendiente** | una entrada de roadmap.sh en la biblioteca | No hay roles profesionales ni contraste | especializaciones con contraste roadmap profesional / currículo |
| 6 | Fundamentos permanentes frente a herramientas temporales | parcial | Non-core de CS2023 | No se distingue de forma explícita | marcado en las especializaciones |
| 7 | Evolución histórica: problemas originales, publicaciones, personas | **parcial (débil)** | área Historia (4 unidades propias) | Ningún artículo fundacional verificado; la línea temporal se delega en el CHM | línea temporal con artículos originales verificados, planteada como preguntas |
| 7 | Actualidad verificada a dic. 2026 y perspectivas 2027 separadas | parcial | `actualidad/fuentes.opml`, bandeja | No hay un estado del arte por área ni separación de perspectivas 2027 | sin cambios de fondo (ver §5 de este informe) |
| 8 | Investigación profunda sobre aprendizaje (modelos mentales, escritura, diagramas, transferencia, pensamiento matemático y sistémico, autonomía a largo plazo) | **parcial** | registro §D | Cubiertas recuperación, espaciado, aprendizaje activo, carga cognitiva, fracaso productivo. Faltan: escritura para aprender, dibujo para aprender, ICAP, inversión de la pericia, transferencia, autorregulación, pensamiento científico, resolución de problemas matemáticos, depuración | ronda 3 con metaanálisis verificados |
| 9 | Aprendizaje con IA | cumplido (con matiz) | metodología, registro §E | Base razonable pero pocos estudios de 2025-26 y ninguno sobre escritura o pensamiento crítico con IA verificado por DOI | ampliar con estudios verificados |
| 10 | Prácticas de científicos e ingenieros, clasificadas por tipo de evidencia | **pendiente** | registro §F marca Dijkstra, Knuth, Pólya como "?" | Solo Hamming y Luhmann | documento de prácticas con fuentes originales y tipo de evidencia |
| 11 | Árbol rama → concepto, cada rama como roadmap | cumplido | `roadmap/`, submapas | — | — |
| 11 | Diferenciar clasificación, prerrequisitos, **secuencias recomendadas**, relaciones, **especializaciones**, **aplicaciones**, líneas de investigación | **parcial** | prerrequisitos entre áreas, ver también, arXiv | Las "capas" son una consecuencia de los prerrequisitos, no una secuencia recomendada; no hay secuencias dentro de un área; especializaciones y aplicaciones no existen como dimensión | rutas (ADR 0014) y especializaciones |
| 12 | Nodos que invitan a investigar; relación con experimentos y proyectos | parcial | fichas de unidad | Experimentos y proyectos quedan como espacio vacío; ninguna práctica concreta procedente de cursos reales | prácticas de fuentes reales (enunciados públicos, sin soluciones) |
| 13 | Biblioteca: identificar, localizar, verificar, citar; copia local cuando sea legal | parcial | 105 fichas verificadas | Solo metadatos: ningún capítulo o sección relacionado con unidades; la decisión sobre copias locales no está documentada por licencia | índices descargados y capítulos por unidad; política de copias |
| 14 | Trazabilidad en 5 niveles, contradicciones visibles | cumplido (con errores) | `Trazabilidad.md` | Inconsistencias: registro §D seguía con "1,95" (Freeman); ADR 0012 decisión 2 conservaba "≥2 marcos ⇒ justificada"; ADR 0012 decisión 13 apuntaba a `master-roadmap/`; rutas `tools/` antiguas | corregidas en esta auditoría |
| 15 | Generador determinista, `_mapa.py` por carpeta, detección de obsoletos | cumplido | pruebas `test_master_roadmap` | — | ampliar solo si las rutas lo necesitan |
| 16 | Estética monocroma, mapa completo y vistas parciales | cumplido | `mapas/` | Sin comprobación visual en Obsidian | — |
| 17 | Plantillas cortas para fuentes, hipótesis, citas, descubrimientos, conclusiones | parcial | 12 plantillas | No hay plantilla de hipótesis/cita/conclusión (se reparten en otras); no se trata la combinación con notas en papel | plantilla de repaso y guía de notas en papel |
| 18 | Actualidad relacionada con fundamentos | parcial | bandeja sugiere área | La bandeja no indica qué saber previo hace falta | la nota de noticia enlaza la ruta o el área |
| 19 | Arquitectura portable, simple | cumplido | ADR 0012, 0013 | — | — |
| 21 | **Evaluar desde la perspectiva de alguien que empieza de cero** | **pendiente** | — | No se hizo en la v1 | recorrido de principiante (§2) |
| 22 | Entregables | cumplido en su mayoría | `sistema/` | "Directorio de libros y documentos" = biblioteca sin capítulos | — |
| — | Revisión legal antes de publicar | parcial | Limitaciones §4 | Sin lectura de los términos de cada marco | `docs/legal.md` |

## 2. Recorrido de principiante (prueba hecha sobre la v1)

Simulación: una persona que sabe aritmética escolar abre `Inicio.md` y sigue "Por dónde empezar".

1. **Capa 0** le ofrece 11 áreas a la vez, entre ellas *Álgebra lineal* y *Cálculo y análisis* a nivel universitario (SWEBOK 17.12, CS2023
   MSF-Linear). No hay nada que diga qué álgebra, funciones o trigonometría necesita antes. **Bloqueo real** para quien empieza de cero.
2. *Fundamentos de programación* está en la **capa 2**, detrás de *Matemáticas discretas*, por el requisito matemático literal de CS2023 SDF.
   Ese requisito es del área completa; OSSU, TYCS, MIT 6.100A y ETH empiezan a programar en el primer semestre. La nota de matiz existe,
   pero la secuencia dibujada empuja en la dirección contraria. **Las capas no son una ruta.**
3. Dentro de un área, las unidades no tienen orden recomendado más allá del número de la fuente.
4. Tras elegir una unidad, las fuentes llegan como libro entero ("OSTEP", "CS:APP"): no sabe qué capítulo leer.
5. No hay forma de responder "quiero dedicarme a sistemas / datos / seguridad: ¿qué recorrido?".

**Conclusión (inferencia):** la v1 es una buena **taxonomía** con prerrequisitos, pero no ofrece **rutas**. Faltan la base elemental,
secuencias explícitas con su procedencia y el enlace fuente → capítulo.

## 3. Inconsistencias corregidas durante la auditoría
- `registro-investigacion.md` §D: Freeman 2014 corregido a "1,5 veces más probable suspender (OR 1,95)".
- ADR 0012 decisión 2: el criterio "≥2 marcos ⇒ justificada" se sustituye por los niveles de lectura P/S/F/? (ya aplicados en el constructor).
- ADR 0012 decisión 13: la carpeta pasó a `plantilla-master-roadmap/` y `mi-master-roadmap/` (ADR 0013).
- Rutas `tools/` → `herramientas/` en el registro y en `candidatas.yaml`.
- Registro §H: los feeds de actualidad sí se verificaron (28, en `fuentes.opml`).

## 4. Profundidad real de la investigación v1
Dos rondas. Fuentes primarias extraídas de forma determinista: CS2023, SWEBOK v4, CE2016 (nivel P). El resto de hallazgos (aprendizaje,
IA, historia, prácticas) son de nivel S: resúmenes de las propias publicaciones o búsquedas. No debe describirse como más que eso.

## 5. Fuera del alcance de la v2 (registrado como pendiente)
- Estado del arte verificado por área a diciembre de 2026 y perspectivas 2027: requiere lectura de revisiones recientes por área; se deja el
  mecanismo (arXiv por área, bandeja) y la plantilla.
- Currículos de Asia y América Latina, PDF de MSC2020 y FORD.
- Ramas FORD fuera de la computación (química, biología...).

## 6. Estado tras la v2 (2026-12-11)
| Requisito pendiente o parcial en la v1 | Qué hizo la v2 | Estado |
|---|---|---|
| §6 Fundamentos elementales | Área *Matemáticas elementales* (10 unidades con secciones literales de OpenStax) y ruta *Fundamentos desde cero* que intercala álgebra y programación | cumplido (matemáticas); física elemental solo como lecturas |
| §6 Roadmaps profesionales | Ruta *Especializaciones* en esqueleto; contraste con roadmap.sh no realizado en detalle | parcial |
| §7 Historia | 22 artículos fundacionales verificados y enlazados a unidades; línea temporal con preguntas pendiente | parcial |
| §8 Aprendizaje | 13 estudios nuevos con resumen leído; metodología ampliada (nivel, generación, libreta) | cumplido en lo esencial |
| §10 Prácticas de científicos | `metodo/Prácticas de científicos e ingenieros.md` con tipo de evidencia | parcial (pocas personas, casi todo metadatos) |
| §11 Secuencias, especializaciones | Rutas recursivas (34), tipos de prerrequisito | cumplido (secuencias); especializaciones en esqueleto |
| §12 Experimentos y proyectos | Criterios de dominio con experimentos concretos en las rutas | parcial |
| §13 Capítulos por unidad | `capitulos.yaml` (32 nodos) y `consulta_ia` en 149 fichas | parcial (solo libros con índice descargable) |
| §21 Perspectiva del principiante | Recorridos simulados (3 perfiles) en el validador y lectura propia de las rutas | cumplido |
| Revisión legal | `docs/legal.md` | cumplido (sin decisión de publicar) |
