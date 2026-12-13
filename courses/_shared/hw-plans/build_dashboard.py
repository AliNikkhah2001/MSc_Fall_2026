#!/usr/bin/env python3
"""Live homework dashboard.

Parses every gate / TA-audit markdown table listed in SOURCES, checks that the
deliverable files exist, optionally asks Kaggle for kernel status, and writes

    courses/_shared/hw-plans/STATUS.md     (readable in the editor)
    courses/_shared/hw-plans/dashboard.html (auto-refreshing page)

Usage:
    python3 build_dashboard.py            # build once
    python3 build_dashboard.py --watch 20 # rebuild every 20 s
    python3 build_dashboard.py --kaggle   # also query Kaggle kernel status
"""
import html, re, subprocess, sys, time, datetime, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[3]          # repo root
C = ROOT / "courses"
OUT = C / "_shared" / "hw-plans"

# (homework label, [(section label, markdown file)], [(deliverable label, path)])
HOMEWORKS = [
    ("SPML HW2 — theory", [
        ("Gate table (author + TA verdict)", "SPML_40816/hw2/theory/GATES.md"),
        ("TA audit", "SPML_40816/hw2/theory/TA_AUDIT_2026-12-11.md"),
    ], [
        ("detailed walkthrough html", "SPML_40816/hw2/theory-solutions.html"),
        ("handwriting sheet html", "SPML_40816/hw2/theory-solutions-handwrite.html"),
        ("detailed pdf", "SPML_40816/hw2/theory/hw2-theory-qa.pdf"),
        ("handwriting pdf", "SPML_40816/hw2/theory/hw2-theory-handwrite.pdf"),
        ("verify_theory.py", "SPML_40816/hw2/theory/verify_theory.py"),
        ("index page", "SPML_40816/hw2/index.html"),
    ]),
    ("SPML HW2 — P01 DD_ZOO (CIFAR, Kaggle GPU)", [
        ("Gates", "SPML_40816/hw2/practicals/P01_GATES.md"),
        ("TA audit", "SPML_40816/hw2/practicals/P01_TA_AUDIT_2026-12-11.md"),
    ], [
        ("executed notebook", "SPML_40816/hw2/practicals/P01_DD_ZOO.ipynb"),
        ("metrics json", "SPML_40816/hw2/practicals/artifacts/metrics/p01_metrics.json"),
        ("results.html", "SPML_40816/hw2/practicals/P01_results.html"),
        ("ARTIFACTS.md", "SPML_40816/hw2/practicals/P01_ARTIFACTS.md"),
    ]),
    ("SPML HW2 — P02 GZOO (Cora)", [
        ("Gates", "SPML_40816/hw2/practicals/P02_GATES.md"),
        ("TA audit", "SPML_40816/hw2/practicals/P02_TA_AUDIT_2026-12-11.md"),
    ], [
        ("executed notebook", "SPML_40816/hw2/practicals/P02_GZOO.ipynb"),
        ("metrics json", "SPML_40816/hw2/practicals/artifacts/metrics/p02_metrics.json"),
        ("results.html", "SPML_40816/hw2/practicals/P02_results.html"),
        ("ARTIFACTS.md", "SPML_40816/hw2/practicals/P02_ARTIFACTS.md"),
    ]),
    ("SPML HW2 — P03 BlackBox (MNIST)", [
        ("Gates", "SPML_40816/hw2/practicals/P03_GATES.md"),
        ("TA audit", "SPML_40816/hw2/practicals/P03_TA_AUDIT_2026-12-11.md"),
    ], [
        ("executed notebook", "SPML_40816/hw2/practicals/P03_BlackBox.ipynb"),
        ("metrics json", "SPML_40816/hw2/practicals/artifacts/metrics/p03_metrics.json"),
        ("results.html", "SPML_40816/hw2/practicals/P03_results.html"),
        ("ARTIFACTS.md", "SPML_40816/hw2/practicals/P03_ARTIFACTS.md"),
    ]),
    ("MLT HW2 — theory", [
        ("TA audit", "MLT_40718/Homeworks/HW2/theory/TA_AUDIT_2026-12-11.md"),
    ], [
        ("detailed html", "MLT_40718/Homeworks/HW2/theory-solutions.html"),
        ("handwriting html", "MLT_40718/Homeworks/HW2/theory-solutions-handwrite.html"),
        ("detailed pdf", "MLT_40718/Homeworks/HW2/theory/hw2-theory-qa.pdf"),
        ("handwriting pdf", "MLT_40718/Homeworks/HW2/theory/hw2-theory-handwrite.pdf"),
    ]),
    ("MLT HW3 — theory", [
        ("TA audit", "MLT_40718/Homeworks/HW3/theory/TA_AUDIT_2026-12-11.md"),
    ], [
        ("detailed html", "MLT_40718/Homeworks/HW3/theory-solutions.html"),
        ("handwriting html", "MLT_40718/Homeworks/HW3/theory-solutions-handwrite.html"),
        ("detailed pdf", "MLT_40718/Homeworks/HW3/theory/hw3-theory-qa.pdf"),
        ("handwriting pdf", "MLT_40718/Homeworks/HW3/theory/hw3-theory-handwrite.pdf"),
    ]),
    ("DGM HW3 — theory", [
        ("TA audit", "DGM_25855/hw3/theory/TA_AUDIT_2026-12-11.md"),
    ], [
        ("detailed html", "DGM_25855/hw3/theory-solutions.html"),
        ("handwriting html", "DGM_25855/hw3/theory-solutions-handwrite.html"),
        ("detailed pdf", "DGM_25855/hw3/theory/hw3-theory-qa.pdf"),
        ("handwriting pdf", "DGM_25855/hw3/theory/hw3-theory-handwrite.pdf"),
    ]),
    ("DGM HW3 — simulation (CIFAR GAN + cGAN, Kaggle GPU)", [
        ("Gates", "DGM_25855/hw3/simulation/GATES.md"),
        ("TA audit", "DGM_25855/hw3/simulation/TA_AUDIT_2026-12-11.md"),
    ], [
        ("notebook", "DGM_25855/hw3/simulation/DGM_CHW3.ipynb"),
        ("results.html", "DGM_25855/hw3/simulation/results.html"),
        ("ARTIFACTS.md", "DGM_25855/hw3/simulation/ARTIFACTS.md"),
    ]),
    ("MLSE HW1 — theory (no HW2 exists)", [
        ("TA audit", "MLSE_40925/homeworks/HW1/theory/TA_AUDIT_2026-12-11.md"),
    ], [
        ("detailed html", "MLSE_40925/homeworks/HW1/theory-solutions.html"),
        ("handwriting html", "MLSE_40925/homeworks/HW1/theory-solutions-handwrite.html"),
        ("detailed pdf", "MLSE_40925/homeworks/HW1/theory/hw1-theory-qa.pdf"),
        ("handwriting pdf", "MLSE_40925/homeworks/HW1/theory/hw1-theory-handwrite.pdf"),
    ]),
    ("MLSE HW1 — simulation (P1_AL, P2_CL, P3_PU)", [
        ("Gates", "MLSE_40925/homeworks/HW1/simulation/GATES.md"),
        ("TA audit", "MLSE_40925/homeworks/HW1/simulation/TA_AUDIT_2026-12-11.md"),
    ], [
        ("P1_AL.ipynb", "MLSE_40925/homeworks/HW1/simulation/P1_AL.ipynb"),
        ("P2_CL.ipynb", "MLSE_40925/homeworks/HW1/simulation/P2_CL.ipynb"),
        ("P3_PU.ipynb", "MLSE_40925/homeworks/HW1/simulation/P3_PU.ipynb"),
        ("results.html", "MLSE_40925/homeworks/HW1/simulation/results.html"),
    ]),
]

