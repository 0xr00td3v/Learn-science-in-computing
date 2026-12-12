---
id: redes-y-comunicaciones
tipo: area
titulo: Networking and communication
orden: 9
procedencia: sintesis
prerrequisitos:
- sistemas-operativos
- probabilidad-y-estadistica
- matematicas-discretas
- algebra-lineal
requiere: []
recomienda:
- sistemas-operativos
completa_con:
- algebra-lineal
- matematicas-discretas
- probabilidad-y-estadistica
cobertura: profunda
correspondencias:
- CS2023 NC
- CE2016 CE-NWK
- SWEBOK 16.7
- CCS2012 Networks
- TYCS networking
- CSEC2017 Connection Security
estado: sin-empezar
---

# Networking and communication

%% gen:inicio %%
> [!info] Card
> **Branch:** [[Computer science]] · **Provenance:** `sintesis` · **Coverage:** `profunda` — units with verbatim topics or objectives from a source

## Mappings

*Reading level: P primary source read · S secondary sources only · F verified metadata · ? pending.*

| Framework | Item | Level |
|---|---|---|
| CS2023 | NC | P |
| CE2016 | CE-NWK | P |
| SWEBOK | 16.7 | P |
| CCS2012 | Networks | S |
| TYCS | networking | S |
| CSEC2017 | Connection Security | S |

## Prerequisites

*Kind: requiere = needed to start · recomienda = advisable before going deeper · completa = needed to complete the whole area, not to start. 'See also' relations are never prerequisites.*

| Previous area | Kind | Basis | Rationale |
|---|---|---|---|
| [[Operating systems]] | recomienda | `sintesis` | TYCS orders OS before networking; sockets and stacks live in the kernel |
| [[Probability and statistics]] | completa | `fuente` | CS2023 NC, Mathematics Requirements |
| [[Discrete mathematics]] | completa | `fuente` | CS2023 NC, Mathematics Requirements: MSF-Discrete (required for the whole area) |
| [[Linear algebra]] | completa | `fuente` | CS2023 NC, Mathematics Requirements: MSF-Linear (required for the whole area) |

## Unlocks

- [[Parallel and distributed computing]]
- [[Security]]
- [[Specialized platforms]]

## Units

- [[NC-Fundamentals - Fundamentals]] · `NC-Fundamentals`
- [[NC-Applications - Networked Applications]] · `NC-Applications`
- [[NC-Reliability - Reliability Support]] · `NC-Reliability`
- [[NC-Routing - Routing and Forwarding]] · `NC-Routing`
- [[NC-SingleHop - Single Hop Communication]] · `NC-SingleHop`
- [[NC-Security - Network Security]] · `NC-Security`
- [[NC-Mobility - Mobility]] · `NC-Mobility`
- [[NC-Emerging - Emerging Topics]] · `NC-Emerging`

## Questions to start investigating

*Proposals (provenance decision): drop or rewrite them. Deliberately unanswered.*

- How does a packet reach the other side of the world when nobody knows the whole route?
- What guarantees does TCP give and what does it pay for them?
- Why is the network where partial failures show most?

## Sources to investigate

- [[cerf-kahn-1974|A Protocol for Packet Network Intercommunication]] · access: restringido
- [[kurose-ross8|Computer Networking (RENTAL EDITION)]] · access: restringido
- [[peterson-davie|Computer Networks: A Systems Approach (6th Edition) - Computer Networks: A Systems Approach Version 6.2-dev documentation]] · access: abierto
- [[rfc8446|Internet Engineering Task Force (IETF) E. Rescorla Request for Comments: 8446 Mozilla Obsoletes: 5077 , 5246 , 6961 Augu]] · access: abierto
- [[rfc9000|RFC 9000: QUIC: A UDP-Based Multiplexed and Secure Transport]] · access: abierto
- [[rfc9293|RFC 9293: Transmission Control Protocol (TCP)]] · access: abierto
- [[saltzer-1984|End-to-end arguments in system design]] · access: restringido

## Current research

*Where advances in this area are published today (not all peer-reviewed).*

- [arXiv cs.NI — recent](https://arxiv.org/list/cs.NI/recent)

## Map

![[map - redes-y-comunicaciones.svg]]

Editable version: [[map - redes-y-comunicaciones.canvas]]
%% gen:fin %%

## My journey

- 
