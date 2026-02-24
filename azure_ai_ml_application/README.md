# Azure AI/ML Practice App

Local Streamlit app for random Azure AI/ML practice questions with deterministic grading and rationale reveal.

## What it supports
- Random question loop
- Unified search across question text, mapped notes, and mapped glossary
- `Check Answer`, `Show Reason`, `Next Random`
- Session stats: answered, correct, streak, accuracy
- Per-question study context panel with:
  - relevant revision guide sections (by subsection refs)
  - relevant glossary terms (by subsection refs)
- Local-only data loading from:
  - `azure_ai_ml_question_maker/manifests/question_bank.csv`
  - `azure_ai_ml_question_maker/batches/*_questions.md`
  - `revision_guide/revision_guide.md`
  - `revision_guide/glossary.md`
- Required question types:
  - `SingleSelect`
  - `MultiSelect`
  - `YesNo`
  - `HotspotCodeCompletion`
  - `DragDropMatching`
  - `DragDropReorder`

## Setup
From workspace root:

```powershell
pip install -r azure_ai_ml_application/requirements.txt
```

## Run
From workspace root:

```powershell
streamlit run azure_ai_ml_application/app.py
```

## Sanity checklist
- App starts and shows `Start Practice`
- Random questions rotate with `Next Random`
- `Check Answer` evaluates each required question type
- `Show Reason` reveals `rationale_text` on demand
- Stats update only once per unique question checked
