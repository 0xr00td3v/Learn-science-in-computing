# Registro de investigación (persistente)

Convención de estado: **P** = leído en la fuente primaria (descargada y comprobada por mí); **S** = confirmado por resúmenes de búsqueda que citan la fuente primaria (no leído completo); **?** = por verificar. Fecha de consulta: 2026-12-11 salvo indicación. Cada entrada que se usa en el vault tiene ficha en `biblioteca/` con su estado.

## A. Marcos curriculares y clasificaciones
| Tema | Fuente | URL | Hallazgo usado | Estado |
|---|---|---|---|---|
| Currículo CS | ACM/IEEE-CS/AAAI CS2023 | https://csed.acm.org/knowledge-areas/ | 17 áreas: AL, AR, AI, DM, FPL, GIT, HCI, MSF, NC, OS, PDC, SEC, SEP, SDF, SE, SPD, SF | P |
| Ingeniería de software | IEEE CS, SWEBOK Guide v4.0 (2024; web v4.0a) | https://www.computer.org/education/bodies-of-knowledge/software-engineering/topics | 18 áreas: Requirements, Architecture, Design, Construction, Testing, SE Operations, Maintenance, Configuration Mgmt, SE Management, SE Process, Models & Methods, Quality, Security, Professional Practice, Economics, Computing / Mathematical / Engineering Foundations | P |
| Clasificación de la literatura | ACM Computing Classification System 2012 | https://www.acm.org/publications/class-2012 (403 a descargas automáticas) | 14 jerarquías de primer nivel; distribuida en **SKOS**; "Networks" es rama propia | S |
| Clasificación matemática | MSC2020 (zbMATH Open + Mathematical Reviews) | https://zbmath.org/static/msc2020.pdf | 03 Lógica y fundamentos, 68 Ciencias de la computación; regla: contenido principalmente de CS → primaria 68 | S |
| Currículo autodidacta | OSSU Computer Science | https://github.com/ossu/computer-science | Estructura: Prerrequisitos → Intro CS → Core (programación, matemáticas, herramientas, sistemas, teoría, seguridad, aplicaciones, ética) → Advanced → Proyecto final | P (estructura) |
| Currículo autodidacta | Teach Yourself CS (Myers, Ozan) | https://teachyourselfcs.com/ | 9 materias: programación, arquitectura, algoritmos, matemáticas para CS, SO, redes, bases de datos, lenguajes y compiladores, sistemas distribuidos | S |
| Roadmaps profesionales | roadmap.sh | https://roadmap.sh/computer-science | Mapas visuales comunitarios por rol/habilidad; listas de temas con recursos; no son currículo científico | S |
| CE, ciberseguridad, datos | CE2016, CSEC2017, DS2021 (ACM) | — | Mencionados por CC2020; áreas no confirmadas aún | ? |

## B. Organización del conocimiento y herramientas
| Tema | Fuente | URL | Hallazgo usado | Estado |
|---|---|---|---|---|
| Vocabularios controlados | W3C SKOS Reference, Rec. 18-08-2009 (Miles, Bechhofer) | https://www.w3.org/TR/skos-reference/ | Modelo de datos para taxonomías/tesauros: concept scheme, conceptos; relaciones jerárquicas (broader/narrower) y asociativas (related) separadas | S (relaciones: conocimiento previo, comprobar) |
| Bases de Obsidian | Obsidian Help, Bases (core, v1.9.0 mayo 2025) | https://obsidian.md/help/bases/syntax | Archivos `.base` YAML con filters, formulas, properties, summaries, views; vistas de tabla/tarjetas sobre propiedades | S |
| Canvas | JSON Canvas 1.0 (2024-03-11) | https://jsoncanvas.org/spec/1.0/ | Formato abierto: nodes (text, file, link, group) y edges; coordenadas x→derecha, y→abajo | S (leer spec antes de generar) |
| Zettelkasten | Niklas Luhmann-Archiv (Bielefeld) | https://www.uni-bielefeld.de/fakultaeten/soziologie/forschung/luhmann-archiv/ | ~90.000 fichas 1951-1996; edición digital | S |
| Zettelkasten/PKM | Búsqueda de evidencia | — | **No se encontró evidencia controlada** de que Zettelkasten/PKM mejore el aprendizaje frente a otras técnicas; solo casos y anécdotas | S (ausencia de evidencia) |

