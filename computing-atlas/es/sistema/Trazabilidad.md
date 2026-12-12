---
tipo: informe
---

# Trazabilidad

Matriz entre **decisiones, componentes, nodos y fuentes**, con la procedencia en cinco niveles:
`fuente` (respaldado directamente), `sintesis` (varias fuentes), `inferencia` (razonamiento propio a partir de fuentes), `decision`
(criterio de diseño), `hipotesis` (pendiente de validar). Las tablas B, C y D se regeneran desde el frontmatter real con `sistema/motor/validar.py`.

## A. Decisiones de arquitectura → fundamento
| Decisión | Fundamento (fuente en `biblioteca/` o registro) | Procedencia |
|---|---|---|
| Árbol de un solo padre + relaciones asociativas | [[skos]] (broader/narrower frente a related); PhySH (facetas) en el registro | sintesis |
| Áreas propias por convergencia de marcos | [[cs2023]], [[swebok4]], [[ce2016]], [[csec2017]], [[ossu-cs]], [[tycs]]; ACM CCS, MSC2020, MIT y ETH en el registro | sintesis |
| Raíz en campos FORD (OCDE) | [[frascati2015]] (etiquetas de 2.º nivel por verificar en el texto) | fuente (parcial) + decision de alcance |
| Temas como hojas dentro de la unidad, no archivos | Directiva del usuario (evitar miles de documentos); enlaces a bloques de Obsidian | decision |
| Objetivos de comprensión literales, sin respuestas | [[cs2023]] (802 resultados de aprendizaje); riesgo de descarga cognitiva: [[risko-gilbert-2016]], [[bastani-2025]], [[shen-tamkin-2026]] | sintesis |
| Disposición de árboles por contornos | [[reingold-tilford-1981]], [[buchheim-2002]] | fuente |
| Prerrequisitos en vista aparte, por capas | [[purchase-1997]] (los cruces dañan la comprensión), [[sugiyama-1981]] | sintesis |
| Mapas en SVG monocromo y JSON Canvas | [[jsoncanvas]]; requisito del usuario (blanco y negro) | decision |
| Biblioteca con metadatos verificados por API, separada de la lectura | Crossref, Open Library, arXiv (servicio de metadatos); requisito del usuario de no inventar referencias | decision |
| Metodología: intento propio, IA como tutor, evaluación sin ayuda | [[dunlosky-2013]], [[freeman-2014]], [[bastani-2025]], [[kestin-2025]], [[shen-tamkin-2026]], [[prather-2024]] | sintesis |
| Actualidad por tipo de evidencia, ejecución manual | Directiva del usuario (sin procesos recurrentes no autorizados) | decision |
| Sin PARA/Zettelkasten como columna vertebral | Ausencia de evidencia controlada sobre su eficacia (registro de investigación, sección B) | inferencia |
| **v2:** base científica y rutas como estructuras separadas, rutas por referencia | Auditoría de la v1 (`investigacion/auditoria-v1.md`); [[skos]]; ADR 0014 | sintesis + decision |
| **v2:** divulgación progresiva (≤ 9 pasos por nivel, mapa de dos niveles) | Carga cognitiva: [[sweller-1988]], [[kalyuga-2003]]; el límite de 9 es criterio propio | sintesis + decision |
| **v2:** tipos de prerrequisito (requiere / recomienda / completa) | Requisitos matemáticos de [[cs2023]] (para el área completa); [[ossu-cs]] y [[tycs]] programan desde el inicio | decision (el tipo de cada arista) |
| **v2:** matemáticas elementales desde OpenStax | [[openstax-prealgebra2e]], [[openstax-elemalgebra2e]], [[openstax-precalc2e]] (índice y licencia CC BY-NC-SA leídos) | fuente (temas) + sintesis (unidades) |
| **v2:** orden de las rutas de sistemas operativos | Índice de [[ostep]] | fuente |
| **v2:** orden de las rutas de programación y algoritmos | Índices de [[thinkpython3]] y [[erickson-algorithms]]; [[sorva-2013]], [[mccauley-2008]] | fuente + sintesis |
| **v2:** metodología adaptada al nivel y centrada en generar | [[kalyuga-2003]], [[bisra-2018]], [[chi-wylie-2014]], [[fiorella-zhang-2018]], [[bangert-drowns-2004]] | sintesis |
| **v2:** IA como tutor, evaluación sin ayuda (refuerzo) | [[fan-2024]], [[darvishi-2024]], [[lee-2025]], [[kazemitabaar-2024]] | sintesis |
| **v2:** nivel de consulta de la IA por fuente (`consulta_ia`) | Directiva del usuario §7 | requisito |

