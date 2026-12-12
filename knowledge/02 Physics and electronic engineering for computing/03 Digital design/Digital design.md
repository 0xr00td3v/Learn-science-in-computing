---
id: diseno-digital
tipo: area
titulo: Digital design
orden: 3
procedencia: sintesis
prerrequisitos:
- logica-y-demostracion
- circuitos-y-electronica
- calculo-y-analisis
- matematicas-discretas
- algebra-lineal
- probabilidad-y-estadistica
requiere: []
recomienda:
- circuitos-y-electronica
- logica-y-demostracion
completa_con:
- algebra-lineal
- calculo-y-analisis
- matematicas-discretas
- probabilidad-y-estadistica
cobertura: profunda
correspondencias:
- CE2016 CE-DIG
- CS2023 AR-Logic
- MIT 6.191
- OSSU core systems (Nand2Tetris)
estado: sin-empezar
---

# Digital design

%% gen:inicio %%
> [!info] Card
> **Branch:** [[Physics and electronic engineering for computing]] · **Provenance:** `sintesis` · **Coverage:** `profunda` — units with verbatim topics or objectives from a source

## Mappings

*Reading level: P primary source read · S secondary sources only · F verified metadata · ? pending.*

| Framework | Item | Level |
|---|---|---|
| CE2016 | CE-DIG | P |
| CS2023 | AR-Logic | P |
| MIT | 6.191 | S |
| OSSU | core systems (Nand2Tetris) | P |

## Prerequisites

*Kind: requiere = needed to start · recomienda = advisable before going deeper · completa = needed to complete the whole area, not to start. 'See also' relations are never prerequisites.*

| Previous area | Kind | Basis | Rationale |
|---|---|---|---|
| [[Logic and proof]] | recomienda | `sintesis` | Boolean algebra |
| [[Circuits and electronics]] | recomienda | `sintesis` | gates implemented with transistors (CE-CAE → CE-DIG) |
| [[Calculus and analysis]] | completa | `fuente` | CS2023 AR, Mathematics Requirements: MSF-Calculus (required for the whole area) |
| [[Discrete mathematics]] | completa | `fuente` | CS2023 AR, Mathematics Requirements: MSF-Discrete (required for the whole area) |
| [[Linear algebra]] | completa | `fuente` | CS2023 AR, Mathematics Requirements: MSF-Linear (required for the whole area) |
| [[Probability and statistics]] | completa | `fuente` | CS2023 AR, Mathematics Requirements: MSF-Probability (required for the whole area) |

## Unlocks

- [[Embedded and real-time systems]]
- [[Computer architecture]]

## Units

- [[AR-Logic - Digital Logic and Digital Systems]] · `AR-Logic`
- [[DIG-02 - Sequential logic and state machines]] · `DIG-02`
- [[DIG-03 - Hardware description languages and FPGAs]] · `DIG-03`

## Questions to start investigating

*Proposals (provenance decision): drop or rewrite them. Deliberately unanswered.*

- How do you build memory out of gates that remember nothing?
- What limits the speed of a synchronous circuit?
- What changes when hardware is described with a language instead of drawn?

## Sources to investigate

- [[harris-ddca-riscv|Digital Design and Computer Architecture: RISC-V Edition]] · access: restringido
- [[nand2tetris|Home – nand2tetris]] · access: abierto
- [[shannon-1938|A symbolic analysis of relay and switching circuits]] · access: restringido

## Current research

*Where advances in this area are published today (not all peer-reviewed).*

- [arXiv cs.AR — recent](https://arxiv.org/list/cs.AR/recent)

## Map

![[map - diseno-digital.svg]]

Editable version: [[map - diseno-digital.canvas]]
%% gen:fin %%

## My journey

- 
