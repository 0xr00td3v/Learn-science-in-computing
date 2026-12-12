---
id: ruta-asignacion-de-memoria
tipo: ruta
titulo: Asignación de memoria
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

# Asignación de memoria

%% gen:inicio %%
> [!info] Ruta de aprendizaje
> **Estás en:** [[Rutas]] › [[Ruta - Ciencias de la computación]] › [[Ruta - Sistemas computacionales]] › [[Ruta - Sistemas operativos en profundidad]] › [[Ruta - Memoria]] › **Asignación de memoria**
> **Procedencia del orden:** `fuente` — OSTEP caps. 14 y 17
> **Cobertura:** `profunda`

**Para quién:** Complemento: cómo se reparte la memoria libre.

**Al terminar podrás:** Listas libres, clases de tamaño, asignadores por bloques y fragmentación.

## Antes de empezar

Nada: puedes empezar por aquí.

## Pasos

*Sigue el orden; los pasos son enlaces a la base científica (no copias). Cada uno indica qué leer y cómo comprobar, sin ayuda, que lo dominas.*

1. **Estudia** el tema [[OS-Memory - Gestión de memoria#^t05|Allocation/deallocation/storage techniques (algorithms and data structure) performance and flexibility Example concept: Arenas, slab allocators, free lists, size classes, heterogeneously sized pages (huge pages)]] de la unidad [[OS-Memory - Gestión de memoria]]
   - **Lee:** *Operating Systems: Three Easy Pieces*: cap. 14 [Memory API](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-api.pdf), cap. 17 [Free Space Management](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-freespace.pdf)
   - **Comprueba sin ayuda:** [[OS-Memory - Gestión de memoria#^o01|objetivo 1]] · [[OS-Memory - Gestión de memoria#^o02|objetivo 2]] · [[OS-Memory - Gestión de memoria#^o03|objetivo 3]] · [[OS-Memory - Gestión de memoria#^o04|objetivo 4]] · [[OS-Memory - Gestión de memoria#^o05|objetivo 5]] · [[OS-Memory - Gestión de memoria#^o06|objetivo 6]]
2. **Estudia** el tema [[OS-Memory - Gestión de memoria#^t07|Security mechanisms and concepts in memory management including sandboxing, protection, isolation, and relevant vectors of attack]] de la unidad [[OS-Memory - Gestión de memoria]]
   - **Lee:** *Operating Systems: Three Easy Pieces*: cap. 13 [Address Spaces](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-intro.pdf), cap. 14 [Memory API](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-api.pdf), cap. 15 [Address Translation](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-mechanism.pdf), cap. 16 [Segmentation](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-segmentation.pdf), cap. 17 [Free Space Management](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-freespace.pdf), cap. 18 [Introduction to Paging](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-paging.pdf), cap. 19 [Translation Lookaside Buffers](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-tlbs.pdf), cap. 20 [Advanced Page Tables](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-smalltables.pdf), cap. 21 [Swapping: Mechanisms](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-beyondphys.pdf), cap. 22 [Swapping: Policies](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-beyondphys-policy.pdf), cap. 23 [Complete VM Systems](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-complete.pdf)
   - **Comprueba sin ayuda:** [[OS-Memory - Gestión de memoria#^o06|objetivo 6]]

## Cómo saber que dominas esta ruta

Implementas sin ayuda un asignador sencillo con lista libre y mides su fragmentación.

## Mapa

![[mapa - ruta-asignacion-de-memoria.svg]]

Versión editable: [[mapa - ruta-asignacion-de-memoria.canvas]]

## Después

- **Vuelve a:** [[Ruta - Memoria]]
%% gen:fin %%

## Mi recorrido

*Notas, dudas y evidencias de esta ruta.*

- 
