# Learn science in computing — Computing Atlas (English)

A system of paths to learn computer science **like a scientist**, from elementary mathematics to reading research, in Obsidian. These are not
notes that explain things to you: they are **paths, maps, questions, objectives, specific chapters of real sources and space for your own
work**.

*Versión en español: branch / rama [`es`](../../tree/es).*

## Getting started
1. Clone the repository and open the **`computing-atlas/en`** folder in Obsidian (better: copy it to your own vault folder and open that copy).
2. Start with **`Home.md`** → *Path - Start here*.
3. In Obsidian, enable the core plugins **Templates** (folder `templates`), **Bases** (Obsidian ≥ 1.9) and **Canvas**.

## What it contains
| | |
|---|---|
| **Paths** (`paths/`) | 34 recursive paths: where to start, which chapter to read, how to check without help that you master it and what comes next. From scratch (algebra and Python interleaved) to operating systems and paging |
| **Knowledge base** (`knowledge/`) | 7 branches, 55 areas, 290 units, ~1,800 topics, mapped to CS2023, SWEBOK v4, CE2016 and other frameworks; prerequisites of kind *requires / recommends / completes* |
| **Library** (`library/`) | 149 sources with verified metadata (Crossref, Open Library, arXiv) and what the AI actually consulted of each |
| **Maps** (`maps/`) | Deterministic black-and-white maps (SVG and JSON Canvas), one per branch, area and path |
| **Method** (`method/`) | User guide, evidence-based learning methodology with AI, practices of scientists and engineers |

**Translation:** framework units keep their original English titles (CS2023, SWEBOK v4, CE2016), and topics, objectives, book sections and
library titles are verbatim from the sources. Own texts were translated by AI from the Spanish originals (`investigacion/datos/en.yaml`).
The research log and ADRs (`investigacion/`, `docs/`) are in Spanish. Library cards are rendered from the verified cards of the `es` branch
(the English builder leaves them as they are when the Spanish vault is not present).

## Regenerate and check
```
pip install pyyaml
python3 herramientas/en/construir_en.py                  # nodes, paths and library from investigacion/datos/ + en.yaml
python3 computing-atlas/en/system/motor/roadmap.py       # maps
python3 computing-atlas/en/system/motor/validar.py       # validation and simulated walkthroughs
python3 -m unittest discover -s tests -t .               # tests
```

## Licenses
Code: **MIT** ([`LICENSE`](LICENSE)). Own content: **CC BY-NC-SA 4.0** ([`LICENSE-CONTENT.txt`](LICENSE-CONTENT.txt)). Third-party material
(CS2023, SWEBOK, CE2016, OpenStax and others) keeps its own terms: [`THIRD-PARTY-NOTICES.md`](THIRD-PARTY-NOTICES.md) · [`LICENSING.md`](LICENSING.md).
