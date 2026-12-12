---
id: cs-os-devices
tipo: unidad
titulo: Gestión de dispositivos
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

# Gestión de dispositivos

%% gen:inicio %%
> [!info] Ficha
> **Rama:** [[Ciencias de la computación]] · **Área:** [[Sistemas operativos]] · **Procedencia:** `fuente`
> **Origen:** CS2023, área OS (Operating Systems), unidad OS-Devices "Device management" · **Título original:** Device management

## Objetivos de comprensión

*Literales de la fuente (en inglés). Son metas, no respuestas: compruébalas sin ayuda.*

1. Explain architecture level device control implementation and link relevant operating system mechanisms and policy (e.g., buffering strategies, direct memory access). ^o01
2. Explain OS device management layers and the architecture (e.g., device controller, device driver, device abstraction). ^o02
3. Explain the relationship between the physical hardware and the virtual devices maintained by the operating system. ^o03
4. Explain I/O data buffering and describe strategies for implementing it. ^o04
5. Describe the advantages and disadvantages of direct memory access and discuss the circumstances in which its use is warranted. ^o05
6. Describe the complexity and best practices for the creation of device drivers. ^o06

## Temas

- Buffering strategies · *KA Core* ^t01
- Direct Memory Access (DMA) and polled I/O, Memory-mapped I/O Example concept: DMA communication protocols (e.g., ring buffers etc.) · *KA Core* ^t02
- Historical and contextual - Persistent storage device management (e.g., magnetic, Solid State Device (SSD)) · *KA Core* ^t03
- Device interface abstractions, hardware abstraction layer · *Non-core* ^t04
- Device driver purpose, abstraction, implementation, and testing challenges · *Non-core* ^t05
- High-level fault tolerance in device communication · *Non-core* ^t06

## Relaciones

Ver también (relación citada por CS2023 en los temas de esta unidad):

- [[AR-IO - Interfaces y comunicación]]
- [[SEP-History - Historia de la computación (CS2023)]]

## Dónde leer

*Capítulos concretos según el índice descargado de cada libro. La correspondencia capítulo → nodo es una decisión propia (`decision`); los capítulos no se han resumido: léelos en la fuente.*

- *Operating Systems: Three Easy Pieces*, cap. 36: [I/O Devices](https://pages.cs.wisc.edu/~remzi/OSTEP/file-devices.pdf)
- *Operating Systems: Three Easy Pieces*, cap. 37: [Hard Disk Drives](https://pages.cs.wisc.edu/~remzi/OSTEP/file-disks.pdf)
- *Operating Systems: Three Easy Pieces*, cap. 38: [Redundant Disk Arrays (RAID)](https://pages.cs.wisc.edu/~remzi/OSTEP/file-raid.pdf)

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
