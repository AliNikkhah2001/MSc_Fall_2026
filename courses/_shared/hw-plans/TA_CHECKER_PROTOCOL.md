# TA checker protocol (independent second agent)

The checker behaves like a strict TA who holds the answer key. It never trusts
the author's `CHECK_REPORT.md`, `GATES.md`, or `results.html`.

## Inputs
- Official handout (PDF / notebook) only, plus the repo rules (`AGENTS.md`, the two skills).
- The author's deliverables (read **after** solving).

## Theory procedure
1. Extract every graded sub-part into a table (id, ask, points).
2. **Solve first**, without opening the author's answer. Verify closed forms,
   constants, quantifier order, inequality directions, edge cases with
   `sympy` / `numpy` / `scipy` (small numeric instance for every formula).
3. Open the author's answer. Classify each sub-part:
   `CORRECT` · `WEAK` (right but gap / black box / missing reason) · `WRONG` · `MISSING`.
4. Style/format gates:
   - Detailed: orient, notation, watch, in-words, warm-up, steps+why, corner, put-together, further.
   - Handwriting: `Q / Write (numbered, each with reason) / Answer`, complete, no fluff.
   - Human master's-student voice; no "clearly", no unproved named theorem, no AI-summary prose.
   - Detailed ↔ handwriting ↔ md ↔ tex ↔ html ↔ pdf all carry the **same** final answers.
5. Write `TA_AUDIT_<date>.md` with the gate table, every fix (before/after), residual risk.

## Simulation procedure
1. Read all handout markdown/TODO cells; list parts, points, required plots/metrics.
2. Grep for stubs (`TO DO|TODO|NotImplemented|^\s*pass\s*$|= None`).
3. For each gate compare **claim ↔ stdout ↔ file on disk ↔ results.html**.
4. Open every figure; judge whether it looks right (not just exists).
5. Judge correctness / reasonableness / optimality: loss signs, label conventions,
   detach/freeze logic, eval mode, seeds, baseline comparison, hyper-parameters,
   metric definitions against the formula in the handout.
6. Cold re-exec (or checkpoint reload) reproduces the printed numbers within tolerance.
7. Anything that needs a GPU re-run is listed as `needs-rerun` — outputs are never hand-edited.

## Gate vocabulary (every row of `GATES.md`)

| Gate | Pass condition |
|------|----------------|
| G-Correct | matches an independent solution / numeric check |
| G-Complete | every sub-part answered; no stubs; every required plot/prose present |
| G-Optimal | best reasonable result / tightest correct bound / simplest valid argument |
| G-Natural | reads like a human student's work; no black-box citations |
| G-Handwrite | (theory) copyable, complete, minimal |
| G-Repro | (sim) seed, config dump, checkpoint, figure, JSON, reload path |
| G-Sync | numbers identical across notebook, `results.html`, `ARTIFACTS.md`, critique |

`Verdict ∈ {PASS, FIX, BLOCKED}`. Only the checker writes `PASS`.

## Recurring mistakes (from SPML HW1 / DGM HW2 / MLT audits)
- claim ≠ stdout ≠ checkpoint on disk (stale re-evals, load-only path called "trained")
- LFS pointer files committed where real weights were expected
- results.html rounding / stale numbers
- named theorem with no local statement or reason
- constants quoted without recomputing
- handwriting sheet that drops the reasons a grader needs
- PDFs not rebuilt after a source fix (no `tectonic` on some machines)
