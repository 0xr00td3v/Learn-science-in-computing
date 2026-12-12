---
id: cs-os-principles
tipo: unidad
titulo: Principios de los sistemas operativos
orden: 2
procedencia: fuente
codigo: OS-Principles
correspondencias:
- CS2023 OS-Principles
relacionados:
- cs-ar-assembly
estado: sin-empezar
titulo_original: Principles of Operating System
---

# Principios de los sistemas operativos

%% gen:inicio %%
> [!info] Ficha
> **Rama:** [[Ciencias de la computación]] · **Área:** [[Sistemas operativos]] · **Procedencia:** `fuente`
> **Origen:** CS2023, área OS (Operating Systems), unidad OS-Principles "Principles of Operating System" · **Título original:** Principles of Operating System

## Objetivos de comprensión

*Literales de la fuente (en inglés). Son metas, no respuestas: compruébalas sin ayuda.*

1. Understand how the application of software design approaches to operating systems design/implementation (e.g., layered, modular, etc.) affects the robustness and maintainability of an operating system. ^o01
2. Categorize system calls by purpose. ^o02
3. Understand dynamics of invoking a system call (e.g., passing parameters, mode change). ^o03
4. Evaluate whether a function can be implemented in the application layer or can only be accomplished by system calls. ^o04
5. Apply OS techniques for isolation, protection, and throughput across OS functions (e.g., starvation similarities in process scheduling, disk request scheduling, semaphores, etc.) and beyond. ^o05
6. Understand how the separation into kernel and user mode affects safety and performance. ^o06
7. Understand the advantages and disadvantages of using interrupt processing in enabling multiprogramming. ^o07
8. Analyze potential vectors of attack via the operating systems and the security features designed to guard against them. ^o08

## Temas

- Operating system software design and approaches (e.g., monolithic, layered, modular, micro-kernel, unikernel) · *CS Core* ^t01
- Abstractions, processes, and resources · *CS Core* ^t02
- Concept of system calls and links to application program interfaces (e.g., Win32, Java, Posix). · *CS Core* ^t03
- The evolution of the link between hardware architecture and the operating system functions · *CS Core* ^t04
- Protection of resources means protecting some machine instructions/functions Example concepts: Applications cannot arbitrarily access memory locations or file storage device addresses. · *CS Core* ^t05
- Leveraging interrupts from hardware level: service routines and implementations. Example concepts: Timer interrupts for implementing time slices · *CS Core* ^t06
- Concept of user/system state and protection, transition to kernel mode using system calls · *CS Core* ^t07
- Mechanism for invoking system calls, the corresponding mode and context switch and return from interrupt · *CS Core* ^t08
- Performance costs of context switches and associated cache flushes when performing process switches in Spectre-mitigated environments. · *CS Core* ^t09

## Relaciones

Ver también (relación citada por CS2023 en los temas de esta unidad):

- [[AR-Assembly - Organización de la máquina a nivel de ensamblador]]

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
