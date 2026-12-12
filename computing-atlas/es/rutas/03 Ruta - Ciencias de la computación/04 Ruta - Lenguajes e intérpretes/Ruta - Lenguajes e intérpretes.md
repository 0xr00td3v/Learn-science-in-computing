---
id: ruta-lenguajes
tipo: ruta
titulo: Lenguajes e intérpretes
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

# Lenguajes e intérpretes

%% gen:inicio %%
> [!info] Ruta de aprendizaje
> **Estás en:** [[Rutas]] › [[Ruta - Ciencias de la computación]] › **Lenguajes e intérpretes**
> **Procedencia del orden:** `fuente` — Orden de capítulos de Crafting Interpreters (Nystrom)
> **Cobertura:** `profunda`

**Para quién:** Quien programa con soltura y conoce estructuras de datos básicas.

**Al terminar podrás:** Implementar un intérprete completo (análisis léxico y sintáctico, evaluación, máquina virtual de bytecode, recolector de basura).

## Antes de empezar

- **Conviene antes** (recomienda): [[Ruta - Algoritmos y estructuras de datos]]

## Pasos

*Sigue el orden; los pasos son enlaces a la base científica (no copias). Cada uno indica qué leer y cómo comprobar, sin ayuda, que lo dominas.*

1. **Estudia** [[FPL-Functional - Programación funcional]] · `FPL-Functional`
   - **Lee:** [[backus-1978|Can programming be liberated from the von Neumann style?: a functional style and its algebra of programs]] (acceso restringido) · [[dijkstra-1968|Letters to the editor: go to statement considered harmful]] (acceso restringido) · [[mccarthy-1960|Recursive functions of symbolic expressions and their computation by machine, Part I]] (acceso restringido)
   - **Comprueba sin ayuda:** explica de memoria los temas del paso y responde sin IA a los ejercicios o preguntas de las lecturas indicadas (plantilla «Evidencia de aprendizaje»).
   - *Orientación:* Crafting Interpreters supone que conoces más de un paradigma: programa funciones de orden superior y cierres antes de implementarlos.
2. **Estudia** [[FPL-Syntax - Análisis sintáctico]] · `FPL-Syntax`
   - **Lee:** *Crafting Interpreters*: cap. 4 [Scanning](https://craftinginterpreters.com/scanning.html), cap. 5 [Representing Code](https://craftinginterpreters.com/representing-code.html), cap. 6 [Parsing Expressions](https://craftinginterpreters.com/parsing-expressions.html)
   - **Comprueba sin ayuda:** explica de memoria los temas del paso y responde sin IA a los ejercicios o preguntas de las lecturas indicadas (plantilla «Evidencia de aprendizaje»).
3. **Estudia** [[FPL-Semantics - Análisis semántico del compilador]] · `FPL-Semantics`
   - **Lee:** *Crafting Interpreters*: cap. 7 [Evaluating Expressions](https://craftinginterpreters.com/evaluating-expressions.html), cap. 8 [Statements and State](https://craftinginterpreters.com/statements-and-state.html), cap. 9 [Control Flow](https://craftinginterpreters.com/control-flow.html), cap. 10 [Functions](https://craftinginterpreters.com/functions.html), cap. 11 [Resolving and Binding](https://craftinginterpreters.com/resolving-and-binding.html)
   - **Comprueba sin ayuda:** explica de memoria los temas del paso y responde sin IA a los ejercicios o preguntas de las lecturas indicadas (plantilla «Evidencia de aprendizaje»).
4. **Estudia** [[FPL-Translation - Traducción y ejecución de lenguajes]] · `FPL-Translation`
   - **Lee:** *Crafting Interpreters*: cap. 2 [A Map of the Territory](https://craftinginterpreters.com/a-map-of-the-territory.html), cap. 14 [Chunks of Bytecode](https://craftinginterpreters.com/chunks-of-bytecode.html), cap. 15 [A Virtual Machine](https://craftinginterpreters.com/a-virtual-machine.html), cap. 16 [Scanning on Demand](https://craftinginterpreters.com/scanning-on-demand.html), cap. 17 [Compiling Expressions](https://craftinginterpreters.com/compiling-expressions.html)
   - **Comprueba sin ayuda:** explica de memoria los temas del paso y responde sin IA a los ejercicios o preguntas de las lecturas indicadas (plantilla «Evidencia de aprendizaje»).
5. **Estudia** [[FPL-Code - Generación de código]] · `FPL-Code`
   - **Lee:** *Crafting Interpreters*: cap. 21 [Global Variables](https://craftinginterpreters.com/global-variables.html), cap. 22 [Local Variables](https://craftinginterpreters.com/local-variables.html), cap. 23 [Jumping Back and Forth](https://craftinginterpreters.com/jumping-back-and-forth.html), cap. 24 [Calls and Functions](https://craftinginterpreters.com/calls-and-functions.html), cap. 25 [Closures](https://craftinginterpreters.com/closures.html)
   - **Comprueba sin ayuda:** explica de memoria los temas del paso y responde sin IA a los ejercicios o preguntas de las lecturas indicadas (plantilla «Evidencia de aprendizaje»).
6. **Estudia** [[FPL-Systems - Modelo de ejecución y de memoria]] · `FPL-Systems`
   - **Lee:** *Crafting Interpreters*: cap. 26 [Garbage Collection](https://craftinginterpreters.com/garbage-collection.html)
   - **Comprueba sin ayuda:** explica de memoria los temas del paso y responde sin IA a los ejercicios o preguntas de las lecturas indicadas (plantilla «Evidencia de aprendizaje»).

## Cómo saber que dominas esta ruta

Tu intérprete pasa las pruebas del libro y puedes añadir, sin ayuda, una construcción nueva al lenguaje.

## Mapa

![[mapa - ruta-lenguajes.svg]]

Versión editable: [[mapa - ruta-lenguajes.canvas]]

## Después

- **Siguiente:** [[Ruta - Teoría de la computación]]
- **Vuelve a:** [[Ruta - Ciencias de la computación]]
%% gen:fin %%

## Mi recorrido

*Notas, dudas y evidencias de esta ruta.*

- 
