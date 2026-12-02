# Writer draft notes — DGM 06-gaussian-mc

## Rewrite pass (2026-12-02, post-verdict)

Responding to `verdict.json` actions (status left `needs_rewrite` for re-verdict).
**Do not self-set pass.**

### Canonical source

- Authoring: `tools/deck_06_gaussian_mc_deep.py` + `tools/deep_data/06-gaussian-mc.json`
- Regenerate: `python3 study/slides/tools/build_decks.py` from course root
- Output: `decks/06-gaussian-mc.json` (15 slides); catalog updated

### Verdict actions addressed

1. **Chebyshev→WLLN local derivation** on WLLN slide: inequality stated, one-line sketch, apply to \(\bar X_n\) with \(\sigma^2/(n\varepsilon^2)\to 0\).
2. **MGF-LTT replaced** by elementary 1-D CoV + LOTUS/linearity argument; StatProofBook `mvn-ltt` cited only for vector extension (no MGF black box required for VAE case).
3. **Hop-2 1-D change-of-variables cluster added** (new slide): \(p_z(z)=p_\varepsilon((z-a)/b)/|b|\), Gaussian warm-up \(z=2+3\varepsilon\), bridge to reparam; source `pdf-linfct`.
4. **Score-function first use** moved to diagram slide with glossary box; WLLN slide no longer names it bare.
5. **REINFORCE / baseline glossed** on corner slide.
6. **Micro-quiz shell expanded** (~91 words).

### Self-audit (writer — not a pass claim)

| Item | Status |
|------|--------|
| ≥12 slides | yes (15) |
| CoV-1D hop taught | yes (new slide) |
| Chebyshev local | yes |
| Unexplained-term list from verdict | glossed |
| Micro-quiz ≥3 | yes (4) |
| Verdict status | leave `needs_rewrite` |
