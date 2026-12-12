---
id: cs-os-devices
tipo: unidad
titulo: Device management
orden: 8
procedencia: fuente
codigo: OS-Devices
correspondencias:
- CS2023 OS-Devices
relacionados:
- cs-ar-io
- cs-sep-history
estado: sin-empezar
titulo_original: Device management
---

# Device management

%% gen:inicio %%
> [!info] Card
> **Branch:** [[Computer science]] · **Area:** [[Operating systems]] · **Provenance:** `fuente`
> **Origin:** CS2023, area OS (Operating Systems), unit OS-Devices 'Device management'

## Learning objectives

*Verbatim from the source. They are goals, not answers: check them without help.*

1. Explain architecture level device control implementation and link relevant operating system mechanisms and policy (e.g., buffering strategies, direct memory access). ^o01
2. Explain OS device management layers and the architecture (e.g., device controller, device driver, device abstraction). ^o02
3. Explain the relationship between the physical hardware and the virtual devices maintained by the operating system. ^o03
4. Explain I/O data buffering and describe strategies for implementing it. ^o04
5. Describe the advantages and disadvantages of direct memory access and discuss the circumstances in which its use is warranted. ^o05
6. Describe the complexity and best practices for the creation of device drivers. ^o06

## Topics

- Buffering strategies · *KA Core* ^t01
- Direct Memory Access (DMA) and polled I/O, Memory-mapped I/O Example concept: DMA communication protocols (e.g., ring buffers etc.) · *KA Core* ^t02
- Historical and contextual - Persistent storage device management (e.g., magnetic, Solid State Device (SSD)) · *KA Core* ^t03
- Device interface abstractions, hardware abstraction layer · *Non-core* ^t04
- Device driver purpose, abstraction, implementation, and testing challenges · *Non-core* ^t05
- High-level fault tolerance in device communication · *Non-core* ^t06

## Relations

See also (associative relation cited by CS2023; never a prerequisite):

- [[AR-IO - Interfacing and Communication]]
- [[SEP-History - Computing History]]

## Where to read

*Specific chapters from each book's downloaded table of contents. The chapter → node mapping is an own decision; chapters are not summarised: read them at the source.*

- *Operating Systems: Three Easy Pieces*, ch. 36: [I/O Devices](https://pages.cs.wisc.edu/~remzi/OSTEP/file-devices.pdf)
- *Operating Systems: Three Easy Pieces*, ch. 37: [Hard Disk Drives](https://pages.cs.wisc.edu/~remzi/OSTEP/file-disks.pdf)
- *Operating Systems: Three Easy Pieces*, ch. 38: [Redundant Disk Arrays (RAID)](https://pages.cs.wisc.edu/~remzi/OSTEP/file-raid.pdf)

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
