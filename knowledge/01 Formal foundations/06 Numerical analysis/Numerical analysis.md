---
id: analisis-numerico
tipo: area
titulo: Numerical analysis
orden: 6
procedencia: sintesis
prerrequisitos:
- calculo-y-analisis
- algebra-lineal
requiere:
- algebra-lineal
- calculo-y-analisis
recomienda: []
completa_con: []
cobertura: profunda
correspondencias:
- SWEBOK 17.10
- MSC2020 65
- CS2023 AR-Representation (coma flotante)
estado: sin-empezar
---

# Numerical analysis

%% gen:inicio %%
> [!info] Card
> **Branch:** [[Formal foundations]] · **Provenance:** `sintesis` · **Coverage:** `profunda` — units with verbatim topics or objectives from a source

## Mappings

*Reading level: P primary source read · S secondary sources only · F verified metadata · ? pending.*

| Framework | Item | Level |
|---|---|---|
| SWEBOK | 17.10 | P |
| MSC2020 | 65 | S |
| CS2023 | AR-Representation (coma flotante) | P |

## Prerequisites

*Kind: requiere = needed to start · recomienda = advisable before going deeper · completa = needed to complete the whole area, not to start. 'See also' relations are never prerequisites.*

| Previous area | Kind | Basis | Rationale |
|---|---|---|---|
| [[Calculus and analysis]] | requiere | `sintesis` | numerical methods approximate objects from analysis |
| [[Linear algebra]] | requiere | `sintesis` | linear systems and decompositions |

## Unlocks

- [[Scientific computing]]

## Units

- [[SWE 17.10 - Numerical Precision, Accuracy, and Error]] · `SWE 17.10`
- [[NUM-02 - Fundamental numerical methods]] · `NUM-02`

## Questions to start investigating

*Proposals (provenance decision): drop or rewrite them. Deliberately unanswered.*

- Why is 0.1 + 0.2 not 0.3 in almost every language?
- When does a correct algorithm give numerically useless results?
- How are the errors of a simulation bounded?

## Sources to investigate

- [[concrete-math|Concrete mathematics: a foundation for computer science]] · access: restringido
- [[goldberg-float|What every computer scientist should know about floating-point arithmetic]] · access: restringido
- [[higham-accuracy|Accuracy and Stability of Numerical Algorithms: Second Edition]] · access: restringido

## Current research

*Where advances in this area are published today (not all peer-reviewed).*

- [arXiv math.NA — recent](https://arxiv.org/list/math.NA/recent)

## Map

![[map - analisis-numerico.svg]]

Editable version: [[map - analisis-numerico.canvas]]
%% gen:fin %%

## My journey

- 
