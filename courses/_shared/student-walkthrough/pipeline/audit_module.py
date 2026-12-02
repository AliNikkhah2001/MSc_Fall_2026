#!/usr/bin/env python3
"""Heuristic audit against DEEP_TEACHING.md (not a full verdict pass)."""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]


def words(html: str) -> int:
    text = re.sub(r"<[^>]+>", " ", html)
    text = re.sub(r"\\\[.*?\\\]", " ", text, flags=re.S)
    text = re.sub(r"\\\(.*?\\\)", " ", text, flags=re.S)
    text = re.sub(r"\$\$.*?\$\$", " ", text, flags=re.S)
    text = re.sub(r"\$[^$]+\$", " ", text)
    return len(re.findall(r"[A-Za-z]{2,}", text))


def audit_deck(path: Path) -> dict:
    data = json.loads(path.read_text())
    slides = data.get("slides", [])
    bodies = [s.get("html", "") for s in slides]
    joined = " ".join(bodies)
    raw = path.read_text()
    w = words(joined)
    short = [i for i, b in enumerate(bodies) if words(b) < 120]
    return {
        "file": str(path),
        "id": data.get("id") or path.stem,
        "n_slides": len(slides),
        "words": w,
        "short_slide_indices": short,
        "has_quiz": bool(
            data.get("quiz")
            or re.search(r'"quiz"\s*:', raw)
            or "box quiz" in joined.lower()
        ),
        "has_playground": "playground" in joined.lower() or "pyodide" in joined.lower(),
        "has_media": bool(re.search(r"<video|<img |figure\.media|lottie", joined, re.I)),
        "len_ok": len(slides) >= 12 or w >= 3500,
        "deep_heuristic_pass": False,  # only verdict agent may set true via verdict.json
    }


COURSE_GLOBS = {
    "DGM_25855": "DGM_25855/study/slides/decks/*.json",
    "SPML_40816": "SPML_40816/teach/content/modules/*.json",
    "MLT_40718": "MLT_40718/platform/content/modules/*.json",
    "MLSE_40925": "MLSE_40925/slides/interactive/decks/*.json",
}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--course", choices=list(COURSE_GLOBS) + ["all"], default="all")
    args = ap.parse_args()
    courses = list(COURSE_GLOBS) if args.course == "all" else [args.course]
    courses_root = ROOT
    out = {}
    for c in courses:
        rows = []
        for path in sorted(courses_root.glob(COURSE_GLOBS[c])):
            rows.append(audit_deck(path))
        out[c] = rows
        dest = Path(__file__).parent / c / "_audit.json"
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(json.dumps(rows, indent=2))
        ok = sum(1 for r in rows if r["len_ok"])
        quiz = sum(1 for r in rows if r["has_quiz"])
        print(f"{c}: {len(rows)} modules, len_ok={ok}, quiz={quiz}")
    print(json.dumps({k: {"n": len(v), "len_ok": sum(1 for r in v if r["len_ok"])} for k, v in out.items()}, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
