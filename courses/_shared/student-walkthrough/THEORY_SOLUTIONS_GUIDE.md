---
name: student-theory-solutions
description: >-
  Author Fall-course theory homework solutions in Student Walkthrough style:
  detailed study HTML/PDF plus condensed handwriting HTML/PDF, with notation,
  in-words, intuition, and self-contained reasons for every named tool. Use when
  writing or revising MLT/DGM/SPML/MLSE theory solutions, handwrite sheets,
  walkthrough_content, hints_data, or when the user asks for homework answers
  that are easy to understand and easy to copy onto paper.
---

# Student theory solutions (detailed + handwriting)


## Student identity (canonical)

- **Name:** Ali Nikkhah
- **Student ID:** 405207341
- **GitHub / Kaggle:** alinikkhah2001

Use these values in every notebook `STUDENT_NAME` / `STUDENT_ID` cell, DGM header, results.html, and submission metadata. Do not invent placeholder IDs.


## When this skill applies

- New theory homework released for MLT, DGM, SPML, or MLSE
- User asks to “do the same” as existing walkthrough / handwrite pages
- Revising tone, notation boxes, or black-box theorem citations
- Packaging `theory-solutions.html`, `*-qa.pdf`, `*-handwrite.html/pdf`

Also follow repo rules in `AGENTS.md` and
`courses/_shared/student-walkthrough/README.md`. This skill is the **homework
solutions** playbook distilled from the MLT HW1 / DGM HW2 work.

## Two deliverables (always both)

| Deliverable | Audience | Content | Typical length |
|-------------|----------|---------|----------------|
| **Detailed walkthrough** | Studying / understanding | Full Student Walkthrough blocks + hints | Long (study) |
| **Handwriting sheet** | Copying onto paper | Full correct math/answers, no study fluff | Short (submit) |

Never ship only one. Link both from the homework index and the detailed page.

### File naming (match existing courses)

```
Homeworks/HWk/   or   hwk/
  theory-solutions.html              # detailed
  theory-solutions-handwrite.html    # handwriting
  theory/
    *-theory-qa.tex / .pdf           # detailed
    *-theory-handwrite.tex / .pdf    # handwriting
    walkthrough_data.py or walkthrough_content.json
    hints_data.py                    # notation / watch / in_words [/ visual]
    handwrite_data.py                # condensed overrides
    _emit_walkthrough.py / _gen_walkthrough.py
    _emit_handwrite.py
```

---

## Tone (both versions)

Write like a Master’s student who is a bit behind and thinking out loud — **not**
like a textbook, cheat sheet, or AI summary.

1. **Never jump to the final answer** in the detailed version. Orient first.
2. **Never cite a theorem/lemma/inequality by name alone.** State the claim
   (formula) and why it applies *in that same step*. Prefer derive-from-definitions.
3. Short paragraphs, human study-note tone. Italic *why* for intuition.
4. Warm up with a tiny example before the general case (detailed).
5. Play with corner / what-if cases (detailed).
6. Bridge to lecture / guide / HW wording when known.

### Forbidden

- Telegraphic cheat-sheet prose as the only explanation
- “By Jensen / by Theorem X …” with no local statement
- Skipping toy cases and edge cases in the detailed version
- Cutting required answer content from the handwriting sheet
- Inventing contest problems that were not in the handout

---

## Detailed walkthrough — required blocks (every subpart)

Order is fixed:

1. **Ask / orient** — restate what is asked in your own words  
2. **Notation hint** — symbol glossary for this part  
3. **Watch the notation** — italic traps (easy misreads, new symbols)  
4. **In words** — longer plain-language paraphrase of the idea  
5. **Visual / real-world** (optional, every few parts) — picture or product analogy  
6. **Warm-up / example** — tiny concrete case  
7. **Steps + why** — derivation; each non-obvious line gets *why*  
8. **Corner / what-if** — broken assumptions, ε→0, support mismatch, …  
9. **Putting it together** — boxed final statement  

CSS / LaTeX classes: `think`, `notation`, `watch`, `inwords`, `visual`,
`example`, `step`+`why`, `corner`, `final` (see `student-theory.css`).

### What “notation / in words / intuition” must do

