---
id: cs-os-scheduling
tipo: unidad
titulo: Planificación
orden: 5
procedencia: fuente
codigo: OS-Scheduling
correspondencias:
- CS2023 OS-Scheduling
relacionados:
- cs-ar-assembly
- cs-ar-memory
- cs-sf-resource
- cs-spd-embedded
- cs-spd-mobile
estado: sin-empezar
titulo_original: Scheduling
---

# Planificación

%% gen:inicio %%
> [!info] Ficha
> **Rama:** [[Ciencias de la computación]] · **Área:** [[Sistemas operativos]] · **Procedencia:** `fuente`
> **Origen:** CS2023, área OS (Operating Systems), unidad OS-Scheduling "Scheduling" · **Título original:** Scheduling

## Objetivos de comprensión

*Literales de la fuente (en inglés). Son metas, no respuestas: compruébalas sin ayuda.*

1. Compare and contrast the common algorithms used for both preemptive and non-preemptive scheduling of tasks in operating systems, such as priority, performance comparison, and fair-share schemes. ^o01
2. Explain the relationships between scheduling algorithms and application domains. ^o02
3. Explain the distinctions among types of processor scheduler such as short-term, medium-term, long-term, and I/O. ^o03
4. Evaluate a problem or solution to determine appropriateness for asymmetric and/or symmetric multiprocessing. ^o04
5. Evaluate a problem or solution to determine appropriateness as a process vs threads. ^o05
6. List some contexts benefitting from preemption and deadline scheduling. ^o06
7. Explain the ways that the logic embodied in scheduling algorithms are applicable to other operating systems mechanisms, such as first come first serve or priority to disk I/O, network scheduling, project scheduling, and problems beyond computing. ^o07

## Temas

- Preemptive and non-preemptive scheduling · *KA Core* ^t01
- Schedulers and policies (e.g., first come, first serve, shortest job first, priority, round robin, multilevel) · *KA Core* ^t02
- Concepts of Symmetric Multi-Processor (SMP) scheduling and cache coherence · *KA Core* ^t03
- Timers (e.g., building many timers out of finite hardware timers) · *KA Core* ^t04
- Fairness and starvation · *KA Core* ^t05
- Subtopics of operating systems such as energy-aware scheduling and real-time scheduling · *Non-core* ^t06
- Cooperative scheduling, such as Linux futexes and userland scheduling. · *Non-core* ^t07

## Relaciones

Ver también (relación citada por CS2023 en los temas de esta unidad):

- [[AR-Assembly - Organización de la máquina a nivel de ensamblador]]
- [[AR-Memory - Jerarquía de memoria]]
- [[SF-Resource - Gestión de recursos]]
- [[SPD-Embedded - Plataformas embebidas]]
- [[SPD-Mobile - Plataformas móviles]]

## Dónde leer

*Capítulos concretos según el índice descargado de cada libro. La correspondencia capítulo → nodo es una decisión propia (`decision`); los capítulos no se han resumido: léelos en la fuente.*

- *Operating Systems: Three Easy Pieces*, cap. 7: [CPU Scheduling](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-sched.pdf)
- *Operating Systems: Three Easy Pieces*, cap. 8: [Multi-level Feedback](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-sched-mlfq.pdf)
- *Operating Systems: Three Easy Pieces*, cap. 9: [Lottery Scheduling](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-sched-lottery.pdf)
- *Operating Systems: Three Easy Pieces*, cap. 10: [Multi-CPU Scheduling](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-sched-multi.pdf)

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
