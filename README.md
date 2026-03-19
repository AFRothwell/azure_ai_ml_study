# Azure AI/ML Study Workspace

This workspace is organized by purpose so app, data, tooling, and archived artifacts stay separate.

## Folder layout
- `frontend/`: Streamlit practice app (UI, grading, loader, feedback).
- `backend/`: question-bank pipeline (DB, scripts, reports, calibration/governance tooling).
- `data/`: study content and references:
  - `data/syllabus.md`
  - `data/question_type_style_guide.md`
  - `data/glossary/`
  - `data/textbook/` (in progress)
- `tools/`: fetchers/scrapers and source acquisition utilities:
  - `tools/azure_ai_ml_lab_fetcher/`
  - `tools/azure_ai_ml_question_fetcher/`
- `archive/`: legacy materials and historical snapshots.

## Quick start
From workspace root:

```powershell
pip install -r frontend/requirements.txt
streamlit run frontend/app.py
```

## Notes
- Active question bank DB is `backend/question_bank.db`.
- Frontend loader includes legacy path fallbacks to avoid breakage during migration.
- If you move major folders again, update path defaults in:
  - `frontend/data_loader.py`
  - `frontend/feedback.py`
  - `backend/scripts/*` defaults and runbooks.
