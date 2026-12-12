---
tipo: informe
---

# Multidisciplinary research report (v1 and v2, 2026-12-11)

*English translation of the Spanish report (translated by the AI). Detailed log and status of each source: `investigacion/registro-investigacion.md`
(repository, in Spanish). Verified cards are in `library/`.*

## 1. Method
1. **Recovering previous work:** three NotebookLM specifications, the CS2023 report, an earlier critical consolidation, eleven ADRs and an
   inventory of 172 concepts.
2. **Two search rounds** (web search engine), following references and prioritising the **downloaded and checked primary source** over summaries.
3. **Deterministic extraction** of the frameworks that allowed it: CS2023 (full HTML, with hash); SWEBOK v4 (official index); CE2016 (official pages).
4. **Bibliographic verification through APIs:** Crossref, Open Library, arXiv or downloading the page. 105 sources included and 0 rejected after
   correcting identifiers in v1 (149 in v2).
5. **Saturation criterion:** taxonomy research was closed when frameworks converged and new searches only added nuances. No claim is made to
   have researched everything.

Evidence levels used: **P** primary source read; **S** confirmed by summaries citing the primary; **?** pending.

## 2. Findings by axis

### 2.1 Knowledge organisation
- **Tree plus relations.** SKOS separates hierarchical from associative relations (S), and PhySH classifies physics by facets with multiple
  membership (P). Hence the vault model: a tree with a single parent per node for navigation, and relations for everything else.
- **No evidence on PKM.** No controlled evidence was found that Zettelkasten, PARA or PKM improve learning compared with other techniques. There
  are only cases, among them Luhmann's archive (S). Useful pieces are taken without adopting them as the backbone.
- **What Obsidian allows.** Its official help (P) confirms links to headings and blocks, typed properties, embeds and link updates on rename.
  Bases (core since 1.9, 2025) offers table views over properties. JSON Canvas 1.0 is an open format (P).

### 2.2 Curriculum
- **CS2023 (P).** 17 areas, 152 units, 1,211 topics, 802 verbatim learning outcomes and 512 "See also" relations. It sets mathematics
  requirements per area, to the point that Architecture and Graphics require calculus.
- **SWEBOK v4 (P).** 18 areas. Software Engineering Operations and Security are new in v4. Its chapters 16 to 18 cover computing, mathematical
  and engineering foundations.
- **CE2016 (P, area level).** 12 areas and 135 units, of which only 3 are published online. It is the main source for circuits, digital
  design, signals and embedded systems.
- **CSEC2017 (S).** 8 security areas. **ACM CCS 2012 (S).** 14 hierarchies distributed in SKOS. **MSC2020 (S).** Class 68 for computer science.
- **OECD FORD, Frascati Manual 2015 (S).** Provides the root of "major branches".
- **University and self-taught curricula (S).** OSSU, TYCS, MIT 6-3 and ETH converge on the core: programming, discrete mathematics,
  algorithms, architecture, operating systems, networks, databases, languages and distributed systems. ETH and MIT include linear algebra
  from the first year.
- **roadmap.sh versus curriculum.** A community map of professional skills, useful for contrast, but without the mathematical base or the
  physics. It is not a scientific curriculum.

### 2.3 Learning
- **Study techniques [F].** Retrieval and distributed practice have high utility; rereading and highlighting, low (Dunlosky et al. 2013).
- **Active learning [F].** Improves exams by +0.47 SD, and failing is 1.5 times more likely with lecturing (Freeman et al. 2014; figures
  checked in the abstract).
- **Current contradictions.** Guidance and cognitive load (Kirschner, Sweller and Clark 2006) versus productive failure (Sinha and Kapur 2021);
  deliberate practice as decisive (Ericsson 1993) versus its modest and domain-dependent weight (Macnamara et al. 2014); the "2 sigma" of
  tutoring (Bloom 1984) versus d ≈ 0.79 (VanLehn 2011).

### 2.4 Learning with AI
- **AI without safeguards (Bastani et al. 2025) [F].** During practice, +48 % with the base version and +127 % with the tutor with safeguards.
  When access is removed, −17 % with the base version. Safeguards mitigate that harm.
- **Well-designed AI tutor (Kestin et al. 2025) [F].** More learning in less time than an active-learning class.
- **AI and skill acquisition (Shen and Tamkin 2026) [F].** AI harms conceptual understanding, code reading and debugging; some usage patterns
  with cognitive engagement preserve learning. No percentages are quoted because third-party summaries did not agree.