- **Notation:** define every symbol the part uses (`$F$` vs `$\widehat F_n$`,
  `$q_\phi$` vs `$p_\theta$`, rates vs counts, …).
- **Watch:** call out swaps students make under stress (prior vs posterior,
  $<$ vs $\le$, $\Omega$ vs $\omega$, density vs mass, …).
- **In words:** explain the *job* of the part without formulas first, then
  connect to the derivation.
- **Why (italic):** after a step, say why that move is legal (independence,
  concavity, tower property, …) — not just rename the step.
- **Visual:** when helpful (plates, bins, A/B groups, rubber-sheet flows).

### Named tools (Hoeffding, McDiarmid, Jensen, KL/Gibbs, change of variables, …)

In the **same bullet/paragraph** where you use them:

1. Name (optional but fine)
2. Statement / formula
3. Why the hypotheses hold here

Same rule applies in the handwriting sheet (see below).

---

## Handwriting sheet — required shape (every subpart)

```
### (id) Title
**Q.** one-line or short restatement of the question
**Write.**
1. … self-contained step (math + reason if a named tool appears) …
2. …
**Answer.** boxed final claim / numbers / decision
```

### Keep

- Full correct answer content (every identity, bound, number, decision the grader expects)
- Short reasons when invoking a named inequality or lemma
- **Every step of the argument, with a one-clause reason for each non-obvious step** (why it cancels, why the inequality direction holds, why independence applies); every proof the answer depends on. Minimal means no prose padding, not missing steps
- Clear final box

### Drop (study-only)

- Long “what is being asked” essays
- Notation / watch / in-words / visual boxes
- Warm-up toy examples (unless the toy case *is* the graded answer)
- Intuition-only italic asides (a one-clause *reason* for a step is NOT an aside — keep it)
- Corner commentary that is not required for the answer

### Condensation rules

- Prefer `handwrite_data.py` overrides for every part when possible.
- If a step says “by (e)” or “BC I”, restate the needed claim briefly.
- Dense LaTeX: 10pt, ~1.55cm margins, enumerate, `\finalans{…}` box — no colored study tcolorboxes.
- Target roughly **1/4–1/5** the prose of the detailed MD, without losing answer completeness.

---

## Systems / open-ended MLSE-style questions

Same two deliverables. Adapt blocks:

- Notation → define metrics, groups, tables, time windows
- In words → what decision the team is making and what confounds exist
- Steps → calculations, comparisons, experiment designs, what to log
- Corner → Simpson, leakage, unit mismatch, selection bias, non-reproducibility
- Final → explicit recommendation + the numbers / criteria that support it

Handwriting: numbers, named comparisons (e.g. $C-B$), decision, 1–2 sentence reason.

---

## Pipeline checklist (new homework)

1. Ingest official PDF into `HWk/` (or `hwk/`); update course `homeworks/index.html`.
2. Extract every graded subpart; do not invent extras.
3. Author detailed content (`walkthrough_data` / JSON) + `hints_data`.
4. Emit detailed HTML + TeX; compile PDF (`tectonic` preferred).
5. Author `handwrite_data` overrides; emit handwrite HTML + TeX; compile PDF.
6. Cross-link detailed ↔ handwrite on both pages and the homework card.
7. Regenerate after any content fix; commit course repo + semester submodule bump.

### Quality bar (reject / rewrite)

- Answer appears in the first paragraph of a detailed part
- Named theorem with no local formula/reason
- No numeric or low-dimensional example in detailed (when applicable)
- No corner/what-if in detailed
- Handwriting missing a graded identity or decision
- Handwriting still full of study boxes
- Index not updated; PDF not rebuilt

---

## Reference implementations

- MLT HW1: `courses/MLT_40718/Homeworks/HW1/` (emitters + hints + handwrite)
- DGM HW2: `courses/DGM_25855/hw2/` (JSON walkthrough + hints + handwrite)
- Shared CSS: `courses/_shared/student-theory.css`
- Deep teaching for *slides* (separate bar): `courses/_shared/student-walkthrough/DEEP_TEACHING.md`

## Related longer docs

- `courses/_shared/student-walkthrough/README.md` — full walkthrough spec
- `courses/_shared/student-walkthrough/STYLE_EXAMPLES.md` — tone examples
- `AGENTS.md` — non-negotiable repo writing rules
