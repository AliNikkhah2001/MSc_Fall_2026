# Writer draft notes — DGM 05-kl (KL divergence)

## Rewrite pass (2026-12-02) — verdict-driven density fix

Responding to the independent `needs_rewrite` audit (thin slide 07, prose
≈2711, unexplained ELBO / Jeffreys / f-divergence / Wasserstein / MC /
reparameterization). **Awaiting re-verdict — do not self-set pass.**

### Canonical source

- Authoring: `courses/DGM_25855/study/slides/tools/deck_05_kl_deep.py`
- Regenerate: `python3 deck_05_kl_deep.py` or `python3 build_decks.py`
- Output: `decks/05-kl.json`; catalog still `slides: 18`

### Fixes vs verdict actions

1. **Slide 07 (Bernoulli):** term-by-term arithmetic (each log contribution with
   approximate decimals), reverse-direction walkthrough, bits trap, ELBO
   reminder, what-if \(p=q\) and \(\theta\to 0\).
2. **Slide 09 (Bin vs Uniform):** narrate each of the three log terms in words
   before compacting to \(\tfrac12\log(9/8)\); SVG kept.
3. **Thin hops / Gaussian:** expanded expectation (02), sum-as-expectation (03),
   and diagonal-Gaussian closed form (15) with explicit normalizer + moment
   cancellations (no “one obtains”).
4. **ELBO:** glossary on history slide before later uses.
5. **Name-drops glossed:** Jeffreys = KL both ways; *f*-divergence = convex
   \(f\) of density ratio; Wasserstein = transport cost; Monte Carlo = sample
   average; reparameterization = \(z=\mu+\sigma\odot\varepsilon\).

### Slide map (18)

| # | Title | Role |
|--:|-------|------|
| 1 | Orient | Hop-0 framing + two-hop map |
| 2 | History | 1951 + **ELBO glossary** |
| 3 | Expectation | Hop 1 (thickened) |
| 4 | Sum/integral as expectation | Hop 2 (thickened) |
| 5 | Log-mass / bits vs nats | Hop 1–2 |
| 6 | Support, absolute continuity, 0 log 0 | Hop 1–2 |
| 7 | Entropy & cross-entropy | Hop 1 |
| 8 | Bernoulli warm-up | Numeric asymmetry + step arithmetic |
| 9 | KL definition | Hop 0 |
| 10 | Bin(2,½) vs Uniform | Worked logs + SVG |
| 11 | Flipped order | Non-symmetry + glossed alternatives |
| 12 | Playground | `pre.playground` |
| 13 | Nonnegativity | Local concave-log Jensen |
| 14 | 3B1B video | iframe |
| 15 | Applications | VAEs / density / compression |
| 16 | Diagonal Gaussian KL | Expanded closed-form derivation |
| 17 | Practice + HW2 §1.3 | MC / reparam gloss on bridge |
| 18 | Micro-quiz | 4 items |

### Writer recount (stripped prose; independent agent must recompute)

- **n_slides:** 18
- **prose_word_count:** ≈ **3877** (≥3500)
- **slides_under_120_prose:** **0**
- Hard contest: N/A (`research.hard_problems_found` empty)
