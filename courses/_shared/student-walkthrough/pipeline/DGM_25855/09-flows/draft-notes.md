# Writer draft notes — 09-flows

## Before → after

| Metric | Before | After |
|--------|--------|-------|
| Slides | 9 | 16 |
| Prose words (est.) | ~340 | ~2060 |
| Short non-rich slides | 9 | 0 |
| Micro-quiz | none | 4 items |
| Playground | none | 2-D coupling + 1-D stretch |
| Videos | none | 3Blue1Brown determinant embed + CS236 |

## Two-hop coverage

- **Hop 0:** CoV density model; RealNVP coupling; flow prior; dequantization; Glow \(1\times1\); MAF sketch.
- **Hop 1:** invertible maps; triangular Jacobians; VAE prior role.
- **Hop 2:** determinant as volume (with 3B1B); density vs mass / absolute continuity; chain rule for compositions.

## Sources used (from research.json)

RealNVP / NICE / Glow / Flow++ / MAF (local PDFs); Papamakarios JMLR survey; StatProofBook PDF-invert + KL-affine; Lecture 5; course guide flows chapter; CS236 L7–L8; Murphy PML2; 3Blue1Brown determinant video. `hard_problems_found` empty — practice from HW2 only (no fabricated contests).

## Platform

Playground + quiz via existing CoursePlayground. Canonical builder: `tools/deck_09_flows_deep.py` via `build_decks.deck_flows()`.

## Intentional gaps

- ≥12 slides satisfied; word count ~2k (OR rule).
- Video / playground / quiz slides intentionally under 120 words with rich media.