## C. Visualización de grafos y árboles
| Tema | Fuente | Hallazgo | Estado |
|---|---|---|---|
| Árboles ordenados | Reingold & Tilford 1981, IEEE TSE "Tidier drawings of trees" | Dibujo ordenado de árboles binarios en tiempo lineal | S |
| Árboles generales | Walker 1990, SPE; Buchheim, Jünger & Leipert, GD 2002 | Walker extiende a grado arbitrario pero es cuadrático; Buchheim et al. lo corrigen a lineal | S |
| Legibilidad | Purchase 1997, GD 1997 LNCS 1353 | Minimizar cruces de aristas es la estética con mayor efecto en la comprensión | S |
| Herramientas | Graphviz (dot, neato, fdp, circo), D2 (dagre, ELK; TALA propietario), Mermaid (dagre; ELK opcional) | Ningún benchmark neutral sobre grafos grandes; varias fuentes son del fabricante de D2 | S |

## D. Ciencias del aprendizaje
| Hallazgo | Fuente | Estado |
|---|---|---|
| Utilidad alta: práctica de recuperación y práctica distribuida; moderada: interrogación elaborativa, autoexplicación, intercalado; baja: resumir, subrayar, releer, palabra clave, imaginería. Solo funciona si el estudiante está motivado y es capaz | Dunlosky et al. 2013, PSPI 14(1):4-58, doi:10.1177/1529100612453266 | S |
| Aprendizaje activo: +0,47 DE en exámenes; con clase magistral es 1,5 veces más probable suspender (razón de probabilidades 1,95; 225 estudios) | Freeman et al. 2014, PNAS | S |
| Práctica distribuida: 839 evaluaciones, 317 experimentos | Cepeda et al. 2006, Psychol. Bull. 132(3):354-380 | S |
| Práctica con tests: g = 0,70 | Adesope et al. 2017, RER 87(3):659-701 | S |
| **Contradicción**: práctica deliberada explica ~12 % de la varianza (26 % juegos, 21 % música, 18 % deportes, 4 % educación, <1 % profesiones), discutido por Platz et al. 2014 y reanálisis posteriores (29-61 %) | Macnamara, Hambrick & Oswald 2014, Psychol. Sci. | S |
| **Tensión**: guía mínima no funciona (carga cognitiva, ejemplos resueltos) frente a fracaso productivo (resolver antes de instruir funciona en ciertas condiciones; 53 estudios, 166 comparaciones) | Kirschner, Sweller & Clark 2006, Ed. Psych. 41:75-86; Sinha & Kapur 2021, RER, doi:10.3102/00346543211019105 | S |
| Tutoría: humana d = 0,79; ITS por pasos 0,76 (no 2 DE); el "2 sigma" de Bloom 1984 descansa en evidencia escasa; metaanálisis 2020: tutoría 0,37 DE | VanLehn 2011, Ed. Psych.; Bloom 1984, Ed. Researcher; von Hippel (Education Next) | S |
| Programación: etiquetas de submetas en ejemplos resueltos mejoran la resolución de problemas nuevos; máquinas nocionales (du Boulay, Sorva) | Morrison, Margulieux et al.; Sorva; Dagstuhl 2019 | S |

## E. Aprendizaje con IA
| Hallazgo | Fuente | Estado |
|---|---|---|
| ~1.000 estudiantes: GPT-4 sin salvaguardas mejora la práctica (+48 %) pero empeora el examen sin IA (−17 %); un tutor con salvaguardas mitiga el daño | Bastani et al. 2025, PNAS 122(26) e2422633122 | S |
| RCT (N = 194, Harvard): tutor de IA diseñado pedagógicamente supera a la clase activa en aprendizaje y tiempo | Kestin, Miller et al. 2025, Sci. Rep., doi:10.1038/s41598-025-97652-6 | S |
| RCT (N = 52, ingenieros junior, librería Trio): con IA, −17 % en el cuestionario, la mayor brecha en depuración; quienes pedían explicaciones conceptuales puntuaban alto; quienes delegaban código, bajo | Shen & Tamkin 2026, arXiv:2601.20245 (Anthropic) | S |
| Novatos: la IA amplía la brecha; ayuda a quien tiene buena metacognición y perjudica a quien no | Prather et al., ICER 2024, arXiv:2405.17739 | S |
| Efectos positivos y negativos según el uso (campo + 2 experimentos preregistrados) | Lehmann, Cornelius & Sting 2024, arXiv:2409.09047 | S |
| Descarga cognitiva (definición) | Risko & Gilbert 2016, Trends Cogn. Sci. | S |
| Correlación negativa uso de IA – pensamiento crítico (encuesta, correlacional) | Gerlich 2025, Societies | S (débil) |
| EEG: menor conectividad al escribir con LLM; sin revisión por pares, muestra pequeña | Kosmyna et al. 2025, arXiv:2506.08872 | S (preliminar) |

