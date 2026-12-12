---
id: sistemas-embebidos
tipo: area
titulo: Embedded and real-time systems
orden: 5
procedencia: sintesis
prerrequisitos:
- diseno-digital
- arquitectura-de-computadores
- sistemas-operativos
- matematicas-discretas
requiere:
- arquitectura-de-computadores
recomienda:
- diseno-digital
- sistemas-operativos
completa_con:
- matematicas-discretas
cobertura: profunda
correspondencias:
- CE2016 CE-ESY
- CS2023 SPD-Embedded SPD-Robot
- CSEC2017 Component Security
estado: sin-empezar
---

# Embedded and real-time systems

%% gen:inicio %%
> [!info] Card
> **Branch:** [[Physics and electronic engineering for computing]] · **Provenance:** `sintesis` · **Coverage:** `profunda` — units with verbatim topics or objectives from a source

## Mappings

*Reading level: P primary source read · S secondary sources only · F verified metadata · ? pending.*

| Framework | Item | Level |
|---|---|---|
| CE2016 | CE-ESY | P |
| CS2023 | SPD-Embedded SPD-Robot | P |
| CSEC2017 | Component Security | S |

## Prerequisites

*Kind: requiere = needed to start · recomienda = advisable before going deeper · completa = needed to complete the whole area, not to start. 'See also' relations are never prerequisites.*

| Previous area | Kind | Basis | Rationale |
|---|---|---|---|
| [[Digital design]] | recomienda | `sintesis` | peripherals and logic |
| [[Computer architecture]] | requiere | `sintesis` | CE-ESY builds on CE-CAO |
| [[Operating systems]] | recomienda | `sintesis` | real-time scheduling |
| [[Discrete mathematics]] | completa | `fuente` | CS2023 SPD, Mathematics Requirements: MSF-Discrete (required for the whole area) |

## Units

- [[SPD-Embedded - Embedded Platforms]] · `SPD-Embedded`
- [[SPD-Robot - Robot Platforms]] · `SPD-Robot`
- [[EMB-01 - Microcontrollers and peripherals]] · `EMB-01`
- [[EMB-02 - Real-time operating systems]] · `EMB-02`

## Questions to start investigating

*Proposals (provenance decision): drop or rewrite them. Deliberately unanswered.*

- What does it mean for a system to be late even if it computes correctly?
- How do you debug a program running on a chip with no screen?
- What changes when software controls something physical that can fail?

## Sources to investigate

- [[white-embedded|Making Embedded Systems: Design Patterns for Great Software]] · access: restringido

## Current research

*Where advances in this area are published today (not all peer-reviewed).*

- [arXiv eess.SY — recent](https://arxiv.org/list/eess.SY/recent)
- [arXiv cs.RO — recent](https://arxiv.org/list/cs.RO/recent)

## Map

![[map - sistemas-embebidos.svg]]

Editable version: [[map - sistemas-embebidos.canvas]]
%% gen:fin %%

## My journey

- 
