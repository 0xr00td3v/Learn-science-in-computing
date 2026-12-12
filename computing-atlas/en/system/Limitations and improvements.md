---
tipo: informe
---

# Known limitations and improvement proposals

## Limitations
1. **Scope.** Deep development in mathematics (including the elementary base), computer science and software engineering; basic in physics,
   electronics, history and learning; **skeleton** in 12 areas (telecommunications, control, robotics, scientific and quantum computing, data
   science, bioinformatics, systems engineering, philosophy of science, chemistry, biology, cognitive science). Earth sciences, medicine,
   agriculture and other engineering fields are out of scope.
2. **English version.** Own texts (titles of branches, areas, own units and paths, questions, path guidance, prerequisite rationales and
   library reasons) were **translated by the AI** from the Spanish originals. Framework units keep their original English titles (CS2023,
   SWEBOK v4, CE2016); topics, objectives, OpenStax sections and library titles are verbatim from the sources.
3. **Own units.** Those of physics, electronics, signals, embedded systems, calculus, numerical analysis, history and learning are own
   synthesis, because CE2016 publishes only 3 of its 135 units. They are marked with provenance `sintesis` or `decision` in [[Traceability]].
4. **Copyright (see `docs/legal.md` in the repository).** The verbatim topics and objectives of CS2023 (© ACM, IEEE, AAAI) and the SWEBOK v4
   sections (© IEEE) are in this vault for personal study, with attribution. **Do not publish the vault** without reviewing this point.
5. **Library.** "Verified" means **the metadata exists and matches**, not that anyone has read the source. Several are restricted-access, and
   no local PDF copy was downloaded. The English cards are rendered from the same verified metadata as the Spanish ones.
6. **Prerequisites.** They exist only between areas, not between units. Those with basis `fuente` come from CS2023's mathematics requirements;
   the rest are syntheses of curricula (OSSU, TYCS, MIT) or decisions. Classifying each as *requiere*, *recomienda* or *completa* is an own
   decision except when the source says so.
7. **Maps.** The complete master map (≈1,900 nodes) needs zoom; the prerequisites view reduces crossings with a heuristic but does not
   eliminate them; text widths are approximate.
8. **Bases.** The `.base` views require Obsidian ≥ 1.9 and have not been checked visually in Obsidian.
9. **Area questions.** Proposed by the AI, marked as `decision`; they come from no source.
10. **Paths.** The deep slice reaches paging topics (Computer science → Computer systems → Operating systems → Memory → Virtual memory).
    Other paths have one or two levels; the *Specializations* are skeletons with mastery criteria still to be defined.
11. **Simulated walkthroughs.** They check path consistency with three profiles; coarse granularity (any step in an area marks it covered);
    they do not replace real learners.
12. **Chapter readings.** Only for books with a downloadable table of contents (33 nodes). The chapter → node mapping is an own decision based
    on titles; the chapters were not read.
13. **SWEBOK v4.0a.** A minor revision exists since 2025-09-25; the vault's index is v4.0.
14. **No English personal-vault sync yet**, and no English current-awareness inbox script (use an RSS reader with `news/fuentes.opml`, whose
    internal attributes are in Spanish).
15. **Two engines.** This vault uses Study Atlas's bilingual engine; the Spanish vault keeps its own engine. Improvements must be carried over
    by hand until both are unified (ADR 0015).

## Improvement proposals
1. **Prerequisites between units**, derived from CS2023 "See also" relations and MIT, ETH and OSSU requirements, each with its basis.
2. **CE2016 units** when published, replacing the own electronics and embedded units.
3. **Reading open sources** to enrich cards with specific sections per unit, without summarising the content for you.
4. **Zotero integration** through `library/biblioteca.json` (CSL-JSON) and Better BibTeX.
5. **Calibrating the methodology** with your own learning evidence.
6. **Developing the skeleton areas** with units from verified curricula and their own paths.
7. **Historical timeline** as questions ("what problem motivated…?") linked to the verified foundational papers.
8. **Unifying both languages** on one engine and one builder with a text table (ADR 0015).
