---
id: ruta-memoria-virtual
tipo: ruta
titulo: Virtual memory and paging
orden: 2
procedencia: fuente
cobertura: profunda
pasos:
- cs-os-memory#^t04
- cs-os-memory#^t02
- cs-os-memory#^t08
entrada_requiere:
- ruta-espacios-de-direcciones
entrada_recomienda: []
estado: sin-empezar
---

# Virtual memory and paging

%% gen:inicio %%
> [!info] Learning path
> **You are in:** [[Paths]] › [[Path - Computer science]] › [[Path - Computer systems]] › [[Path - Operating systems in depth]] › [[Path - Memory]] › **Virtual memory and paging**
> **Provenance of the order:** `fuente` — OSTEP ch. 18-23
> **Coverage:** `profunda`

**For whom:** After address spaces.

**When you finish you will be able to:** Paging, TLBs, multi-level page tables, swapping to disk and replacement policies.

## Before you start

- **You need first (requires)**: [[Path - Address spaces and translation]]

## Steps

*Follow the order; steps are links to the knowledge base (not copies). Each one says what to read and how to check, without help, that you master it.*

1. **Study** the topic [[OS-Memory - Memory Management#^t04|Concepts of paging, page replacement, thrashing and allocation of pages and frames]] in unit [[OS-Memory - Memory Management]]
   - **Read:** *Operating Systems: Three Easy Pieces*: ch. 18 [Introduction to Paging](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-paging.pdf), ch. 19 [Translation Lookaside Buffers](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-tlbs.pdf), ch. 20 [Advanced Page Tables](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-smalltables.pdf)
   - **Check without help:** [[OS-Memory - Memory Management#^o02|objective 2]]
   - *Guidance:* Compute translations by hand before using the simulator.
2. **Study** the topic [[OS-Memory - Memory Management#^t02|Impact of memory hierarchy including cache concept, cache lookup, and per-CPU caching on operating system mechanisms and policy]] in unit [[OS-Memory - Memory Management]]
   - **Read:** *Operating Systems: Three Easy Pieces*: ch. 19 [Translation Lookaside Buffers](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-tlbs.pdf)
   - **Check without help:** [[OS-Memory - Memory Management#^o04|objective 4]]
3. **Study** the topic [[OS-Memory - Memory Management#^t08|Virtual memory: leveraging virtual memory hardware for OS services and efficiency]] in unit [[OS-Memory - Memory Management]]
   - **Read:** *Operating Systems: Three Easy Pieces*: ch. 21 [Swapping: Mechanisms](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-beyondphys.pdf), ch. 22 [Swapping: Policies](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-beyondphys-policy.pdf), ch. 23 [Complete VM Systems](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-complete.pdf)
   - **Check without help:** [[OS-Memory - Memory Management#^o05|objective 5]]

## How to know you master this path

You explain without help what happens on a page fault and measure in your own program the effect of traversing a matrix by rows or by columns.

## Map

![[map - ruta-memoria-virtual.svg]]

Editable version: [[map - ruta-memoria-virtual.canvas]]

## Next

- **Next:** [[Path - Memory allocation]]
- **Back to:** [[Path - Memory]]
%% gen:fin %%

## My journey

- 
