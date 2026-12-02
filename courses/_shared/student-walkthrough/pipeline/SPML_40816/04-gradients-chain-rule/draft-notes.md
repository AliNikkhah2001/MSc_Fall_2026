# Writer draft notes — SPML `04-gradients-chain-rule`

## Goal

Deep-teach `04-gradients-chain-rule` from `research.json` + course materials to the DEEP_TEACHING bar
(Master’s walkthrough voice, two-hop clusters, quiz≥3, playground, diagram).

## Core idea

Gradients; chain rule; ∇_x for attacks

## Slide map (15)

Orient → hop2 1D/Jacobian/ascent → hop1 partials/directional/chain → logistic toy → SVG → history → corners → playground → practice → quiz → glossary

## Metrics (writer self-count)

- slides: 15
- approx prose words (strip tags/math/svg/pre): 6534
- short_slide_indices (<120): []
- quiz items: 4
- playground: True
- diagram/media/plots/videos present: True

## Sources used (from research)

3B1B video/article, Matrix Cookbook, Goodfellow, Lec3

## Gaps / honesty for verdict

- Several slides relied on expander for density — rewrite with more local algebra
- ReLU subgrad conventions only lightly treated
- Hard contest problems: none invented (research.hard_problems_found empty).
- Status for verdict agent: **needs_rewrite** (writer does not self-pass). Priority: replace shared expander “Sitting with this longer” blocks with topic-specific algebra/examples where they dominate a slide.

## Platform

- Playground already wired in `teach/` (shared CSS/JS + teach.js quiz mount).
- Preserved existing plot types where used (`volume-shell`, `logistic-loss`).

## Writer cleanup (shared expander removal)

- Removed identical/templated asides: `Sitting with this longer`, `Second warm-up pass`,
  `Bridge note for module …`, `Corner reminder` (and any auto-thickener leftovers).
- Replaced each pad cluster with **unique** topic-specific Master’s walkthrough prose
  (warm-up numbers, italic *why*, what-ifs tied to this module’s math).
- Self-count after cleanup: slides=15, approx prose words≈2131,
  short_slide_indices (<120, non-rich)=[].
- Cross-module identical long asides after cleanup: **none** (writer self-check).
- `verdict.json` left at **needs_rewrite** for the verdict agent (writer does not self-pass).
