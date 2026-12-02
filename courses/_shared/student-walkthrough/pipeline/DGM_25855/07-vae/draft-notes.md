# Writer draft notes — 07-vae

## Before → after

| Metric | Before | After |
|--------|--------|-------|
| Slides | 10 | 18 |
| Prose words (est.) | ~384 | ~2650 |
| Short non-rich slides | 10 | 0 |
| Micro-quiz | none | 4 items |
| Playground | none | discrete ELBO + KL gap |
| Videos | CS236 link | CS236 + history citations |

## Two-hop coverage

- **Hop 0:** latent-variable ELBO (Paths A/B), reconstruction−KL, reparameterization, CVAE.
- **Hop 1:** marginal likelihood; variational \(q_\phi\); diagonal-Gaussian KL bridge.
- **Hop 2:** Bayes posterior; Jensen for log (local); importance-sampling identity; affine Gaussian; MC vs score-function gradients.

## Sources used (from research.json)

Kingma & Welling AEVB + FnT tutorial (local + arXiv:1906.02691); Lecture 4 PDF; course guide VAE chapter; CS236 L6 / notes; StatProofBook Jensen + KL; Sohn CVAE; Murphy PML2; Edinburgh ATML Weeks 2–3 (reparam + IW-ELBO hard practice — real PDFs, not fabricated).

## Platform

`pre.playground` + `quiz` field / `data-quiz` → existing `CoursePlayground` in `courses/_shared/playground/` (already wired in DGM `index.html` + `platform.js`). Canonical builder: `tools/deck_07_vae_deep.py` via `build_decks.deck_vae()`.

## Intentional gaps / verdict follow-ups

- Word count is below 3500 but slide count is 18 (≥12 OR ≥3500 satisfied).
- Playground + micro-quiz slides stay under 120 words by design (rich-media exemption).
- Rezende 2014 mentioned in history but not deeply expanded (research gap note).
