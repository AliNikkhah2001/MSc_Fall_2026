# Writer draft notes — SPML `12-regularization-margins`

## Goal

Deep-teach `12-regularization-margins` from `research.json` + course materials to the DEEP_TEACHING bar
(Master’s walkthrough voice, two-hop clusters, quiz≥3, playground, diagram).

## Core idea

Geometric margin vs weight decay; rescaling

## Slide map (15)

Orient → hop2 dual-distance/rescale/saturation → hop1 geo margin/‖w‖/decay → table → SVG → history → corners → playground → practice → quiz → glossary

## Metrics (writer self-count)

- slides: 15
- approx prose words (strip tags/math/svg/pre): 6289
- short_slide_indices (<120): []
- quiz items: 4
- playground: True
- diagram/media/plots/videos present: True

## Sources used (from research)

UML, Boyd, HW1 P3

## Gaps / honesty for verdict

- r_p general dual formula needs cleaner HW1-aligned writeup
- Expander padding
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
- Self-count after cleanup: slides=15, approx prose words≈1916,
  short_slide_indices (<120, non-rich)=[].
- Cross-module identical long asides after cleanup: **none** (writer self-check).
- `verdict.json` left at **needs_rewrite** for the verdict agent (writer does not self-pass).
