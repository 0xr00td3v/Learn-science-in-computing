---
id: ruta-concurrencia
tipo: ruta
titulo: Concurrency
orden: 3
procedencia: fuente
cobertura: profunda
pasos:
- cs-os-concurrency
entrada_requiere:
- ruta-procesos
entrada_recomienda: []
estado: sin-empezar
---

# Concurrency

%% gen:inicio %%
> [!info] Learning path
> **You are in:** [[Paths]] › [[Path - Computer science]] › [[Path - Computer systems]] › [[Path - Operating systems in depth]] › **Concurrency**
> **Provenance of the order:** `fuente` — OSTEP ch. 26-33
> **Coverage:** `profunda`

**For whom:** Second piece of OSTEP.

**When you finish you will be able to:** Threads, locks, condition variables, semaphores and concurrency bugs.

## Before you start

- **You need first (requires)**: [[Path - Processes and scheduling]]

## Steps

*Follow the order; steps are links to the knowledge base (not copies). Each one says what to read and how to check, without help, that you master it.*

1. **Study** [[OS-Concurrency - Concurrency]] · `OS-Concurrency`
   - **Read:** *Operating Systems: Three Easy Pieces*: ch. 26 [Concurrency and Threads](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-intro.pdf), ch. 27 [Thread API](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-api.pdf), ch. 28 [Locks](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-locks.pdf), ch. 29 [Locked Data Structures](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-locks-usage.pdf), ch. 30 [Condition Variables](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-cv.pdf), ch. 31 [Semaphores](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-sema.pdf), ch. 32 [Concurrency Bugs](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-bugs.pdf), ch. 33 [Event-based Concurrency](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-events.pdf)
   - **Check without help:** [[OS-Concurrency - Concurrency#^o01|objective 1]] · [[OS-Concurrency - Concurrency#^o02|objective 2]] · [[OS-Concurrency - Concurrency#^o03|objective 3]] · [[OS-Concurrency - Concurrency#^o04|objective 4]] · [[OS-Concurrency - Concurrency#^o05|objective 5]] · [[OS-Concurrency - Concurrency#^o06|objective 6]]

## How to know you master this path

You find and fix a race condition in a threaded program without help, and explain why your fix works.

## Map

![[map - ruta-concurrencia.svg]]

Editable version: [[map - ruta-concurrencia.canvas]]

## Next

- **Next:** [[Path - Persistence]]
- **Back to:** [[Path - Operating systems in depth]]
%% gen:fin %%

## My journey

- 
