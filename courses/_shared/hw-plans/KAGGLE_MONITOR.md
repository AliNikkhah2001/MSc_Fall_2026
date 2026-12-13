# Kaggle live monitor — 2026-12-12 01:45 (P01 v2 COMPLETE; ckpt pull still 403)

| Kernel | Status | Link |
|--------|--------|------|
| `spml-hw2-p01-dd-zoo` | **COMPLETE** (v2 @ **2026-12-11T21:03:31**) | https://www.kaggle.com/code/alinikkhah2001/spml-hw2-p01-dd-zoo |
| `spml-hw2-p03-blackbox` | **COMPLETE** | https://www.kaggle.com/code/alinikkhah2001/spml-hw2-p03-blackbox |
| `dgm-hw3-chw3` | **COMPLETE** | https://www.kaggle.com/code/alinikkhah2001/dgm-hw3-chw3 |
| `spml-hw2-p02-gzoo` | **COMPLETE** | https://www.kaggle.com/code/alinikkhah2001/spml-hw2-p02-gzoo |
| MLSE P1 (local CPU) | **COMPLETE (local)** | `simulation/P1_AL.ipynb` |

## P01 v2 key metrics (executed notebook / `p01_metrics.json`)

| Item | Value |
|------|------:|
| Teacher / student / surrogate clean | 92.50% / 92.69% / 92.75% |
| Teacher PGD @8/255 | 87.05% |
| Student PGD @8/255 | 86.25% |
| Transfer → student @8/255 | 22.69% |
| NES teacher @8/255 (100 imgs) | 2.00% |
| ARD robust teacher PGD @8/255 | 61.32% |
| ARD robust_student / cifar-strides PGD @8 | 30.41% / 38.33% |

**Pull status:** executed notebook + figures + metrics synced. Checkpoint download truncated
at `robust_student.pt` on first COMPLETE pull. **2026-12-12 re-try:** `~/.kaggle/access_token`
present (KGAT_ shape); `kaggle.json` absent; CLI `kernels status` / `kernels output` and
Bearer probes to `www.kaggle.com` / `api.kaggle.com` all return **403 / Authentication required**.
No v2 `.pt` landed; v1 ResNet weights remain quarantined under
`artifacts/checkpoints/v1_quarantine/`.

**User action:** browser-download the five checkpoints from the kernel Output tab above into
`courses/SPML_40816/hw2/practicals/artifacts/checkpoints/`, or refresh API auth
(`kaggle auth login` / new token / VPN) and re-run:

```bash
export KAGGLE_API_TOKEN="$(tr -d '\n' < ~/.kaggle/access_token)"
python3 -m kaggle kernels output alinikkhah2001/spml-hw2-p01-dd-zoo \
  -p courses/SPML_40816/hw2/practicals/artifacts/p01/kaggle_out
```

**Prior failure:** v1 ERROR — GDrive quota (`p01_kaggle_run.log`).

**Master goal:** MLSE P3.2/P6.2 **PASS** (forecast recalibration 2026-12-13). P01 scientific COMPLETE; packaging still missing `teacher/student/surrogate/robust_student_cifar_strides.pt` (Kaggle `/output` HTTP 403 from this host); `robust_student.pt` mirrored locally.
checkpoints mirrored. MLSE P3.2 / P6.2 (TA P1 6.1) = BLOCKED-needs-user. No unauthorized git push.
