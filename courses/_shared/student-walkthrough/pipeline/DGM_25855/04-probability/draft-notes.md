# Writer draft notes — DGM 04-probability

## Rewrite pass (2026-12-02) — deep-teach foundations

Responding to research pack `pipeline/DGM_25855/04-probability/research.json` and
`DEEP_TEACHING.md`. **Awaiting official verdict agent — do not self-set pass.**

### Canonical source

- Authoring: `tools/deck_04_probability_deep.py + tools/deep_data/04-probability.json`
- Wired through: `study/slides/tools/build_decks.py` → `04-probability` deep import
- Regenerate: `python3 study/slides/tools/build_decks.py` from course root
- Output: `decks/04-probability.json`; catalog `slides: 14`

### Core idea & hops taught

- **Hop 0:** density vs probability; Bayes; expectation / LOTUS
- **Hop clusters:** integral-as-mass; pdf/pmf/support; product rule/total prob; Bayes; indicators/linearity; LOTUS

### Required ingredients checklist (writer self-audit)

| Item | Status |
|------|--------|
| ≥12 slides | yes (14) |
| Orient + warm-up | yes |
| Two-hop clusters | yes |
| History / applications | yes |
| Numerical example | yes |
| Diagram / SVG and/or video links | yes |
| Playground (`pre.playground`) | yes |
| Sourced proof pointers | yes (StatProofBook PDF/Bayes/LOTUS; MacKay Ch.2; 3B1B Bayes; MIT 6.041 PS4) |
| Hard practice | MIT 6.041 PS4 sketch + Edinburgh Week 2 pointers (sourced) |
| Micro-quiz (≥3) | yes (4) |
| Glossary on first use | yes (box.def) |
| Walkthrough voice | attempted (Master's study-note) |

### Approx prose words (rough strip): 1651

### Notes / gaps for verdict agent

- Official prose recount should strip math/SVG/pre like the 05-kl audit method.
- Do **not** invent olympiad problems beyond research `hard_problems_found`.
- Parallel writers own 05-kl / 07-vae / 09-flows; this pass left those alone (build still regenerates them from their deep modules).

### Density pass

Expanded THIN slides (<120 stripped prose without rich media) with extra think-boxes.
Re-audit: hard_fail_short_slides = []. Approx prose now ~1764. Module length bar met via **≥12 slides** (OR ≥3500 words).
