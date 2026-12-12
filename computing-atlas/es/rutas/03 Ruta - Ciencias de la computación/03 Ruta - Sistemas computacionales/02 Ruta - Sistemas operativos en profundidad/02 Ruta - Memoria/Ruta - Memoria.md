---
id: ruta-memoria
tipo: ruta
titulo: Memoria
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

# Memoria

%% gen:inicio %%
> [!info] Ruta de aprendizaje
> **Estás en:** [[Rutas]] › [[Ruta - Ciencias de la computación]] › [[Ruta - Sistemas computacionales]] › [[Ruta - Sistemas operativos en profundidad]] › **Memoria**
> **Procedencia del orden:** `fuente` — OSTEP caps. 13-23; temas de CS2023 OS-Memory
> **Cobertura:** `profunda`

**Para quién:** Segunda parte de la virtualización: la memoria.

**Al terminar podrás:** Cómo cada proceso cree tener una memoria propia y cómo el sistema y el hardware la traducen, la asignan y la amplían con el disco.

## Antes de empezar

- **Conviene antes** (recomienda): [[Ruta - Procesos y planificación]]

## Pasos

*Sigue el orden; los pasos son enlaces a la base científica (no copias). Cada uno indica qué leer y cómo comprobar, sin ayuda, que lo dominas.*

1. **Subruta:** [[Ruta - Espacios de direcciones y traducción]] — Direcciones lógicas y físicas, traducción por hardware (base y límite) y segmentación.
2. **Subruta:** [[Ruta - Memoria virtual y paginación]] — Paginación, TLB, tablas de páginas multinivel, intercambio con disco y políticas de reemplazo.
3. **Subruta:** [[Ruta - Asignación de memoria]] — Listas libres, clases de tamaño, asignadores por bloques y fragmentación.

## Cómo saber que dominas esta ruta

Dada una dirección virtual y una tabla de páginas, calculas a mano la dirección física, y lo compruebas con el simulador de OSTEP.

## Mapa

![[mapa - ruta-memoria.svg]]

Versión editable: [[mapa - ruta-memoria.canvas]]

## Después

- **Siguiente:** [[Ruta - Concurrencia]]
- **Vuelve a:** [[Ruta - Sistemas operativos en profundidad]]
%% gen:fin %%

## Mi recorrido

*Notas, dudas y evidencias de esta ruta.*

- 
