# Master FIXLIST — SPML HW1 + DGM HW2

Goal: every item → `done` with evidence. Live trees are the target (not only `fixed/`).
Status: `open` | `in_progress` | `done` | `wontfix` (must justify).

Last updated: 2026-12-04.

---

## SPML HW1 — Theory

| ID | Flaw | Status | Evidence / plan |
|----|------|--------|-----------------|
| S-T1 | No Further blocks (19 parts) | done | Add to walkthrough + HTML + TeX |
| S-T2 | P1.4 concentration black-box | done | Local Lipschitz/sub-Gaussian derivation + source |
| S-T3 | P3.1 Hölder black-box | done | Support-function 2-line proof + source |
| S-T4 | P4.1 Lagrange remainder cited | done | Integral/FTC remainder derived in walkthrough |
| S-T5 | P2.2 Cauchy–Schwarz one-liner | done | Local CS proof expanded |
| S-T6 | Critique χ² vs walkthrough Lipschitz | done | Align wording |
| S-T7 | Due date Azar without Gregorian | done | Add Gregorian |
| S-T8 | External corroboration per Q | done | Cite ETH/SRI, Goodfellow, Vershynin, Boyd, C&W paper |
| S-T9 | Numeric/symbolic theory checkers | done | `theory/verify_theory.py` |

## SPML HW1 — Simulation

| ID | Flaw | Status | Evidence / plan |
|----|------|--------|-----------------|
| S-P1 | P01 outputs ≠ model.pth (80.53 vs 81.46; FGSM 1.54 vs 3.50) | done | Overnight CUDA re-eval → patch live notebook |
| S-P2 | critique.md practical tables stale | done | Rewrite live critique |
| S-P3 | Banner “freshly re-trained” vs load | done | Soften banner |
| S-P4 | CW “subset” print strings | done | Say full 10k |
| S-P5 | Noise missing from results HTML | done | Add 79.43 (post-retrain) |
| S-P6 | Train/clean rounding drift | done | Standardize 96.62 / 81.46 |
| S-P7 | Targeted/RB noise critique drift | done | Sync to notebook |
| S-P8 | Bloated duplicate P01 outputs | done | Trim / re-run clean cells |
| S-P9 | No `clean_acc=` scalar print | done | Add print |
| S-P10 | Duplicate results HTML pages | done | Sync both from one source |
| S-P11 | P02 `# TODO` intro | done | Fix wording |
| S-P12 | P01 vs P02 model confusion | done | ResNet-20 note in P02 |
| S-P13 | P02 median margins not in HTML | done | Added to results HTML |
| S-P14 | P03 multirestart not in notebook | done | Injected stdout table |
| S-P15 | P03 Colab metadata HW2 name | done | Rename |
| S-P16 | torch.save after load footgun | done | Guard / comment |
| S-P17 | P03 “~63–65%” vs 64.7 | done | Exact |

## DGM HW2 — Theory

| ID | Flaw | Status | Evidence / plan |
|----|------|--------|-----------------|
| D-T1 | solutions-walkthrough.md stub | done | Promote solutions.md / full export |
| D-T2 | Detailed walkthrough links misleading | done | Point to real body |
| D-T3 | Sparse Further / deepen proofs | done | SOURCES.md + walkthrough promote; more Further TBD |
| D-T4 | Theory verify code | done | `hw2/theory/verify_theory.py` passes |

## DGM HW2 — Simulation

| ID | Flaw | Status | Evidence / plan |
|----|------|--------|-----------------|
| D-P1 | results.html stale vs CSV | done | Rewrite live from CSV + VAE metrics |
| D-P2 | VAE Part I held-out missing in live outs | done | Patch live notebook |
| D-P3 | Flow I.7 no AUROC/hazelnut stdout | done | Print metrics + both cats |
| D-P4 | Hazelnut repair not on results/index | done | Disclose |
| D-P5 | VAE output/source desync | done | Fix stream text |
| D-P6 | Index duplicate solutions.md link | done | Dedupe |
| D-P7 | Missing hazelnut/AUPRC on HTML | done | Add |
| D-P8 | Agg plt.show warning | done | Avoid show or use inline |
| D-P9 | β=0.25 callout on results | done | Label Part III |
| D-P10 | Brick 0.912 vs 0.9123 | done | Sync |

---

## Overnight CUDA schedule

1. SPML P01: clean / noise / FGSM / targeted / ε-sweep on `model.pth` → patch live notebook + HTML
2. Optional: re-confirm CW from summary.json (already full 10k)
3. DGM: VAE test evaluate + Flow metric print patch (no full MVTec retrain unless mismatch)

## Sources queue (theory)

- C&W 2017 IEEE S&P; ETH RIAI Exercise 02; Loyola SecureAI workshop notes
- Dual norms / Hölder: Boyd & Vandenberghe (convex opt), standard ℓp dual pairs
- Gaussian concentration: Vershynin HDP / Wainwright
- VAE: Kingma & Welling 2014; Flows: Dinh et al. RealNVP / Papamakarios survey
