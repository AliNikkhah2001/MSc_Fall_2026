# Writer draft notes — DGM 02-linear-algebra

## Rewrite pass (2026-12-02, post-verdict)

Responding to `verdict.json` actions (status left `needs_rewrite` for re-verdict).
**Do not self-set pass.**

### Canonical source

- Authoring: `tools/deck_02_linear_algebra_deep.py` + `tools/deep_data/02-linear-algebra.json`
- Regenerate: `python3 study/slides/tools/build_decks.py` from course root
- Output: `decks/02-linear-algebra.json` (12 slides)

### Verdict actions addressed

1. **Change-of-basis hop-2 cluster expanded** (slide 03): numeric 2-D \(P=\mathrm{diag}(2,0.5)\) and shear examples, \(x=Pc\), \(c=P^{-1}x\), \(|\det P|\) volume reading, explicit “Jacobian is local \(P\)”; removed “details in any LA text” deferral as primary teaching.
2. **RealNVP glossed** on Jacobian-triangle slide (coupling-layer architecture).
3. **Singular glossed** (= non-invertible / det 0) on CoB what-if; playground reinforces.
4. **Jacobian + Glow defined** in orient glossary before hop list / first use.
5. **Micro-quiz shell expanded** (~89 words); hop-2 basis slide densified slightly.

### Self-audit (writer — not a pass claim)

| Item | Status |
|------|--------|
| ≥12 slides | yes (12) |
| CoB taught in-module | yes |
| Unexplained-term list from verdict | glossed |
| Micro-quiz ≥3 | yes (4) |
| Verdict status | leave `needs_rewrite` |
