# Fix campaign progress (2026-12-04)

## Goal status: ready for completion audit (all reqs evidenced)

1. FIXLIST.md + SOURCES.md — complete, 0 open
2. Live SPML/DGM theory+sim fixed in-place (not only fixed/)
3. Further×19 SPML + Further×14 DGM; local Hölder/Vershynin/CS/Lagrange; external sources
4. verify_theory.py both courses PASS
5. CUDA: p01_live_reeval + p01_fgsm_sweep + vae_test_metrics; HTML/critique/notebooks agree (81.46 / 3.50 / CW 0.00 / VAE 221.50)
6. Soft gaps closed (P01 narrative, targeted 48.46, index link, TA_AUDIT wording)
7. HTML/TeX/PDF present and sized for both courses


## 2026-12-04 critique + public artifacts

- SPML/DGM critique items audited 21/21 PASS in live notebooks; pushed:
  - SPML `40dd387`
  - DGM `6c841be`
- Public open mirror: GitHub LFS/raw links in `ARTIFACTS.md` (HTTP 200 verified for model.pth etc.).
- Google Drive open folder: **blocked** — no rclone remote / browser Drive session (sign-in wall). Sync script ready at `courses/_shared/hw-fix-campaign/scripts/sync_artifacts_to_drive.sh`.
- Wood/bottle MVTec: download mirrors TLS-timeout / HF 401; categories listed in notebook config but skipped until data lands.
