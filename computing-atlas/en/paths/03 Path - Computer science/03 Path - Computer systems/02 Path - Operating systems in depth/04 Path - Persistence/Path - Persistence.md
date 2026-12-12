---
id: ruta-persistencia
tipo: ruta
titulo: Persistence
orden: 4
procedencia: fuente
cobertura: profunda
pasos:
- cs-os-devices
- cs-os-files
- cs-os-faults
entrada_requiere: []
entrada_recomienda:
- ruta-procesos
estado: sin-empezar
---

# Persistence

%% gen:inicio %%
> [!info] Learning path
> **You are in:** [[Paths]] › [[Path - Computer science]] › [[Path - Computer systems]] › [[Path - Operating systems in depth]] › **Persistence**
> **Provenance of the order:** `fuente` — OSTEP ch. 36-45
> **Coverage:** `profunda`

**For whom:** Third piece of OSTEP.

**When you finish you will be able to:** Devices, disks, file systems and crash consistency.

## Before you start

- **Advisable first (recommends)**: [[Path - Processes and scheduling]]

## Steps

*Follow the order; steps are links to the knowledge base (not copies). Each one says what to read and how to check, without help, that you master it.*

1. **Study** [[OS-Devices - Device management]] · `OS-Devices`
   - **Read:** *Operating Systems: Three Easy Pieces*: ch. 36 [I/O Devices](https://pages.cs.wisc.edu/~remzi/OSTEP/file-devices.pdf), ch. 37 [Hard Disk Drives](https://pages.cs.wisc.edu/~remzi/OSTEP/file-disks.pdf), ch. 38 [Redundant Disk Arrays (RAID)](https://pages.cs.wisc.edu/~remzi/OSTEP/file-raid.pdf)
   - **Check without help:** [[OS-Devices - Device management#^o01|objective 1]] · [[OS-Devices - Device management#^o02|objective 2]] · [[OS-Devices - Device management#^o03|objective 3]] · [[OS-Devices - Device management#^o04|objective 4]] · [[OS-Devices - Device management#^o05|objective 5]] · [[OS-Devices - Device management#^o06|objective 6]]
2. **Study** [[OS-Files - File Systems API and Implementation]] · `OS-Files`
   - **Read:** *Operating Systems: Three Easy Pieces*: ch. 39 [Files and Directories](https://pages.cs.wisc.edu/~remzi/OSTEP/file-intro.pdf), ch. 40 [File System Implementation](https://pages.cs.wisc.edu/~remzi/OSTEP/file-implementation.pdf), ch. 41 [Fast File System (FFS)](https://pages.cs.wisc.edu/~remzi/OSTEP/file-ffs.pdf), ch. 42 [FSCK and Journaling](https://pages.cs.wisc.edu/~remzi/OSTEP/file-journaling.pdf), ch. 43 [Log-structured File System (LFS)](https://pages.cs.wisc.edu/~remzi/OSTEP/file-lfs.pdf), ch. 44 [Flash-based SSDs](https://pages.cs.wisc.edu/~remzi/OSTEP/file-ssd.pdf), ch. 45 [Data Integrity and Protection](https://pages.cs.wisc.edu/~remzi/OSTEP/file-integrity.pdf)
   - **Check without help:** [[OS-Files - File Systems API and Implementation#^o01|objective 1]] · [[OS-Files - File Systems API and Implementation#^o02|objective 2]] · [[OS-Files - File Systems API and Implementation#^o03|objective 3]]
3. **Study** [[OS-Faults - Fault tolerance]] · `OS-Faults`
   - **Read:** [[csapp3|Computer Systems: A Programmer's Perspective (3rd Edition)]] (access restringido) · [[ostep|Operating Systems: Three Easy Pieces]] (access abierto) · [[ritchie-thompson-1974|The UNIX time-sharing system]] (access restringido)
   - **Check without help:** [[OS-Faults - Fault tolerance#^o01|objective 1]] · [[OS-Faults - Fault tolerance#^o02|objective 2]] · [[OS-Faults - Fault tolerance#^o03|objective 3]] · [[OS-Faults - Fault tolerance#^o04|objective 4]] · [[OS-Faults - Fault tolerance#^o05|objective 5]]

## How to know you master this path

You explain without help how a journaling file system recovers after a power cut.

## Map

![[map - ruta-persistencia.svg]]

Editable version: [[map - ruta-persistencia.canvas]]

## Next

- **Back to:** [[Path - Operating systems in depth]]
%% gen:fin %%

## My journey

- 
