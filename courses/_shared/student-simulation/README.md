# Student simulation notebooks — planning, gates, reproducibility


## Student identity (canonical)

- **Name:** Ali Nikkhah
- **Student ID:** 405207341
- **GitHub / Kaggle:** alinikkhah2001

Use these values in every notebook `STUDENT_NAME` / `STUDENT_ID` cell, DGM header, results.html, and submission metadata. Do not invent placeholder IDs.


Playbook for **practical / simulation** homework across MLT, DGM, SPML, MLSE.
Companion to theory walkthroughs (`student-walkthrough/`) and the Cursor skill
`student-simulation-notebooks`.

## Always do this before coding

1. **Unzip / locate** the official notebook + any data stubs.
2. **Read every markdown + TODO cell**; list parts, points, and required plots/metrics.
3. **Probe the machine**: `torch.cuda.is_available()`, device name, VRAM, whether
   TF/JAX/etc. are installed. Prefer the stack that already has a working GPU
   binding when the handout allows alternatives.
4. **Write a plan** with wall-clock estimates (implement vs train vs package).
5. **Build an acceptance-gate table** (one row per part/subpart + global packaging
   gates). Do not start the long train until smoke gates pass.
6. **Mine past TA audits / FIXLIST** in this repo so the same claim/stdout/ckpt
   bugs do not recur.

## Acceptance-gate table (template)

Copy into the homework `simulation/` folder as `GATES.md` and tick with evidence.

| ID | Part | Pts | Done | Correctness | Completeness / docs | Metrics / quality | Repro |
|----|------|----:|:----:|-------------|---------------------|-------------------|-------|
| H0 | Name / ID | — | ☐ | Filled | — | — | — |
| H1 | No stubs | — | ☐ | Zero `TO DO` / bare `pass` / `None` left in student cells | All “write here” markdown answered | — | Restart & Run All OK |
| … | … | … | ☐ | Unit tests / asserts / shapes | Required plots + prose | Target quality | Seed + ckpt + saved fig |

**Global packaging gates (always):**

| ID | Gate | Evidence |
|----|------|----------|
| P0 | Every numeric/visual **claim** has a file under `artifacts/` | path listed in `ARTIFACTS.md` |
| P1 | `results.html` numbers **equal** notebook printed metrics | side-by-side diff |
| P2 | Cold re-exec or ckpt reload reproduces plots within tolerance | log / seeded grids |
| P3 | Large ckpts mirrored — **prefer public Kaggle notebook URL** (Output) over git-LFS `.pt` blobs; Drive/LFS only if no Kaggle run | public link in `ARTIFACTS.md` |

## Mistakes that kept biting us (do not repeat)

From SPML HW1 + DGM HW2 + SPML HW2 P01 packaging:

- Blocking PASS on copying every large `.pt` into the git tree when a **public Kaggle
  Output** already has them (prefer the public notebook link as P3).

- Metrics in `results.html` / banners **not printed** in the notebook stdout.
- Eval numbers from a **different checkpoint** than the one saved/shipped.
- Banner says “freshly trained” while the cell only **loads** weights.
- Stale HTML/CSV after a later re-run.
- Second category / held-out metrics only in a sidecar file, never printed.
- Cell **source vs saved output** desync.
- Leftover `# TODO` / `pass` in a “finished” notebook.
- Rounding drift across HTML / critique / stdout.
- `plt.show()` under Agg without also **saving** figures.
- Claiming artifacts that are **absent** from the repo / Pages / Drive.
- No seed / hyperparameter dump → non-reproducible.
- Optional data repairs undocumented on the results page.

## Completing a notebook (procedure)

### A. Environment

- Print `device`, GPU name, VRAM, package versions at the top.
- Set **one** global seed (`torch.manual_seed`, `numpy`, `cuda.manual_seed_all`).
- Create `artifacts/{figures,checkpoints,metrics}/` before training.
- Prefer batch sizes that fit VRAM with headroom; enable `cudnn.benchmark` when input sizes are fixed.

### B. Implementation order

1. Fill pure functions + **run unit tests** before any long train.
2. Smoke-train **1–2 epochs** (or a few steps); check shapes, non-NaN loss, a sample grid.
3. Full train with periodic grids + loss logs written to disk **and** shown inline.
4. Final evaluation cells that **reload the saved checkpoint** (proves the file works).
5. Answer every markdown prompt with concrete observations tied to *these* plots.

### C. Packaging

- `ARTIFACTS.md` — table of path → role → how to reload.
- `results.html` — short human summary; numbers copied from notebook prints / JSON.
- `GATES.md` — ticked gate table with evidence paths.
- Homework `index.html` links to notebook + results + artifacts.
- **P3 mirror:** after a Kaggle GPU run, set the notebook **Public** and link
  `https://www.kaggle.com/code/<user>/<slug>` in `ARTIFACTS.md` (Output holds `.pt`).
  Prefer that over committing large checkpoints to git-LFS (API/WAF and pack failures).
  Drive/LFS only when there is no public Kaggle kernel.

### D. Final audit (before calling it done)

```bash
# stubs
rg -n "TO DO|TODO|NotImplemented|^\s*pass\s*$|combined = None|generator_input_dim = None" notebook.ipynb

# claims vs files
# every results.html number appears in notebook stdout or metrics JSON
# every figure path exists under artifacts/
```

Re-run the notebook top-to-bottom once on a clean kernel. If anything fails or
drift exceeds tolerance, fix and re-run — do not hand-edit outputs to “look done”.

## Time estimation cheat-sheet

| Work | Typical |
|------|---------|
| Read + gate table | 20–40 min |
| Helpers + unit tests | 15–45 min |
| Smoke train | 2–10 min |
| Full train (small GAN / cGAN on 6 GB laptop) | 15–60 min |
| Packaging + cold re-exec | 30–60 min |

Scale up for large MVTec / ImageNet-style jobs; schedule overnight when needed.

## Related files

- Cursor skill: `.cursor/skills/student-simulation-notebooks/SKILL.md`
- Theory companion: `courses/_shared/student-walkthrough/`
- Past audits: `courses/*/hw*/TA_AUDIT.md`, `courses/_shared/hw-fix-campaign/FIXLIST.md`