## F. Prácticas de científicos e ingenieros
| Hallazgo | Fuente | Estado |
|---|---|---|
| "You and Your Research", Bellcore, 7-03-1986, transcripción de J. F. Kaiser | Hamming | S |
| Luhmann: fichero como "compañero de comunicación" | Luhmann-Archiv; Schmidt 2018 | S |
| Dijkstra EWD, Knuth (literate programming 1984), Feynman, Pólya | — | ? (pendiente) |

## G. Gestión bibliográfica y metadatos
| Hallazgo | Fuente | Estado |
|---|---|---|
| CSL-JSON: formato de intercambio entre gestores y citeproc; Zotero importa/exporta CSL-JSON, BibTeX, BibLaTeX, RIS; Better BibTeX da claves estables y "Better CSL JSON" | Zotero docs; Better BibTeX; Zettlr docs | S |
| OpenAlex (CC0; API con clave gratuita recomendada), Crossref REST `/works/{doi}` (polite pool con email) | docs.openalex.org; api.crossref.org | S |

## H. Historia y actualidad
| Hallazgo | Fuente | Estado |
|---|---|---|
| Línea temporal de la computación | Computer History Museum, https://www.computerhistory.org/timeline/ | S |
| Fuentes de actualidad (LWN, CACM, Quanta, arXiv, IETF) | 28 feeds comprobados uno a uno (`actualidad/fuentes.opml`); CACM bloquea la descarga automática | P (accesibilidad) |

## Vacíos abiertos tras la ronda 1
CE2016/CSEC2017/DS2021; currículos no estadounidenses; fundamentos de física/electrónica; Graphviz/D2 instalables sin permisos; capacidades de Obsidian (propiedades, enlaces a encabezados, embebidos, carpeta-nota); fuentes de historia primarias (DOIs de Turing, Shannon, von Neumann); fuentes de actualidad verificadas; prácticas documentadas de Dijkstra, Knuth, Pólya, Lamport.

## Ronda 2 (2026-12-11) — fuentes primarias extraídas de forma determinista
| Fuente | Resultado | Datos | Estado |
|---|---|---|---|
| CS2023, informe HTML completo (sha256 8fc72122…) | 17 áreas, 152 unidades, 1.211 temas con nivel (CS Core / KA Core / Non-core), 802 resultados de aprendizaje literales, 512 relaciones "See also", requisitos matemáticos de 16 áreas. `FPL-Methodologies` sin temas extraíbles | `investigacion/datos/cs2023.json` (extractor `herramientas/curriculo/extraer_cs2023.py`). El HTML NO se versiona: © 2024 ACM, IEEE, AAAI, sin licencia abierta | P |
| SWEBOK v4.0, índice oficial | 18 capítulos, 117 secciones, 453 subsecciones | `investigacion/datos/swebok4.json` | P |
| CE2016 en csed.acm.org | 12 áreas con nº de unidades y horas core (135 unidades, 420 h). Solo 3 páginas de unidad publicadas (CE-CAE1-3): el resto 404 | `investigacion/datos/ce2016.json` | P (áreas) |
| CSEC2017 | 8 áreas: Data, Software, Component, Connection, System, Human, Organizational, Societal Security; 6 conceptos transversales | — | S |
| JSON Canvas 1.0 (spec oficial) | Campos obligatorios de nodos (id, type, x, y, width, height) y aristas (id, fromNode, toNode); colores preset "1"-"6" | — | P |
| Ayuda oficial de Obsidian (repositorio obsidian-help) | Propiedades con tipos; enlaces wiki y Markdown; enlaces a encabezados y bloques (`#^id`); embebidos `![[...]]`; caracteres no válidos en enlaces `# | ^ : %% [[ ]]`; actualización automática de enlaces al renombrar | — | P |
| PhySH (APS) | Clasificación de la física **facetada**: Research Areas, Physical Systems, Properties, Techniques, Professional Topics; un concepto puede estar en varias facetas | — | P |
| OECD FORD (Frascati Manual 2015) | 6 campos amplios y subcampos de 2 dígitos (p. ej. 2.2 Electrical/electronic/information engineering). Etiqueta exacta de 1.2 no leída (PDF sin extractor; API finlandesa inaccesible) | — | S / ? |
| ACM CCS 2012, MSC2020 (zbMATH) | Bloquean la descarga automática (403) | — | S |
| ETH Zúrich BSc | 1.er semestre: programación, estructuras de datos y algoritmos, álgebra lineal, matemáticas discretas | — | S |
| MIT 6-3 | Fundamentos: programación (6.101), algoritmos (6.121), estructuras de computación (6.191) | — | S |
| ABET CAC 2025-26 | Criterios de programa fijan temas, no asignaturas | — | S |
| Pólya, How to Solve It (1945) | Comprender, planear, ejecutar, revisar; heurísticas | — | S |
| Ranganathan, Colon Classification | Facetas PMEST | — | S |
| Feeds de actualidad | LWN, RFC Editor, arXiv por categoría, Quanta CS (RSS 200); arXiv API (Atom 200); CACM 403 | — | P (accesibilidad) |
| APIs bibliográficas | Crossref `/works/{doi}` 200; OpenAlex 200 sin clave; Open Library ISBN | — | P |