KAGGLE = ["spml-hw2-p01-dd-zoo", "spml-hw2-p02-gzoo", "spml-hw2-p03-blackbox", "dgm-hw3-chw3"]

GREEN = re.compile(r"(☑|✅|\bPASS\b|\bCORRECT\b|\bDONE\b)", re.I)
AMBER = re.compile(r"(\bFIX\b|\bWEAK\b|needs[- ]rerun|\bPARTIAL\b|\bin[_ ]progress\b)", re.I)
RED = re.compile(r"(✗|❌|\bWRONG\b|\bBLOCKED\b|\bMISSING\b|\bFAIL\b)", re.I)
OPEN = re.compile(r"(☐|\bopen\b|\bauthor\b)", re.I)


def classify(cell):
    t = cell.strip()
    if not t or t in {"—", "-"}:
        return "na"
    # "WRONG → CORRECT" / "WEAK → PASS": only the after-state counts.
    if "→" in t:
        return classify(t.split("→")[-1].strip())
    # Explicit PASS/CORRECT/☑ wins over incidental prose ("σ blocked 1/3", "partial-info").
    if re.search(r"(☑|✅|\bPASS\b|\bCORRECT\b|\bDONE\b)", t, re.I):
        return "green"
    # Whole-cell / leading verdict only — avoid "blocked 1" in defence evidence.
    if re.match(r"^(✗|❌)?\s*(WRONG|BLOCKED|MISSING|FAIL)\b", t, re.I) or t in {"✗", "❌"}:
        return "red"
    if re.match(r"^(FIX|WEAK|PARTIAL)\b", t, re.I) or re.search(r"\bneeds[- ]rerun\b", t, re.I):
        return "amber"
    if GREEN.search(t) and not RED.search(t):
        return "green"
    if OPEN.search(t):
        return "open"
    return "text"


