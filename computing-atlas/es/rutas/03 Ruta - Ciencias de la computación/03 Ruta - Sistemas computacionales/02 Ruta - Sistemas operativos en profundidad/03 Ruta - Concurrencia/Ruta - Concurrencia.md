---
id: ruta-concurrencia
tipo: ruta
titulo: Concurrencia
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

# Concurrencia

%% gen:inicio %%
> [!info] Ruta de aprendizaje
> **Estás en:** [[Rutas]] › [[Ruta - Ciencias de la computación]] › [[Ruta - Sistemas computacionales]] › [[Ruta - Sistemas operativos en profundidad]] › **Concurrencia**
> **Procedencia del orden:** `fuente` — OSTEP caps. 26-33
> **Cobertura:** `profunda`

**Para quién:** Segunda pieza de OSTEP.

**Al terminar podrás:** Hilos, cerrojos, variables de condición, semáforos y errores de concurrencia.

## Antes de empezar

- **Necesitas antes** (requiere): [[Ruta - Procesos y planificación]]

## Pasos

*Sigue el orden; los pasos son enlaces a la base científica (no copias). Cada uno indica qué leer y cómo comprobar, sin ayuda, que lo dominas.*

1. **Estudia** [[OS-Concurrency - Concurrencia]] · `OS-Concurrency`
   - **Lee:** *Operating Systems: Three Easy Pieces*: cap. 26 [Concurrency and Threads](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-intro.pdf), cap. 27 [Thread API](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-api.pdf), cap. 28 [Locks](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-locks.pdf), cap. 29 [Locked Data Structures](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-locks-usage.pdf), cap. 30 [Condition Variables](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-cv.pdf), cap. 31 [Semaphores](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-sema.pdf), cap. 32 [Concurrency Bugs](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-bugs.pdf), cap. 33 [Event-based Concurrency](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-events.pdf)
   - **Comprueba sin ayuda:** [[OS-Concurrency - Concurrencia#^o01|objetivo 1]] · [[OS-Concurrency - Concurrencia#^o02|objetivo 2]] · [[OS-Concurrency - Concurrencia#^o03|objetivo 3]] · [[OS-Concurrency - Concurrencia#^o04|objetivo 4]] · [[OS-Concurrency - Concurrencia#^o05|objetivo 5]] · [[OS-Concurrency - Concurrencia#^o06|objetivo 6]]

## Cómo saber que dominas esta ruta

Encuentras y corriges sin ayuda una condición de carrera en un programa con hilos, y explicas por qué tu corrección funciona.

## Mapa

![[mapa - ruta-concurrencia.svg]]

Versión editable: [[mapa - ruta-concurrencia.canvas]]

## Después

- **Siguiente:** [[Ruta - Persistencia]]
- **Vuelve a:** [[Ruta - Sistemas operativos en profundidad]]
%% gen:fin %%

## Mi recorrido

*Notas, dudas y evidencias de esta ruta.*

- 