## E. Componentes → origen
| Componente | Ubicación | Origen |
|---|---|---|
| Datos curriculares literales | `investigacion/datos/cs2023.json`, `swebok4.json`, `ce2016.json` (repositorio) | fuente, extraídos por script con hash |
| Taxonomía propia | `investigacion/datos/taxonomia.yaml` (repositorio) | sintesis + decision |
| Constructor de nodos | `herramientas/curriculo/construir_vault.py` (repositorio) | decision |
| Motor de mapas | `sistema/motor/roadmap.py` | decision; algoritmos de [[reingold-tilford-1981]] y [[sugiyama-1981]] |
| Validador | `sistema/motor/validar.py` | decision |
| Verificador bibliográfico | `herramientas/biblioteca/verificar.py` (repositorio) | decision; Crossref, Open Library, arXiv |
| Plantillas | `plantillas/` | sintesis: Pólya ([[polya-htsi]]), Hamming ([[hamming-1986]]), Keshav ([[keshav-2007]]), cuaderno de laboratorio |
| Preguntas de área | bloque generado de cada área | decision (propuestas de la IA, marcadas) |
| Rutas de aprendizaje | `investigacion/datos/rutas.yaml` (repositorio) → `rutas/` | sintesis + decision (orden `fuente` cuando sigue el índice de un libro) |
| Lecturas por capítulo | `investigacion/datos/capitulos.yaml` e `indices/` (repositorio) | fuente (índices) + decision (correspondencia) |
| Extractor de índices | `herramientas/biblioteca/indices.py` (repositorio) | decision; solo estructura, nunca contenido |
| Recorridos simulados | `sistema/motor/recorridos.py` → [[Recorridos simulados]] | decision |

%% gen:inicio %%
*Sección generada por `sistema/motor/validar.py` a partir del frontmatter real de los nodos (2026-12-12).*

## B. Áreas → correspondencias y su nivel de lectura

Nivel: **P** fuente primaria leída y extraída · **S** solo confirmada por resúmenes · **F** estudio con metadatos verificados (no leído completo) · **?** pendiente. El número de correspondencias **no** se usa como medida de calidad: lo que pesa es que haya al menos una correspondencia P o una decisión explícita.

