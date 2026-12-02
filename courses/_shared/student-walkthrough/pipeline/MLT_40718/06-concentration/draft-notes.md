# Writer draft notes — MLT 06-concentration

## Sources used (from research.json)

- StatProofBook Markov / Chebyshev / Boole
- Boucheron–Lugosi–Massart concentration book pointer
- Local concentration notes + course Part 1
- **Hard practice (listed only):** MIT 18.657 PS1 Problem 4 (bin packing McDiarmid + vector means)

## Authoring

- Generators: `platform/scripts/_deep_06_concentration.py` + density pad `_pad_deep_density.py`
- Output: `platform/content/modules/06-concentration.json`
- Platform: `index.html` loads `../../_shared/playground/{playground.css,playground.js}`; `deck.js` calls `CoursePlayground.enhance` / `enhanceQuizzes` after mount and on navigate (path is `../../` because `platform/` is one level shallower than DGM `study/slides/`)

## Slide map (14)

| # | Role |
|--:|------|
| 1 | Orient + two-hop map |
| 2 | History / applications |
| 3–4 | Hop2 indicators; Hop1 Markov proof |
| 5–6 | Chebyshev; union bound |
| 7–8 | MGF/Chernoff; Hoeffding + canvas plot |
| 9 | McDiarmid |
| 10 | Invert → n(ε,δ) |
| 11 | Playground ladder rates |
| 12 | Numeric + SVG |
| 13 | MIT PS1 Problem 4 walkthrough sketch |
| 14 | HW bridge + micro-quiz (4) |

## Metrics (writer self-count)

- Slides: 14 (≥12)
- Words ≈ 1822 (length bar via slide count)
- Quiz: 4 questions
- Playground: yes · diagrams: canvas + SVG
- Hard OCW: Problem 4 only
