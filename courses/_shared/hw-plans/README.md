# Homework plans, gates, and the independent TA checker

Every homework (theory **and** simulation) gets two files **before** any
solution is written, and both are ticked with evidence at the end:

| File | Purpose | Lives in |
|------|---------|----------|
| `PLAN.md` | Every problem → sub-part → sub-sub-part, what it asks, method, deliverable, time estimate | `<course>/<hw>/PLAN.md` |
| `GATES.md` | Same rows as the plan plus the pass gates and the evidence column | `<course>/<hw>/theory/GATES.md` and `<course>/<hw>/simulation/GATES.md` |

Template: [`PLAN_TEMPLATE.md`](PLAN_TEMPLATE.md). Checker protocol:
[`TA_CHECKER_PROTOCOL.md`](TA_CHECKER_PROTOCOL.md).

## The three roles (never merge them)

1. **Planner** – reads the handout, writes `PLAN.md`, `GATES.md`. Writes no answers.
2. **Author** – solves, writes the detailed walkthrough + handwriting sheet (theory)
   or implements/trains/packages (simulation). May not tick its own gates.
3. **TA checker** – a *separate* agent/session with no access to the author's
   reasoning. It solves every sub-part itself first, then grades the author's
   answer against the gates, and is the only role allowed to tick `Verdict`.

If the checker finds anything WRONG / MISSING / WEAK the part goes back to the
author, and the checker re-grades **that part** (not just "looks fine now").

## Two deliverable formats for written work

| Format | Goal | Rule of thumb |
|--------|------|---------------|
| **Detailed walkthrough** | understand it | orient → notation → watch → in words → warm-up → steps+why → corner → put together → further |
| **Handwriting** | copy it onto paper and submit | minimal but *complete*: every step, and a one-clause reason for every non-obvious step, every proof, every named tool with its formula. No essays, no toy warm-ups, no study boxes. |

The handwriting sheet must still let a TA tick every rubric line, so a missing
reason is a defect, not a saving. See the updated rules in
`.cursor/skills/student-theory-solutions/SKILL.md`.

## Files by course

| Course | HW | Plan status |
|--------|----|-------------|
| SPML 40816 | HW2 | handout not in repo yet — plan scaffold in `courses/SPML_40816/hw2/PLAN.md` |
| MLT 40718 | HW2, HW3 | audited; see `Homeworks/HW{2,3}/theory/TA_AUDIT_2026-12-11.md` |
| DGM 25855 | HW3 | audited; see `hw3/theory/` and `hw3/simulation/TA_AUDIT_2026-12-11.md` |
| MLSE 40925 | HW1 (no HW2 released) | audited; see `homeworks/HW1/{theory,simulation}/TA_AUDIT_2026-12-11.md` |
