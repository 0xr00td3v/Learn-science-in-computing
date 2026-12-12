---
id: ruta-memoria-virtual
tipo: ruta
titulo: Memoria virtual y paginación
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

# Memoria virtual y paginación

%% gen:inicio %%
> [!info] Ruta de aprendizaje
> **Estás en:** [[Rutas]] › [[Ruta - Ciencias de la computación]] › [[Ruta - Sistemas computacionales]] › [[Ruta - Sistemas operativos en profundidad]] › [[Ruta - Memoria]] › **Memoria virtual y paginación**
> **Procedencia del orden:** `fuente` — OSTEP caps. 18-23
> **Cobertura:** `profunda`

**Para quién:** Tras los espacios de direcciones.

**Al terminar podrás:** Paginación, TLB, tablas de páginas multinivel, intercambio con disco y políticas de reemplazo.

## Antes de empezar

- **Necesitas antes** (requiere): [[Ruta - Espacios de direcciones y traducción]]

## Pasos

*Sigue el orden; los pasos son enlaces a la base científica (no copias). Cada uno indica qué leer y cómo comprobar, sin ayuda, que lo dominas.*

1. **Estudia** el tema [[OS-Memory - Gestión de memoria#^t04|Concepts of paging, page replacement, thrashing and allocation of pages and frames]] de la unidad [[OS-Memory - Gestión de memoria]]
   - **Lee:** *Operating Systems: Three Easy Pieces*: cap. 18 [Introduction to Paging](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-paging.pdf), cap. 19 [Translation Lookaside Buffers](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-tlbs.pdf), cap. 20 [Advanced Page Tables](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-smalltables.pdf)
   - **Comprueba sin ayuda:** [[OS-Memory - Gestión de memoria#^o02|objetivo 2]]
   - *Orientación:* Calcula traducciones a mano antes de usar el simulador.
2. **Estudia** el tema [[OS-Memory - Gestión de memoria#^t02|Impact of memory hierarchy including cache concept, cache lookup, and per-CPU caching on operating system mechanisms and policy]] de la unidad [[OS-Memory - Gestión de memoria]]
   - **Lee:** *Operating Systems: Three Easy Pieces*: cap. 19 [Translation Lookaside Buffers](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-tlbs.pdf)
   - **Comprueba sin ayuda:** [[OS-Memory - Gestión de memoria#^o04|objetivo 4]]
3. **Estudia** el tema [[OS-Memory - Gestión de memoria#^t08|Virtual memory: leveraging virtual memory hardware for OS services and efficiency]] de la unidad [[OS-Memory - Gestión de memoria]]
   - **Lee:** *Operating Systems: Three Easy Pieces*: cap. 21 [Swapping: Mechanisms](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-beyondphys.pdf), cap. 22 [Swapping: Policies](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-beyondphys-policy.pdf), cap. 23 [Complete VM Systems](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-complete.pdf)
   - **Comprueba sin ayuda:** [[OS-Memory - Gestión de memoria#^o05|objetivo 5]]

## Cómo saber que dominas esta ruta

Explicas sin ayuda qué ocurre en un fallo de página y mides en un programa propio el efecto de recorrer una matriz por filas o por columnas.

## Mapa

![[mapa - ruta-memoria-virtual.svg]]

Versión editable: [[mapa - ruta-memoria-virtual.canvas]]

## Después

- **Siguiente:** [[Ruta - Asignación de memoria]]
- **Vuelve a:** [[Ruta - Memoria]]
%% gen:fin %%

## Mi recorrido

*Notas, dudas y evidencias de esta ruta.*

- 
