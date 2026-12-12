---
tipo: informe
---

# Traceability

Matrix between **decisions, components, nodes and sources**, with provenance in five levels: `fuente` (directly sourced), `sintesis` (several
sources), `inferencia` (own reasoning from sources), `decision` (design criterion), `hipotesis` (to be validated). Tables B, C and D are
regenerated from the real frontmatter by `system/motor/validar.py`. (Sections A and E translated by the AI from the Spanish vault.)

## A. Architecture decisions → rationale
| Decision | Rationale (source in `library/` or log) | Provenance |
|---|---|---|
| Single-parent tree + associative relations | [[skos]] (broader/narrower versus related); PhySH (facets) in the log | sintesis |
| Own areas by convergence of frameworks | [[cs2023]], [[swebok4]], [[ce2016]], [[csec2017]], [[ossu-cs]], [[tycs]]; ACM CCS, MSC2020, MIT and ETH in the log | sintesis |
| Root in OECD FORD fields | [[frascati2015]] (second-level labels to be verified in the text) | fuente (partial) + scope decision |
| Topics as leaves inside the unit, not files | User directive (avoid thousands of documents); Obsidian block links | decision |
| Verbatim learning objectives, no answers | [[cs2023]] (802 learning outcomes); risk of cognitive offloading: [[risko-gilbert-2016]], [[bastani-2025]], [[shen-tamkin-2026]] | sintesis |
| Tree layout by contours | [[reingold-tilford-1981]], [[buchheim-2002]] | fuente |
| Prerequisites in a separate, layered view | [[purchase-1997]] (crossings harm understanding), [[sugiyama-1981]] | sintesis |
| Maps in monochrome SVG and JSON Canvas | [[jsoncanvas]]; user requirement (black and white) | decision |
| Library with API-verified metadata, separate from reading | Crossref, Open Library, arXiv (metadata services); user requirement not to invent references | decision |
| Methodology: own attempt, AI as tutor, assessment without help | [[dunlosky-2013]], [[freeman-2014]], [[bastani-2025]], [[kestin-2025]], [[shen-tamkin-2026]], [[prather-2024]] | sintesis |
| Current awareness by type of evidence, run manually | User directive (no unauthorised recurring processes) | decision |
| No PARA/Zettelkasten as the backbone | No controlled evidence of their effectiveness (research log, section B) | inferencia |
| **v2:** knowledge base and paths as separate structures, paths by reference | v1 audit (`investigacion/auditoria-v1.md`); [[skos]]; ADR 0014 | sintesis + decision |
| **v2:** progressive disclosure (≤ 9 steps per level, two-level map) | Cognitive load: [[sweller-1988]], [[kalyuga-2003]]; the limit of 9 is an own criterion | sintesis + decision |
| **v2:** prerequisite kinds (requiere / recomienda / completa) | Mathematics requirements of [[cs2023]] (for the whole area); [[ossu-cs]] and [[tycs]] program from the start | decision (the kind of each edge) |
| **v2:** elementary mathematics from OpenStax | [[openstax-prealgebra2e]], [[openstax-elemalgebra2e]], [[openstax-precalc2e]] (index and CC BY-NC-SA licence read) | fuente (topics) + sintesis (units) |
| **v2:** order of the operating-systems paths | Index of [[ostep]] | fuente |
| **v2:** order of the programming and algorithms paths | Indexes of [[thinkpython3]] and [[erickson-algorithms]]; [[sorva-2013]], [[mccauley-2008]] | fuente + sintesis |
| **v2:** methodology adapted to level and centred on generating | [[kalyuga-2003]], [[bisra-2018]], [[chi-wylie-2014]], [[fiorella-zhang-2018]], [[bangert-drowns-2004]] | sintesis |
| **v2:** AI as tutor, assessment without help (reinforced) | [[fan-2024]], [[darvishi-2024]], [[lee-2025]], [[kazemitabaar-2024]] | sintesis |
| **v2:** AI consultation level per source (`consulta_ia`) | User directive §7 | requirement |

