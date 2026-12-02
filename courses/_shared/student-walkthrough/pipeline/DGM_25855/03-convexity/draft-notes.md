# Writer draft notes — DGM 03-convexity

## Rewrite pass (2026-12-02) — deep-teach foundations

Responding to research pack `pipeline/DGM_25855/03-convexity/research.json` and
`DEEP_TEACHING.md`. **Awaiting official verdict agent — do not self-set pass.**

### Canonical source

- Authoring: `tools/deck_03_convexity_deep.py + tools/deep_data/03-convexity.json`
- Wired through: `study/slides/tools/build_decks.py` → `03-convexity` deep import
- Regenerate: `python3 study/slides/tools/build_decks.py` from course root
- Output: `decks/03-convexity.json`; catalog `slides: 12`

### Core idea & hops taught

- **Hop 0:** convex sets/functions; Jensen; concave log; nonconvex neural what-if
- **Hop clusters:** line segment; sublevel; expectation; first-order; sets; epigraph; Jensen; local=global

### Required ingredients checklist (writer self-audit)

| Item | Status |
|------|--------|
| ≥12 slides | yes (12) |
| Orient + warm-up | yes |
| Two-hop clusters | yes |
| History / applications | yes |
| Numerical example | yes |
| Diagram / SVG and/or video links | yes |
| Playground (`pre.playground`) | yes |
| Sourced proof pointers | yes (Boyd cvxbook + EE364a slides; StatProofBook Jensen; MacKay Gibbs; CS229 overview) |
| Hard practice | Boyd Ch.3 exercises (sourced) |
| Micro-quiz (≥3) | yes (4) |
| Glossary on first use | yes (box.def) |
| Walkthrough voice | attempted (Master's study-note) |

### Approx prose words (rough strip): 1139

### Notes / gaps for verdict agent

- Official prose recount should strip math/SVG/pre like the 05-kl audit method.
- Do **not** invent olympiad problems beyond research `hard_problems_found`.
- Parallel writers own 05-kl / 07-vae / 09-flows; this pass left those alone (build still regenerates them from their deep modules).

### Density pass

Expanded THIN slides (<120 stripped prose without rich media) with extra think-boxes.
Re-audit: hard_fail_short_slides = []. Approx prose now ~1408. Module length bar met via **≥12 slides** (OR ≥3500 words).
