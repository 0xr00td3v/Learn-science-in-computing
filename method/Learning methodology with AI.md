---
id: metodologia-aprendizaje-ia
tipo: metodo
titulo: Intensive learning methodology with AI
procedencia: sintesis
---

# Intensive learning methodology with AI

Goal: use AI as much as possible **without letting it think for you**. The evidence below says when it helps and when it gets in the way;
the methodology is derived from it. Each claim carries its source (in `library/`) and its level: **[F]** directly backed by the source
(abstract or text checked), **[S]** synthesis of several sources, **[D]** own design decision, **[H]** hypothesis your experience must test.

*English translation of the Spanish methodology (translated by the AI; the sources are the same).*

## 1. What the evidence says

### Study techniques
- **[F]** Retrieval practice (testing yourself) and practice distributed over time have high utility; elaborative interrogation,
  self-explanation and interleaving, moderate utility; rereading, highlighting and summarising, low. The techniques only help learners who
  are motivated and able to use them. — [[dunlosky-2013]]
- **[F]** The testing effect is confirmed by later meta-analyses. — [[adesope-2017]], [[roediger-karpicke-2006]]; spacing: [[cepeda-2006]]
- **[F]** In university science and engineering courses, active learning improves exam scores by 0.47 standard deviations, and with
  traditional lecturing students are 1.5 times more likely to fail (225 studies). — [[freeman-2014]]
- **[S] Unresolved tension**: minimal guidance fails with novices because of cognitive overload, and worked examples help ([[kirschner-2006]],
  [[sweller-1988]]); but trying to solve *before* receiving instruction ("productive failure") works under certain conditions
  ([[sinha-kapur-2021]]). Rule of thumb: **try first when you have a base; study examples first when everything is new**.
- **[F] Contradiction**: deliberate practice explains a modest and highly variable share of performance depending on the domain
  ([[macnamara-2014]]), against the original thesis that considered it decisive ([[ericsson-1993]]). It is not a universal recipe.
- **[F]** Self-explaining examples distinguishes those who learn more. — [[chi-1989]]
- **[F]** Prompting self-explanation improves learning: g = 0.55 across 69 effect sizes. — [[bisra-2018]]
- **[F]** What helps novices (worked examples, detailed guidance) can lose effectiveness or harm those who already know: **expertise
  reversal**. — [[kalyuga-2003]]
- **[F]** The more constructive and interactive the activity (generating, explaining, debating) compared with passive ones (reading,
  listening), the more is learned: the ICAP hypothesis, supported by studies of note taking, concept mapping and self-explanation. — [[chi-wylie-2014]]
- **[F] Writing to learn** has a **small** positive effect; it grows with metacognitive prompts ("what don't I understand?") and with longer
  interventions, and shrinks with long writing assignments. — [[bangert-drowns-2004]]
