---
id: arquitectura-de-computadores
tipo: area
titulo: Arquitectura de computadores
orden: 6
procedencia: sintesis
prerrequisitos:
- diseno-digital
- fundamentos-de-programacion
- calculo-y-analisis
- matematicas-discretas
- algebra-lineal
- probabilidad-y-estadistica
correspondencias:
- CS2023 AR
- CE2016 CE-CAO
- SWEBOK 16.2
- CCS2012 Computer systems organization
- TYCS architecture
- MIT 6.191
- OSSU core systems
estado: sin-empezar
requiere:
- fundamentos-de-programacion
recomienda:
- diseno-digital
completa_con:
- algebra-lineal
- calculo-y-analisis
- matematicas-discretas
- probabilidad-y-estadistica
cobertura: profunda
---

# Arquitectura de computadores

%% gen:inicio %%
> [!info] Ficha
> **Rama:** [[Ciencias de la computación]] · **Procedencia:** `sintesis` · **Cobertura:** `profunda` — unidades con temas u objetivos literales de una fuente

## Correspondencias

*Nivel de lectura: **P** fuente primaria leída · **S** solo resúmenes que la citan · **F** estudio con metadatos verificados · **?** pendiente. El número de correspondencias no mide la calidad del área.*

| Marco | Elemento | Nivel |
|---|---|---|
| CS2023 | AR | P |
| CE2016 | CE-CAO | P |
| SWEBOK | 16.2 | P |
| CCS2012 | Computer systems organization | S |
| TYCS | architecture | S |
| MIT | 6.191 | S |
| OSSU | core systems | P |

## Prerrequisitos

*Tipo: **requiere** = necesaria para empezar · **recomienda** = conviene antes de profundizar · **completa** = necesaria para completar el área, no para empezar. Base = de dónde sale la relación; el tipo es una decisión propia salvo cuando la fuente lo dice. Las relaciones «ver también» nunca son prerrequisitos.*

| Área previa | Tipo | Base | Justificación |
|---|---|---|---|
| [[Diseño digital]] | recomienda | `sintesis` | Nand2Tetris y MIT 6.191 construyen la CPU desde la lógica |
| [[Fundamentos de programación]] | requiere | `sintesis` | TYCS |
| [[Cálculo y análisis]] | completa | `fuente` | CS2023 AR, Mathematics Requirements: MSF-Calculus (requerido para el área completa) |
| [[Matemáticas discretas]] | completa | `fuente` | CS2023 AR, Mathematics Requirements: MSF-Discrete (requerido para el área completa) |
| [[Álgebra lineal]] | completa | `fuente` | CS2023 AR, Mathematics Requirements: MSF-Linear (requerido para el área completa) |
| [[Probabilidad y estadística]] | completa | `fuente` | CS2023 AR, Mathematics Requirements: MSF-Probability (requerido para el área completa) |

## Desbloquea

Áreas que tienen esta como prerrequisito:

- [[Sistemas embebidos y tiempo real]]
- [[Fundamentos de sistemas]]
- [[Sistemas operativos]]

## Unidades

- [[AR-Representation - Representación de datos a nivel de máquina]] · `AR-Representation`
- [[AR-Assembly - Organización de la máquina a nivel de ensamblador]] · `AR-Assembly`
- [[AR-Memory - Jerarquía de memoria]] · `AR-Memory`
- [[AR-IO - Interfaces y comunicación]] · `AR-IO`
- [[AR-Organization - Organización funcional]] · `AR-Organization`
- [[AR-Heterogeneity - Arquitecturas heterogéneas]] · `AR-Heterogeneity`
- [[AR-Security - Arquitecturas de procesador seguras]] · `AR-Security`
- [[AR-Quantum - Arquitecturas cuánticas]] · `AR-Quantum`
- [[AR-SEP - Sostenibilidad del hardware]] · `AR-SEP`

## Preguntas para empezar a investigar

*Propuesta de la IA (procedencia `decision`): descártalas o reescríbelas. No tienen respuesta aquí a propósito.*

- ¿Qué hace la CPU en cada ciclo de reloj al ejecutar una instrucción?
- ¿Por qué la memoria, y no el cálculo, suele ser el cuello de botella?
- ¿Qué compromisos separan una arquitectura RISC de una CISC?

## Fuentes para investigar

- [[csapp3|Computer Systems: A Programmer's Perspective (3rd Edition)]] · acceso: restringido
- [[goldberg-float|What every computer scientist should know about floating-point arithmetic]] · acceso: restringido
- [[harris-ddca-riscv|Digital Design and Computer Architecture: RISC-V Edition]] · acceso: restringido
- [[nand2tetris|Home – nand2tetris]] · acceso: abierto
- [[patterson-hennessy-riscv|Computer Organization and Design RISC-V Edition: The Hardware Software Interface]] · acceso: restringido
- [[von-neumann-1945|First draft of a report on the EDVAC]] · acceso: restringido

## Investigación actual

*Dónde se publican hoy avances de esta área (preprints sin revisión por pares; categorías de arXiv elegidas por diseño). Usa la plantilla **Noticia o avance** para lo que leas.*

- [arXiv cs.AR — recientes](https://arxiv.org/list/cs.AR/recent)

## Mapa

![[mapa - arquitectura-de-computadores.svg]]

Versión editable en Canvas: [[mapa - arquitectura-de-computadores.canvas]]
%% gen:fin %%

## Mi recorrido por esta área

- 
