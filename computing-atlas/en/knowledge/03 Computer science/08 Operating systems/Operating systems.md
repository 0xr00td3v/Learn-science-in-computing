---
id: sistemas-operativos
tipo: area
titulo: Operating systems
orden: 8
procedencia: sintesis
prerrequisitos:
- arquitectura-de-computadores
- matematicas-discretas
requiere:
- arquitectura-de-computadores
recomienda: []
completa_con:
- matematicas-discretas
cobertura: profunda
correspondencias:
- CS2023 OS
- SWEBOK 16.5
- CE2016 CE-SRM
- CCS2012 Software and its engineering (operating systems)
- TYCS operating systems
- OSSU core systems
estado: sin-empezar
---

# Operating systems

%% gen:inicio %%
> [!info] Card
> **Branch:** [[Computer science]] · **Provenance:** `sintesis` · **Coverage:** `profunda` — units with verbatim topics or objectives from a source

## Mappings

*Reading level: P primary source read · S secondary sources only · F verified metadata · ? pending.*

| Framework | Item | Level |
|---|---|---|
| CS2023 | OS | P |
| SWEBOK | 16.5 | P |
| CE2016 | CE-SRM | P |
| CCS2012 | Software and its engineering (operating systems) | S |
| TYCS | operating systems | S |
| OSSU | core systems | P |

## Prerequisites

*Kind: requiere = needed to start · recomienda = advisable before going deeper · completa = needed to complete the whole area, not to start. 'See also' relations are never prerequisites.*

| Previous area | Kind | Basis | Rationale |
|---|---|---|---|
| [[Computer architecture]] | requiere | `sintesis` | TYCS: architecture before OS |
| [[Discrete mathematics]] | completa | `fuente` | CS2023 OS, Mathematics Requirements: MSF-Discrete |

## Unlocks

- [[Embedded and real-time systems]]
- [[Networking and communication]]
- [[Parallel and distributed computing]]
- [[Security]]
- [[Operations, maintenance and configuration]]

## Units

- [[OS-Purpose - Role and Purpose of Operating Systems]] · `OS-Purpose`
- [[OS-Principles - Principles of Operating System]] · `OS-Principles`
- [[OS-Concurrency - Concurrency]] · `OS-Concurrency`
- [[OS-Protection - Protection and Safety]] · `OS-Protection`
- [[OS-Scheduling - Scheduling]] · `OS-Scheduling`
- [[OS-Process - Process Model]] · `OS-Process`
- [[OS-Memory - Memory Management]] · `OS-Memory`
- [[OS-Devices - Device management]] · `OS-Devices`
- [[OS-Files - File Systems API and Implementation]] · `OS-Files`
- [[OS-Virtualization - Virtualization]] · `OS-Virtualization`
- [[OS-Faults - Fault tolerance]] · `OS-Faults`
- [[OS-SEP - Society, Ethics, and the Profession]] · `OS-SEP`

## Questions to start investigating

*Proposals (provenance decision): drop or rewrite them. Deliberately unanswered.*

- How does the system make each program believe it has the machine to itself?
- What exactly happens during a system call?
- Why does concurrency produce bugs that cannot be reproduced?

## Sources to investigate

- [[csapp3|Computer Systems: A Programmer's Perspective (3rd Edition)]] · access: restringido
- [[ostep|Operating Systems: Three Easy Pieces]] · access: abierto
- [[ritchie-thompson-1974|The UNIX time-sharing system]] · access: restringido

## Current research

*Where advances in this area are published today (not all peer-reviewed).*

- [arXiv cs.OS — recent](https://arxiv.org/list/cs.OS/recent)

## Map

![[map - sistemas-operativos.svg]]

Editable version: [[map - sistemas-operativos.canvas]]
%% gen:fin %%

## My journey

- 
