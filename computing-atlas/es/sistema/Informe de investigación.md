---
tipo: informe
---

# Informe de investigación multidisciplinar (v1 y v2, 2026-12-11)

Registro detallado y estado de cada fuente: `investigacion/registro-investigacion.md` (repositorio). Las fichas verificadas están en `biblioteca/`.

## 1. Método
1. **Recuperación del trabajo previo:** tres especificaciones de NotebookLM, el informe CS2023, una consolidación crítica anterior, once ADR y un inventario de 172 conceptos.
2. **Dos rondas de búsqueda** (buscador web), siguiendo referencias y priorizando la **fuente primaria descargada y comprobada** frente a resúmenes.
3. **Extracción determinista** de los marcos que lo permitían:
   - CS2023: HTML completo, con hash;
   - SWEBOK v4: índice oficial;
   - CE2016: páginas oficiales.
4. **Verificación bibliográfica por API:** Crossref, Open Library, arXiv o descarga de la página. 105 fuentes incluidas y 0 rechazadas tras corregir los identificadores en la v1 (149 en la v2).
5. **Criterio de saturación:** se dio por terminada la investigación de taxonomía cuando los marcos convergían y las búsquedas nuevas solo añadían matices. No se afirma haber investigado todo.

Niveles de evidencia usados: **P** fuente primaria leída; **S** confirmada por resúmenes que citan la primaria; **?** pendiente.

## 2. Hallazgos por eje

### 2.1 Organización del conocimiento
- **Árbol más relaciones.** SKOS separa las relaciones jerárquicas de las asociativas (S), y PhySH clasifica la física por facetas con pertenencia múltiple (P). De ahí el modelo del vault: un árbol con un único padre por nodo para navegar, y relaciones para todo lo demás.
- **Sin evidencia sobre PKM.** No se encontró evidencia controlada de que Zettelkasten, PARA o PKM mejoren el aprendizaje frente a otras técnicas. Solo hay casos, entre ellos el archivo de Luhmann (S). Se toman piezas útiles sin adoptarlos como columna vertebral.
- **Lo que permite Obsidian.** Su ayuda oficial (P) confirma enlaces a encabezados y a bloques, propiedades con tipos, embebidos y actualización de enlaces al renombrar. Bases (núcleo desde la 1.9, 2025) ofrece vistas de tabla sobre las propiedades. JSON Canvas 1.0 es un formato abierto (P).

### 2.2 Currículo
- **CS2023 (P).** 17 áreas, 152 unidades, 1.211 temas, 802 resultados de aprendizaje literales y 512 relaciones "See also". Fija requisitos matemáticos por área, hasta el punto de que Arquitectura y Gráficos exigen cálculo.
- **SWEBOK v4 (P).** 18 áreas. Ingeniería de Software, Operaciones y Seguridad son nuevas en v4. Sus capítulos 16 a 18 cubren fundamentos de computación, de matemáticas y de ingeniería.
- **CE2016 (P, nivel de área).** 12 áreas y 135 unidades, de las que solo 3 están publicadas en línea. Es la fuente principal de circuitos, diseño digital, señales y embebidos.
- **CSEC2017 (S).** 8 áreas de seguridad.
- **ACM CCS 2012 (S).** 14 jerarquías distribuidas en SKOS.
- **MSC2020 (S).** Fija la clase 68 para ciencias de la computación.
- **FORD de la OCDE, Manual de Frascati 2015 (S).** Ofrece la raíz de "grandes ramas".
- **Currículos de universidades y autodidactas (S).** OSSU, TYCS, MIT 6-3 y ETH convergen en el núcleo: programación, matemáticas discretas, algoritmos, arquitectura, sistemas operativos, redes, bases de datos, lenguajes y sistemas distribuidos. ETH y MIT incluyen álgebra lineal desde el primer año.
- **roadmap.sh frente a currículo.** Es un mapa comunitario de habilidades profesionales, útil para contrastar, pero sin la base matemática ni la física. No es un currículo científico.

