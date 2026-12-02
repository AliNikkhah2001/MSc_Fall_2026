# Writer draft notes — SPML `15-pgd-evaluation`

## Goal

Expand the thin `15-pgd-evaluation` deck to the deep-teaching bar using `research.json` +
course materials, with Master’s walkthrough voice.

## Core idea

PGD attack; best-iterate; evaluation honesty

## Slide map (14)

| # | Title | Role |
|--:|-------|------|
| 1 | Orient | Glossary + two-hop |
| 2 | Hop 2 · FGSM baseline | One-step special case |
| 3 | Hop 2 · Dual-norm steps | Inside the loop |
| 4 | Hop 1 · PGD update | Formula + Madry video |
| 5 | Hop 1 · Best-iterate | Monotone bookkeeping |
| 6 | Hop 1 · Failure ≠ certificate | Carlini moral |
| 7 | Scalar numeric HW1 | Oscillation end-to-end |
| 8 | Diagram SVG | Trajectory + projection |
| 9 | History Madry saddle | Eval culture |
| 10 | Eval knobs | K/α/restarts |
| 11 | Playground | Scalar PGD |
| 12 | Practice + HW1 P4 + P02 | Sample |
| 13 | Micro-quiz | 4 items |
| 14 | Glossary / further | Bridge to patches |

## Platform wiring

- `teach/index.html` already loads `../../_shared/playground/playground.css` + `playground.js` (same pattern as DGM).
- `teach/js/teach.js` mounts `slide.quiz` via `data-quiz` and calls `CoursePlayground.enhance` / `enhanceQuizzes`.
- Writer preserved existing plot types where present (`lp-balls-2d`, `fgsm-box`).

## Sources used (from research)

- Madry 2018
- Carlini 2017
- Madry Lecture 11
- Lec3
- P02
- HW1 P4

## Gaps left for verdict / later research

- No external GIF of PGD landscape (SVG+playground used)
- No contest problem

## Self-check vs DEEP_TEACHING §2–§3

- ≥12 slides: yes (14); short_slide_indices after expand: [].
- Approx teaching words: 2321.
- Micro-quiz ≥3: 4 questions.
- Playground: True; diagram/media: True.
- Two-hop clusters before / with main derivations.
- No fabricated hard contest problem.

