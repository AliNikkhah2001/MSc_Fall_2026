---
name: student-simulation-notebooks
description: >-
  Plan, implement, train, and package Fall-course simulation/practical notebooks
  (DGM/SPML/MLT/MLSE) with acceptance-gate checklists, CUDA run estimates, zero
  TODO stubs, and reproducible plots/checkpoints/metrics. Use when a practical
  homework ZIP/notebook arrives, when the user asks to run simulation on GPU, or
  when packaging results.html / ARTIFACTS.md for a coding assignment.
---

## Student identity (canonical)

- **Name:** Ali Nikkhah
- **Student ID:** 405207341
- **GitHub / Kaggle:** alinikkhah2001

Use these values in every notebook `STUDENT_NAME` / `STUDENT_ID` cell, DGM header, results.html, and submission metadata. Do not invent placeholder IDs.

# Student simulation notebooks

## When this skill applies

- New practical / CHW / simulation notebook for DGM, SPML, MLT, or MLSE
- User asks to “do the simulation”, “run on CUDA”, or “same as last practical”
- Packaging `results.html`, checkpoints, figures, or Drive/LFS mirrors
- Fixing TA-audit issues (stale metrics, stub TODOs, claim ≠ stdout)

Canonical long form: [`courses/_shared/student-simulation/README.md`](../../../courses/_shared/student-simulation/README.md).

## Mandatory workflow (every homework)

1. **Inventory** — unzip; list every TODO / points / required plot / markdown answer.
2. **Machine probe** — CUDA device, VRAM, which ML framework actually works here.
   If the handout allows TF *or* PyTorch and only one has GPU, use that one.
3. **Plan + time estimate** — implement vs smoke vs full train vs package.
4. **Acceptance-gate table** — one row per part + global P0–P3 packaging gates.
   Write it as `simulation/GATES.md` before the long train.
5. **Past-mistake pass** — skim latest `TA_AUDIT.md` / `FIXLIST.md`; explicitly
   avoid claim/stdout/ckpt desync, leftover TODOs, missing artifact files.
6. **Implement → smoke → full train → package → cold re-exec → tick gates with evidence.**
7. **Do not stop** until every gate has file/stdout evidence (not memory).

## Gate dimensions (each row)

For every part check **all four**:

| Dimension | Meaning |
|-----------|---------|
| Correctness | Asserts, shapes, unit tests, non-NaN, protocol matches handout |
| Completeness | Code + required plots + written analysis; no `TO DO` / bare `pass` |
| Metrics / quality | Best reasonable result on this GPU (epochs, lr, class filter, etc.) |
| Repro | Seed, saved ckpt, saved figure/JSON, reload path documented |

Global packaging: **P0** artifacts on disk (metrics/figs/nb), **P1** `results.html` ↔ notebook,
**P2** cold re-exec / ckpt reload, **P3** public mirror for large weights.

## Finding (2026-12-13) — prefer public Kaggle over git-LFS `.pt`

Large checkpoints (tens–hundreds of MB) are a bad fit for git even with LFS: pulls fail on
API/WAF 403, pack HTTP 400, and Pages cannot host them. **Default P3 for Kaggle runs:**

1. Finish the kernel on Kaggle (GPU) with a reload-check cell that proves Output `.pt` files load.
2. Sync **executed notebook + metrics JSON + figures + written answers + `results.html`** into the repo.
3. At the end, set the Kaggle notebook **Public**.
4. Put the **same notebook URL** in `ARTIFACTS.md` / `GATES.md` P3 as the official weight mirror
   (Output tab), e.g. `https://www.kaggle.com/code/<user>/<slug>`.
5. Optionally keep one small local `.pt` via LFS; do **not** block PASS on mirroring every weight
   into `artifacts/checkpoints/` when the public kernel Output is complete and linked.

This closed SPML HW2 P01 packaging when local `kernels output` stayed HTTP 403.

## Hard rules

- Never leave `# TO DO`, `pass`-only stubs, or `= None` placeholders in student cells.
- Never claim a metric that the notebook did not print (or write to JSON that the notebook loads and prints).
- Save figures to `artifacts/` **and** display them; `plt.show()` alone is not enough.
- After training, prefer a cell that **loads the checkpoint** and regenerates the final grid.
- Keep `ARTIFACTS.md` + `results.html` + `GATES.md` in sync in the same change set.
- Prefer documenting “loaded ckpt from epoch N” over falsely saying “just trained” when only evaluating.
- **End of every Kaggle practical:** make the notebook public and record its URL as the P3 mirror.

## Suggested layout

```
hwK/simulation/
  <official>.ipynb
  ARTIFACTS.md
  GATES.md
  results.html
  artifacts/
    figures/
    checkpoints/
    metrics/
```

## Related

- Theory solutions skill: `student-theory-solutions`
- Shared README: `courses/_shared/student-simulation/README.md`
- Fix campaign: `courses/_shared/hw-fix-campaign/FIXLIST.md`