- **Novices (Prather et al. 2024) [F].** AI widens the gap: it speeds up those with good metacognition and disorients those without.
- **Cognitive offloading [F/S].** Defined by Risko and Gilbert (2016). The EEG study by Kosmyna et al. (2025) is preliminary.

### 2.5 Practices of scientists and engineers (S)
Hamming, "You and Your Research" (1986): choose important problems and work with the door open — personal testimony, not experimental
evidence. Pólya (1945): problem-solving heuristics. Knuth: literate programming (1984). Dijkstra's EWD archive: original manuscripts online.
Luhmann: a card index of about 90,000 cards. Used as inspiration for the templates, not as methods of proven effectiveness.

### 2.6 Visualisation
Tree layout: Reingold and Tilford (1981) and Walker (1990), corrected to linear time by Buchheim et al. (2002). Readability: Purchase (1997):
edge crossings are the aesthetic that most harms understanding. Layered graphs: Sugiyama, Tagawa and Toda (1981). No neutral benchmark was
found between Graphviz, D2 and Mermaid for large graphs.

### 2.7 History and current awareness
Foundational papers verified by DOI: Turing 1936-37, Shannon 1948 and 1949, von Neumann 1945 (republished 1993), Dijkstra 1968, Hoare 1969,
Codd 1970, Lamport 1978, Thompson 1984 and Vaswani 2017. Current awareness: 28 verified feeds (standards, preprints, releases and news).

## 3. Contradictions and corrections to earlier documents
- The NotebookLM report mixed CS2013 codes (IAS, IS, PBD) and omitted MSF and AI as areas (P); its coverage percentages have no method and were discarded.
- A claim that eventual consistency "satisfies" Raft's linearizability is a conceptual error.
- **Freeman 2014 in third-party summaries:** they quoted 1.95 where the paper says "1.5 times more likely to fail"; 1.95 is the odds ratio.

## 4. Round 3 (v2): gaps found by using v1
- **Taxonomy versus path.** The v1 audit showed that prerequisite layers are not a path: they put programming behind discrete mathematics
  because of a CS2023 requirement for the **whole area**. v2 separates the knowledge base from the [[Paths]] and distinguishes *requiere*,
  *recomienda* and *completa* (ADR 0014).
- **Elementary foundations.** OpenStax publishes its books under CC BY-NC-SA 4.0 with a machine-readable table of contents: the basis of the
  [[Elementary mathematics]] area (index).
- **Chapter readings.** Downloaded tables of contents of OSTEP, Think Python 3e, Erickson, Crafting Interpreters, Pro Git, Missing Semester and
  OpenStax; 33 nodes with specific chapters (index; chapters not read).
- **Learning (abstract read):** writing to learn has a small effect ([[bangert-drowns-2004]]); drawing beats reading or summarising, with mixed
  results against other strategies ([[fiorella-zhang-2018]]); self-explanation g = 0.55 ([[bisra-2018]]); ICAP ([[chi-wylie-2014]]); expertise
  reversal ([[kalyuga-2003]]); transfer in 9 dimensions ([[barnett-ceci-2002]]); mixed practice ([[rohrer-taylor-2007]]); notional machines
  ([[sorva-2013]]); debugging ([[mccauley-2008]]); engineering design ([[dym-2005]]).
- **AI (abstract read):** "metacognitive laziness" ([[fan-2024]]); reliance instead of learning ([[darvishi-2024]]); confidence in AI and critical
  thinking, correlational ([[lee-2025]]); novices with a code generator no worse at manual modification ([[kazemitabaar-2023]]); assistant
  without solutions ([[kazemitabaar-2024]]). **Visible contradiction:** [[kazemitabaar-2023]] finds no harm in young novices, while
  [[bastani-2025]] and [[shen-tamkin-2026]] do; population, task and measure differ, so it is not resolved here.
- **History:** 22 foundational papers with verified metadata (not read), linked to their units.
- **Legal:** CS2023 and SWEBOK terms read (see `docs/legal.md`); SWEBOK v4.0a exists (2025-09-25) and the extracted index is v4.0.

### Gaps after round 3
Specializations and professional roadmaps (skeleton only); 12 skeleton areas; documented practices of lesser-known engineers; state of the art
per area as of December 2026; complementary external research (Claude Duet), still to be received.
