# Writer draft notes — SPML `14-fgsm`

## Goal

Expand the thin FGSM deck to the deep-teaching bar using `research.json` +
course materials, with Master’s walkthrough voice and a full local derivation of
the L∞ box linear maximizer (dual L¹) — no bare lemma citations.

## Slide map (16)

| # | Title | Role |
|--:|-------|------|
| 1 | What are we trying to understand? | Orient + glossary + two-hop roadmap |
| 2 | Hop 2 · Partial derivatives / ∇ₓ L | Chain rule through net; ReLU what-if |
| 3 | Hop 2 · L∞ balls and dual L¹ | Norm definitions + Hölder pairing intuition |
| 4 | Hop 2 · Argmax over the box | Coordinate-wise derivation → ε sign(g), value ε‖g‖₁ |
| 5 | Hop 1 · First-order Taylor model | Linearize loss; remainder preview |
| 6 | Warm-up: 2-D numeric FGSM toy | Logistic linear classifier, exact numbers |
| 7 | Deriving FGSM | Hops glued; `fgsm-box` plot preserved |
| 8 | Diagram: L∞ box + sign pattern | Inline SVG + `fgsm-box` canvas |
| 9 | History: Goodfellow 2015 | Linear accumulation + adversarial training |
| 10 | Untargeted vs targeted | Sign flip / objective change; P01 watch |
| 11 | When linear approx fails | Taylor lower bound → PGD motivation |
| 12 | Applications | HW1, training, transfer, debugging |
| 13 | Code playground | `pre.playground` Pyodide toy logistic |
| 14 | Practice + HW1/P01 sample | Textbook drill + homework bridge |
| 15 | Micro-quiz | 4 items (numeric, conceptual, what-if, targeted) |
| 16 | Glossary / further | Term sweep + next module |

## Platform wiring

- Linked `../../_shared/playground/playground.css` + `playground.js` from
  `teach/index.html` (correct relative path from `SPML_40816/teach/`).
- `teach.js` now mounts `slide.quiz` via `data-quiz` and calls
  `CoursePlayground.enhance` / `enhanceQuizzes` after HTML + plots.
- CSS aliases for `.box.def` and `.box.quiz`.
- Enhanced `fgsm-box` canvas drawing (box, raw ∇L dashed, corner step) while
  keeping `plots: [{ type: "fgsm-box", ... }]` schema.

## Sources used (from research)

- Goodfellow et al. 2015 (local PDF + arXiv HTML)
- Madry lab Lecture 11 PDF
- Oberman & Finlay Lipschitz / signed-gradient note
- Course Lec3; HW1 theory Problem 4; P01 notebook

## Gaps left for verdict / later research

- No reputable short FGSM demo GIF/video embedded yet (`media_found` was empty).
  Inline SVG + `fgsm-box` cover the diagram requirement.
- No contest/olympiad hard problem (research correctly left `hard_problems_found` empty).

## Self-check vs DEEP_TEACHING §2–§3

- ≥12 slides: yes (16); every slide body ≥120 words (audit).
- Two-hop clusters: slides 2–5 before main formula.
- Micro-quiz ≥3: 4 questions on slide 15.
- Numeric toy: slide 6 (+ playground slide 13).
- History + applications: slides 9, 12.
- Proof/derivation local: slide 4 + 7.
- Playground: slide 13; platform wired.
