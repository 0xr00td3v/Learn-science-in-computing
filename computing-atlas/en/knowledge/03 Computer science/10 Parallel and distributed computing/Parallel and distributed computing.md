---
id: computacion-paralela-y-distribuida
tipo: area
titulo: Parallel and distributed computing
orden: 10
procedencia: sintesis
prerrequisitos:
- sistemas-operativos
- redes-y-comunicaciones
- algoritmos-y-estructuras-de-datos
- matematicas-discretas
requiere:
- sistemas-operativos
recomienda:
- algoritmos-y-estructuras-de-datos
- redes-y-comunicaciones
completa_con:
- matematicas-discretas
cobertura: profunda
correspondencias:
- CS2023 PDC
- TYCS distributed systems
- CCS2012 Computing methodologies (parallel)
- OSSU advanced systems
estado: sin-empezar
---

# Parallel and distributed computing

%% gen:inicio %%
> [!info] Card
> **Branch:** [[Computer science]] · **Provenance:** `sintesis` · **Coverage:** `profunda` — units with verbatim topics or objectives from a source

## Mappings

*Reading level: P primary source read · S secondary sources only · F verified metadata · ? pending.*

| Framework | Item | Level |
|---|---|---|
| CS2023 | PDC | P |
| TYCS | distributed systems | S |
| CCS2012 | Computing methodologies (parallel) | S |
| OSSU | advanced systems | P |

## Prerequisites

*Kind: requiere = needed to start · recomienda = advisable before going deeper · completa = needed to complete the whole area, not to start. 'See also' relations are never prerequisites.*

| Previous area | Kind | Basis | Rationale |
|---|---|---|---|
| [[Operating systems]] | requiere | `sintesis` | concurrency in the OS (CS2023 OS-Concurrency → PDC) |
| [[Networking and communication]] | recomienda | `sintesis` | communication between nodes |
| [[Algorithms and data structures]] | recomienda | `sintesis` | PDC-Algorithms |
| [[Discrete mathematics]] | completa | `fuente` | CS2023 PDC, Mathematics Requirements: MSF-Discrete (required for the whole area) |

## Unlocks

- [[Scientific computing]]

## Units

- [[PDC-Programs - Programs]] · `PDC-Programs`
- [[PDC-Communication - Communication]] · `PDC-Communication`
- [[PDC-Coordination - Coordination]] · `PDC-Coordination`
- [[PDC-Evaluation - Evaluation]] · `PDC-Evaluation`
- [[PDC-Algorithms - Algorithms]] · `PDC-Algorithms`

## Questions to start investigating

*Proposals (provenance decision): drop or rewrite them. Deliberately unanswered.*

- Why does adding machines not always speed a system up?
- What can and cannot be guaranteed when messages are lost or arrive late?
- How do several machines agree without a common clock?

## Sources to investigate

- [[ddia|Designing Data-Intensive Applications: The Big Ideas Behind Reliable, Scalable, and Maintainable Systems]] · access: restringido
- [[dean-ghemawat-2008|MapReduce: simplified data processing on large clusters]] · access: restringido
- [[lamport-1978|Time, clocks, and the ordering of events in a distributed system]] · access: restringido
- [[lamport-1998|The part-time parliament]] · access: restringido
- [[raft-2014|Raft Consensus Algorithm]] · access: abierto
- [[van-steen-ds|DISTRIBUTED-SYSTEMS.NET - Maarten van Steen]] · access: abierto

## Current research

*Where advances in this area are published today (not all peer-reviewed).*

- [arXiv cs.DC — recent](https://arxiv.org/list/cs.DC/recent)

## Map

![[map - computacion-paralela-y-distribuida.svg]]

Editable version: [[map - computacion-paralela-y-distribuida.canvas]]
%% gen:fin %%

## My journey

- 
