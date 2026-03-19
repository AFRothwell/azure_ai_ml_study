# Textbook Workspace

## Purpose
This folder is the canonical source for the CGP-style online Azure AI/ML textbook.

The textbook is web-first and integrated into the Streamlit app in two render modes:
- `full` textbook chapter pages
- `compact` right-rail question context

## Canonical Inputs
1. `data/syllabus.md`
2. `data/question_bank.md`
3. `glossary/glossary.md`

## Core Files
- `textbook/textbook.md` - authored textbook source.
- `textbook/FORMATTING_GUIDE.md` - directive contract.
- `textbook/PRODUCTION_STANDARD.md` - production and naming standards.
- `textbook/IMPLEMENTATION_PLAN.md` - delivery plan.
- `textbook/IMPLEMENTATION_JOURNAL.md` - progress log.
- `textbook/REQUIREMENTS_QUESTIONNAIRE.md` - locked decisions.

## Visual Pipeline
- Diagram specs: `textbook/visuals/diagram_specs/`
- Chart specs: `textbook/visuals/chart_specs/`
- Generated assets: `textbook/assets/generated/`

## Automation
- Lint directives/continuity/glossary/chapter structure:
  - `python textbook/scripts/lint_textbook.py`
- Generate charts from specs:
  - `python textbook/scripts/generate_charts.py`
- Run visual QA checks:
  - `python textbook/scripts/visual_qa_check.py`
- Capture full-page screenshot regressions (requires running app):
  - `python textbook/scripts/capture_textbook_screenshots.py --base-url http://localhost:8501 --chapters 2.1.1 2.1.2`

## Authoring Rules
- Keep chapter headings as `## X.Y.Z Title`.
- Keep terminology glossary-aligned.
- Add continuity with `callback` directives.
- Use visuals only when they improve understanding.
- Keep compact mode scannable; full mode does the heavy teaching.

