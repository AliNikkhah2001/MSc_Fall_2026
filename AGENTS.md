# AGENTS — AI MSc / MSc Fall courses


## Student identity (canonical)

- **Name:** Ali Nikkhah
- **Student ID:** 405207341
- **GitHub / Kaggle:** alinikkhah2001

Use these values in every notebook `STUDENT_NAME` / `STUDENT_ID` cell, DGM header, results.html, and submission metadata. Do not invent placeholder IDs.


This repository holds Fall course sites (DGM, SPML, MLT, MLSE) under `courses/`.
**All theory homework answers and interactive teaching decks must follow the
Student Walkthrough format** described here and in
[`courses/_shared/student-walkthrough/README.md`](courses/_shared/student-walkthrough/README.md).

## Non-negotiable writing style

Write like a Master’s student who is a bit behind the course and is thinking
out loud on paper — **not** like a textbook or an AI summary.

1. **Never jump to the final answer.** Every part starts with orientation.
2. **Do not cite a theorem or lemma by name unless you also write its proof
   (or a full local derivation) in that same section.** Prefer deriving the
   needed inequality/identity from definitions so a behind-the-curve reader
   never has to look up a black box.
3. **Explain where each step comes from** in plain language; use italic *why*
   asides for intuition. If you cancel a term, say why it cancels.
4. **Warm up first:** toy numbers, 1-D / 2-D cases, then the general case.
5. **Play with the question:** corner cases, what-ifs, broken assumptions,
   “what if ε→0?”, support mismatches, discrete vs continuous, etc.
6. **Bridge to course materials:** cite the matching lecture slide, guide
   section, or homework part when one exists; include a short sample question.
7. **Easy + detailed + realistic:** short paragraphs, indented steps, human
   study-note tone — not machine/AI summary prose. See
   `courses/_shared/student-walkthrough/STYLE_EXAMPLES.md`.

## Required structure (homework *and* teaching slides)

For **every** homework subpart and every teaching subsection / slide cluster,
include these blocks (names may vary by HTML/CSS, but the *roles* are fixed):

| Order | Role | Purpose |
|------:|------|---------|
| 1 | **Ask / orient** | Restate what is being asked in your own words |
| 2 | **Warm-up / example** | Tiny concrete case before symbols |
| 3 | **Steps + why** | Derivation; each non-obvious line gets *why* |
| 4 | **Corner / what-if** | Edge cases, failed assumptions, contrasts |
| 5 | **Practice (teaching)** or **Put together (HW)** | Mini exercise or boxed final statement |
| 6 | **Further** | Optional deeper proof, related HW sample, reading pointer |

Teaching decks also add, when relevant:

- **How this idea/formula showed up** historically or in the lecture arc
- **Sample question** pulled from homework / slides / exams if found
- **Further study** pointers (papers, guide chapters, next module)

## Export / packaging for homework theory

When writing or rewriting homework theory solutions, produce **all** of:

- Markdown walkthrough (`solutions-walkthrough.md` or equivalent)
- LaTeX Q/A (`*-theory-qa.tex`) compiled to PDF (prefer `tectonic`)
- Collapsible HTML using `student-theory.css` (`.think`, `.example`, `.corner`,
  `.step`, `.final`, `.indent`)
- Index links labeled **Detailed walkthrough** (HTML + PDF)

Canonical CSS: `courses/_shared/student-theory.css` (copy into each course
`assets/` if the site is served standalone).

## Interactive teaching decks

| Course | Deck root | Format |
|--------|-----------|--------|
| DGM 25855 | `courses/DGM_25855/study/slides/decks/*.json` | slide `html` + `box.*` classes |
| SPML 40816 | `courses/SPML_40816/teach/content/modules/*.json` | same idea via teach platform |
| MLT 40718 | `courses/MLT_40718/platform/content/modules/*.json` | platform modules |
| MLSE 40925 | `courses/MLSE_40925/slides/interactive/` | build/extend JSON decks + shell |

