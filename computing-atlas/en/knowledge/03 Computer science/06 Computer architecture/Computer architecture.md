---
id: arquitectura-de-computadores
tipo: area
titulo: Computer architecture
orden: 6
procedencia: sintesis
prerrequisitos:
- diseno-digital
- fundamentos-de-programacion
- calculo-y-analisis
- matematicas-discretas
- algebra-lineal
- probabilidad-y-estadistica
requiere:
- fundamentos-de-programacion
recomienda:
- diseno-digital
completa_con:
- algebra-lineal
- calculo-y-analisis
- matematicas-discretas
- probabilidad-y-estadistica
cobertura: profunda
correspondencias:
- CS2023 AR
- CE2016 CE-CAO
- SWEBOK 16.2
- CCS2012 Computer systems organization
- TYCS architecture
- MIT 6.191
- OSSU core systems
estado: sin-empezar
---

# Computer architecture

%% gen:inicio %%
> [!info] Card
> **Branch:** [[Computer science]] · **Provenance:** `sintesis` · **Coverage:** `profunda` — units with verbatim topics or objectives from a source

## Mappings

*Reading level: P primary source read · S secondary sources only · F verified metadata · ? pending.*

| Framework | Item | Level |
|---|---|---|
| CS2023 | AR | P |
| CE2016 | CE-CAO | P |
| SWEBOK | 16.2 | P |
| CCS2012 | Computer systems organization | S |
| TYCS | architecture | S |
| MIT | 6.191 | S |
| OSSU | core systems | P |

## Prerequisites

*Kind: requiere = needed to start · recomienda = advisable before going deeper · completa = needed to complete the whole area, not to start. 'See also' relations are never prerequisites.*

| Previous area | Kind | Basis | Rationale |
|---|---|---|---|
| [[Digital design]] | recomienda | `sintesis` | Nand2Tetris and MIT 6.191 build the CPU from logic |
| [[Programming fundamentals]] | requiere | `sintesis` | TYCS |
| [[Calculus and analysis]] | completa | `fuente` | CS2023 AR, Mathematics Requirements: MSF-Calculus (required for the whole area) |
| [[Discrete mathematics]] | completa | `fuente` | CS2023 AR, Mathematics Requirements: MSF-Discrete (required for the whole area) |
| [[Linear algebra]] | completa | `fuente` | CS2023 AR, Mathematics Requirements: MSF-Linear (required for the whole area) |
| [[Probability and statistics]] | completa | `fuente` | CS2023 AR, Mathematics Requirements: MSF-Probability (required for the whole area) |

## Unlocks

- [[Embedded and real-time systems]]
- [[Systems fundamentals]]
- [[Operating systems]]

## Units

- [[AR-Representation - Machine-Level Data Representation]] · `AR-Representation`
- [[AR-Assembly - Assembly Level Machine Organization]] · `AR-Assembly`
- [[AR-Memory - Memory Hierarchy]] · `AR-Memory`
- [[AR-IO - Interfacing and Communication]] · `AR-IO`
- [[AR-Organization - Functional Organization]] · `AR-Organization`
- [[AR-Heterogeneity - Heterogeneous Architectures]] · `AR-Heterogeneity`
- [[AR-Security - Secure Processor Architectures]] · `AR-Security`
- [[AR-Quantum - Quantum Architectures]] · `AR-Quantum`
- [[AR-SEP - Sustainability Issues]] · `AR-SEP`

## Questions to start investigating

*Proposals (provenance decision): drop or rewrite them. Deliberately unanswered.*

- What does the CPU do in each clock cycle when executing an instruction?
- Why is memory, not computation, usually the bottleneck?
- Which trade-offs separate a RISC from a CISC architecture?

## Sources to investigate

- [[csapp3|Computer Systems: A Programmer's Perspective (3rd Edition)]] · access: restringido
- [[goldberg-float|What every computer scientist should know about floating-point arithmetic]] · access: restringido
- [[harris-ddca-riscv|Digital Design and Computer Architecture: RISC-V Edition]] · access: restringido
- [[nand2tetris|Home – nand2tetris]] · access: abierto
- [[patterson-hennessy-riscv|Computer Organization and Design RISC-V Edition: The Hardware Software Interface]] · access: restringido
- [[von-neumann-1945|First draft of a report on the EDVAC]] · access: restringido

## Current research

*Where advances in this area are published today (not all peer-reviewed).*

- [arXiv cs.AR — recent](https://arxiv.org/list/cs.AR/recent)

## Map

![[map - arquitectura-de-computadores.svg]]

Editable version: [[map - arquitectura-de-computadores.canvas]]
%% gen:fin %%

## My journey

- 
