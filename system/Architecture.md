---
tipo: informe
---

# Architecture

Short version for the vault. The full decision record is in the repository (`docs/adr/0011` to `0015`).

## Two structures
```
paths/      (pedagogical: where to start, in what order, how to check mastery)
 └─ Path → sub-paths → sub-paths … (no limit; ≤ 9 steps per level)
       └─ steps = references by id to the base:  unit · area · topic (unit#^tNN)
                         │
knowledge/  (knowledge base: classification with no pedagogical order)
Branches (7, aligned with the OECD FORD fields)
 └─ Areas (55, with deep / basic / skeleton coverage)
     └─ Units (290, from CS2023, SWEBOK v4, CE2016, OpenStax or marked own units)
         └─ Topics (≈1,800 leaves inside each unit, linkable with #^tNN)
+ prerequisites between areas: requiere · recomienda · completa_con   + see also (associative)   + readings by chapter   + library
```
- **Canonical representation:** the folders (hierarchy) and each note's frontmatter. There is no database: the engine reads the vault.
  A hand-made sub-path (folder with a `tipo: ruta` note) appears on the maps by itself.
- **System and user keys:** the system rewrites `id, tipo, orden, procedencia, codigo, correspondencias, relacionados, prerrequisitos,
  requiere, recomienda, completa_con, cobertura, titulo_original, pasos, entrada_requiere, entrada_recomienda`. The others (`estado`, `titulo`,
  any key you add) are yours and are never overwritten.
- **Stable identifiers:** the `id` does not change even if the title or folder does, and ids, topic anchors and path references are the same
  as in the Spanish vault.
- **Generated versus personal:** only what lies between `%% gen:inicio %%` and `%% gen:fin %%` and files carrying the generated marker are
  rewritten. `work/` is exclusively yours.

## How the English vault is built
- Same research data as the Spanish vault; English text of own content comes from `investigacion/datos/en.yaml` (the builder fails if an entry
  is missing). Builder: `herramientas/en/construir_en.py`.
- Framework units keep their original English titles; topics, objectives, book sections and library titles are verbatim from their sources.
- Engine: the bilingual engine of Study Atlas (`study-atlas/en`), installed in `system/motor/` with `textos.json` and `config.json`.

## Maps
- Single engine `system/motor/roadmap.py` (standard Python, no dependencies). Trees by contours (Reingold-Tilford, n-ary).
- A three-line `_mapa.py` in each branch, area and **path** folder, regenerating only that subtree.
- Outputs: monochrome SVG and JSON Canvas per branch, area and path; master map (down to units, and complete with topics); `maps/Paths.svg`
  (all paths); prerequisites view (thick line: requires · dashed: recommends · dotted: completes the area).
- Each path's map: its steps and one more level (progressive disclosure). The complete map exists, but it is not for studying.
- `--check` detects missing, stale or obsolete maps; `--prune` removes obsolete ones; a file without the marker is never overwritten.

## Validation
`system/motor/validar.py` checks links, topic and objective anchors (and that a linked topic's text has not changed), prerequisite cycles
(all and `requiere` only), Canvas files, up-to-date maps and, with `recorridos.py`, the paths: references, width per level, readings and
checks on every step, cycles between paths and three learner walkthroughs ([[Simulated walkthroughs]]).

## Why
See [[Traceability]] (decision → rationale), [[Research report]] and [[Limitations and improvements]].