def parse_tables(text):
    """Return list of (heading, header_cells, rows) for every markdown table."""
    tables, heading, lines, i = [], "", text.splitlines(), 0
    while i < len(lines):
        ln = lines[i]
        if ln.startswith("#"):
            heading = ln.lstrip("#").strip()
        if ln.lstrip().startswith("|") and i + 1 < len(lines) and re.match(r"^\s*\|[\s:\-|]+\|\s*$", lines[i + 1]):
            hdr = [c.strip() for c in ln.strip().strip("|").split("|")]
            rows, j = [], i + 2
            while j < len(lines) and lines[j].lstrip().startswith("|"):
                cells = [c.strip() for c in re.split(r"(?<!\\)\|", lines[j].strip().strip("|"))]
                rows.append(cells)
                j += 1
            tables.append((heading, hdr, rows))
            i = j
            continue
        i += 1
    return tables


def row_state(hdr, cells):
    """Worst-of / best-of over gate-ish columns -> green | amber | red | open | na."""
    gate_cols = [k for k, h in enumerate(hdr) if re.search(
        r"correct|complete|optimal|natural|handwrite|metrics|repro|verdict|corr|comp|nat|hw|sync|after|status|done", h, re.I)
        or h.strip().lower() in {"c", "co", "o", "n", "h", "r", "s"}]
    states = [classify(cells[k]) for k in gate_cols if k < len(cells)]
    states = [s for s in states if s not in ("na", "text")]
    if not states:
        return "na"
    for bad in ("red", "amber", "open"):
        if bad in states:
            return bad
    return "green"


def verdict_state(hdr, cells):
    if not any(re.search(r"verdict", h, re.I) for h in hdr):
        return None
    if len(cells) != len(hdr):          # unescaped '|' inside math shifted the columns
        for c in reversed(cells):
            if re.search(r"(PASS|FIX|WEAK|WRONG|CORRECT|BLOCKED|MISSING)", c):
                return classify(c)
        return "open"
    for k, h in enumerate(hdr):
        if re.search(r"verdict", h, re.I):
            return classify(cells[k])
    return None


START = datetime.datetime.now().replace(hour=12, minute=10, second=0, microsecond=0).timestamp()
STUB = re.compile(r"NotImplementedError|YOUR CODE HERE|#\s*TODO|#TODO")


def deliverable_state(path):
    """new = written today after the handout landed (and, for notebooks, stub-free + executed);
    old = exists but untouched today; no = missing."""
    if not path.exists():
        return "no"
    if path.stat().st_mtime < START:
        return "old"
    if path.suffix == ".ipynb":
        try:
            import json
            nb = json.loads(path.read_text())
            code = [c for c in nb["cells"] if c["cell_type"] == "code"]
            src = "\n".join("".join(c["source"]) for c in code)
            if STUB.search(src):
                return "wip"
            if not any(c.get("outputs") for c in code):
                return "wip"
        except Exception:
            return "wip"
    return "new"


