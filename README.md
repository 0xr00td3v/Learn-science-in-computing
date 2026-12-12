# Learn science in computing — Computing Atlas (English)

A system of paths to learn computer science **like a scientist**, from elementary mathematics to reading research, in Obsidian. These are not
notes that explain things to you: they are **paths, maps, questions, objectives, specific chapters of real sources and space for your own
work**.

*Versión en español: branch / rama [`es`](../../tree/es).*

## Getting started
1. Clone the repository (`git clone -b en https://github.com/0xr00td3v/Learn-science-in-computing.git`) and open the folder in Obsidian as a vault.
2. Start with **`Home.md`** → *Path - Start here*.
3. In Obsidian, enable the core plugins **Templates** (folder `templates`), **Bases** (Obsidian ≥ 1.9) and **Canvas**.

## What it contains
| Folder | |
|---|---|
| `paths/` | 34 recursive paths: where to start, which chapter to read, how to check without help that you master it and what comes next. From scratch (algebra and Python interleaved) to operating systems and paging |
| `knowledge/` | Knowledge base: 7 branches, 55 areas, 290 units and about 1,800 topics, mapped to CS2023, SWEBOK v4, CE2016 and other frameworks |
| `library/` | 149 sources with verified metadata and what the AI actually consulted of each |
| `maps/` | Black-and-white maps (SVG and JSON Canvas) |
| `method/` | User guide, evidence-based learning methodology with AI and practices of scientists and engineers |
| `templates/` · `work/` | Note templates and your work space |
| `system/` | Map engine, validator, reports, traceability and legal notices |

**Translation:** framework units keep their original English titles (CS2023, SWEBOK v4, CE2016), and topics, objectives, book sections and
library titles are verbatim from the sources. Own texts were translated by AI from the Spanish originals.

Maps and validation (Python 3.10+, no dependencies): `python3 system/motor/roadmap.py` · `python3 system/motor/validar.py`.

## Licenses
Code **MIT** and own content **CC BY-NC-SA 4.0**. Third-party material (CS2023, SWEBOK, CE2016, OpenStax and others) keeps its own terms.
Details in [`system/legal/`](system/legal/LICENSING.md).
