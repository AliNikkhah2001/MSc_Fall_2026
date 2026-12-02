# Writer draft notes — MLSE 01a-why-systems

## What changed

Expanded the thin ~9-slide deck into a **14-slide** deep-teaching module for **Why ML systems?**.

### Canonical source

- Authoring: `courses/MLSE_40925/slides/interactive/tools/deep/` (`d*.py` + `_density.py`)
- Build: `python3 slides/interactive/tools/build_deep_priority.py`
- `build_decks.py` prefers deep builders for priority ids so regeneration does not wipe them
- Platform: `index.html` + `platform.js` wired to `courses/_shared/playground/` (Pyodide + quiz)

### Two-hop map

Hop0 ML system beyond model; hop1 tiny-box/debt buckets/stakeholders; hop2 technical debt metaphor, skew preview, socio-technical owners

### Ingredients

- Walkthrough voice (orient → warm-up → *why* → what-if → practice → takeaway)
- History/applications from research pack (Huyen, Sculley, Google SRE / Rules of ML / MLOps as relevant)
- Diagram: notebook vs production SVG
- Playground: shipping readiness checklist
- Micro-quiz: 4 items on final slide (`quiz` field → `data-quiz`)
- Glossary via `dfn` / `aside.box.def` on first use
- No fabricated contest problems (`hard_problems_found` empty)

### Self-check snapshot

- Slides: 14 (≥12) — length bar via slide count
- Approx prose words ≈ 2901 (OR with ≥12 slides)
- Short non-rich slides: none
- Verdict agent should re-audit unexplained terms and tone independently
