# Textbook Implementation Plan (Streamlit-First)

## Goal
Deliver a CGP-style online textbook that shares one canonical content source and supports:
- `full` textbook page rendering, and
- `compact` question-page right-rail rendering.

## Canonical Inputs
- `data/syllabus.md`
- `data/question_bank.md`
- `glossary/glossary.md`
- `textbook/FORMATTING_GUIDE.md`
- `textbook/PRODUCTION_STANDARD.md`

## Locked Product Direction
- Web-first experience (not print-first).
- Default one routable page per `X.Y.Z`.
- Adaptive split policy for long chapters.
- Concept callbacks across chapters (no mascot canon).
- Hybrid visual pipeline: diagram specs + generated charts + optional static assets.

## Delivery Phases

### Phase 1 - Standards and Contracts (Completed)
- Lock requirements and decisions.
- Lock directive contract including `callback`, `visual`, `quick-check`.
- Define parser node contract (`type`, `ref`, `node_id`, `title`, `meta`, `body`, `visibility`).

### Phase 2 - Textbook Authoring Baseline (Completed)
- Create canonical `textbook/textbook.md`.
- Author pilot chapters `2.1.1` and `2.1.2`.
- Include callback continuity links and visual blocks.

### Phase 3 - App Integration (Completed)
- Add textbook view inside Streamlit app.
- Add deep-link flow from question `subsection_refs` to textbook chapter.
- Add compact right-rail rendering from textbook nodes.
- Keep practice session state stable across view switches.

### Phase 4 - Automation and Quality Gates (Completed)
- Add directive/continuity/glossary/chapter lint checks.
- Add deterministic chart generation script.
- Add visual QA checks and screenshot capture script.
- Add parser/lint tests for contract behavior and fallback handling.

### Phase 5 - Scale-Out (Next)
- Expand authoring through syllabus order.
- Run lints and visual QA per chapter batch.
- Keep glossary synchronized as terms are introduced.

## Acceptance Criteria
- Every chapter is addressable by `X.Y.Z` route.
- Right rail is useful within a short scan window.
- Callback targets always resolve to valid chapters.
- Visual asset paths are deterministic and lint-clean.
- Glossary terms used in definition blocks are present in `glossary/glossary.md`.

## Risks and Mitigations
- Risk: over-styling slows throughput.
  - Mitigation: visuals only when they materially improve comprehension.
- Risk: glossary drift.
  - Mitigation: lint gate + immediate term updates.
- Risk: continuity breaks across chapters.
  - Mitigation: callback target linting and chapter-level QA.

## Immediate Next Actions
1. Continue authoring next chapters in syllabus order.
2. Run `textbook/scripts/lint_textbook.py` before each merge.
3. Generate new charts with `textbook/scripts/generate_charts.py` when adding chart specs.

