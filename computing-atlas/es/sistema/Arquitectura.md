---
tipo: informe
---

# Arquitectura

Versión resumida para el vault. El registro completo de decisiones está en el repositorio (`docs/adr/0011` a `0014`).

## Dos estructuras
```
rutas/  (pedagógica: por dónde empezar, en qué orden, cómo comprobar el dominio)
 └─ Ruta → subrutas → subrutas … (sin límite; ≤ 9 pasos por nivel)
       └─ pasos = referencias por id a la base:  unidad · área · tema (unidad#^tNN)
                         │
roadmap/ (base científica: clasificación sin orden pedagógico)
Ramas (7, alineadas con los campos FORD de la OCDE)
 └─ Áreas (55, con cobertura profunda / básica / esqueleto)
     └─ Unidades (290, de CS2023, SWEBOK v4, CE2016, OpenStax o propias marcadas)
         └─ Temas (≈1.800 hojas dentro de cada unidad, enlazables con #^tNN)
+ prerrequisitos entre áreas: requiere · recomienda · completa_con   + ver también (asociativa)   + lecturas por capítulo   + biblioteca
```
- **Representación canónica:** las carpetas (jerarquía) y el frontmatter de cada nota. No hay base de datos: el motor lee el vault.
  Una subruta creada a mano (carpeta con nota `tipo: ruta`) aparece sola en los mapas.
- **Claves del sistema y del usuario:** el sistema reescribe `id, tipo, orden, procedencia, codigo, correspondencias, relacionados,
  prerrequisitos, requiere, recomienda, completa_con, cobertura, titulo_original, pasos, entrada_requiere, entrada_recomienda`. Las demás
  (`estado`, `titulo`, cualquier clave que añadas) son tuyas y nunca se sobrescriben.
- **Identificadores estables:** el `id` no cambia aunque cambien el título o la carpeta. Si renombras o mueves una nota, se respeta.
- **Generado frente a personal:** solo se reescribe lo que está entre `%% gen:inicio %%` y `%% gen:fin %%` y los archivos con la marca de
  generado. `trabajo/` es exclusivamente tuyo.

## Mapas
- Motor único `sistema/motor/roadmap.py` (Python estándar, sin dependencias). Árboles por contornos (Reingold-Tilford, n-ario).
- Un `_mapa.py` de tres líneas en cada carpeta de rama, área y **ruta**, que regenera solo ese subárbol.
- Salidas: SVG monocromo y JSON Canvas por rama, área y ruta; mapa maestro (hasta unidades y completo con temas); `mapas/Rutas.svg`
  (todas las rutas); vista de prerrequisitos (línea gruesa: requiere · discontinua: recomienda · punteada: completa el área).
- Mapa de cada ruta: sus pasos y un nivel más (divulgación progresiva). El mapa completo existe, pero no es para estudiar.
- `--check` detecta mapas ausentes, desactualizados u obsoletos; `--prune` elimina los obsoletos; un archivo sin la marca nunca se sobrescribe.

## Validación
`sistema/motor/validar.py` comprueba enlaces, anclas de temas y objetivos (y que el texto del tema enlazado no haya cambiado), ciclos de
prerrequisitos (todos y solo `requiere`), Canvas, mapas al día y, con `recorridos.py`, las rutas: referencias, anchura por nivel, lecturas y
comprobaciones en cada paso, ciclos entre rutas y tres recorridos de estudiante ([[Recorridos simulados]]).

## Por qué así
Ver [[Trazabilidad]] (decisión → fundamento), [[Informe de investigación]] y [[Limitaciones y mejoras]].