**Criterio de saturación (ronda 2):** los marcos curriculares (CS2023, SWEBOK, CE2016, CSEC2017, CCS, MSC, ABET) y los currículos de referencia (OSSU, TYCS, MIT, ETH) convergen en el mismo núcleo de áreas; las búsquedas nuevas solo añadían matices. Se cierra la investigación de taxonomía para la v1. Quedan abiertos: unidades de CE2016, PDF de MSC2020/FORD, currículos de Asia y América Latina, fuentes primarias de historia más allá de los artículos fundacionales.

| Categorías de arXiv por área | 38 categorías comprobadas (API de arXiv con totalResults > 0, o canal RSS oficial con su nombre) | P |

## Ronda 3 (2026-12-11) — vacíos detectados por la auditoría de la v1
Nivel de consulta (ADR 0014): **completo** (texto completo leído o extraído) · **índice** (índice de capítulos descargado; capítulos no leídos)
· **resumen** (resumen de los propios autores leído) · **metadatos** (solo existencia y cita verificadas). Lo leído se guarda en
`investigacion/datos/resumenes/` y `investigacion/datos/indices/`.

### Aprendizaje: escritura, dibujo, autoexplicación, transferencia, nivel del estudiante
| Hallazgo | Fuente | Consulta |
|---|---|---|
| Escribir para aprender: efecto pequeño y positivo (48 programas); mayor con indicaciones metacognitivas y tratamientos largos; menor en 6.º-8.º curso y con textos largos | Bangert-Drowns, Hurley y Wilkinson 2004, RER, doi:10.3102/00346543074001029 | resumen |
| Dibujar supera a leer o resumir en comprensión y transferencia; frente a imaginar o ver ilustraciones del profesor, resultados mixtos | Fiorella y Zhang 2018, Ed. Psych. Rev., doi:10.1007/s10648-018-9444-8 | resumen (página del editor) |
| ICAP: interactivo > constructivo > activo > pasivo | Chi y Wylie 2014, Ed. Psychologist, doi:10.1080/00461520.2014.965823 | resumen |
| Inversión de la pericia: técnicas eficaces con novatos pierden eficacia o perjudican a expertos | Kalyuga, Ayres, Chandler y Sweller 2003, doi:10.1207/S15326985EP3801_4 | resumen |
| Ocho estrategias generativas | Fiorella y Mayer 2016, doi:10.1007/s10648-015-9348-9 | resumen (página del editor) |
| Autoexplicación inducida: g = 0,55 (69 efectos, 64 informes) | Bisra et al. 2018, doi:10.1007/s10648-018-9434-x | resumen (página del editor) |
| Transferencia lejana: 9 dimensiones; un único tamaño de efecto no tiene sentido | Barnett y Ceci 2002, Psychol. Bull., doi:10.1037/0033-2909.128.4.612 | resumen |
| Práctica de problemas mezclada y espaciada mejora el resultado a una semana | Rohrer y Taylor 2007, Instr. Sci., doi:10.1007/s11251-007-9015-8 | resumen (página del editor) |
| Efecto de ponerse a prueba con material educativo; repasar da más confianza pero menos retención diferida | Roediger y Karpicke 2006, doi:10.1111/j.1467-9280.2006.01693.x | resumen |
| Depuración: revisión de la literatura educativa (causas, tipos, proceso, enseñanza) | McCauley et al. 2008, CSE, doi:10.1080/08993400802114581 | resumen |
| Máquinas nocionales como objetivo explícito en programación inicial | Sorva 2013, TOCE, doi:10.1145/2483710.2483713 | resumen |
| Pensamiento de diseño en ingeniería; ABP como modelo más usado, con preguntas de investigación abiertas | Dym et al. 2005, JEE, doi:10.1002/j.2168-9830.2005.tb00832.x | resumen |
| Aprendizaje autorregulado; pensamiento científico en primaria y secundaria | Zimmerman 2002; Zimmerman 2007 | metadatos (sin resumen disponible) |

