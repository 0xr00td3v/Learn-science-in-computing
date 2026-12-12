---
id: guia-de-uso
tipo: metodo
titulo: User guide
---

# User guide

> [!important] Where to write
> This is the **generated** English vault of Computing Atlas: the tools build it from the research data, and it is not edited by hand.
> To study, copy this folder to your own vault and open that copy in Obsidian. (The sync tool that updates a personal vault without
> touching your work exists for the Spanish vault; an English personal-vault sync is not available yet.)

## What is in this vault
| Folder | What it is | Who writes it |
|---|---|---|
| `paths/` | Recursive **learning paths**: where to start, what to read, how to check mastery | The generator keeps the grey block; your `estado` and your *My journey* section are yours |
| `knowledge/` | The **knowledge base**: **branches → areas → units**, with topics as leaves inside each unit | The generator creates the notes and keeps the grey block (`%% gen %%`); **everything else is yours** |
| `maps/` | Master map (black-and-white SVG), version with all topics, index, prerequisites and full paths map | Engine only |
| `library/` | Sources with verified metadata (Crossref, Open Library, arXiv or the page itself) and what the AI consulted of each (`consulta_ia`) | Verifier + your reading notes |
| `work/` | Your notes, diagrams, experiments, projects, questions, errors, readings, journal and evidence | You only |
| `templates/` | 12 short templates (*Templates* plugin, `Ctrl/Cmd+P → Insert template`) | — |
| `method/` | This guide, the [[Learning methodology with AI]], [[Practices of scientists and engineers]] and [[Current awareness]] | — |
| `news/` | OPML sources | — |
| `system/` | Engine, reports, traceability, Bases views | — |

## Two structures: paths and knowledge base
- **Paths (`paths/`)**: the **pedagogical** structure. They answer *where do I start, what do I study first, when do I go deeper and how do I
  know I master it*. Each path has sub-paths, which can have their own, with no depth limit. Each level shows only its steps (at most 9) and a
  map of that level and the next. At the top of each path, **"You are in"** shows your position; at the bottom, **"Next"** shows the next step.
- **Knowledge base (`knowledge/`)**: the **reference** structure. It organises knowledge by discipline, with no pedagogical order. Paths link
  to it; they copy nothing. If a unit changes, every path that uses it sees the change.
- **Prerequisite kinds** (in areas and paths): **requiere** = you need it to start · **recomienda** = advisable before going deeper ·
  **completa** = you need it to complete the whole area, not to start. "See also" relations are never prerequisites. The "What you can start"
  layers use only *requiere*.
- **Coverage**: `profunda` (deep: verbatim topics or objectives from a source), `basica` (basic: own units with sources) and `esqueleto`
  (skeleton: to be developed; only mappings, questions and research lines). Maps draw skeletons with a dashed border.

> [!note] Frontmatter keys and values are canonical (Spanish) in both languages, so maps, views and sync work the same.
> Glossary: `tipo` kind · `titulo` title · `orden` order · `procedencia` provenance (`fuente` source, `sintesis` synthesis, `inferencia` inference,
> `decision`, `hipotesis` hypothesis) · `estado` status (`sin-empezar` not started, `en-curso` in progress, `completada` done; units:
> `explorando`, `estudiando`, `consolidado`) · `requiere` requires · `recomienda` recommends · `completa_con` completed with · `cobertura`
> coverage · `pasos` steps · `lectura` reading (`sin-leer`, `leyendo`, `leida`) · `consulta_ia` what the AI consulted · `acceso` access
> (`abierto` open, `restringido` restricted) · `nodos` nodes.

## How to walk a path
1. Read **For whom** and **Before you start**. If something marked *requiere* is missing, go to that path first.
2. For each step: open the link to the base, read the **listed chapters** at the original source and check the linked objectives **without
   help** (template *Learning evidence*).
3. When you pass the **mastery criterion**, set `estado: completada` on the path (`sin-empezar` → `en-curso` → `completada`). To continue another
   day, open [[Paths.base]].
4. Want to go deeper than a path offers? Create a folder inside its folder with a note that has `tipo: ruta`, a unique `id` and a `pasos` list
   of base ids. The engine adds it to the maps as a sub-path.

## How to read a node
- **Card:** where it comes from (verbatim source, synthesis or decision) and its provenance.
- **Learning objectives:** verbatim from the source (CS2023 or CE2016). They are your exam without help; they carry no answers.
- **Topics:** leaves of the tree, in the source's original language, with their level (*CS Core*, *KA Core*, *Non-core*). Link one with `[[unit#^t03]]`.
- **Relations / prerequisites:** with their basis (`fuente`, `sintesis`, `decision`) and rationale.
- **Questions to start:** proposed by the AI, marked as such. Delete or change them.
- **Sources to investigate:** links to the library, with their access condition.
- **My questions / My work:** your space. The generator never touches it.
- **`estado`** (property): `sin-empezar` → `explorando` → `estudiando` → `consolidado`. Only mark `consolidado` if you meet the objectives **without help**.

## A day of work
1. Open a unit, template **Study session**.
2. Follow the cycle of the [[Learning methodology with AI]] (try → read → explain → draw → experiment → check with AI → check without help).
3. A topic that deserves its own note: template **Own concept** in `work/notes/`, linked to `[[unit#^tNN]]`.

## Diagrams
- **Your diagrams** go in `work/diagrams/` (Canvas, Excalidraw or SVG). They are personal work: **no script touches them**.
- **Roadmap maps** are generated infrastructure. To modify one, duplicate it into `work/diagrams/`.

## Regenerating maps and checking the vault
From the vault folder (requires Python 3.10+, no dependencies):
```
python3 system/motor/roadmap.py            # regenerates everything deterministically
python3 system/motor/roadmap.py --check    # are any maps stale? (writes nothing)
python3 system/motor/roadmap.py --prune    # deletes maps of nodes that no longer exist
python3 "knowledge/03 Computer science/_mapa.py"   # only that branch's sub-map (every branch, area and path has one)
python3 system/motor/validar.py            # full vault validation
```

## Extending the roadmap
- **New unit or area:** create the folder or note with frontmatter (`id` unique, `tipo`, `titulo`, `orden`) and run the engine again; it appears on the maps.
- **New source:** template **Quick source**; if it deserves a place in the library, add it to `investigacion/datos/candidatas.yaml` in the
  repository (with its English reason in `investigacion/datos/en.yaml`), run the verifier and the English builder.
- **Moving or renaming:** Obsidian updates links; the engine uses the `id`, which does not change.

## Obsidian setup (once)
The vault ships no configuration of its own so as not to impose settings. In **Settings → Core plugins**, enable:
- **Templates**, and in its options set the template folder = `templates`.
- **Bases** (Obsidian ≥ 1.9) for [[Progress.base]], [[Paths.base]] and [[Library.base]].
- **Canvas** for the `.canvas` maps.
Recommended in **Files and links**: "Automatically update internal links" on, and `work/notes` as the folder for new notes.
