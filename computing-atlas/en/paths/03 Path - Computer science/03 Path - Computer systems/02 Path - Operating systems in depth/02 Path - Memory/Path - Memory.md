---
id: ruta-memoria
tipo: ruta
titulo: Memory
orden: 2
procedencia: fuente
cobertura: profunda
pasos:
- ruta-espacios-de-direcciones
- ruta-memoria-virtual
- ruta-asignacion-de-memoria
entrada_requiere: []
entrada_recomienda:
- ruta-procesos
estado: sin-empezar
---

# Memory

%% gen:inicio %%
> [!info] Learning path
> **You are in:** [[Paths]] › [[Path - Computer science]] › [[Path - Computer systems]] › [[Path - Operating systems in depth]] › **Memory**
> **Provenance of the order:** `fuente` — OSTEP ch. 13-23; CS2023 OS-Memory topics
> **Coverage:** `profunda`

**For whom:** Second part of virtualisation: memory.

**When you finish you will be able to:** How each process believes it has its own memory and how the system and the hardware translate it, allocate it and extend it with the disk.

## Before you start

- **Advisable first (recommends)**: [[Path - Processes and scheduling]]

## Steps

*Follow the order; steps are links to the knowledge base (not copies). Each one says what to read and how to check, without help, that you master it.*

1. **Sub-path:** [[Path - Address spaces and translation]] — Logical and physical addresses, hardware translation (base and bounds) and segmentation.
2. **Sub-path:** [[Path - Virtual memory and paging]] — Paging, TLBs, multi-level page tables, swapping to disk and replacement policies.
3. **Sub-path:** [[Path - Memory allocation]] — Free lists, size classes, block allocators and fragmentation.

## How to know you master this path

Given a virtual address and a page table, you compute the physical address by hand and check it with OSTEP's simulator.

## Map

![[map - ruta-memoria.svg]]

Editable version: [[map - ruta-memoria.canvas]]

## Next

- **Next:** [[Path - Concurrency]]
- **Back to:** [[Path - Operating systems in depth]]
%% gen:fin %%

## My journey

- 
