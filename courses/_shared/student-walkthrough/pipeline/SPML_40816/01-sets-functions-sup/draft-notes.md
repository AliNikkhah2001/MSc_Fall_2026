# Writer draft notes — SPML `01-sets-functions-sup`

## Goal

Deep-teach `01-sets-functions-sup` from `research.json` + course materials to the DEEP_TEACHING bar
(Master’s walkthrough voice, two-hop clusters, quiz≥3, playground, diagram).

## Core idea

Sets, maps, supremum / Lipschitz as a sup

## Slide map (14)

Orient → hop2 order/domain/slopes → hop1 maps/sup/Lip → numeric+SVG → history → corners → playground → practice/HW1 → quiz → glossary

## Metrics (writer self-count)

- slides: 14
- approx prose words (strip tags/math/svg/pre): 4651
- short_slide_indices (<120): []
- quiz items: 4
- playground: True
- diagram/media/plots/videos present: True

## Sources used (from research)

Vershynin HDP, Boyd, Lec2, HW1 theory

## Gaps / honesty for verdict

- Epigraph diagram was research gap — used chord SVG instead
- Expander padding on thinner slides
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
- Self-count after cleanup: slides=14, approx prose words≈2742,
  short_slide_indices (<120, non-rich)=[].
- Cross-module identical long asides after cleanup: **none** (writer self-check).
- `verdict.json` left at **needs_rewrite** for the verdict agent (writer does not self-pass).