### 2.3 Aprendizaje
- **Técnicas de estudio [F].** La recuperación y la práctica distribuida tienen utilidad alta. Releer y subrayar, baja (Dunlosky et al. 2013).
- **Aprendizaje activo [F].** Mejora los exámenes en +0,47 DE y suspender es 1,5 veces más probable con clase magistral (Freeman et al. 2014; cifras comprobadas en el resumen).
- **Contradicciones vigentes.**
  - Guía y carga cognitiva (Kirschner, Sweller y Clark 2006) frente a fracaso productivo (Sinha y Kapur 2021).
  - Práctica deliberada como factor decisivo (Ericsson 1993) frente a su peso modesto y variable según el dominio (Macnamara et al. 2014).
  - El "2 sigma" de la tutoría (Bloom 1984) frente a d ≈ 0,79 (VanLehn 2011).

### 2.4 Aprendizaje con IA
- **IA sin salvaguardas (Bastani et al. 2025) [F].** Durante la práctica, +48 % con la versión base y +127 % con el tutor con salvaguardas. Al retirar el acceso, −17 % con la versión base. Las salvaguardas mitigan ese daño.
- **Tutor de IA bien diseñado (Kestin et al. 2025) [F].** Logra más aprendizaje en menos tiempo que una clase activa.
- **IA y adquisición de habilidades (Shen y Tamkin 2026) [F].** La IA perjudica la comprensión conceptual, la lectura de código y la depuración. Ciertos patrones de uso con implicación cognitiva preservan el aprendizaje. No cito porcentajes porque los resúmenes de terceros no coincidían entre sí.
- **Novatos (Prather et al. 2024) [F].** La IA amplía la brecha: acelera a quien tiene buena metacognición y desorienta a quien no.
- **Descarga cognitiva [F/S].** Definida por Risko y Gilbert (2016). El estudio de EEG de Kosmyna et al. (2025) es preliminar.

### 2.5 Prácticas de científicos e ingenieros (S)
- **Hamming, "You and Your Research" (1986).** Elegir problemas importantes y trabajar con la puerta abierta. Es testimonio personal, no evidencia experimental.
- **Pólya (1945).** Heurísticas de resolución de problemas.
- **Knuth.** Programación literaria (1984).
- **Archivo EWD de Dijkstra.** Manuscritos originales disponibles en línea.
- **Luhmann.** Fichero con unas 90.000 fichas.

Se usan como inspiración para las plantillas, no como métodos de eficacia probada.

### 2.6 Visualización
- **Disposición de árboles.** Reingold y Tilford (1981) y Walker (1990), corregido a tiempo lineal por Buchheim et al. (2002).
- **Legibilidad.** Purchase (1997): los cruces de aristas son la estética que más daña la comprensión.
- **Grafos por capas.** Sugiyama, Tagawa y Toda (1981).
- **Herramientas.** No hay un benchmark neutral entre Graphviz, D2 y Mermaid para grafos grandes. Del catálogo awesome-repositories (88 repositorios) se leyeron 2 páginas: casi todo son herramientas de interfaz gráfica o librerías JavaScript, y ninguna menciona Obsidian.

### 2.7 Historia y actualidad
- **Artículos fundacionales verificados por DOI.** Turing 1936-37, Shannon 1948 y 1949, von Neumann 1945 (republicado en 1993), Dijkstra 1968, Hoare 1969, Codd 1970, Lamport 1978, Thompson 1984 y Vaswani 2017.
- **Fuentes de actualidad.** 28 feeds verificados (estándares, preprints, lanzamientos y noticias). CACM bloquea la descarga automática.

## 3. Contradicciones y correcciones a los documentos previos
- **Códigos de CS2023 en el Informe de NotebookLM.** Mezcla códigos de CS2013 (IAS, IS, PBD) y omite MSF y AI como áreas (P).
- **Porcentajes de cobertura del Informe.** No tienen método; se descartan.
- **Cifras de BrowseComp en v2.** Son correctas en lo esencial salvo el 29,2 % de humanos, que no se ha verificado (S).
- **Raft en v2.** Dice que la consistencia eventual "satisface" la linealizabilidad de Raft, lo cual es un error conceptual.
- **Freeman 2014 en resúmenes de terceros.** Citaban 1,95 donde el artículo dice "1,5 veces más probable suspender": el 1,95 es la razón de probabilidades. Se corrige en la metodología.

