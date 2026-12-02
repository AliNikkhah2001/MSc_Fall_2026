# Writer draft notes — MLSE 02b-data-centric

## What changed

Expanded the thin ~9-slide deck into a **13-slide** deep-teaching module for **Data-centric AI**.

### Canonical source

- Authoring: `courses/MLSE_40925/slides/interactive/tools/deep/` (`d*.py` + `_density.py`)
- Build: `python3 slides/interactive/tools/build_deep_priority.py`
- `build_decks.py` prefers deep builders for priority ids so regeneration does not wipe them
- Platform: `index.html` + `platform.js` wired to `courses/_shared/playground/` (Pyodide + quiz)

### Two-hop map

Hop0 data-centric iteration; hop1 commodity models/slice bugs/data loop; hop2 guidelines-as-contracts, eval-as-product, versioned datasets

### Ingredients

- Walkthrough voice (orient → warm-up → *why* → what-if → practice → takeaway)
- History/applications from research pack (Huyen, Sculley, Google SRE / Rules of ML / MLOps as relevant)
- Diagram: data-centric iteration SVG
- Playground: label noise ceiling calculator
- Micro-quiz: 4 items on final slide (`quiz` field → `data-quiz`)
- Glossary via `dfn` / `aside.box.def` on first use
- No fabricated contest problems (`hard_problems_found` empty)

### Self-check snapshot

- Slides: 13 (≥12) — length bar via slide count
- Approx prose words ≈ 2980 (OR with ≥12 slides)
- Short non-rich slides: none
- Verdict agent should re-audit unexplained terms and tone independently
