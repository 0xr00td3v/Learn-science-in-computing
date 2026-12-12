---
id: cs-os-concurrency
tipo: unidad
titulo: Concurrencia
orden: 3
procedencia: fuente
codigo: OS-Concurrency
correspondencias:
- CS2023 OS-Concurrency
relacionados:
- cs-pdc-coordination
- cs-pdc-evaluation
- cs-pdc-programs
- cs-sf-evaluation
- cs-sf-foundations
estado: sin-empezar
titulo_original: Concurrency
---

# Concurrencia

%% gen:inicio %%
> [!info] Ficha
> **Rama:** [[Ciencias de la computación]] · **Área:** [[Sistemas operativos]] · **Procedencia:** `fuente`
> **Origen:** CS2023, área OS (Operating Systems), unidad OS-Concurrency "Concurrency" · **Título original:** Concurrency

## Objetivos de comprensión

*Literales de la fuente (en inglés). Son metas, no respuestas: compruébalas sin ayuda.*

1. Understand the advantages and disadvantages of concurrency as inseparable functions within the operating system framework. ^o01
2. Understand how architecture level implementation results in concurrency problems including race conditions. ^o02
3. Understand concurrency issues in multiprocessor systems. ^o03
4. Understand the range of mechanisms that can be employed at the operating system level to realize concurrent systems and describe the benefits of each. ^o04
5. Understand techniques for achieving synchronization in an operating system (e.g., describe how a semaphore can be implemented using OS primitives) including intra-concurrency control and use of hardware atomics. ^o05
6. Accurately analyze code to identify race conditions and appropriate solutions for addressing race conditions. ^o06

## Temas

- Thread abstraction relative to concurrency · *CS Core* ^t01
- Race conditions, critical regions (role of interrupts, if needed) · *CS Core* ^t02
- Deadlocks and starvation · *CS Core* ^t03
- Multiprocessor issues (spin-locks, reentrancy). · *CS Core* ^t04
- Multiprocess concurrency vs multithreading · *CS Core* ^t05
- Thread creation, states, structures · *KA Core* ^t06
- Thread APIs · *KA Core* ^t07
- Deadlocks and starvation (necessary conditions/mitigations) · *KA Core* ^t08
- Implementing thread safe code (semaphores, mutex locks, condition variables). · *KA Core* ^t09
- Race conditions in shared memory · *KA Core* ^t10
- Managing atomic access to OS objects (e.g., big kernel lock vs many small locks vs lockless data structures like lists) · *Non-core* ^t11

## Relaciones

Ver también (relación citada por CS2023 en los temas de esta unidad):

- [[PDC-Coordination - Coordinación]]
- [[PDC-Evaluation - Evaluación]]
- [[PDC-Programs - Programas paralelos y distribuidos]]
- [[SF-Evaluation - Evaluación del rendimiento]]
- [[SF-Foundations - Conceptos básicos de sistemas]]

## Dónde leer

*Capítulos concretos según el índice descargado de cada libro. La correspondencia capítulo → nodo es una decisión propia (`decision`); los capítulos no se han resumido: léelos en la fuente.*

- *Operating Systems: Three Easy Pieces*, cap. 26: [Concurrency and Threads](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-intro.pdf)
- *Operating Systems: Three Easy Pieces*, cap. 27: [Thread API](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-api.pdf)
- *Operating Systems: Three Easy Pieces*, cap. 28: [Locks](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-locks.pdf)
- *Operating Systems: Three Easy Pieces*, cap. 29: [Locked Data Structures](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-locks-usage.pdf)
- *Operating Systems: Three Easy Pieces*, cap. 30: [Condition Variables](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-cv.pdf)
- *Operating Systems: Three Easy Pieces*, cap. 31: [Semaphores](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-sema.pdf)
- *Operating Systems: Three Easy Pieces*, cap. 32: [Concurrency Bugs](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-bugs.pdf)
- *Operating Systems: Three Easy Pieces*, cap. 33: [Event-based Concurrency](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-events.pdf)

## Fuentes para investigar

- [[csapp3|Computer Systems: A Programmer's Perspective (3rd Edition)]] · acceso: restringido
- [[ostep|Operating Systems: Three Easy Pieces]] · acceso: abierto
- [[ritchie-thompson-1974|The UNIX time-sharing system]] · acceso: restringido
%% gen:fin %%

## Mis preguntas

- 

## Mi trabajo

*Enlaza aquí tus notas, diagramas, experimentos y evidencias de aprendizaje (carpeta `trabajo/`).*

- 
