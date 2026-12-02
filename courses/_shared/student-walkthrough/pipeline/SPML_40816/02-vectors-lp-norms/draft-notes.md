# Writer draft notes — SPML `02-vectors-lp-norms`

## Goal

Expand the thin `02-vectors-lp-norms` deck to the deep-teaching bar using `research.json` +
course materials, with Master’s walkthrough voice.

## Core idea

ℓp norms and nesting B_p ⊆ B_q

## Slide map (14)

| # | Title | Role |
|--:|-------|------|
| 1 | What are we trying to understand? | Orient + glossary + two-hop |
| 2 | Hop 2 · Absolute value / [0,1] powers | Hop-2 monotonicity |
| 3 | Hop 2 · p→∞ max-norm | Hop-2 limit |
| 4 | Hop 1 · Vectors in ℝⁿ | Hop-1 coordinates |
| 5 | Hop 1 · Definition + unit balls | Defs + lp-balls-2d plot + 3B1B video |
| 6 | Warm-up ‖(1,1)‖p | Numeric nest feel |
| 7 | Derivation B_p ⊆ B_q | Full local proof |
| 8 | Diagram SVG + canvas | Media |
| 9 | History / applications | Vershynin/Boyd/attacks |
| 10 | Corners / regularizers | HW1 sharp bounds setup |
| 11 | Playground | Pyodide lp norms |
| 12 | Practice + HW1 P2 | Drill + sample |
| 13 | Micro-quiz | 4 items |
| 14 | Glossary / further | Bridge to 03 |

## Platform wiring

- `teach/index.html` already loads `../../_shared/playground/playground.css` + `playground.js` (same pattern as DGM).
- `teach/js/teach.js` mounts `slide.quiz` via `data-quiz` and calls `CoursePlayground.enhance` / `enhanceQuizzes`.
- Writer preserved existing plot types where present (`lp-balls-2d`, `fgsm-box`).

## Sources used (from research)

- Vershynin HDP
- Matrix Cookbook local
- HW1 Problem 2
- 3B1B vectors video

## Gaps left for verdict / later research

- No contest problem (research empty)
- Playlist not a single short GIF

## Self-check vs DEEP_TEACHING §2–§3

- ≥12 slides: yes (14); short_slide_indices after expand: [].
- Approx teaching words: 2366.
- Micro-quiz ≥3: 4 questions.
- Playground: True; diagram/media: True.
- Two-hop clusters before / with main derivations.
- No fabricated hard contest problem.