def kaggle_status():
    out = {}
    for k in KAGGLE:
        try:
            r = subprocess.run([sys.executable, "-m", "kaggle", "kernels", "status", f"alinikkhah2001/{k}"],
                               capture_output=True, text=True, timeout=40)
            m = re.search(r'status "KernelWorkerStatus\.(\w+)"', r.stdout + r.stderr)
            out[k] = m.group(1) if m else "not pushed / unknown"
        except Exception as e:  # noqa
            out[k] = f"error: {type(e).__name__}"
    return out


def build(use_kaggle):
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    md = [f"# Homework master status — {now}", "",
          "Deliverables: ✅ written today & valid · 🛠 notebook still stubbed/unexecuted · 🕓 exists but untouched today · ⬜ missing", "", "Legend: 🟩 pass/ticked · 🟨 fix/weak/needs-rerun · 🟥 wrong/blocked/missing · ⬜ open (not yet ticked or no TA verdict) · — n/a", ""]
    htm = []
    summary = []
    for title, sections, deliverables in HOMEWORKS:
        counts = dict(green=0, amber=0, red=0, open=0, na=0)
        sec_html, sec_md = [], []
        tot_rows = ta_pass = 0
        for label, rel in sections:
            p = C / rel
            if not p.exists():
                sec_html.append(f"<h4>{html.escape(label)} <span class='miss'>file not created yet</span></h4>")
                sec_md.append(f"- **{label}**: _not created yet_ (`{rel}`)")
                continue
            tables = parse_tables(p.read_text(errors="ignore"))
            sec_html.append(f"<h4>{html.escape(label)} <code>{html.escape(rel)}</code></h4>")
            sec_md.append(f"- **{label}** `{rel}`")
            for heading, hdr, rows in tables:
                if len(hdr) < 4 or len(rows) < 2:
                    continue
                sec_html.append(f"<div class='tbl'><div class='th'>{html.escape(heading)}</div><table><tr>" +
                                "".join(f"<th>{html.escape(h)}</th>" for h in hdr) + "<th>state</th></tr>")
                for cells in rows:
                    st = row_state(hdr, cells)
                    vs = verdict_state(hdr, cells)
                    eff = vs if vs in ("green", "amber", "red") else st
                    if vs == "open" and st == "green":
                        eff = "open"
                    counts[eff if eff in counts else "na"] += 1
                    tot_rows += 1
                    if vs == "green":
                        ta_pass += 1
                    tds = "".join(f"<td class='{classify(c)}'>{html.escape(c)}</td>" for c in cells[:len(hdr)])
                    sec_html.append(f"<tr>{tds}<td class='{eff}'>{eff}</td></tr>")
                sec_html.append("</table></div>")
        known = counts["green"] + counts["amber"] + counts["red"] + counts["open"]
        pct = 100 * counts["green"] / known if known else 0
        have = [(l, deliverable_state(C / r)) for l, r in deliverables]
        n_have = sum(1 for _, e in have if e == "new")
        summary.append((title, counts, known, pct, n_have, len(have)))
        md += [f"## {title}",
               f"- rows: 🟩 {counts['green']}  🟨 {counts['amber']}  🟥 {counts['red']}  ⬜ {counts['open']}  (of {known}) — **{pct:.0f}% green**",
               f"- deliverables written today: {n_have}/{len(have)} — " + ", ".join({"new": "✅ ", "old": "🕓 ", "wip": "🛠 ", "no": "⬜ "}[e] + l for l, e in have)] + sec_md + [""]
        bar = f"<div class='bar'><i class='g' style='width:{pct:.0f}%'></i></div>"
        dl = " ".join(f"<span class='chip {e}'>{html.escape(l)}</span>" for l, e in have)
        htm.append(f"<details open><summary><b>{html.escape(title)}</b> — {pct:.0f}% green "
                   f"(🟩{counts['green']} 🟨{counts['amber']} 🟥{counts['red']} ⬜{counts['open']}) "
                   f"· files {n_have}/{len(have)}</summary>{bar}<div class='chips'>{dl}</div>{''.join(sec_html)}</details>")
    ks = kaggle_status() if use_kaggle else {}
    p01 = ks.get("spml-hw2-p01-dd-zoo", "unknown")
    if ks:
        md += ["## Kaggle kernels (alinikkhah2001)"] + [f"- `{k}`: **{v}**" for k, v in ks.items()] + [""]
        htm.insert(0, "<div class='kg'><b>Kaggle:</b> " + " · ".join(f"{html.escape(k)}: <b>{html.escape(v)}</b>" for k, v in ks.items()) + "</div>")
    # Remaining BLOCKED — derive from on-disk gates evidence (keep prose honest)
    ckpt_dir = C / "SPML_40816/hw2/practicals/artifacts/checkpoints"
    needed = [
        "teacher.pt", "student.pt", "surrogate.pt",
        "robust_student.pt", "robust_student_cifar_strides.pt",
    ]
    have_ckpts = [n for n in needed if (ckpt_dir / n).is_file() and (ckpt_dir / n).stat().st_size > 1000]
    miss_ckpts = [n for n in needed if n not in have_ckpts]
    blocked = []
    if miss_ckpts:
        blocked.append(
            f"- **SPML HW2 P01 packaging** — Kaggle `{p01}` (v2 COMPLETE @ 2026-12-11T21:03:31); "
            f"executed nb + metrics/figures/answers synced; on disk: {', '.join(have_ckpts) or '(none)'}. "
            f"**Still missing v2 `.pt`:** {', '.join(miss_ckpts)}. "
            f"Host Kaggle API/browser still HTTP 403 for `/output` (2026-12-13); "
            f"download from https://www.kaggle.com/code/alinikkhah2001/spml-hw2-p01-dd-zoo → Output "
            f"into `artifacts/checkpoints/`. v1 ResNet weights remain in `v1_quarantine/`."
        )
    if not blocked:
        blocked.append("- *(none — all dashboard rows PASS or cleared)*")
    md += ["## Remaining BLOCKED", *blocked, ""]
    htm.append("<details open><summary><b>Remaining BLOCKED</b></summary><ul>" +
               "".join(f"<li>{html.escape(b[2:])}</li>" for b in blocked) + "</ul></details>")
    overall_known = sum(s[2] for s in summary)
    overall_green = sum(s[1]["green"] for s in summary)
    head = f"OVERALL {100*overall_green/overall_known if overall_known else 0:.0f}% green ({overall_green}/{overall_known} rows)"
    md.insert(1, f"**{head}**")
    page = f"""<!doctype html><meta charset=utf-8><meta http-equiv=refresh content=20>
<title>HW dashboard</title><style>
body{{font:13px/1.4 -apple-system,Segoe UI,sans-serif;margin:18px;background:#fafafa;color:#222}}
details{{background:#fff;border:1px solid #ddd;border-radius:6px;margin:10px 0;padding:6px 10px}}
summary{{cursor:pointer;font-size:14px}} h4{{margin:10px 0 4px}} code{{color:#888;font-size:11px}}
table{{border-collapse:collapse;width:100%;font-size:11.5px}} th,td{{border:1px solid #ddd;padding:3px 5px;vertical-align:top}}
th{{background:#f0f0f0;text-align:left}} .th{{font-weight:600;margin:6px 0 2px}}
td.green{{background:#d9f2d9}} td.amber{{background:#fff0c2}} td.red{{background:#f9cccc}} td.open{{background:#ececec}}
.bar{{height:8px;background:#eee;border-radius:4px;margin:6px 0}} .bar i{{display:block;height:8px;background:#4caf50;border-radius:4px}}
.chip{{display:inline-block;padding:1px 7px;margin:2px;border-radius:9px;font-size:11px}} .chip.new{{background:#d9f2d9}} .chip.old{{background:#e8e8f5}} .chip.wip{{background:#fff0c2}} .chip.no{{background:#eee;color:#888}}
.miss{{color:#b36b00;font-weight:400;font-size:11px}} .kg{{background:#eef;padding:6px 10px;border-radius:6px}}
</style><h2>Homework master status — {now}</h2><p><b>{head}</b> · auto-refresh 20 s</p>{''.join(htm)}"""
    (OUT / "STATUS.md").write_text("\n".join(md))
    (OUT / "dashboard.html").write_text(page)
    return head


if __name__ == "__main__":
    kg = "--kaggle" in sys.argv
    if "--watch" in sys.argv:
        n = int(sys.argv[sys.argv.index("--watch") + 1])
        while True:
            print(time.strftime("%H:%M:%S"), build(kg), flush=True)
            time.sleep(n)
    else:
        print(build(kg))