## E. Components → origin
| Component | Location | Origin |
|---|---|---|
| Verbatim curriculum data | `investigacion/datos/cs2023.json`, `swebok4.json`, `ce2016.json` (repository) | fuente, extracted by script with hash |
| Own taxonomy | `investigacion/datos/taxonomia.yaml` (repository) | sintesis + decision |
| Node builder | `herramientas/curriculo/construir_vault.py` (Spanish) · `herramientas/en/construir_en.py` (English) (repository) | decision |
| Map engine | `system/motor/roadmap.py` | decision; algorithms of [[reingold-tilford-1981]] and [[sugiyama-1981]] |
| Validator | `system/motor/validar.py` | decision |
| Bibliographic verifier | `herramientas/biblioteca/verificar.py` (repository) | decision; Crossref, Open Library, arXiv |
| Templates | `templates/` | sintesis: Pólya ([[polya-htsi]]), Hamming ([[hamming-1986]]), Keshav ([[keshav-2007]]), lab notebook |
| Area questions | generated block of each area | decision (AI proposals, marked) |
| Learning paths | `investigacion/datos/rutas.yaml` (repository) → `paths/` | sintesis + decision (order `fuente` when it follows a book's index) |
| Chapter readings | `investigacion/datos/capitulos.yaml` and `indices/` (repository) | fuente (indexes) + decision (mapping) |
| Index extractor | `herramientas/biblioteca/indices.py` (repository) | decision; structure only, never content |
| Simulated walkthroughs | `system/motor/recorridos.py` → [[Simulated walkthroughs]] | decision |

%% gen:inicio %%
*Sections B-D generated by validar.py from the real frontmatter (2026-12-12).*

## B. Areas → mappings and their reading level

Level: **P** primary source read or extracted · **S** secondary sources only · **F** verified metadata · **?** pending. The number of mappings does not measure quality.

| Branch | Area | Provenance | P | S | F/? | Mappings |
|---|---|---|---|---|---|---|
| Formal foundations | [[Elementary mathematics]] | `sintesis` | 3 | 1 | 0 | OpenStax Prealgebra 2e (P); OpenStax Elementary Algebra 2e (P); OpenStax Precalculus 2e (P); MSC2020 97 (mathematics education) (S) |
| Formal foundations | [[Logic and proof]] | `sintesis` | 3 | 2 | 0 | SWEBOK 17.1-17.2 (P); CS2023 MSF-Discrete (P); MSC2020 03 (S); OSSU core math (P); ETH (S) |
| Formal foundations | [[Discrete mathematics]] | `sintesis` | 3 | 4 | 0 | CS2023 MSF-Discrete (P); SWEBOK 17.3-17.8 17.11 (P); MSC2020 05 11 (S); OSSU core math (P); TYCS math (S); ETH (S); MIT (S) |
| Formal foundations | [[Linear algebra]] | `sintesis` | 2 | 2 | 0 | CS2023 MSF-Linear (P); MSC2020 15 (S); ETH first semester (S); OSSU core math (P) |
| Formal foundations | [[Calculus and analysis]] | `sintesis` | 3 | 1 | 0 | SWEBOK 17.12 (P); MSC2020 26 34 49 (S); CE2016 (mathematical base) (P); OSSU core math (P) |
| Formal foundations | [[Probability and statistics]] | `sintesis` | 3 | 1 | 0 | CS2023 MSF-Probability MSF-Statistics (P); SWEBOK 17.9 18.5 (P); MSC2020 60 62 (S); OSSU core math (P) |
| Formal foundations | [[Numerical analysis]] | `sintesis` | 2 | 1 | 0 | SWEBOK 17.10 (P); MSC2020 65 (S); CS2023 AR-Representation (coma flotante) (P) |
| Physics and electronic engineering for computing | [[Physics for computing]] | `decision` | 1 | 2 | 0 | FORD 1.3 (S); PhySH (P); ETH foundation year (physics) (S) |
| Physics and electronic engineering for computing | [[Circuits and electronics]] | `fuente` | 1 | 2 | 0 | CE2016 CE-CAE (P); FORD 2.2 (S); MIT 6-1 (S) |
| Physics and electronic engineering for computing | [[Digital design]] | `sintesis` | 3 | 1 | 0 | CE2016 CE-DIG (P); CS2023 AR-Logic (P); MIT 6.191 (S); OSSU core systems (Nand2Tetris) (P) |
| Physics and electronic engineering for computing | [[Signals and systems]] | `fuente` | 1 | 2 | 0 | CE2016 CE-SGP (P); FORD 2.2 (S); MIT 6.3000 (S) |
| Physics and electronic engineering for computing | [[Embedded and real-time systems]] | `sintesis` | 2 | 1 | 0 | CE2016 CE-ESY (P); CS2023 SPD-Embedded SPD-Robot (P); CSEC2017 Component Security (S) |
| Physics and electronic engineering for computing | [[Telecommunications and information theory]] | `decision` | 0 | 1 | 2 | arXiv cs.IT (F); arXiv eess.SP (F); FORD 2.2 (S) |
| Physics and electronic engineering for computing | [[Control and automation]] | `decision` | 0 | 1 | 2 | arXiv eess.SY (F); arXiv math.OC (F); FORD 2.2 (S) |
| Physics and electronic engineering for computing | [[Robotics]] | `decision` | 2 | 0 | 1 | arXiv cs.RO (F); CS2023 SPD-Robot (P); CS2023 AI-Robotics (P) |
| Computer science | [[Programming fundamentals]] | `sintesis` | 3 | 3 | 0 | CS2023 SDF (P); SWEBOK 16.4 (P); OSSU intro/core programming (P); TYCS programming (S); MIT 6.101 (S); ETH first semester (S) |
| Computer science | [[Algorithms and data structures]] | `sintesis` | 3 | 4 | 0 | CS2023 AL (P); SWEBOK 16.3 (P); CCS2012 Theory of computation (S); OSSU core theory (P); TYCS algorithms (S); MIT 6.121 6.122 (S); ETH first semester (S) |
| Computer science | [[Theory of computation]] | `sintesis` | 3 | 2 | 0 | CS2023 AL-Complexity AL-Models (P); SWEBOK 17.5 17.6 (P); MSC2020 68Q 03D (S); CCS2012 Theory of computation (S); OSSU core theory (P) |
| Computer science | [[Programming paradigms and languages]] | `sintesis` | 3 | 2 | 0 | CS2023 FPL (P); SWEBOK 16.4 (P); CCS2012 Software notations and tools (S); TYCS languages (S); OSSU core programming (P) |
| Computer science | [[Compilers and language implementation]] | `sintesis` | 1 | 2 | 0 | CS2023 FPL-Translation..FPL-Methodologies (P); TYCS languages and compilers (S); CCS2012 Compilers (S) |
| Computer science | [[Computer architecture]] | `sintesis` | 4 | 3 | 0 | CS2023 AR (P); CE2016 CE-CAO (P); SWEBOK 16.2 (P); CCS2012 Computer systems organization (S); TYCS architecture (S); MIT 6.191 (S); OSSU core systems (P) |
| Computer science | [[Systems fundamentals]] | `fuente` | 2 | 1 | 0 | CS2023 SF (P); SWEBOK 16.1 (P); CCS2012 Computer systems organization (S) |
| Computer science | [[Operating systems]] | `sintesis` | 4 | 2 | 0 | CS2023 OS (P); SWEBOK 16.5 (P); CE2016 CE-SRM (P); CCS2012 Software and its engineering (operating systems) (S); TYCS operating systems (S); OSSU core systems (P) |
| Computer science | [[Networking and communication]] | `sintesis` | 3 | 3 | 0 | CS2023 NC (P); CE2016 CE-NWK (P); SWEBOK 16.7 (P); CCS2012 Networks (S); TYCS networking (S); CSEC2017 Connection Security (S) |
| Computer science | [[Parallel and distributed computing]] | `sintesis` | 2 | 2 | 0 | CS2023 PDC (P); TYCS distributed systems (S); CCS2012 Computing methodologies (parallel) (S); OSSU advanced systems (P) |
| Computer science | [[Data management]] | `sintesis` | 2 | 2 | 0 | CS2023 DM (P); SWEBOK 16.6 (P); CCS2012 Information systems (S); TYCS databases (S) |
| Computer science | [[Artificial intelligence]] | `sintesis` | 3 | 1 | 1 | CS2023 AI (P); SWEBOK 16.9 (P); CCS2012 Computing methodologies (AI (S); ML) (?); OSSU advanced (P) |
| Computer science | [[Graphics and interactive techniques]] | `sintesis` | 2 | 1 | 0 | CS2023 GIT (P); CCS2012 Computing methodologies (computer graphics) (S); CE2016 CE-SGP (imagen) (P) |
| Computer science | [[Human-computer interaction]] | `sintesis` | 2 | 1 | 0 | CS2023 HCI (P); SWEBOK 16.8 (P); CCS2012 Human-centered computing (S) |
| Computer science | [[Security]] | `sintesis` | 3 | 2 | 0 | CS2023 SEC (P); CSEC2017 (8 areas) (S); SWEBOK 13 (P); CE2016 CE-SEC (P); CCS2012 Security and privacy (S) |
| Computer science | [[Specialized platforms]] | `fuente` | 1 | 1 | 0 | CS2023 SPD (P); CCS2012 Applied computing (S) |
| Computer science | [[Scientific computing]] | `decision` | 0 | 1 | 2 | arXiv cs.CE (F); arXiv physics.comp-ph (F); MSC2020 65 (S) |
| Computer science | [[Quantum computing]] | `decision` | 1 | 0 | 2 | arXiv quant-ph (F); arXiv cs.ET (F); CS2023 AR-Quantum (P) |
| Computer science | [[Data science]] | `decision` | 1 | 0 | 2 | arXiv stat.ML (F); arXiv stat.ME (F); CS2023 DM-Analytics (P) |
| Computer science | [[Bioinformatics and computational biology]] | `decision` | 0 | 0 | 2 | arXiv q-bio.QM (F); arXiv q-bio.GN (F) |
| Software engineering | [[Requirements]] | `fuente` | 2 | 0 | 0 | SWEBOK 1 (P); CS2023 SE-Requirements (P) |
| Software engineering | [[Software architecture and design]] | `fuente` | 2 | 0 | 0 | SWEBOK 2 3 (P); CS2023 SE-Design (P) |
| Software engineering | [[Software construction]] | `fuente` | 2 | 0 | 0 | SWEBOK 4 (P); CS2023 SE-Construction SE-Refactoring SE-Tools (P) |
| Software engineering | [[Testing and quality]] | `fuente` | 2 | 0 | 0 | SWEBOK 5 12 (P); CS2023 SE-Validation SE-Reliability SE-Formal (P) |
| Software engineering | [[Operations, maintenance and configuration]] | `fuente` | 3 | 0 | 0 | SWEBOK 6 7 8 (P); CS2023 SE-Tools (P); CE2016 CE-SPE (P) |
| Software engineering | [[Management, processes and models]] | `fuente` | 2 | 0 | 0 | SWEBOK 9 10 11 (P); CS2023 SE-Teamwork (P) |
| Software engineering | [[Software engineering economics]] | `fuente` | 1 | 0 | 0 | SWEBOK 15 (P) |
| Software engineering | [[Software security]] | `fuente` | 2 | 1 | 0 | SWEBOK 13 (P); CSEC2017 Software Security (S); CS2023 SEC-Coding SEC-Engineering (P) |
| Software engineering | [[Professional practice]] | `fuente` | 3 | 0 | 0 | SWEBOK 14 (P); CE2016 CE-PPP (P); CS2023 SE-Teamwork SEP-Communication (P) |
| Software engineering | [[Systems engineering]] | `decision` | 1 | 0 | 1 | arXiv eess.SY (F); SWEBOK 18.1-18.2 (P) |
| Science, society and history of computing | [[History of computing]] | `sintesis` | 1 | 2 | 0 | CS2023 SEP-History (P); CCS2012 Social and professional topics (history) (S); Computer History Museum (S) |
| Science, society and history of computing | [[Ethics, society and law]] | `fuente` | 2 | 1 | 0 | CS2023 SEP (P); CSEC2017 Human/Societal Security (S); SWEBOK 14.1 (P) |
| Research, engineering and learning | [[Scientific method and empirical research]] | `sintesis` | 1 | 0 | 0 | SWEBOK 18.4 18.7 18.9 (P) |
| Research, engineering and learning | [[Engineering as a discipline]] | `fuente` | 1 | 0 | 0 | SWEBOK 18.1-18.3 18.6 18.8 (P) |
| Research, engineering and learning | [[Philosophy and history of science]] | `decision` | 0 | 0 | 2 | arXiv physics.hist-ph (F); arXiv math.HO (F) |
| Research, engineering and learning | [[Learning how to learn]] | `sintesis` | 0 | 0 | 4 | Dunlosky et al. 2013 (F); Freeman et al. 2014 (F); Kirschner, Sweller and Clark 2006 (F); Sinha and Kapur 2021 (F) |
| Research, engineering and learning | [[Reading, writing and keeping records]] | `decision` | 0 | 0 | 3 | Hamming 1986 (F); Pólya 1945 (F); Knuth (literate programming) (?) |
| Natural and cognitive sciences | [[Chemistry]] | `decision` | 0 | 1 | 1 | arXiv physics.chem-ph (F); FORD 1.4 (S) |
| Natural and cognitive sciences | [[Biology]] | `decision` | 0 | 1 | 1 | arXiv q-bio.GN (F); FORD 1.6 (S) |
| Natural and cognitive sciences | [[Cognitive science]] | `decision` | 0 | 1 | 2 | arXiv q-bio.NC (F); arXiv cs.NE (F); FORD 5.1 (S) |

## C. Prerequisites between areas → kind and basis

| Previous area | Area | Kind | Basis | Rationale |
|---|---|---|---|---|
| [[Elementary mathematics]] | [[Discrete mathematics]] | recomienda | `inferencia` | algebraic language and elementary counting |
| [[Logic and proof]] | [[Discrete mathematics]] | recomienda | `sintesis` | SWEBOK 17 orders logic and proof before sets, graphs and counting |
| [[Elementary mathematics]] | [[Linear algebra]] | requiere | `inferencia` | manipulating equations and linear systems (Elementary Algebra 2e ch. 5) before matrices |
| [[Elementary mathematics]] | [[Calculus and analysis]] | requiere | `sintesis` | OpenStax Calculus Vol. 1 starts from functions and graphs (ch. 1); Precalculus → Calculus is OpenStax's sequence |
| [[Elementary mathematics]] | [[Probability and statistics]] | requiere | `inferencia` | fractions, percentages and elementary counting (Prealgebra 2e; Precalculus 2e ch. 11) |
| [[Calculus and analysis]] | [[Probability and statistics]] | completa | `sintesis` | continuous variables require integration (MIT 18.05; Blitzstein and Hwang) |
| [[Discrete mathematics]] | [[Probability and statistics]] | recomienda | `inferencia` | discrete probability uses counting; SWEBOK presents them consecutively (17.8, 17.9), which is not a declared prerequisite |
| [[Calculus and analysis]] | [[Numerical analysis]] | requiere | `sintesis` | numerical methods approximate objects from analysis |
| [[Linear algebra]] | [[Numerical analysis]] | requiere | `sintesis` | linear systems and decompositions |
| [[Elementary mathematics]] | [[Physics for computing]] | requiere | `sintesis` | University Physics uses algebra and trigonometry from ch. 1 (units and vectors) |
| [[Physics for computing]] | [[Circuits and electronics]] | requiere | `sintesis` | CE-CAE3 starts from electrical quantities |
| [[Calculus and analysis]] | [[Circuits and electronics]] | recomienda | `sintesis` | circuit analysis with differential equations |
| [[Logic and proof]] | [[Digital design]] | recomienda | `sintesis` | Boolean algebra |
| [[Circuits and electronics]] | [[Digital design]] | recomienda | `sintesis` | gates implemented with transistors (CE-CAE → CE-DIG) |
| [[Calculus and analysis]] | [[Digital design]] | completa | `fuente` | CS2023 AR, Mathematics Requirements: MSF-Calculus (required for the whole area) |
| [[Discrete mathematics]] | [[Digital design]] | completa | `fuente` | CS2023 AR, Mathematics Requirements: MSF-Discrete (required for the whole area) |
| [[Linear algebra]] | [[Digital design]] | completa | `fuente` | CS2023 AR, Mathematics Requirements: MSF-Linear (required for the whole area) |
| [[Probability and statistics]] | [[Digital design]] | completa | `fuente` | CS2023 AR, Mathematics Requirements: MSF-Probability (required for the whole area) |
| [[Calculus and analysis]] | [[Signals and systems]] | requiere | `sintesis` | transforms and integrals |
| [[Linear algebra]] | [[Signals and systems]] | recomienda | `sintesis` | linear systems |
| [[Digital design]] | [[Embedded and real-time systems]] | recomienda | `sintesis` | peripherals and logic |
| [[Computer architecture]] | [[Embedded and real-time systems]] | requiere | `sintesis` | CE-ESY builds on CE-CAO |
| [[Operating systems]] | [[Embedded and real-time systems]] | recomienda | `sintesis` | real-time scheduling |
| [[Discrete mathematics]] | [[Embedded and real-time systems]] | completa | `fuente` | CS2023 SPD, Mathematics Requirements: MSF-Discrete (required for the whole area) |
| [[Probability and statistics]] | [[Telecommunications and information theory]] | requiere | `inferencia` | entropy and channel capacity are defined with probability (Shannon 1948) |
| [[Signals and systems]] | [[Telecommunications and information theory]] | recomienda | `inferencia` | modulation and sampling |
| [[Calculus and analysis]] | [[Control and automation]] | requiere | `inferencia` | models with differential equations |
| [[Signals and systems]] | [[Control and automation]] | recomienda | `inferencia` | linear systems and transforms |
| [[Control and automation]] | [[Robotics]] | recomienda | `inferencia` | motion control |
| [[Linear algebra]] | [[Robotics]] | requiere | `inferencia` | coordinate transformations |
| [[Elementary mathematics]] | [[Programming fundamentals]] | recomienda | `decision` | school algebra is enough to start (functions and expressions); it need not be completed first |
| [[Discrete mathematics]] | [[Programming fundamentals]] | completa | `fuente` | CS2023 SDF, Mathematics Requirements: MSF-Discrete (required for the whole area) |
| [[Programming fundamentals]] | [[Algorithms and data structures]] | requiere | `sintesis` | OSSU, TYCS and MIT put programming before algorithms |
| [[Discrete mathematics]] | [[Algorithms and data structures]] | completa | `fuente` | CS2023 AL, Mathematics Requirements |
| [[Algorithms and data structures]] | [[Theory of computation]] | recomienda | `sintesis` | complexity compares algorithms |
| [[Logic and proof]] | [[Theory of computation]] | requiere | `inferencia` | CS2023 AL requires MSF-Discrete, which includes logic; the direct dependency on logic is an inference |
| [[Discrete mathematics]] | [[Theory of computation]] | completa | `fuente` | CS2023 AL, Mathematics Requirements: MSF-Discrete (required for the whole area) |
| [[Programming fundamentals]] | [[Programming paradigms and languages]] | requiere | `sintesis` | OSSU core programming |
| [[Discrete mathematics]] | [[Programming paradigms and languages]] | completa | `fuente` | CS2023 FPL, Mathematics Requirements: MSF-Discrete (required for the whole area) |
| [[Probability and statistics]] | [[Programming paradigms and languages]] | completa | `fuente` | CS2023 FPL, Mathematics Requirements: MSF-Probability (required for the whole area) |
| [[Programming paradigms and languages]] | [[Compilers and language implementation]] | requiere | `sintesis` | you implement what you know how to use |
| [[Theory of computation]] | [[Compilers and language implementation]] | recomienda | `sintesis` | automata and grammars underpin lexical and syntax analysis |
| [[Discrete mathematics]] | [[Compilers and language implementation]] | completa | `fuente` | CS2023 FPL, Mathematics Requirements: MSF-Discrete (required for the whole area) |
| [[Probability and statistics]] | [[Compilers and language implementation]] | completa | `fuente` | CS2023 FPL, Mathematics Requirements: MSF-Probability (required for the whole area) |
| [[Digital design]] | [[Computer architecture]] | recomienda | `sintesis` | Nand2Tetris and MIT 6.191 build the CPU from logic |
| [[Programming fundamentals]] | [[Computer architecture]] | requiere | `sintesis` | TYCS |
| [[Calculus and analysis]] | [[Computer architecture]] | completa | `fuente` | CS2023 AR, Mathematics Requirements: MSF-Calculus (required for the whole area) |
| [[Discrete mathematics]] | [[Computer architecture]] | completa | `fuente` | CS2023 AR, Mathematics Requirements: MSF-Discrete (required for the whole area) |
| [[Linear algebra]] | [[Computer architecture]] | completa | `fuente` | CS2023 AR, Mathematics Requirements: MSF-Linear (required for the whole area) |
| [[Probability and statistics]] | [[Computer architecture]] | completa | `fuente` | CS2023 AR, Mathematics Requirements: MSF-Probability (required for the whole area) |
| [[Computer architecture]] | [[Systems fundamentals]] | recomienda | `sintesis` | SF integrates hardware and software |
| [[Discrete mathematics]] | [[Systems fundamentals]] | completa | `fuente` | CS2023 SF, Mathematics Requirements: MSF-Discrete (required for the whole area) |
| [[Linear algebra]] | [[Systems fundamentals]] | completa | `fuente` | CS2023 SF, Mathematics Requirements: MSF-Linear (required for the whole area) |
| [[Probability and statistics]] | [[Systems fundamentals]] | completa | `fuente` | CS2023 SF, Mathematics Requirements: MSF-Probability (required for the whole area) |
| [[Computer architecture]] | [[Operating systems]] | requiere | `sintesis` | TYCS: architecture before OS |
| [[Discrete mathematics]] | [[Operating systems]] | completa | `fuente` | CS2023 OS, Mathematics Requirements: MSF-Discrete |
| [[Operating systems]] | [[Networking and communication]] | recomienda | `sintesis` | TYCS orders OS before networking; sockets and stacks live in the kernel |
| [[Probability and statistics]] | [[Networking and communication]] | completa | `fuente` | CS2023 NC, Mathematics Requirements |
| [[Discrete mathematics]] | [[Networking and communication]] | completa | `fuente` | CS2023 NC, Mathematics Requirements: MSF-Discrete (required for the whole area) |
| [[Linear algebra]] | [[Networking and communication]] | completa | `fuente` | CS2023 NC, Mathematics Requirements: MSF-Linear (required for the whole area) |
| [[Operating systems]] | [[Parallel and distributed computing]] | requiere | `sintesis` | concurrency in the OS (CS2023 OS-Concurrency → PDC) |
| [[Networking and communication]] | [[Parallel and distributed computing]] | recomienda | `sintesis` | communication between nodes |
| [[Algorithms and data structures]] | [[Parallel and distributed computing]] | recomienda | `sintesis` | PDC-Algorithms |
| [[Discrete mathematics]] | [[Parallel and distributed computing]] | completa | `fuente` | CS2023 PDC, Mathematics Requirements: MSF-Discrete (required for the whole area) |
| [[Algorithms and data structures]] | [[Data management]] | recomienda | `sintesis` | indexes = data structures |
| [[Discrete mathematics]] | [[Data management]] | completa | `fuente` | CS2023 DM, Mathematics Requirements (relational algebra) |
| [[Algorithms and data structures]] | [[Artificial intelligence]] | requiere | `sintesis` | search |
| [[Probability and statistics]] | [[Artificial intelligence]] | completa | `fuente` | CS2023 AI, Mathematics Requirements |
| [[Linear algebra]] | [[Artificial intelligence]] | completa | `fuente` | CS2023 AI, Mathematics Requirements |
| [[Calculus and analysis]] | [[Artificial intelligence]] | recomienda | `sintesis` | gradient-based optimisation |
| [[Discrete mathematics]] | [[Artificial intelligence]] | completa | `fuente` | CS2023 AI, Mathematics Requirements: MSF-Discrete (required for the whole area) |
| [[Linear algebra]] | [[Graphics and interactive techniques]] | requiere | `fuente` | CS2023 GIT, Mathematics Requirements |
| [[Calculus and analysis]] | [[Graphics and interactive techniques]] | recomienda | `sintesis` | lighting and animation |
| [[Calculus and analysis]] | [[Graphics and interactive techniques]] | completa | `fuente` | CS2023 GIT, Mathematics Requirements: MSF-Calculus (required for the whole area) |
| [[Discrete mathematics]] | [[Graphics and interactive techniques]] | completa | `fuente` | CS2023 GIT, Mathematics Requirements: MSF-Discrete (required for the whole area) |
| [[Probability and statistics]] | [[Graphics and interactive techniques]] | completa | `fuente` | CS2023 GIT, Mathematics Requirements: MSF-Probability (required for the whole area) |
| [[Programming fundamentals]] | [[Human-computer interaction]] | recomienda | `sintesis` | prototyping |
| [[Probability and statistics]] | [[Human-computer interaction]] | recomienda | `sintesis` | evaluation with users |
| [[Probability and statistics]] | [[Human-computer interaction]] | completa | `fuente` | CS2023 HCI, Mathematics Requirements: MSF-Statistics (required for the whole area) |
| [[Operating systems]] | [[Security]] | recomienda | `sintesis` | isolation and access control |
| [[Networking and communication]] | [[Security]] | recomienda | `sintesis` | connection security (CSEC2017) |
| [[Discrete mathematics]] | [[Security]] | completa | `fuente` | CS2023 SEC, Mathematics Requirements (cryptography) |
| [[Probability and statistics]] | [[Security]] | completa | `fuente` | CS2023 SEC, Mathematics Requirements: MSF-Probability (required for the whole area) |
| [[Programming fundamentals]] | [[Specialized platforms]] | requiere | `sintesis` | SPD applies SDF to specific platforms |
| [[Networking and communication]] | [[Specialized platforms]] | recomienda | `sintesis` | web and mobile |
| [[Discrete mathematics]] | [[Specialized platforms]] | completa | `fuente` | CS2023 SPD, Mathematics Requirements: MSF-Discrete (required for the whole area) |
| [[Numerical analysis]] | [[Scientific computing]] | requiere | `inferencia` | numerical methods are the basis of simulation |
| [[Parallel and distributed computing]] | [[Scientific computing]] | recomienda | `inferencia` | high-performance computing |
| [[Linear algebra]] | [[Quantum computing]] | requiere | `inferencia` | states as vectors and gates as unitary matrices |
| [[Probability and statistics]] | [[Quantum computing]] | recomienda | `inferencia` | probabilistic measurement |
| [[Probability and statistics]] | [[Data science]] | requiere | `inferencia` | statistical inference |
| [[Data management]] | [[Data science]] | recomienda | `inferencia` | obtaining and preparing data |
| [[Algorithms and data structures]] | [[Bioinformatics and computational biology]] | requiere | `inferencia` | sequence alignment = dynamic programming |
| [[Probability and statistics]] | [[Bioinformatics and computational biology]] | recomienda | `inferencia` | probabilistic sequence models |
| [[Programming fundamentals]] | [[Requirements]] | recomienda | `decision` | it helps to know how to build something before specifying systems |
| [[Programming paradigms and languages]] | [[Software architecture and design]] | recomienda | `sintesis` | patterns and abstractions depend on the paradigm |
| [[Requirements]] | [[Software architecture and design]] | recomienda | `inferencia` | architecture responds to requirements (a reading of SWEBOK 2, not a declared prerequisite) |
| [[Programming fundamentals]] | [[Software construction]] | requiere | `inferencia` | software construction presupposes knowing how to program |
| [[Software construction]] | [[Testing and quality]] | requiere | `sintesis` | you test what has been built |
| [[Operating systems]] | [[Operations, maintenance and configuration]] | recomienda | `sintesis` | operating software is operating systems |
| [[Software construction]] | [[Operations, maintenance and configuration]] | requiere | `inferencia` | operating and maintaining requires built software |
| [[Probability and statistics]] | [[Software engineering economics]] | recomienda | `sintesis` | estimation under uncertainty |
| [[Security]] | [[Software security]] | requiere | `sintesis` | security fundamentals (CS2023 SEC) |
| [[Software construction]] | [[Software security]] | requiere | `sintesis` | you secure what you build |
| [[Requirements]] | [[Systems engineering]] | recomienda | `inferencia` | system requirements precede software requirements |
| [[Probability and statistics]] | [[Scientific method and empirical research]] | recomienda | `inferencia` | empirical methods (SWEBOK 18.4) use statistical analysis (18.5) |
| [[Learning how to learn]] | [[Cognitive science]] | recomienda | `decision` | study techniques apply results from cognitive psychology |

## D. Units NOT taken literally from a source

Own synthesis or decisions: check them against the listed sources.

| Unit | Provenance | Origin |
|---|---|---|
| [[MEL-01 - Numbers and operations]] | `sintesis` | Own unit (sintesis) based on: OpenStax Prealgebra 2e ch. 1, 3-7 |
| [[MEL-02 - Algebraic language and linear equations]] | `sintesis` | Own unit (sintesis) based on: OpenStax Prealgebra 2e ch. 2 and 8, Elementary Algebra 2e ch. 2-3 |
| [[MEL-03 - Graphs and systems of linear equations]] | `sintesis` | Own unit (sintesis) based on: OpenStax Elementary Algebra 2e ch. 4-5 |
| [[MEL-04 - Polynomials, factoring and rational expressions]] | `sintesis` | Own unit (sintesis) based on: OpenStax Elementary Algebra 2e ch. 6-8 |
| [[MEL-05 - Roots and quadratic equations]] | `sintesis` | Own unit (sintesis) based on: OpenStax Elementary Algebra 2e ch. 9-10 |
| [[MEL-06 - Functions]] | `sintesis` | Own unit (sintesis) based on: OpenStax Precalculus 2e ch. 1-3 |
| [[MEL-07 - Exponential and logarithmic functions]] | `sintesis` | Own unit (sintesis) based on: OpenStax Precalculus 2e ch. 4 |
| [[MEL-08 - Trigonometry]] | `sintesis` | Own unit (sintesis) based on: OpenStax Precalculus 2e ch. 5-8 |
| [[MEL-09 - Geometry and analytic geometry]] | `sintesis` | Own unit (sintesis) based on: OpenStax Prealgebra 2e ch. 9, Precalculus 2e ch. 10 |
| [[MEL-10 - Sequences, counting and elementary probability]] | `sintesis` | Own unit (sintesis) based on: OpenStax Precalculus 2e ch. 11 |
| [[CAL-02 - Multivariable calculus and optimisation]] | `sintesis` | Own unit (sintesis) based on: MIT 18.02 (OCW), CS2023 AI Mathematics Requirements |
| [[CAL-03 - Differential equations]] | `sintesis` | Own unit (sintesis) based on: MIT 18.03 (OCW), CE2016 CE-SGP |
| [[NUM-02 - Fundamental numerical methods]] | `sintesis` | Own unit (sintesis) based on: MSC2020 65 |
| [[FIS-01 - Electricity and magnetism]] | `sintesis` | Own unit (sintesis) based on: Feynman Lectures on Physics vol. II, PhySH |
| [[FIS-02 - Waves and signal propagation]] | `sintesis` | Own unit (sintesis) based on: Feynman Lectures on Physics vol. I |
| [[FIS-03 - Semiconductor physics]] | `sintesis` | Own unit (sintesis) based on: Feynman Lectures on Physics vol. III, CE2016 CE-CAE |
| [[FIS-04 - Thermodynamics and physical limits of computation]] | `decision` | Own unit (decision) based on: Landauer 1961 |
| [[ELE-04 - Circuit analysis]] | `sintesis` | Own unit (sintesis) based on: CE2016 CE-CAE, MIT 6.002 (OCW) |
| [[ELE-05 - Semiconductor devices and analog circuits]] | `sintesis` | Own unit (sintesis) based on: CE2016 CE-CAE |
| [[DIG-02 - Sequential logic and state machines]] | `sintesis` | Own unit (sintesis) based on: CE2016 CE-DIG |
| [[DIG-03 - Hardware description languages and FPGAs]] | `sintesis` | Own unit (sintesis) based on: CE2016 CE-DIG |
| [[SEN-01 - Signals and linear systems]] | `sintesis` | Own unit (sintesis) based on: CE2016 CE-SGP |
| [[SEN-02 - Sampling and quantization]] | `sintesis` | Own unit (sintesis) based on: CE2016 CE-SGP, Shannon 1949 |
| [[SEN-03 - Frequency analysis and filtering]] | `sintesis` | Own unit (sintesis) based on: CE2016 CE-SGP |
| [[EMB-01 - Microcontrollers and peripherals]] | `sintesis` | Own unit (sintesis) based on: CE2016 CE-ESY |
| [[EMB-02 - Real-time operating systems]] | `sintesis` | Own unit (sintesis) based on: CE2016 CE-ESY |
| [[HIS-01 - Theoretical foundations (1936-1950)]] | `sintesis` | Own unit (sintesis) based on: Turing 1936, Shannon 1948, von Neumann 1945, Computer History Museum |
| [[HIS-02 - Languages, operating systems and the software industry (1950-1975)]] | `sintesis` | Own unit (sintesis) based on: Computer History Museum |
| [[HIS-03 - Microprocessors, personal computing and the Internet (1970-1995)]] | `sintesis` | Own unit (sintesis) based on: Computer History Museum |
| [[HIS-04 - Web, mobile, cloud and deep learning (1990-2026)]] | `sintesis` | Own unit (sintesis) based on: Computer History Museum |
| [[INV-01 - Literature review and critical reading]] | `sintesis` | Own unit (sintesis) based on: Hamming 1986, MMAT 2018 (vfinal-notebook-guia) |
| [[APR-04 - Metacognition and deliberate practice]] | `sintesis` | Own unit (sintesis) based on: Macnamara et al. 2014, Prather et al. 2024 |
| [[LEC-01 - Reading papers and technical documentation]] | `sintesis` | Own unit (sintesis) based on: Keshav 2007 (How to Read a Paper) |
| [[LEC-02 - Writing to think and to communicate]] | `sintesis` | Own unit (sintesis) based on: Pólya 1945, Knuth 1984 |
| [[LEC-03 - Research notebook, error log and own diagrams]] | `decision` | Own unit (decision) based on: Luhmann-Archiv, Hamming 1986 |
%% gen:fin %%
