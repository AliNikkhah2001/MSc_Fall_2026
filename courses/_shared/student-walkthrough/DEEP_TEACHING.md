# Deep teaching bar (two-hop curriculum)

Extends the Student Walkthrough. Homework solutions and interactive slides must
meet **all** of the following. The resource-research → writer → verdict loop
keeps iterating until a module’s verdict is `pass`.

## 1. Two-hop idea graph

For every core idea \(I\):

| Hop | What to teach | Example |
|-----|---------------|---------|
| 0 | \(I\) itself | KL divergence definition + derivation |
| 1 | Direct prerequisites / linked ideas of \(I\) | expectation, log-density, support |
| 2 | Prerequisites of those hop-1 ideas | indicator / integral as expectation, change of variables, absolute continuity |

Each hop gets its own slide cluster or collapsible subsection (not a one-line
name-drop). Links between hops are explicit (“you need this because…”).

## 2. Minimum length / density

Per **topic subsection** (one catalog deck module, or one HW subpart):

| Artifact | Minimum |
|----------|---------|
| Interactive module | ≥ **12** slides **or** ≥ **3500** words of teaching HTML across the module |
| Single teaching slide body | ≥ **120** words of prose (excluding pure formula blocks) **or** a rich media/playground block that carries the explanation |
| HW walkthrough subpart | ≥ **400** words before the final box |
| Micro-quiz | ≥ **3** questions at end of every module/section |

Short definition-only slides are **fail**.

## 3. Required ingredients (each module)

1. **Orient + warm-up** (toy numbers)
2. **Main derivation** with italic *why* (no bare theorem names without local proof)
3. **Two-hop prerequisites** taught, not merely linked
4. **History / who invented or popularized** (when findable; cite source)
5. **Applications** (course + outside)
6. **Numerical example** worked end-to-end
7. **Plot / diagram** (SVG, canvas, or static figure) and/or **GIF/short video** embed when a reputable source exists
8. **Sample code** and, where the platform allows, an **interactive Python playground** (Pyodide / runnable snippet / Observable-style)
9. **Textbook-style practice** (cite book/notes when used)
10. **Proof pointer or local proof** from a real resource when relevant (e.g. [Book of Statistical Proofs](https://statproofbook.github.io/), course notes, papers) — summarize + walk through; link out
11. **Hard practice** only if a real olympiad / grad-exam / contest problem is **found**; walk through brilliantly; **do not invent** fake contest problems to fill a quota
12. **Micro-quiz** (3–5 items: conceptual + numeric + “what breaks if…”)
13. **Glossary**: every technical term introduced is defined in-place the first time

## 4. Unexplained-term rule

A technical term is unexplained if it appears in bold/math/code and the reader
has not seen a one-sentence definition earlier in that module or in a hop-1/2
prerequisite slide linked from it. Verdict agents must list unexplained terms;
writer must fix them before `pass`.

## 5. Multi-agent pipeline

```
research agent  →  found_sources.json (URLs, PDFs, proofs, videos, problems)
writer agent    →  expands decks/HW using ONLY found + course materials
verdict agent   →  pass | needs_exploration | needs_rewrite  + checklist
```

- Research may use web search, local lecture PDFs, textbooks already in-repo,
  StatProofBook, arXiv abstracts, reputable video links (3Blue1Brown, course
  lectures, etc.).
- Writer must cite sources in slide `sources` / a “Further” box.
- Verdict refuses `pass` if any §2–§4 item fails.
- Loop until `pass` or explicit user pause.

Scratchpads live under:

`courses/_shared/student-walkthrough/pipeline/<course>/<module>/`

Files: `research.json`, `draft-notes.md`, `verdict.json`.

## 6. Platform hooks

| Feature | Implementation preference |
|---------|----------------------------|
| Micro-quiz | `aside.box.quiz` + JSON `quiz: [{q, choices?, answer, why}]` rendered by platform.js / teach.js |
| Playground | `pre.playground` + Pyodide runner shared in `_shared/playground/` |
| Video/GIF | `figure.media` with `<video>` / `<img>` and source caption |
| Diagrams | inline SVG or existing plot widgets |
| Glossary | `dfn` / `aside.box.def` on first use |

Update each course’s slide CSS/JS to understand `quiz`, `playground`, `media`
without inventing a second runtime.

## 7. Completion (goal audit)

A course is deep-teach complete only when **every** interactive module has
`verdict.json` with `"status": "pass"` and HW theory pages pass a glossary +
length scan. Status board: `courses/homework-status.html` deep-teach column.
