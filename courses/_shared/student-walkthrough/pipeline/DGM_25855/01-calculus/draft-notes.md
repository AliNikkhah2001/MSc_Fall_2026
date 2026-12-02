# Writer draft notes — DGM 01-calculus

## Rewrite pass (2026-12-02, post-verdict)

Responding to `verdict.json` actions (status left `needs_rewrite` for re-verdict).
**Do not self-set pass.**

### Canonical source

- Authoring: `tools/deck_01_calculus_deep.py` + `tools/deep_data/01-calculus.json`
- Regenerate: `python3 study/slides/tools/build_decks.py` from course root
- Output: `decks/01-calculus.json` (13 slides); catalog updated

### Verdict actions addressed

1. **Hop-2 epigraph cluster added** (new slide): definition \(\mathrm{epi}\,f=\{(x,t):t\ge f(x)\}\), 1-D \(x^2\) warm-up, why Boyd/convexity cares, what-if graph vs epi. Orient hop map kept (now taught).
2. **LOTUS glossed** on Jensen slide (average \(g\) under law of \(X\)).
3. **First-use glosses:** autodiff + Jacobian (history slide, before foreshadow); ReLU + subgradient (corner); dequantization (Jensen course arc); ELBO one-liner.
4. **Jacobian defined on/before first use** (history glossary box).
5. **Micro-quiz shell expanded** (~88 words orientation).

### Self-audit (writer — not a pass claim)

| Item | Status |
|------|--------|
| ≥12 slides | yes (13) |
| Epigraph hop taught | yes (new slide) |
| Unexplained-term list from verdict | glossed |
| Micro-quiz ≥3 | yes (4) |
| Verdict status | leave `needs_rewrite` |