## 4. Vacíos y trabajo futuro
- **Unidades propias sin marco literal.** CE2016 solo publica 3 de sus 135 unidades, así que las de física, electrónica, señales y embebidos son síntesis propia, igual que las de cálculo, numérico, historia y aprendizaje, y están marcadas.
- **Fuentes que bloquean la descarga.** MSC2020 y ACM CCS lo hacen, y el PDF de FORD no se pudo extraer.
- **Currículos por contrastar.** Asia, América Latina y Europa (más allá de ETH y TUM), así como los Grados españoles (Libro Blanco de ANECA).
- **Historia por profundizar.** Falta una línea temporal propia con fuentes primarias por época.
- **Evidencia sobre repetición espaciada.** No hay datos sobre su eficacia con código frente a hechos, un vacío que ya señalaba v1.

## 5. Ronda 3 (v2): vacíos detectados al usar la v1
*Detalle con DOI y nivel de consulta en `investigacion/registro-investigacion.md` del repositorio. Nivel de consulta de la IA: **completo**,
**índice**, **resumen** o **metadatos** (también en cada ficha de la biblioteca, campo `consulta_ia`).*

- **Taxonomía frente a ruta.** La auditoría de la v1 (`investigacion/auditoria-v1.md`) mostró que las capas de prerrequisitos no son una ruta:
  ponían programación detrás de matemáticas discretas por un requisito de CS2023 para el **área completa**. La v2 separa la base científica
  de las [[Rutas]] y distingue *requiere*, *recomienda* y *completa* (ADR 0014).
- **Fundamentos elementales.** OpenStax publica sus libros con CC BY-NC-SA 4.0 y un índice estructurado legible por máquina: es la base del
  área [[Matemáticas elementales]] (índice).
- **Lecturas por capítulo.** Índices descargados de OSTEP, Think Python 3e, Erickson, Crafting Interpreters, Pro Git, Missing Semester y
  OpenStax; 33 nodos con capítulos concretos (índice; los capítulos no se han leído).
- **Aprendizaje (resumen leído):** escribir para aprender tiene efecto pequeño ([[bangert-drowns-2004]]); dibujar supera a leer o resumir,
  con resultados mixtos frente a otras estrategias ([[fiorella-zhang-2018]]); autoexplicación g = 0,55 ([[bisra-2018]]); ICAP
  ([[chi-wylie-2014]]); inversión de la pericia ([[kalyuga-2003]]); transferencia en 9 dimensiones ([[barnett-ceci-2002]]); práctica mezclada
  ([[rohrer-taylor-2007]]); máquinas nocionales ([[sorva-2013]]); depuración ([[mccauley-2008]]); diseño en ingeniería ([[dym-2005]]).
- **IA (resumen leído):** «pereza metacognitiva» ([[fan-2024]]); dependencia en lugar de aprendizaje ([[darvishi-2024]]); confianza en la IA y
  pensamiento crítico, correlacional ([[lee-2025]]); novatos con generador de código sin peor modificación manual ([[kazemitabaar-2023]]);
  asistente sin soluciones ([[kazemitabaar-2024]]). **Contradicción visible:** [[kazemitabaar-2023]] no encuentra daño en novatos jóvenes,
  mientras [[bastani-2025]] y [[shen-tamkin-2026]] sí lo encuentran; difieren la población, la tarea y la medida, así que no se resuelve aquí.
- **Historia:** 22 artículos fundacionales con metadatos verificados (no leídos), enlazados a sus unidades.
- **Legal:** términos de CS2023 y SWEBOK leídos (ver `docs/legal.md` del repositorio); existe SWEBOK v4.0a (25-09-2025) y el índice
  extraído es de la v4.0.

### Vacíos tras la ronda 3
- Especializaciones y roadmaps profesionales: solo esqueleto; falta el contraste detallado con roadmap.sh.
- Áreas en esqueleto (12): telecomunicaciones, control, robótica, computación científica y cuántica, ciencia de datos, bioinformática,
  ingeniería de sistemas, filosofía de la ciencia, química, biología y ciencias cognitivas.
- Prácticas documentadas de ingenieros menos conocidos; estado del arte por área a diciembre de 2026.
- Investigación externa complementaria (Claude Duet): pendiente de recibir e incorporar.
