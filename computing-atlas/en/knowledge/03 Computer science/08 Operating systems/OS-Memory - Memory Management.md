---
id: cs-os-memory
tipo: unidad
titulo: Memory Management
orden: 7
procedencia: fuente
codigo: OS-Memory
correspondencias:
- CS2023 OS-Memory
relacionados:
- cs-ar-memory
- cs-ar-organization
- cs-msf-discrete
- cs-sec-foundations
- cs-sf-performance
estado: sin-empezar
titulo_original: Memory Management
---

# Memory Management

%% gen:inicio %%
> [!info] Card
> **Branch:** [[Computer science]] · **Area:** [[Operating systems]] · **Provenance:** `fuente`
> **Origin:** CS2023, area OS (Operating Systems), unit OS-Memory 'Memory Management'

## Learning objectives

*Verbatim from the source. They are goals, not answers: check them without help.*

1. Explain memory hierarchy and cost-performance tradeoffs. ^o01
2. Summarize the principles of virtual memory as applied to caching and paging. ^o02
3. Evaluate the tradeoffs in terms of memory size (main memory, cache memory, auxiliary memory) and processor speed. ^o03
4. Describe the reason for and use of cache memory (performance and proximity, how caches complicate isolation and virtual machine abstraction). ^o04
5. Code/Develop efficient programs that consider the effects of page replacement and frame allocation on the performance of a process and the system in which it executes. ^o05
6. Explain how hardware is utilized for efficient virtualization ^o06

## Topics

- Review of physical memory, address translation and memory management hardware · *KA Core* ^t01
- Impact of memory hierarchy including cache concept, cache lookup, and per-CPU caching on operating system mechanisms and policy · *KA Core* ^t02
- Logical and physical addressing, address space virtualization · *KA Core* ^t03
- Concepts of paging, page replacement, thrashing and allocation of pages and frames · *KA Core* ^t04
- Allocation/deallocation/storage techniques (algorithms and data structure) performance and flexibility Example concept: Arenas, slab allocators, free lists, size classes, heterogeneously sized pages (huge pages) · *KA Core* ^t05
- Memory caching and cache coherence and the effect of flushing the cache to avoid speculative execution vulnerabilities · *KA Core* ^t06
- Security mechanisms and concepts in memory management including sandboxing, protection, isolation, and relevant vectors of attack · *KA Core* ^t07
- Virtual memory: leveraging virtual memory hardware for OS services and efficiency · *Non-core* ^t08

## Relations

See also (associative relation cited by CS2023; never a prerequisite):

- [[AR-Memory - Memory Hierarchy]]
- [[AR-Organization - Functional Organization]]
- [[MSF-Discrete - Discrete Mathematics]]
- [[SEC-Foundations - Foundational Security]]
- [[SF-Performance - System Performance]]

## Where to read

*Specific chapters from each book's downloaded table of contents. The chapter → node mapping is an own decision; chapters are not summarised: read them at the source.*

- *Operating Systems: Three Easy Pieces*, ch. 13: [Address Spaces](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-intro.pdf)
- *Operating Systems: Three Easy Pieces*, ch. 14: [Memory API](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-api.pdf)
- *Operating Systems: Three Easy Pieces*, ch. 15: [Address Translation](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-mechanism.pdf)
- *Operating Systems: Three Easy Pieces*, ch. 16: [Segmentation](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-segmentation.pdf)
- *Operating Systems: Three Easy Pieces*, ch. 17: [Free Space Management](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-freespace.pdf)
- *Operating Systems: Three Easy Pieces*, ch. 18: [Introduction to Paging](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-paging.pdf)
- *Operating Systems: Three Easy Pieces*, ch. 19: [Translation Lookaside Buffers](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-tlbs.pdf)
- *Operating Systems: Three Easy Pieces*, ch. 20: [Advanced Page Tables](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-smalltables.pdf)
- *Operating Systems: Three Easy Pieces*, ch. 21: [Swapping: Mechanisms](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-beyondphys.pdf)
- *Operating Systems: Three Easy Pieces*, ch. 22: [Swapping: Policies](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-beyondphys-policy.pdf)
- *Operating Systems: Three Easy Pieces*, ch. 23: [Complete VM Systems](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-complete.pdf)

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