| Rama | Área | Procedencia | P | S | F/? | Correspondencias |
|---|---|---|---|---|---|---|
| Fundamentos formales | [[Matemáticas elementales]] | `sintesis` | 3 | 1 | 0 | OpenStax Prealgebra 2e (P); OpenStax Elementary Algebra 2e (P); OpenStax Precalculus 2e (P); MSC2020 97 (educación matemática) (S) |
| Fundamentos formales | [[Lógica y demostración]] | `sintesis` | 3 | 2 | 0 | SWEBOK 17.1-17.2 (P); CS2023 MSF-Discrete (P); MSC2020 03 (S); OSSU core math (P); ETH (S) |
| Fundamentos formales | [[Matemáticas discretas]] | `sintesis` | 3 | 4 | 0 | CS2023 MSF-Discrete (P); SWEBOK 17.3-17.8 17.11 (P); MSC2020 05 11 (S); OSSU core math (P); TYCS math (S); ETH (S); MIT (S) |
| Fundamentos formales | [[Álgebra lineal]] | `sintesis` | 2 | 2 | 0 | CS2023 MSF-Linear (P); MSC2020 15 (S); ETH 1.er semestre (S); OSSU core math (P) |
| Fundamentos formales | [[Cálculo y análisis]] | `sintesis` | 3 | 1 | 0 | SWEBOK 17.12 (P); MSC2020 26 34 49 (S); CE2016 (base matemática) (P); OSSU core math (P) |
| Fundamentos formales | [[Probabilidad y estadística]] | `sintesis` | 3 | 1 | 0 | CS2023 MSF-Probability MSF-Statistics (P); SWEBOK 17.9 18.5 (P); MSC2020 60 62 (S); OSSU core math (P) |
| Fundamentos formales | [[Análisis numérico]] | `sintesis` | 2 | 1 | 0 | SWEBOK 17.10 (P); MSC2020 65 (S); CS2023 AR-Representation (coma flotante) (P) |
| Física e ingeniería electrónica para la computación | [[Física para la computación]] | `decision` | 1 | 2 | 0 | FORD 1.3 (S); PhySH (P); ETH año básico (física) (S) |
| Física e ingeniería electrónica para la computación | [[Circuitos y electrónica]] | `fuente` | 1 | 2 | 0 | CE2016 CE-CAE (P); FORD 2.2 (S); MIT 6-1 (S) |
| Física e ingeniería electrónica para la computación | [[Diseño digital]] | `sintesis` | 3 | 1 | 0 | CE2016 CE-DIG (P); CS2023 AR-Logic (P); MIT 6.191 (S); OSSU core systems (Nand2Tetris) (P) |
| Física e ingeniería electrónica para la computación | [[Señales y sistemas]] | `fuente` | 1 | 2 | 0 | CE2016 CE-SGP (P); FORD 2.2 (S); MIT 6.3000 (S) |
| Física e ingeniería electrónica para la computación | [[Sistemas embebidos y tiempo real]] | `sintesis` | 2 | 1 | 0 | CE2016 CE-ESY (P); CS2023 SPD-Embedded SPD-Robot (P); CSEC2017 Component Security (S) |
| Física e ingeniería electrónica para la computación | [[Telecomunicaciones y teoría de la información]] | `decision` | 0 | 1 | 2 | arXiv cs.IT (F); arXiv eess.SP (F); FORD 2.2 (S) |
| Física e ingeniería electrónica para la computación | [[Control y automatización]] | `decision` | 0 | 1 | 2 | arXiv eess.SY (F); arXiv math.OC (F); FORD 2.2 (S) |
| Física e ingeniería electrónica para la computación | [[Robótica]] | `decision` | 2 | 0 | 1 | arXiv cs.RO (F); CS2023 SPD-Robot (P); CS2023 AI-Robotics (P) |
| Ciencias de la computación | [[Fundamentos de programación]] | `sintesis` | 3 | 3 | 0 | CS2023 SDF (P); SWEBOK 16.4 (P); OSSU intro/core programming (P); TYCS programming (S); MIT 6.101 (S); ETH 1.er semestre (S) |
| Ciencias de la computación | [[Algoritmos y estructuras de datos]] | `sintesis` | 3 | 4 | 0 | CS2023 AL (P); SWEBOK 16.3 (P); CCS2012 Theory of computation (S); OSSU core theory (P); TYCS algorithms (S); MIT 6.121 6.122 (S); ETH 1.er semestre (S) |
| Ciencias de la computación | [[Teoría de la computación]] | `sintesis` | 3 | 2 | 0 | CS2023 AL-Complexity AL-Models (P); SWEBOK 17.5 17.6 (P); MSC2020 68Q 03D (S); CCS2012 Theory of computation (S); OSSU core theory (P) |
| Ciencias de la computación | [[Paradigmas y lenguajes de programación]] | `sintesis` | 3 | 2 | 0 | CS2023 FPL (P); SWEBOK 16.4 (P); CCS2012 Software notations and tools (S); TYCS languages (S); OSSU core programming (P) |
| Ciencias de la computación | [[Compiladores e implementación de lenguajes]] | `sintesis` | 1 | 2 | 0 | CS2023 FPL-Translation..FPL-Methodologies (P); TYCS languages and compilers (S); CCS2012 Compilers (S) |
| Ciencias de la computación | [[Arquitectura de computadores]] | `sintesis` | 4 | 3 | 0 | CS2023 AR (P); CE2016 CE-CAO (P); SWEBOK 16.2 (P); CCS2012 Computer systems organization (S); TYCS architecture (S); MIT 6.191 (S); OSSU core systems (P) |
| Ciencias de la computación | [[Fundamentos de sistemas]] | `fuente` | 2 | 1 | 0 | CS2023 SF (P); SWEBOK 16.1 (P); CCS2012 Computer systems organization (S) |
| Ciencias de la computación | [[Sistemas operativos]] | `sintesis` | 4 | 2 | 0 | CS2023 OS (P); SWEBOK 16.5 (P); CE2016 CE-SRM (P); CCS2012 Software and its engineering (operating systems) (S); TYCS operating systems (S); OSSU core systems (P) |
| Ciencias de la computación | [[Redes y comunicaciones]] | `sintesis` | 3 | 3 | 0 | CS2023 NC (P); CE2016 CE-NWK (P); SWEBOK 16.7 (P); CCS2012 Networks (S); TYCS networking (S); CSEC2017 Connection Security (S) |
| Ciencias de la computación | [[Computación paralela y distribuida]] | `sintesis` | 2 | 2 | 0 | CS2023 PDC (P); TYCS distributed systems (S); CCS2012 Computing methodologies (parallel) (S); OSSU advanced systems (P) |
| Ciencias de la computación | [[Gestión de datos]] | `sintesis` | 2 | 2 | 0 | CS2023 DM (P); SWEBOK 16.6 (P); CCS2012 Information systems (S); TYCS databases (S) |
| Ciencias de la computación | [[Inteligencia artificial]] | `sintesis` | 3 | 1 | 1 | CS2023 AI (P); SWEBOK 16.9 (P); CCS2012 Computing methodologies (AI (S); ML) (?); OSSU advanced (P) |
| Ciencias de la computación | [[Gráficos y técnicas interactivas]] | `sintesis` | 2 | 1 | 0 | CS2023 GIT (P); CCS2012 Computing methodologies (computer graphics) (S); CE2016 CE-SGP (imagen) (P) |
| Ciencias de la computación | [[Interacción persona-computador]] | `sintesis` | 2 | 1 | 0 | CS2023 HCI (P); SWEBOK 16.8 (P); CCS2012 Human-centered computing (S) |
| Ciencias de la computación | [[Seguridad]] | `sintesis` | 3 | 2 | 0 | CS2023 SEC (P); CSEC2017 (8 áreas) (S); SWEBOK 13 (P); CE2016 CE-SEC (P); CCS2012 Security and privacy (S) |
| Ciencias de la computación | [[Plataformas especializadas]] | `fuente` | 1 | 1 | 0 | CS2023 SPD (P); CCS2012 Applied computing (S) |
| Ciencias de la computación | [[Computación científica]] | `decision` | 0 | 1 | 2 | arXiv cs.CE (F); arXiv physics.comp-ph (F); MSC2020 65 (S) |
| Ciencias de la computación | [[Computación cuántica]] | `decision` | 1 | 0 | 2 | arXiv quant-ph (F); arXiv cs.ET (F); CS2023 AR-Quantum (P) |
| Ciencias de la computación | [[Ciencia de datos]] | `decision` | 1 | 0 | 2 | arXiv stat.ML (F); arXiv stat.ME (F); CS2023 DM-Analytics (P) |
| Ciencias de la computación | [[Bioinformática y biología computacional]] | `decision` | 0 | 0 | 2 | arXiv q-bio.QM (F); arXiv q-bio.GN (F) |
| Ingeniería de software | [[Requisitos]] | `fuente` | 2 | 0 | 0 | SWEBOK 1 (P); CS2023 SE-Requirements (P) |
| Ingeniería de software | [[Arquitectura y diseño de software]] | `fuente` | 2 | 0 | 0 | SWEBOK 2 3 (P); CS2023 SE-Design (P) |
| Ingeniería de software | [[Construcción de software]] | `fuente` | 2 | 0 | 0 | SWEBOK 4 (P); CS2023 SE-Construction SE-Refactoring SE-Tools (P) |
| Ingeniería de software | [[Pruebas y calidad]] | `fuente` | 2 | 0 | 0 | SWEBOK 5 12 (P); CS2023 SE-Validation SE-Reliability SE-Formal (P) |
| Ingeniería de software | [[Operaciones, mantenimiento y configuración]] | `fuente` | 3 | 0 | 0 | SWEBOK 6 7 8 (P); CS2023 SE-Tools (P); CE2016 CE-SPE (P) |
| Ingeniería de software | [[Gestión, procesos y modelos]] | `fuente` | 2 | 0 | 0 | SWEBOK 9 10 11 (P); CS2023 SE-Teamwork (P) |
| Ingeniería de software | [[Economía de la ingeniería de software]] | `fuente` | 1 | 0 | 0 | SWEBOK 15 (P) |
| Ingeniería de software | [[Seguridad del software]] | `fuente` | 2 | 1 | 0 | SWEBOK 13 (P); CSEC2017 Software Security (S); CS2023 SEC-Coding SEC-Engineering (P) |
| Ingeniería de software | [[Práctica profesional]] | `fuente` | 3 | 0 | 0 | SWEBOK 14 (P); CE2016 CE-PPP (P); CS2023 SE-Teamwork SEP-Communication (P) |
| Ingeniería de software | [[Ingeniería de sistemas]] | `decision` | 1 | 0 | 1 | arXiv eess.SY (F); SWEBOK 18.1-18.2 (P) |
| Ciencia, sociedad e historia de la computación | [[Historia de la computación]] | `sintesis` | 1 | 2 | 0 | CS2023 SEP-History (P); CCS2012 Social and professional topics (history) (S); Computer History Museum (S) |
| Ciencia, sociedad e historia de la computación | [[Ética, sociedad y derecho]] | `fuente` | 2 | 1 | 0 | CS2023 SEP (P); CSEC2017 Human/Societal Security (S); SWEBOK 14.1 (P) |
| Investigación, ingeniería y aprendizaje | [[Método científico e investigación empírica]] | `sintesis` | 1 | 0 | 0 | SWEBOK 18.4 18.7 18.9 (P) |
| Investigación, ingeniería y aprendizaje | [[La ingeniería como disciplina]] | `fuente` | 1 | 0 | 0 | SWEBOK 18.1-18.3 18.6 18.8 (P) |
| Investigación, ingeniería y aprendizaje | [[Aprender a aprender]] | `sintesis` | 0 | 0 | 4 | Dunlosky et al. 2013 (F); Freeman et al. 2014 (F); Kirschner, Sweller y Clark 2006 (F); Sinha y Kapur 2021 (F) |
| Investigación, ingeniería y aprendizaje | [[Filosofía e historia de la ciencia]] | `decision` | 0 | 0 | 2 | arXiv physics.hist-ph (F); arXiv math.HO (F) |
| Investigación, ingeniería y aprendizaje | [[Lectura, escritura y registro del trabajo]] | `decision` | 0 | 0 | 3 | Hamming 1986 (F); Pólya 1945 (F); Knuth (programación literaria) (?) |
| Ciencias naturales y cognitivas | [[Química]] | `decision` | 0 | 1 | 1 | arXiv physics.chem-ph (F); FORD 1.4 (S) |
| Ciencias naturales y cognitivas | [[Biología]] | `decision` | 0 | 1 | 1 | arXiv q-bio.GN (F); FORD 1.6 (S) |
| Ciencias naturales y cognitivas | [[Ciencias cognitivas]] | `decision` | 0 | 1 | 2 | arXiv q-bio.NC (F); arXiv cs.NE (F); FORD 5.1 (S) |

