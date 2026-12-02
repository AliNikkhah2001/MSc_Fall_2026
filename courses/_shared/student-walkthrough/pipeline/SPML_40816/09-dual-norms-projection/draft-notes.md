# Writer draft notes — SPML `09-dual-norms-projection`

## Goal

Expand the thin `09-dual-norms-projection` deck to the deep-teaching bar using `research.json` +
course materials, with Master’s walkthrough voice.

## Core idea

Dual norms via Hölder; projection onto attack sets

## Slide map (14)

| # | Title | Role |
|--:|-------|------|
| 1 | Orient | Glossary + two-hop |
| 2 | Hop 2 · nesting refresher | Why ball choice matters |
| 3 | Hop 2 · sign / soft-threshold | L∞ vs L1 geometry |
| 4 | Hop 1 · Hölder | Upper bound + equality cases |
| 5 | Hop 1 · Dual norm identity | max = ε‖w‖q |
| 6 | Hop 1 · Projection | Clamp into C + fgsm-box plot |
| 7 | Diagram SVG | L2 vs L∞ maximizers |
| 8 | Worst-case linear shift | Scores / Goodfellow |
| 9 | History Boyd→signed grad | Applications |
| 10 | Corners / what-ifs | L2∩cube etc. |
| 11 | Playground | Dual max + clamp |
| 12 | Practice + HW1 P3 | Sample |
| 13 | Micro-quiz | 4 items |
| 14 | Glossary / further | Bridge to 10/14 |

## Platform wiring

- `teach/index.html` already loads `../../_shared/playground/playground.css` + `playground.js` (same pattern as DGM).
- `teach/js/teach.js` mounts `slide.quiz` via `data-quiz` and calls `CoursePlayground.enhance` / `enhanceQuizzes`.
- Writer preserved existing plot types where present (`lp-balls-2d`, `fgsm-box`).

## Sources used (from research)

- Boyd A.1.6
- EE364A duality
- Vershynin Hölder
- HW1 P3
- Oberman & Finlay

## Gaps left for verdict / later research

- No GIF animation of dual maximizer (SVG used)
- No contest problem

## Self-check vs DEEP_TEACHING §2–§3

- ≥12 slides: yes (14); short_slide_indices after expand: [].
- Approx teaching words: 2348.
- Micro-quiz ≥3: 4 questions.
- Playground: True; diagram/media: True.
- Two-hop clusters before / with main derivations.
- No fabricated hard contest problem.