When expanding decks: **keep each platform’s JSON schema valid**, update
`catalog.json` / `manifest.json` slide counts, and prefer adding slides over
cramming one mega-slide. Reuse KaTeX / existing `platform.js` — do not invent a
second slide runtime unless the course has none (then clone DGM/MLT patterns).

### Slide box vocabulary (align across courses)

Use existing visual classes where present (`def`, `result`, `intuition`,
`practice`, `solution`, `watch`, `prereq`, `hwq`, `hwsol`). Map walkthrough
roles onto them:

- Ask/orient → `prereq` or short lead paragraph  
- Warm-up → `practice` or labeled “Warm-up”  
- Why → `intuition` (*italic why* inside)  
- Corner/what-if → `watch`  
- Final takeaway → `result`  
- HW sample → `hwq` / `hwsol` or clear “Sample from HW…” aside  

If a platform CSS lacks a class, add a compatible `.box.think|example|corner|whatif`
rule rather than inventing a one-off design.

## Course inventory expectations

- Expand **every** existing interactive module/subsection; do not leave thin
  “definition only” slides when the topic feeds homework.
- If a course has **no** interactive teaching shell (or only a stub), **create**
  one covering every released lecture/subsection, in this format.
- MLSE homeworks may be unreleased; still build teaching decks from available
  lecture PDFs and systems topics.

## Quality bar (reject / rewrite if)

- Answer appears in the first paragraph
- “By Jensen / by Theorem …” with no local justification
- No numeric or low-dimensional example
- No corner case or what-if
- Tone is telegraphic cheat-sheet rather than study notes
- HTML/PDF/index not updated after a theory rewrite

## Deep teaching (two-hop) — mandatory for decks

Interactive teaching is **not** done at walkthrough-skeleton depth. Every module
must also satisfy
[`courses/_shared/student-walkthrough/DEEP_TEACHING.md`](courses/_shared/student-walkthrough/DEEP_TEACHING.md):

- Teach idea → linked prerequisites → prerequisites-of-prerequisites (2 hops)
- Min length: ≥12 slides or ≥3500 words/module; slides ≥120 words (or rich media)
- Micro-quiz at end of every section; glossary for every technical term
- Plots/diagrams, numerical examples, code + interactive Python playgrounds,
  sourced videos/GIFs when found, textbook problems, history/applications,
  proofs from real online resources; hard contest problems **only if found**
- Pipeline: research → writer → verdict (`pipeline/<course>/<module>/verdict.json` must be `pass`)

## Simulation / practical notebooks

Practical homework must follow
[`courses/_shared/student-simulation/README.md`](courses/_shared/student-simulation/README.md)
and the Cursor skill `.cursor/skills/student-simulation-notebooks/SKILL.md`
(also under `~/.cursor/skills/`): plan + time estimate, acceptance-gate table
(`GATES.md`), zero TODO stubs, artifacts on disk, `results.html` synced to
notebook claims, cold re-exec / checkpoint reload before calling it done.

## Related files

- Detailed spec + templates: `courses/_shared/student-walkthrough/README.md`
- Theory solutions playbook (detailed + handwriting): `courses/_shared/student-walkthrough/THEORY_SOLUTIONS_GUIDE.md`
- Cursor skill: `.cursor/skills/student-theory-solutions/SKILL.md` (also installed under `~/.cursor/skills/`)
- Simulation playbook: `courses/_shared/student-simulation/README.md`
- Simulation skill: `.cursor/skills/student-simulation-notebooks/SKILL.md` (also under `~/.cursor/skills/`)
- Deep teaching bar: `courses/_shared/student-walkthrough/DEEP_TEACHING.md`
- Pipeline: `courses/_shared/student-walkthrough/pipeline/README.md`
- Style examples: `courses/_shared/student-walkthrough/STYLE_EXAMPLES.md`
- Homework HTML CSS: `courses/_shared/student-theory.css`
- Status board: `courses/homework-status.html`
- Cursor rule: `.cursor/rules/student-walkthrough.mdc`
