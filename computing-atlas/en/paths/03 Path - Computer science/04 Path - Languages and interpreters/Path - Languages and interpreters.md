---
id: ruta-lenguajes
tipo: ruta
titulo: Languages and interpreters
orden: 4
procedencia: fuente
cobertura: profunda
pasos:
- cs-fpl-functional
- cs-fpl-syntax
- cs-fpl-semantics
- cs-fpl-translation
- cs-fpl-code
- cs-fpl-systems
entrada_requiere: []
entrada_recomienda:
- ruta-algoritmos
estado: sin-empezar
---

# Languages and interpreters

%% gen:inicio %%
> [!info] Learning path
> **You are in:** [[Paths]] › [[Path - Computer science]] › **Languages and interpreters**
> **Provenance of the order:** `fuente` — Chapter order of Crafting Interpreters (Nystrom)
> **Coverage:** `profunda`

**For whom:** Anyone who programs fluently and knows basic data structures.

**When you finish you will be able to:** Implement a complete interpreter (scanning and parsing, evaluation, bytecode virtual machine, garbage collector).

## Before you start

- **Advisable first (recommends)**: [[Path - Algorithms and data structures]]

## Steps

*Follow the order; steps are links to the knowledge base (not copies). Each one says what to read and how to check, without help, that you master it.*

1. **Study** [[FPL-Functional - Functional Programming]] · `FPL-Functional`
   - **Read:** [[backus-1978|Can programming be liberated from the von Neumann style?: a functional style and its algebra of programs]] (access restringido) · [[dijkstra-1968|Letters to the editor: go to statement considered harmful]] (access restringido) · [[mccarthy-1960|Recursive functions of symbolic expressions and their computation by machine, Part I]] (access restringido)
   - **Check without help:** explain the step's topics from memory and answer the readings' exercises or questions without AI (template 'Learning evidence').
   - *Guidance:* Crafting Interpreters assumes you know more than one paradigm: program higher-order functions and closures before implementing them.
2. **Study** [[FPL-Syntax - Syntax Analysis]] · `FPL-Syntax`
   - **Read:** *Crafting Interpreters*: ch. 4 [Scanning](https://craftinginterpreters.com/scanning.html), ch. 5 [Representing Code](https://craftinginterpreters.com/representing-code.html), ch. 6 [Parsing Expressions](https://craftinginterpreters.com/parsing-expressions.html)
   - **Check without help:** explain the step's topics from memory and answer the readings' exercises or questions without AI (template 'Learning evidence').
3. **Study** [[FPL-Semantics - Compiler Semantic Analysis]] · `FPL-Semantics`
   - **Read:** *Crafting Interpreters*: ch. 7 [Evaluating Expressions](https://craftinginterpreters.com/evaluating-expressions.html), ch. 8 [Statements and State](https://craftinginterpreters.com/statements-and-state.html), ch. 9 [Control Flow](https://craftinginterpreters.com/control-flow.html), ch. 10 [Functions](https://craftinginterpreters.com/functions.html), ch. 11 [Resolving and Binding](https://craftinginterpreters.com/resolving-and-binding.html)
   - **Check without help:** explain the step's topics from memory and answer the readings' exercises or questions without AI (template 'Learning evidence').
4. **Study** [[FPL-Translation - Language Translation and Execution]] · `FPL-Translation`
   - **Read:** *Crafting Interpreters*: ch. 2 [A Map of the Territory](https://craftinginterpreters.com/a-map-of-the-territory.html), ch. 14 [Chunks of Bytecode](https://craftinginterpreters.com/chunks-of-bytecode.html), ch. 15 [A Virtual Machine](https://craftinginterpreters.com/a-virtual-machine.html), ch. 16 [Scanning on Demand](https://craftinginterpreters.com/scanning-on-demand.html), ch. 17 [Compiling Expressions](https://craftinginterpreters.com/compiling-expressions.html)
   - **Check without help:** explain the step's topics from memory and answer the readings' exercises or questions without AI (template 'Learning evidence').
5. **Study** [[FPL-Code - Code Generation]] · `FPL-Code`
   - **Read:** *Crafting Interpreters*: ch. 21 [Global Variables](https://craftinginterpreters.com/global-variables.html), ch. 22 [Local Variables](https://craftinginterpreters.com/local-variables.html), ch. 23 [Jumping Back and Forth](https://craftinginterpreters.com/jumping-back-and-forth.html), ch. 24 [Calls and Functions](https://craftinginterpreters.com/calls-and-functions.html), ch. 25 [Closures](https://craftinginterpreters.com/closures.html)
   - **Check without help:** explain the step's topics from memory and answer the readings' exercises or questions without AI (template 'Learning evidence').
6. **Study** [[FPL-Systems - Systems Execution and Memory Model]] · `FPL-Systems`
   - **Read:** *Crafting Interpreters*: ch. 26 [Garbage Collection](https://craftinginterpreters.com/garbage-collection.html)
   - **Check without help:** explain the step's topics from memory and answer the readings' exercises or questions without AI (template 'Learning evidence').

## How to know you master this path

Your interpreter passes the book's tests and you can add a new construct to the language without help.

## Map

![[map - ruta-lenguajes.svg]]

Editable version: [[map - ruta-lenguajes.canvas]]

## Next

- **Next:** [[Path - Theory of computation]]
- **Back to:** [[Path - Computer science]]
%% gen:fin %%

## My journey

- 
