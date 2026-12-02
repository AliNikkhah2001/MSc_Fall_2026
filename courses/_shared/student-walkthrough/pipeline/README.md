# Deep-teaching agent pipeline

Three roles. Run them in order for one module at a time (or a small batch).
Do not mark a module done without a `verdict.json` of `pass`.

## Layout

```
pipeline/<course>/<module-id>/
  research.json     # outputs of research agent
  draft-notes.md    # optional writer scratch
  verdict.json      # outputs of verdict agent
```

Courses: `DGM_25855`, `SPML_40816`, `MLT_40718`, `MLSE_40925`.

## research.json schema

```json
{
  "module": "05-kl",
  "course": "DGM_25855",
  "core_idea": "KL divergence",
  "hop1": ["expectation", "log-density", "support"],
  "hop2": ["integral-as-expectation", "absolute-continuity", "Jensen-for-log"],
  "sources": [
    {
      "title": "...",
      "url_or_path": "...",
      "kind": "proof|textbook|video|article|course-pdf|code",
      "why_useful": "...",
      "quotes_or_outline": "..."
    }
  ],
  "hard_problems_found": [],
  "media_found": [],
  "gaps": ["what still needs searching"]
}
```

`hard_problems_found` stays empty unless a real contest/exam problem URL/citation
exists. Never fabricate.

## verdict.json schema

```json
{
  "module": "05-kl",
  "status": "needs_exploration",
  "checklist": {
    "min_slides_or_words": false,
    "two_hop": false,
    "micro_quiz": false,
    "numerical_example": false,
    "diagram_or_media": false,
    "code_or_playground": false,
    "history_applications": false,
    "proof_sourced": false,
    "no_unexplained_terms": false,
    "walkthrough_voice": false
  },
  "unexplained_terms": [],
  "missing_hops": [],
  "actions": ["search for …", "add quiz …", "expand slide …"]
}
```

`status` ∈ `pass` | `needs_exploration` | `needs_rewrite`.

## Agent prompts (short)

**Research:** Given module id + current deck JSON + lecture PDFs, build the
two-hop graph and fill `research.json` with real sources (web + local). Prefer
StatProofBook, course PDFs, primary papers, high-quality videos.

**Writer:** Read `research.json` + deep-teaching bar. Expand the module JSON /
HW HTML. Add quiz, playground, diagrams, hop-1/2 clusters. Cite sources. Keep
Master’s walkthrough voice.

**Verdict:** Score against DEEP_TEACHING.md §2–§4. Be strict. If anything fails,
set non-pass and list concrete actions. Never pass on intent.

## Automation helpers

- `audit_module.py` — length + quiz + term heuristics (not a full pass)
- `init_module.sh` — create scratchpad dirs
