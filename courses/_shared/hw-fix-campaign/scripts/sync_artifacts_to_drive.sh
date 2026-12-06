#!/usr/bin/env bash
# Upload all claimed homework artifacts to a public Google Drive folder via rclone.
# Prereq: rclone remote named gdrive: (oauth once: rclone config)
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../../../.." && pwd)"
MANIFEST="$ROOT/courses/_shared/hw-fix-campaign/artifacts_manifest.json"
REMOTE="${GDRIVE_REMOTE:-gdrive:MSc_Fall_2026_HW_artifacts}"
if ! command -v rclone >/dev/null; then
  echo "Install rclone: https://rclone.org/install/" >&2
  exit 1
fi
if ! rclone listremotes | grep -q "^${GDRIVE_REMOTE:-gdrive}:"; then
  echo "No rclone remote 'gdrive:' — run: rclone config" >&2
  exit 1
fi
python3 - <<PY
import json, subprocess, pathlib
root=pathlib.Path("$ROOT")
remote="$REMOTE"
items=json.loads(pathlib.Path("$MANIFEST").read_text())
for it in items:
    src=root/it['path']
    # keep relative path under remote
    dst=f"{remote}/{it['path']}"
    print('copy', src, '->', dst)
    subprocess.check_call(['rclone','copyto',str(src),dst])
print('done', len(items), 'files')
# try to create public link on folder
try:
    out=subprocess.check_output(['rclone','link', remote], text=True).strip()
    print('PUBLIC_FOLDER_URL', out)
    for md in [
        root/'courses/SPML_40816/hw1/practicals/ARTIFACTS.md',
        root/'courses/DGM_25855/hw2/simulation/ARTIFACTS.md',
        root/'courses/_shared/hw-fix-campaign/ARTIFACTS.md',
    ]:
        t=md.read_text()
        t=t.replace('> **DRIVE_LINK_PLACEHOLDER** — run `scripts/sync_artifacts_to_drive.sh` after `rclone` is authorized to `gdrive:` remote; script prints the public folder URL into this file.',
                    f'> **Open folder:** {out}')
        md.write_text(t)
except Exception as e:
    print('link failed', e)
PY