## C. Prerrequisitos entre áreas → base

| Área previa | Área | Base | Justificación |
|---|---|---|---|

## D. Unidades que NO proceden literalmente de un marco curricular

Son síntesis o decisiones propias; sus temas no son literales y deben contrastarse con las fuentes indicadas.

| Unidad | Procedencia | Origen declarado |
|---|---|---|
| [[MEL-01 - Números y operaciones]] | `sintesis` | Unidad propia (sintesis) a partir de: OpenStax Prealgebra 2e caps. 1, 3-7 |
| [[MEL-02 - Lenguaje algebraico y ecuaciones lineales]] | `sintesis` | Unidad propia (sintesis) a partir de: OpenStax Prealgebra 2e caps. 2 y 8, Elementary Algebra 2e caps. 2-3 |
| [[MEL-03 - Gráficas y sistemas de ecuaciones lineales]] | `sintesis` | Unidad propia (sintesis) a partir de: OpenStax Elementary Algebra 2e caps. 4-5 |
| [[MEL-04 - Polinomios, factorización y expresiones racionales]] | `sintesis` | Unidad propia (sintesis) a partir de: OpenStax Elementary Algebra 2e caps. 6-8 |
| [[MEL-05 - Raíces y ecuaciones cuadráticas]] | `sintesis` | Unidad propia (sintesis) a partir de: OpenStax Elementary Algebra 2e caps. 9-10 |
| [[MEL-06 - Funciones]] | `sintesis` | Unidad propia (sintesis) a partir de: OpenStax Precalculus 2e caps. 1-3 |
| [[MEL-07 - Funciones exponenciales y logarítmicas]] | `sintesis` | Unidad propia (sintesis) a partir de: OpenStax Precalculus 2e cap. 4 |
| [[MEL-08 - Trigonometría]] | `sintesis` | Unidad propia (sintesis) a partir de: OpenStax Precalculus 2e caps. 5-8 |
| [[MEL-09 - Geometría y geometría analítica]] | `sintesis` | Unidad propia (sintesis) a partir de: OpenStax Prealgebra 2e cap. 9, Precalculus 2e cap. 10 |
| [[MEL-10 - Sucesiones, conteo y probabilidad elemental]] | `sintesis` | Unidad propia (sintesis) a partir de: OpenStax Precalculus 2e cap. 11 |
| [[CAL-02 - Cálculo multivariable y optimización]] | `sintesis` | Unidad propia (sintesis) a partir de: MIT 18.02 (OCW), CS2023 AI Mathematics Requirements |
| [[CAL-03 - Ecuaciones diferenciales]] | `sintesis` | Unidad propia (sintesis) a partir de: MIT 18.03 (OCW), CE2016 CE-SGP |
| [[NUM-02 - Métodos numéricos fundamentales]] | `sintesis` | Unidad propia (sintesis) a partir de: MSC2020 65 |
| [[FIS-01 - Electricidad y magnetismo]] | `sintesis` | Unidad propia (sintesis) a partir de: Feynman Lectures on Physics vol. II, PhySH |
| [[FIS-02 - Ondas y propagación de señales]] | `sintesis` | Unidad propia (sintesis) a partir de: Feynman Lectures on Physics vol. I |
| [[FIS-03 - Física de semiconductores]] | `sintesis` | Unidad propia (sintesis) a partir de: Feynman Lectures on Physics vol. III, CE2016 CE-CAE |
| [[FIS-04 - Termodinámica y límites físicos de la computación]] | `decision` | Unidad propia (decision) a partir de: Landauer 1961 |
| [[ELE-04 - Análisis de circuitos]] | `sintesis` | Unidad propia (sintesis) a partir de: CE2016 CE-CAE, MIT 6.002 (OCW) |
| [[ELE-05 - Dispositivos semiconductores y circuitos analógicos]] | `sintesis` | Unidad propia (sintesis) a partir de: CE2016 CE-CAE |
| [[DIG-02 - Lógica secuencial y máquinas de estados]] | `sintesis` | Unidad propia (sintesis) a partir de: CE2016 CE-DIG |
| [[DIG-03 - Lenguajes de descripción de hardware y FPGA]] | `sintesis` | Unidad propia (sintesis) a partir de: CE2016 CE-DIG |
| [[SEN-01 - Señales y sistemas lineales]] | `sintesis` | Unidad propia (sintesis) a partir de: CE2016 CE-SGP |
| [[SEN-02 - Muestreo y cuantificación]] | `sintesis` | Unidad propia (sintesis) a partir de: CE2016 CE-SGP, Shannon 1949 |
| [[SEN-03 - Análisis en frecuencia y filtrado]] | `sintesis` | Unidad propia (sintesis) a partir de: CE2016 CE-SGP |
| [[EMB-01 - Microcontroladores y periféricos]] | `sintesis` | Unidad propia (sintesis) a partir de: CE2016 CE-ESY |
| [[EMB-02 - Sistemas operativos de tiempo real]] | `sintesis` | Unidad propia (sintesis) a partir de: CE2016 CE-ESY |
| [[HIS-01 - Fundamentos teóricos (1936-1950)]] | `sintesis` | Unidad propia (sintesis) a partir de: Turing 1936, Shannon 1948, von Neumann 1945, Computer History Museum |
| [[HIS-02 - Lenguajes, sistemas operativos y la industria del software (1950-1975)]] | `sintesis` | Unidad propia (sintesis) a partir de: Computer History Museum |
| [[HIS-03 - Microprocesadores, computación personal e Internet (1970-1995)]] | `sintesis` | Unidad propia (sintesis) a partir de: Computer History Museum |
| [[HIS-04 - Web, móvil, nube y aprendizaje profundo (1990-2026)]] | `sintesis` | Unidad propia (sintesis) a partir de: Computer History Museum |
| [[INV-01 - Revisión de literatura y lectura crítica]] | `sintesis` | Unidad propia (sintesis) a partir de: Hamming 1986, MMAT 2018 (vfinal-notebook-guia) |
| [[APR-04 - Metacognición y práctica deliberada]] | `sintesis` | Unidad propia (sintesis) a partir de: Macnamara et al. 2014, Prather et al. 2024 |
| [[LEC-01 - Leer artículos y documentación técnica]] | `sintesis` | Unidad propia (sintesis) a partir de: Keshav 2007 (How to Read a Paper) |
| [[LEC-02 - Escribir para pensar y para comunicar]] | `sintesis` | Unidad propia (sintesis) a partir de: Pólya 1945, Knuth 1984 |
| [[LEC-03 - Cuaderno de investigación, errores y diagramas propios]] | `decision` | Unidad propia (decision) a partir de: Luhmann-Archiv, Hamming 1986 |
%% gen:fin %%
