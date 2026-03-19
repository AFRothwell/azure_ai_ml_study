# Textbook Implementation Journal

## 2026-03-08

### Objectives
- Lock textbook product decisions.
- Establish a production standard for directive-driven authoring.
- Build pilot textbook chapters and app integration baseline.

### Completed
- Finalized requirements in `textbook/REQUIREMENTS_QUESTIONNAIRE.md`.
- Updated plan and formatting contract:
  - `textbook/IMPLEMENTATION_PLAN.md`
  - `textbook/FORMATTING_GUIDE.md`
- Added production standard:
  - `textbook/PRODUCTION_STANDARD.md`
- Added canonical textbook source:
  - `textbook/textbook.md`
- Added visual sources and generated asset pipeline:
  - `textbook/visuals/diagram_specs/`
  - `textbook/visuals/chart_specs/`
  - `textbook/assets/generated/`
  - `textbook/scripts/generate_charts.py`
- Added lint automation:
  - `textbook/scripts/lint_textbook.py`
- Added contract tests:
  - `textbook/tests/test_textbook_contract.py`
- Integrated textbook into app with:
  - dedicated textbook view,
  - compact right-rail rendering from textbook nodes,
  - deep-link flow from question refs.

### Locked Decisions
- Platform: Streamlit-first integrated app.
- Continuity: concept callbacks only.
- Page policy: adaptive chapter splitting when needed.
- Compact defaults: always show `exam-tip`, `decision-rule`, `warning`.
- Visual strategy: hybrid diagram specs + generated charts + optional static assets.

### Next Actions
- Author the next chapter batch in syllabus order.
- Run lint + chart generation as part of each chapter update.
- Keep glossary synchronized during authoring, not as a deferred batch.
