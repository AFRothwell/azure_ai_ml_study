# Textbook Integration Handoff (Application Agent)

## Context
You are extending the existing Streamlit practice app to support textbook-style study content.

This handoff is self-contained and should be used even if prior chat history is unavailable.

## Source of Truth (Read First)
1. `textbook/README.md`
2. `textbook/FORMATTING_GUIDE.md`
3. Existing app code in `frontend/app.py`

## Current App Baseline (Already Exists)
- Working random-practice flow in Streamlit.
- Right-side study context panel (relevant notes + glossary).
- Stable question state in `st.session_state` (`current_id`, search state, stats, check/reason state).

## Product Direction
Build textbook support in two render surfaces from one content source:

1. **Full textbook page** (deep study page)
2. **Compact relevant-notes panel** (right rail on question page)

Both must render from `textbook/textbook.md` directives.

## Non-Negotiable Constraints
- Do not break current random-practice behavior.
- Do not reset question state when switching between practice and textbook views.
- Keep implementation incremental (MVP first).
- Avoid adding decorative components unless the content uses them.
- Keep style semantic and theme-driven; no hard-coded colors in content.

## Required Implementation Plan

### Phase 1 — Navigation + State Safety (MVP)
- Add view switching between `practice` and `textbook`.
- Keep all existing session keys intact when switching views.
- Add return path from textbook view back to the exact current question state.

### Phase 2 — Textbook Loader + Parser (MVP)
- Load `textbook/textbook.md`.
- Parse directive blocks from `textbook/FORMATTING_GUIDE.md` contract.
- Normalize to render nodes: `type`, `title?`, `meta?`, `body`, `ref`.

### Phase 3 — Dual Renderer (MVP)
- Implement `full` renderer for textbook page.
- Implement `compact` renderer for right rail.
- Filter compact nodes by active question `subsection_refs`.

### Phase 4 — Styling Layer (MVP)
- Apply a light CSS/theme mapping by directive type.
- Use Streamlit-native containers/callouts first.
- Keep visual hierarchy clear but restrained.

## Directive Coverage (MVP)
Support these first:
- `overview`
- `goals`
- `definition`
- `mental-model`
- `example`
- `decision-rule`
- `warning`
- `exam-tip`
- `bridge`

If a directive is unknown, render a safe fallback block (do not crash).

## Compact-Mode Rules (MVP)
- Show concise summaries in right rail.
- Always keep `exam-tip`, `decision-rule`, and `warning` visible.
- Truncate long examples to key takeaway.
- Keep right rail scannable (no oversized visuals).

## Data and Dependency Notes
- Existing `data_loader.py` currently points revision/glossary paths to `revision_guide/...`.
- Textbook integration should read from `textbook/textbook.md` and continue glossary from `glossary/glossary.md`.
- If you update loaders, keep backward compatibility where practical.

## Acceptance Criteria
1. User can switch between Practice and Textbook page without losing question/session state.
2. Textbook page renders directive content in full mode.
3. Right rail shows compact relevant notes from the same source for current refs.
4. App remains stable across mixed question types.
5. Styling is semantic and maintainable (content unchanged, render controls appearance).

## What Not to Do Yet
- Do not over-design rare directive types before core flow works.
- Do not implement heavy graphics pipeline first.
- Do not duplicate content into separate files for full vs compact views.

## Immediate Build Order
1. Navigation key + safe state switching.
2. Minimal parser with 3-4 directive types.
3. Full page render.
4. Compact right-rail filter/render.
5. Expand directive set and styling.
