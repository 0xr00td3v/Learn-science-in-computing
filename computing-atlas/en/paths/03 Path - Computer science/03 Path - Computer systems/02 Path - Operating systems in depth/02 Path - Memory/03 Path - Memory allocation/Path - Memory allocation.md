---
id: ruta-asignacion-de-memoria
tipo: ruta
titulo: Memory allocation
orden: 3
procedencia: fuente
cobertura: profunda
pasos:
- cs-os-memory#^t05
- cs-os-memory#^t07
entrada_requiere: []
entrada_recomienda: []
estado: sin-empezar
---

# Memory allocation

%% gen:inicio %%
> [!info] Learning path
> **You are in:** [[Paths]] › [[Path - Computer science]] › [[Path - Computer systems]] › [[Path - Operating systems in depth]] › [[Path - Memory]] › **Memory allocation**
> **Provenance of the order:** `fuente` — OSTEP ch. 14 and 17
> **Coverage:** `profunda`

**For whom:** Complement: how free memory is handed out.

**When you finish you will be able to:** Free lists, size classes, block allocators and fragmentation.

## Before you start

Nothing: you can start here.

## Steps

*Follow the order; steps are links to the knowledge base (not copies). Each one says what to read and how to check, without help, that you master it.*

1. **Study** the topic [[OS-Memory - Memory Management#^t05|Allocation/deallocation/storage techniques (algorithms and data structure) performance and flexibility Example concept: Arenas, slab allocators, free lists, size classes, heterogeneously sized pages (huge pages)]] in unit [[OS-Memory - Memory Management]]
   - **Read:** *Operating Systems: Three Easy Pieces*: ch. 14 [Memory API](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-api.pdf), ch. 17 [Free Space Management](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-freespace.pdf)
   - **Check without help:** [[OS-Memory - Memory Management#^o01|objective 1]] · [[OS-Memory - Memory Management#^o02|objective 2]] · [[OS-Memory - Memory Management#^o03|objective 3]] · [[OS-Memory - Memory Management#^o04|objective 4]] · [[OS-Memory - Memory Management#^o05|objective 5]] · [[OS-Memory - Memory Management#^o06|objective 6]]
2. **Study** the topic [[OS-Memory - Memory Management#^t07|Security mechanisms and concepts in memory management including sandboxing, protection, isolation, and relevant vectors of attack]] in unit [[OS-Memory - Memory Management]]
   - **Read:** *Operating Systems: Three Easy Pieces*: ch. 13 [Address Spaces](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-intro.pdf), ch. 14 [Memory API](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-api.pdf), ch. 15 [Address Translation](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-mechanism.pdf), ch. 16 [Segmentation](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-segmentation.pdf), ch. 17 [Free Space Management](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-freespace.pdf), ch. 18 [Introduction to Paging](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-paging.pdf), ch. 19 [Translation Lookaside Buffers](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-tlbs.pdf), ch. 20 [Advanced Page Tables](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-smalltables.pdf), ch. 21 [Swapping: Mechanisms](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-beyondphys.pdf), ch. 22 [Swapping: Policies](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-beyondphys-policy.pdf), ch. 23 [Complete VM Systems](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-complete.pdf)
   - **Check without help:** [[OS-Memory - Memory Management#^o06|objective 6]]

## How to know you master this path

You implement a simple free-list allocator without help and measure its fragmentation.

## Map

![[map - ruta-asignacion-de-memoria.svg]]

Editable version: [[map - ruta-asignacion-de-memoria.canvas]]

## Next

- **Back to:** [[Path - Memory]]
%% gen:fin %%

## My journey

- 
