# Azure AI/ML Practice + Textbook App

Local Streamlit app for integrated practice and textbook study.

## Quick Start
From workspace root:

```powershell
pip install -r frontend/requirements.txt
streamlit run frontend/app.py
```

## What it supports
- Practice mode:
  - random question loop
  - search + jump
  - `Check Answer`, `Show Reason`, `Next Random`
  - session stats
- Textbook mode:
  - chapter routing by `X.Y.Z`
  - previous/next chapter navigation
  - callback jump links
- Right-rail glossary-first relevant concepts cards
  - structured fields: definition, why it matters, exam trap, decision rule
  - clickable related concept links with in-panel focus/highlight
- Deep link from question context into textbook chapter
- Simplified feedback capture with focused categories:
  - `Incorrect Definition`
  - `Missing Definition`
  - `Unclear Definition`
  - `Issue With Question`
  - `Bug Report`
- Required question types:
  - `SingleSelect`
  - `MultiSelect`
  - `YesNo`
  - `HotspotCodeCompletion`
  - `DragDropMatching`
  - `DragDropReorder`

## Data sources
- `backend/question_bank.db` (canonical, required)
- `data/glossary/glossary.md` (preferred)
- `data/textbook/textbook.md` (textbook source)
- `data/syllabus.md` (fallback study notes)
- Legacy fallbacks remain supported if old folders exist

## App docs
- Active handoffs: `frontend/docs/handoffs/`
- Legacy build briefs/prompts: `frontend/docs/handoffs/legacy/`

## Sanity checklist
- App starts and shows `Start Study Session`
- Practice mode works across mixed question types
- Relevant Concepts panel renders glossary cards with clickable term linking
- Textbook mode loads chapters from `data/textbook/textbook.md`
- Deep-link from question context opens the matching textbook chapter