- **[F] Learning by drawing** is consistently more effective than only reading or summarising; against other model-based strategies
  (imagining, viewing the instructor's illustrations) results are mixed. — [[fiorella-zhang-2018]]; generative strategies: [[fiorella-mayer-2016]]
- **[F]** Mixing problem types and spacing them (instead of practising the lesson's topic in a block) improves results one week later. — [[rohrer-taylor-2007]]
- **[F]** Far transfer exists under some conditions, but it depends on nine dimensions (what is transferred, to which context, how long
  afterwards…); talking about a single effect makes no sense. — [[barnett-ceci-2002]]
- **[F]** Programming: understanding the **notional machine** (what the computer does when executing) is one of the major obstacles for
  beginners and should be treated as an explicit learning goal. — [[sorva-2013]]; debugging remains difficult to learn and challenging to
  teach despite research dating back to the mid-1970s. — [[mccauley-2008]]
- **[F]** Engineering: design is hard to learn and harder still to teach; project-based learning is the most-favoured pedagogical model for
  teaching it, and open research questions remain about best practices. — [[dym-2005]]
- **[S]** Tutoring helps, but less than often believed: human ≈ step-based tutoring systems; the "2 sigma" is a goal more than a measurement. — [[vanlehn-2011]], [[bloom-1984]]

### AI and learning
- **[F]** Experiment with ~1,000 high-school students (mathematics): with unrestricted GPT-4, practice scores improve by 48 %, but once it is
  removed they perform **17 % worse** than those who never had it. A tutor with safeguards (hints, not answers) largely mitigates that harm. — [[bastani-2025]]
- **[F]** An AI tutor **designed with the same pedagogical principles** as an active-learning class achieved more learning in less time
  (randomised trial, 194 physics students). — [[kestin-2025]]
- **[F]** When learning a new programming library, AI assistance **harmed conceptual understanding, code reading and debugging** with no
  average efficiency gain; those who delegated all the code gained speed at the cost of not learning; three of six usage patterns with
  cognitive engagement preserved learning. — [[shen-tamkin-2026]]
- **[F]** Among novices, generative AI widens the gap: it speeds up those who already have good metacognition and disorients those who do
  not. — [[prather-2024]]; positive and negative effects depending on use: [[lehmann-2024]]
- **[F]** Delegating to external tools ("cognitive offloading") changes what we remember and how we distribute effort. — [[risko-gilbert-2016]]
- **[F]** ChatGPT improved the essay score, but **not** knowledge gain or transfer, and it changed self-regulated learning processes
  (experiment with 117 university students); the authors warn that it may promote dependence and "metacognitive laziness". — [[fan-2024]]
- **[F]** In a trial with 1,625 students, those who received AI assistance for giving feedback **relied on it rather than learning from it**;
  when it was removed, self-monitoring checklists compensated only partly. — [[darvishi-2024]]
- **[F] Correlational:** higher confidence in AI is associated with less critical thinking; higher self-confidence, with more (survey of 319
  knowledge workers). — [[lee-2025]]
- **[F] Nuance:** novices aged 10-17 with a code generator performed better at writing code **without** doing worse at modifying it by hand. —
  [[kazemitabaar-2023]]. An assistant that **does not reveal solutions** and gives pseudo-code and hints was used by 700 students over a
  semester. — [[kazemitabaar-2024]]
- **[H] Preliminary**: lower brain connectivity when writing with an LLM (not peer-reviewed, small sample). — [[kosmyna-2025]]

## 2. Principles derived from it
1. **[S] Your own attempt before any help.** Write your answer, your code or your diagram first, even if it is bad
   ([[bastani-2025]], [[sinha-kapur-2021]]).
2. **[S] AI gives hints, questions and counterexamples, not solutions.** Ask it for conceptual explanations, not finished code
   ([[shen-tamkin-2026]], [[kestin-2025]]).
3. **[S] Assess yourself without assistance.** What you know is what you can do without the AI in front of you ([[bastani-2025]]).
4. **[S] Retrieve and space.** Return to each unit days later and explain it from memory ([[dunlosky-2013]], [[cepeda-2006]]).
5. **[D] AI finds sources; you read them.** Every important claim is checked at the source (`library/`), not in the model's answer.
6. **[S] Adapt guidance to your level.** With a new topic, study worked examples and self-explain them; once you have a base, try first and
   use the examples to compare ([[kalyuga-2003]], [[sinha-kapur-2021]], [[bisra-2018]]).
7. **[S] Generate rather than consume.** Explain, draw your model, write with metacognitive questions; passive activities teach least
   ([[chi-wylie-2014]], [[fiorella-zhang-2018]], [[bangert-drowns-2004]]).
8. **[D] Log your AI use.** In each session write down what you asked and what you did yourself: it helps detect dependence.

## 3. Work cycle for a roadmap node
1. **Orient yourself (10 min, no AI).** Read the unit card: learning objectives, topics, prerequisites. Write in *My questions* what you want
   to find out and what you think you already know.
2. **Predict.** Before reading, write how you think it works (even if you are wrong: the error guides your reading).
3. **Read sources.** Start with those in *Sources to investigate*. AI can help you **find** more sources and locate sections; you read.
4. **Explain in your own words** in an own note (template *Own concept*) and **draw your diagram** (Canvas or Excalidraw) without copying.
5. **Experiment.** A program, a simulation or a measurement (template *Experiment*). Break things on purpose and log the errors (*Error*).
6. **Check with AI in tutor mode.** Use the prompt in section 4: let it ask you questions, point out gaps and propose counterexamples.
7. **Check without help.** Answer the unit's learning objectives from memory (*Study session*). Whatever fails goes back to step 3.
8. **Consolidate and space.** Schedule the next review (1 day, 1 week, 1 month) and set `estado` on the card:
   `explorando` → `estudiando` → `consolidado` only once you pass the check without help.

## 4. Recommended prompts (copy and adapt)
- **Socratic tutor:** "I am studying *[unit]*. Don't give me the answer. Ask me one question at a time to check whether I understand
  *[objective]*; if I fail, give me a minimal hint, not the solution."
- **Reviewer of my explanation:** "This is my explanation of *[concept]*. Point out incorrect or imprecise claims and tell me which primary
  source would clarify them. Don't rewrite it."
- **Source finder:** "Which primary sources (standard, original paper, official documentation, reference book) cover *[topic]*? Give me
  title, author, year and where to find them; say if you are unsure about any of them."
- **Counterexample generator:** "Propose a case in which my model of *[concept]* would make a wrong prediction."
- **Guided debugging:** "I have this error. Don't tell me the cause: ask me questions so that I find it myself."

## 5. Warning signs
- You cannot reproduce without AI something you "already did" with AI.
- Your notes look more like AI answers than like your way of explaining.
- You mark `consolidado` without having passed the check without help.
- You spend more time asking than trying.

## 6. Limits of this methodology
The cited studies come from high-school mathematics, university physics and one specific programming library; extrapolating them to all
your learning is an **inference [S]**. Try it, measure your progress with the checks without help, and adjust.

## 7. How the notebook, Obsidian, books, the terminal and AI fit together

*Design decision [D], supported by the evidence above [S]. Avoid rituals: use only what serves you.*

| Tool | What for | Why |
|---|---|---|
| **Paper notebook** | Predictions, calculations by hand, quick diagrams, attempts without help | Drawing and generating help more than reading ([[fiorella-zhang-2018]]); paper does not tempt you to ask the AI |
| **Original book or paper** | The reference explanation | The source is the authority; AI does not replace it (principle 5) |
| **Terminal and editor** | Experiments, programs, measurements | What you can build and measure is evidence of understanding |
| **Obsidian** (`work/`) | Your explanation written up, links to the base and the paths, evidence | Writing with metacognitive questions ([[bangert-drowns-2004]]) and retrieving later ([[dunlosky-2013]]) |
| **AI** | Finding sources, asking you questions, reviewing your explanations, giving hints | Always after your attempt and never as the solution ([[bastani-2025]], [[darvishi-2024]]) |

**Suggested flow for a path step:** notebook (what I know and what I predict) → book (listed chapters) → notebook (explain and draw without
looking) → terminal (experiment) → AI in tutor mode (let it question you) → check without help → Obsidian (evidence and link in the path).
If a photo of your notebook sums up your work well, save it in `work/` and link it: there is no need to write everything up.

## 8. By level

| Level | What changes |
|---|---|
| **Starting from scratch** | More worked examples with self-explanation; short, frequent exercises; AI only to question you and explain concepts ([[kalyuga-2003]], [[sorva-2013]]) |
| **You have a base** | Try before looking (productive failure); mix problems from different topics; small projects ([[sinha-kapur-2021]], [[rohrer-taylor-2007]]) |
| **Advanced or researching** | Read original papers in three passes ([[keshav-2007]]); reproduce results; write for others; use AI to search the literature and counterarguments, verifying every reference |