### IA y aprendizaje (2023-2025)
| Hallazgo | Fuente | Consulta |
|---|---|---|
| ChatGPT mejora la nota del texto, no el conocimiento ni la transferencia; «pereza metacognitiva» (N = 117) | Fan et al. 2024, BJET, doi:10.1111/bjet.13544 | resumen |
| Los estudiantes se apoyan en la IA en vez de aprender de ella (RCT, 1.625 estudiantes) | Darvishi et al. 2024, C&E, doi:10.1016/j.compedu.2023.104967 | resumen |
| Más confianza en la IA ↔ menos pensamiento crítico (encuesta, 319; correlacional) | Lee et al. 2025, CHI, doi:10.1145/3706598.3713778 | resumen |
| Novatos de 10-17 años con Codex: mejor al escribir código, sin peor modificación manual | Kazemitabaar et al. 2023, CHI, doi:10.1145/3544548.3580919 | resumen |
| Asistente que no revela soluciones (700 estudiantes, un semestre): 4 principios de diseño | Kazemitabaar et al. 2024, CHI, doi:10.1145/3613904.3642773 | resumen |

### Historia: artículos fundacionales (Crossref)
Turing 1936 y 1950, Shannon 1938 y 1948, Hamming 1950, McCarthy 1960, Dijkstra 1968, Hoare 1969, Codd 1970, Cook 1971, Parnas 1972,
Cerf y Kahn 1974, Ritchie y Thompson 1974, Diffie y Hellman 1976, Rivest, Shamir y Adleman 1978, Lamport 1978 y 1998, Backus 1978,
Saltzer, Reed y Clark 1984, Knuth 1984, Brooks 1987, Dean y Ghemawat 2008: **metadatos** (22 DOI resueltos; ninguno leído).

### Libros abiertos con índice descargado
OpenStax (Prealgebra 2e, Elementary/Intermediate Algebra 2e, Algebra and Trigonometry 2e, Precalculus 2e, Calculus 1-3, University Physics 1-3,
Introductory Statistics 2e; licencia CC BY-NC-SA 4.0 leída en el archivo oficial), Think Python 3e (CC BY-NC-SA 4.0), Pro Git (CC BY-NC-SA 3.0),
Algorithms de Erickson (CC BY 4.0), OSTEP (lectura libre, sin licencia de redistribución), Crafting Interpreters (© Nystrom), Missing Semester
(licencia no encontrada): **índice**.

### Clasificaciones
| Hallazgo | Fuente | Consulta |
|---|---|---|
| 12 categorías nuevas de arXiv existen (cs.IT, cs.CE, physics.comp-ph, q-bio.QM, q-bio.NC, physics.chem-ph, cs.ET, cs.NE, physics.ed-ph, eess.AS, math.HO, q-bio.GN) | canales RSS oficiales | metadatos |
| FORD 2.2 «Electrical engineering, electronic engineering, information engineering» en Frascati 2015 | tabla comparativa de RD Alliance (secundaria); PDF de la OCDE no extraíble sin `pdftotext` | S |
| Términos de uso de CS2023 y SWEBOK v4 (ver `docs/legal.md`); existe SWEBOK v4.0a (25-09-2025) | informe CS2023; página de descarga de SWEBOK | completo (avisos legales) |

### Criterio de cierre de la ronda 3 y vacíos que quedan
Se cerró al cubrir los vacíos que bloqueaban la v2: base elemental con fuente abierta, lecturas por capítulo para el corte profundo (sistemas
operativos) y evidencia sobre escritura, dibujo, transferencia, nivel del estudiante e IA. **Quedan abiertos:** prácticas documentadas de
ingenieros menos conocidos; estado del arte por área a diciembre de 2026; currículos de Asia y América Latina; etiquetas FORD de segundo nivel
en la fuente primaria; índice de SWEBOK v4.0a; investigación externa complementaria de Claude Duet (pendiente de recibir).
