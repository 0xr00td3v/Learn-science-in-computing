---
id: compiladores-e-implementacion
tipo: area
titulo: Compilers and language implementation
orden: 5
procedencia: sintesis
prerrequisitos:
- paradigmas-y-lenguajes
- teoria-de-la-computacion
- matematicas-discretas
- probabilidad-y-estadistica
requiere:
- paradigmas-y-lenguajes
recomienda:
- teoria-de-la-computacion
completa_con:
- matematicas-discretas
- probabilidad-y-estadistica
cobertura: profunda
correspondencias:
- CS2023 FPL-Translation..FPL-Methodologies
- TYCS languages and compilers
- CCS2012 Compilers
estado: sin-empezar
---

# Compilers and language implementation

%% gen:inicio %%
> [!info] Card
> **Branch:** [[Computer science]] · **Provenance:** `sintesis` · **Coverage:** `profunda` — units with verbatim topics or objectives from a source

## Mappings

*Reading level: P primary source read · S secondary sources only · F verified metadata · ? pending.*

| Framework | Item | Level |
|---|---|---|
| CS2023 | FPL-Translation..FPL-Methodologies | P |
| TYCS | languages and compilers | S |
| CCS2012 | Compilers | S |

## Prerequisites

*Kind: requiere = needed to start · recomienda = advisable before going deeper · completa = needed to complete the whole area, not to start. 'See also' relations are never prerequisites.*

| Previous area | Kind | Basis | Rationale |
|---|---|---|---|
| [[Programming paradigms and languages]] | requiere | `sintesis` | you implement what you know how to use |
| [[Theory of computation]] | recomienda | `sintesis` | automata and grammars underpin lexical and syntax analysis |
| [[Discrete mathematics]] | completa | `fuente` | CS2023 FPL, Mathematics Requirements: MSF-Discrete (required for the whole area) |
| [[Probability and statistics]] | completa | `fuente` | CS2023 FPL, Mathematics Requirements: MSF-Probability (required for the whole area) |

## Units

- [[FPL-Translation - Language Translation and Execution]] · `FPL-Translation`
- [[FPL-Abstraction - Program Abstraction and Representation]] · `FPL-Abstraction`
- [[FPL-Syntax - Syntax Analysis]] · `FPL-Syntax`
- [[FPL-Semantics - Compiler Semantic Analysis]] · `FPL-Semantics`
- [[FPL-Analysis - Program Analysis and Analyzers]] · `FPL-Analysis`
- [[FPL-Code - Code Generation]] · `FPL-Code`
- [[FPL-Systems - Systems Execution and Memory Model]] · `FPL-Systems`
- [[FPL-Formalism - Formal Semantics]] · `FPL-Formalism`
- [[FPL-Methodologies - Formal Development Methodologies]] · `FPL-Methodologies`

## Questions to start investigating

*Proposals (provenance decision): drop or rewrite them. Deliberately unanswered.*

- What happens, step by step, between writing a program and the CPU running it?
- How can one program reason about another program?
- Why can an interpreter and a compiler give different results?

## Sources to investigate

- [[cooper-eac3|Engineering a Compiler]] · access: restringido
- [[crafting-interpreters|Crafting Interpreters]] · access: abierto
- [[nand2tetris|Home – nand2tetris]] · access: abierto
- [[software-foundations|Software Foundations]] · access: abierto
- [[thompson-1984|Reflections on trusting trust]] · access: restringido

## Current research

*Where advances in this area are published today (not all peer-reviewed).*

- [arXiv cs.PL — recent](https://arxiv.org/list/cs.PL/recent)

## Map

![[map - compiladores-e-implementacion.svg]]

Editable version: [[map - compiladores-e-implementacion.canvas]]
%% gen:fin %%

## My journey

- 
