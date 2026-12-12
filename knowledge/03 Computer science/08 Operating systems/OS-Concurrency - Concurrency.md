---
id: cs-os-concurrency
tipo: unidad
titulo: Concurrency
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

# Concurrency

%% gen:inicio %%
> [!info] Card
> **Branch:** [[Computer science]] · **Area:** [[Operating systems]] · **Provenance:** `fuente`
> **Origin:** CS2023, area OS (Operating Systems), unit OS-Concurrency 'Concurrency'

## Learning objectives

*Verbatim from the source. They are goals, not answers: check them without help.*

1. Understand the advantages and disadvantages of concurrency as inseparable functions within the operating system framework. ^o01
2. Understand how architecture level implementation results in concurrency problems including race conditions. ^o02
3. Understand concurrency issues in multiprocessor systems. ^o03
4. Understand the range of mechanisms that can be employed at the operating system level to realize concurrent systems and describe the benefits of each. ^o04
5. Understand techniques for achieving synchronization in an operating system (e.g., describe how a semaphore can be implemented using OS primitives) including intra-concurrency control and use of hardware atomics. ^o05
6. Accurately analyze code to identify race conditions and appropriate solutions for addressing race conditions. ^o06

## Topics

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

## Relations

See also (associative relation cited by CS2023; never a prerequisite):

- [[PDC-Coordination - Coordination]]
- [[PDC-Evaluation - Evaluation]]
- [[PDC-Programs - Programs]]
- [[SF-Evaluation - Performance Evaluation]]
- [[SF-Foundations - Basic Concepts]]

## Where to read

*Specific chapters from each book's downloaded table of contents. The chapter → node mapping is an own decision; chapters are not summarised: read them at the source.*

- *Operating Systems: Three Easy Pieces*, ch. 26: [Concurrency and Threads](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-intro.pdf)
- *Operating Systems: Three Easy Pieces*, ch. 27: [Thread API](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-api.pdf)
- *Operating Systems: Three Easy Pieces*, ch. 28: [Locks](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-locks.pdf)
- *Operating Systems: Three Easy Pieces*, ch. 29: [Locked Data Structures](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-locks-usage.pdf)
- *Operating Systems: Three Easy Pieces*, ch. 30: [Condition Variables](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-cv.pdf)
- *Operating Systems: Three Easy Pieces*, ch. 31: [Semaphores](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-sema.pdf)
- *Operating Systems: Three Easy Pieces*, ch. 32: [Concurrency Bugs](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-bugs.pdf)
- *Operating Systems: Three Easy Pieces*, ch. 33: [Event-based Concurrency](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-events.pdf)

Chapter and section titles taken from: *Operating Systems: Three Easy Pieces* — lectura libre: «This book is and will always be free in PDF form» (página oficial); sin licencia de redistribución.

## Sources to investigate

- [[csapp3|Computer Systems: A Programmer's Perspective (3rd Edition)]] · access: restringido
- [[ostep|Operating Systems: Three Easy Pieces]] · access: abierto
- [[ritchie-thompson-1974|The UNIX time-sharing system]] · access: restringido
%% gen:fin %%

## My questions

- 

## My work

*Link here your notes, diagrams, experiments and learning evidence (work folder).*

- 
