---
id: seguridad
tipo: area
titulo: Security
orden: 15
procedencia: sintesis
prerrequisitos:
- sistemas-operativos
- redes-y-comunicaciones
- matematicas-discretas
- probabilidad-y-estadistica
requiere: []
recomienda:
- redes-y-comunicaciones
- sistemas-operativos
completa_con:
- matematicas-discretas
- probabilidad-y-estadistica
cobertura: profunda
correspondencias:
- CS2023 SEC
- CSEC2017 (8 areas)
- SWEBOK 13
- CE2016 CE-SEC
- CCS2012 Security and privacy
estado: sin-empezar
---

# Security

%% gen:inicio %%
> [!info] Card
> **Branch:** [[Computer science]] · **Provenance:** `sintesis` · **Coverage:** `profunda` — units with verbatim topics or objectives from a source

## Mappings

*Reading level: P primary source read · S secondary sources only · F verified metadata · ? pending.*

| Framework | Item | Level |
|---|---|---|
| CS2023 | SEC | P |
| CSEC2017 | (8 areas) | S |
| SWEBOK | 13 | P |
| CE2016 | CE-SEC | P |
| CCS2012 | Security and privacy | S |

## Prerequisites

*Kind: requiere = needed to start · recomienda = advisable before going deeper · completa = needed to complete the whole area, not to start. 'See also' relations are never prerequisites.*

| Previous area | Kind | Basis | Rationale |
|---|---|---|---|
| [[Operating systems]] | recomienda | `sintesis` | isolation and access control |
| [[Networking and communication]] | recomienda | `sintesis` | connection security (CSEC2017) |
| [[Discrete mathematics]] | completa | `fuente` | CS2023 SEC, Mathematics Requirements (cryptography) |
| [[Probability and statistics]] | completa | `fuente` | CS2023 SEC, Mathematics Requirements: MSF-Probability (required for the whole area) |

## Unlocks

- [[Software security]]

## Units

- [[SEC-Foundations - Foundational Security]] · `SEC-Foundations`
- [[SEC-Coding - Secure Coding]] · `SEC-Coding`
- [[SEC-Crypto - Cryptography]] · `SEC-Crypto`
- [[SEC-Engineering - Security Analysis, Design, and Engineering]] · `SEC-Engineering`
- [[SEC-Forensics - Digital Forensics]] · `SEC-Forensics`
- [[SEC-Governance - Security Governance]] · `SEC-Governance`
- [[SEC-SEP - Society, Ethics, and the Profession]] · `SEC-SEP`

## Questions to start investigating

*Proposals (provenance decision): drop or rewrite them. Deliberately unanswered.*

- Who is a system protected against and what can that adversary do?
- Why does correct cryptography fail so often in practice?
- How is an incident investigated without destroying the evidence?

## Sources to investigate

- [[anderson-se3|Security Engineering - A Guide to Building Dependable Distributed Systems]] · access: abierto
- [[boneh-shoup|A Graduate Course in Applied Cryptography]] · access: abierto
- [[csec2017|Cybersecurity Curricula 2017: Curriculum Guidelines for Post-Secondary Degree Programs in Cybersecurity]] · access: abierto
- [[diffie-hellman-1976|New directions in cryptography]] · access: restringido
- [[fips203|Module-lattice-based key-encapsulation mechanism standard]] · access: abierto
- [[rfc8446|Internet Engineering Task Force (IETF) E. Rescorla Request for Comments: 8446 Mozilla Obsoletes: 5077 , 5246 , 6961 Augu]] · access: abierto
- [[sp800-207|Zero Trust Architecture]] · access: abierto
- [[thompson-1984|Reflections on trusting trust]] · access: restringido

## Current research

*Where advances in this area are published today (not all peer-reviewed).*

- [arXiv cs.CR — recent](https://arxiv.org/list/cs.CR/recent)

## Map

![[map - seguridad.svg]]

Editable version: [[map - seguridad.canvas]]
%% gen:fin %%

## My journey

- 
