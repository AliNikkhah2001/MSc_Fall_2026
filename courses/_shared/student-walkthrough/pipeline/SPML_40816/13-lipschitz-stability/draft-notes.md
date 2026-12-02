# Writer rewrite notes — 13-lipschitz-stability

**Date:** 2026-12-02  
**Trigger:** verdict `needs_rewrite` (eigenvalue hop-2 gap; bare λ_max; SVD / spectral-normalization glossary fails)  
**Status:** rewrite done; **do not self-pass** — awaiting independent re-verdict.

## Changes

1. **New hop-2 slide** (inserted after suprema): *Eigenvalues of WᵀW and the Rayleigh quotient* — Av=λv, 2×2 diag(2,1/2) as eigenpairs, R(v)=vᵀAv/vᵀv, max R=λ_max via eigen-expansion, **then** σ_max=√λ_max.
2. **Operator-norm / SVD slide** rewritten to depend on that hop; **singular value decomposition (SVD)** expanded on first uses (intro glossary + that slide).
3. **L(f_W)=‖W‖₂ slide**: bare λ_max inequality replaced by a local Rayleigh paragraph pointing at the hop-2 slide; QᵀQ=I made explicit for orthogonal init.
4. **Spectral normalization** defined on first appearance (composition slide): rescale W ← W/‖W‖₂ so ‖W‖₂≈1; echoed in history / practice / glossary.
5. Quiz: added Rayleigh / λ_max item (5 items total). Playground / SVG / walkthrough voice kept.
6. Verdict file left at `needs_rewrite` for re-audit.

## Writer self-check (not a pass)

- Slides ≥ 12: yes (15)
- Words ≥ 3500 OR slides rule: both satisfied after rewrite
- Two-hop eigenvalue cluster: taught before σ_max naming
- No unexplained load-bearing terms from prior unexplained_terms list (pending verdict confirmation)
