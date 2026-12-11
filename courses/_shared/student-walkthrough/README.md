# Student walkthrough format


## Student identity (canonical)

- **Name:** Ali Nikkhah
- **Student ID:** 405207341
- **GitHub / Kaggle:** alinikkhah2001

Use these values in every notebook `STUDENT_NAME` / `STUDENT_ID` cell, DGM header, results.html, and submission metadata. Do not invent placeholder IDs.


Canonical writing and packaging standard for **homework theory solutions** and
**interactive teaching slides** across DGM, SPML, MLT, and MLSE.

Audience: a Master’s student who is a little behind — patient explanations,
no skipped algebra, no intimidation by theorem names.

---

## 1. Voice

- First person plural or plain explanatory (“So what is this asking…”, “Let me try n=2…”).
- Short paragraphs. Prefer clarity over cleverness.
- Italic *why* for intuition that is not already on the equation line.
- Realistic homework energy: check a special case, notice a trap, then generalize.

Avoid: “Clearly,” “It is trivial that,” wall-of-symbols with no narration,
or “By Lemma 3.2” / “By Theorem …” **unless the full proof or a complete local
derivation is written in that same section.** Prefer starting from definitions
so someone a bit behind never hits a black box. See `STYLE_EXAMPLES.md`.

---

## 2. Block sequence (every HW part / every teaching subsection)

### 2.1 Ask / orient
Restate the goal in plain language. List given objects and the target.

### 2.2 Warm-up / simple case
Plug in tiny dimensions or numbers. If the claim is an identity, verify on a
Bernoulli, isotropic Gaussian, 2×2 matrix, ε=0, etc.

### 2.3 Steps with justification
Derive in order. After each non-obvious transition, say *why* that move is legal
(definition, algebra, inequality direction, support condition…).

### 2.4 Corner cases & what-ifs
Support mismatch, discrete vs continuous, ε→0, ties, empty set, non-differentiable
points, batch size 1, targeted vs untargeted, bits vs nats, …

### 2.5 Practice (teaching) or putting-it-together (HW)
- Teaching: one short practice prompt the reader can try; optional sketched solution in a collapsed/secondary box.
- Homework: a clearly marked **final answer** box *after* the walkthrough.

### 2.6 Further (recommended)
Deeper proof, related lecture page, link to homework sample, “if you want more
see guide §…”.

---

## 3. Homework HTML / LaTeX mapping

### HTML (`student-theory.css`)

```html
<details class="qa">
  <summary>…</summary>
  <div class="qa-body">
    <div class="think">…orient…</div>
    <div class="example">…warm-up…</div>
    <div class="step">…derivation… <em>why:</em> …</div>
    <div class="corner">…what-if…</div>
    <div class="final">…boxed answer…</div>
    <div class="indent"><em>Further:</em> …</div>
  </div>
</details>
```

### LaTeX

Use the shared colored environments if present (`thinkbox`, `examplebox`,
`cornerbox`, `stepbox`, `finalbox`), or indented italic *why* paragraphs.
Compile with `tectonic` when system TeX is unavailable.

### Deliverables checklist

- [ ] `solutions-walkthrough.md` (or course-equivalent)
- [ ] `*-theory-qa.tex` + PDF
- [ ] `theory-solutions.html` (collapsible)
- [ ] Homework / course index: **Detailed walkthrough** → HTML + PDF
- [ ] Terse archive kept separately if useful (`solutions.md`)

---

## 4. Interactive slide mapping

Keep platform schemas:

| Course | Files | Notes |
|--------|-------|-------|
| DGM | `study/slides/decks/*.json` + `catalog.json` | `html`, `sources`, boxes `def|result|intuition|practice|watch|prereq` |
| SPML | `teach/content/modules/*.json` + `manifest.json` | teach.js platform |
| MLT | `platform/content/modules/*.json` + `manifest.json` | refs catalog |
| MLSE | `slides/interactive/` | create real decks if stubbed; mirror DGM shell |

**Expansion rule:** for each existing thin slide cluster, add slides (or rich
sections) so the block sequence in §2 appears. Prefer **more slides** over one
overloaded slide. Update slide counts in the catalog/manifest.

### Suggested slide titles inside a topic

1. What are we trying to understand?
2. Warm-up with a tiny example
3. Main derivation (may span 2–3 slides)
4. Why / how this formula showed up
5. Corner cases & what-ifs
6. Practice check
7. Sample from homework / lecture (if found)
8. Further study / next module bridge

---

## 5. Templates

### 5.1 Homework subpart (markdown sketch)

```markdown
### Problem X.Y

**What is this asking?** …
*I need to relate A to B under assumption C.*

**Warm-up.** Take … Then …

**Steps.**
1. … *Why:* …
2. … *Why:* …

**Corner / what-if.** If … then … breaks because …

**Final.** …
```

### 5.2 Teaching slide HTML fragment (DGM-style)

```html
<aside class="box prereq"><p class="box-title">What is this asking?</p><p>…</p></aside>
<aside class="box practice"><p class="box-title">Warm-up</p><p>…</p></aside>
<p>Main line: \[ \ldots \]</p>
<aside class="box intuition"><p class="box-title">Why this step</p><p><em>…</em></p></aside>
<aside class="box watch"><p class="box-title">What if…</p><p>…</p></aside>
<aside class="box result"><p class="box-title">Takeaway</p><p>…</p></aside>
```

---

## 6. Sourcing homework samples

When expanding teaching materials, search the same course for:

- `**/theory/**/*.md`, `**/solutions*.md`, walkthrough HTML
- homework PDFs / `*-Theoretical.txt`
- lecture slide PDFs under `lectures/` or `slides/`

Quote or paraphrase a **short** sample question; link to the full walkthrough
rather than pasting an entire solution into a slide.

---

## 7. Local preview

```bash
python3 -m http.server 8020 --directory /home/ali/Documents/university/courses
```

Then open course `study/slides/`, `teach/`, `platform/`, or
`slides/interactive/` over HTTP (KaTeX/JSON fetch needs a server).
