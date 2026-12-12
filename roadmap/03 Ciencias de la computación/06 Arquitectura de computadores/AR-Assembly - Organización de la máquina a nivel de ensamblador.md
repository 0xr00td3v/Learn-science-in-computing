---
id: cs-ar-assembly
tipo: unidad
titulo: Organización de la máquina a nivel de ensamblador
orden: 2
procedencia: fuente
codigo: AR-Assembly
correspondencias:
- CS2023 AR-Assembly
relacionados:
- cs-fpl-translation
- cs-os-principles
- cs-os-process
- cs-os-scheduling
- cs-pdc-programs
estado: sin-empezar
titulo_original: Assembly Level Machine Organization
---

# Organización de la máquina a nivel de ensamblador

%% gen:inicio %%
> [!info] Ficha
> **Rama:** [[Ciencias de la computación]] · **Área:** [[Arquitectura de computadores]] · **Procedencia:** `fuente`
> **Origen:** CS2023, área AR (Architecture and Organization), unidad AR-Assembly "Assembly Level Machine Organization" · **Título original:** Assembly Level Machine Organization

## Objetivos de comprensión

*Literales de la fuente (en inglés). Son metas, no respuestas: compruébalas sin ayuda.*

1. Discuss how the classical von Neumann functional units are implemented in embedded systems, particularly on-chip and off-chip memory. ^o01
2. Describe how instructions are executed in a classical von Neumann machine, with extensions for threads, multiprocessor synchronization, and SIMD execution. ^o02
3. Assess an example diagram with instruction-level parallelism and hazards to describe how they are managed in typical processor pipelines. ^o03
4. Discuss how instructions are represented at the machine level and in the context of a symbolic assembler. ^o04
5. Map an example of high-level language patterns into assembly/machine language notations. ^o05
6. Contrast different instruction formats considering aspects such as addresses per instruction and variable-length vs fixed-length formats. ^o06
7. Analyze a subroutine diagram to comment on how subroutine calls are handled at the assembly level. ^o07
8. Describe basic concepts of interrupts and I/O operations. ^o08
9. Write a simple assembly language program for string/array processing and manipulation. ^o09

## Temas

- von Neumann machine architecture · *CS Core* ^t01
- Control unit: instruction fetch, decode, and execution · *CS Core* ^t02
- Introduction to SIMD vs MIMD and the Flynn taxonomy · *CS Core* ^t03
- Shared memory multiprocessors/multicore organization · *CS Core* ^t04
- Instruction set architecture (ISA) (e.g., x86, ARM and RISC-V) · *KA Core* ^t05
- Subroutine call and return mechanisms · *KA Core* ^t06
- I/O and interrupts · *KA Core* ^t07
- Heap, static, stack, and code segments · *KA Core* ^t08

## Relaciones

Ver también (relación citada por CS2023 en los temas de esta unidad):

- [[FPL-Translation - Traducción y ejecución de lenguajes]]
- [[OS-Principles - Principios de los sistemas operativos]]
- [[OS-Process - Modelo de procesos]]
- [[OS-Scheduling - Planificación]]
- [[PDC-Programs - Programas paralelos y distribuidos]]

## Fuentes para investigar

- [[csapp3|Computer Systems: A Programmer's Perspective (3rd Edition)]] · acceso: restringido
- [[goldberg-float|What every computer scientist should know about floating-point arithmetic]] · acceso: restringido
- [[harris-ddca-riscv|Digital Design and Computer Architecture: RISC-V Edition]] · acceso: restringido
- [[nand2tetris|Home – nand2tetris]] · acceso: abierto
- [[patterson-hennessy-riscv|Computer Organization and Design RISC-V Edition: The Hardware Software Interface]] · acceso: restringido
- [[von-neumann-1945|First draft of a report on the EDVAC]] · acceso: restringido
%% gen:fin %%

## Mis preguntas

- 

## Mi trabajo

*Enlaza aquí tus notas, diagramas, experimentos y evidencias de aprendizaje (carpeta `trabajo/`).*

- 
