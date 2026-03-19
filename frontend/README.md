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
  - term + definition only
  - clickable in-definition concept links with in-panel jump/highlight
- Deep link from question context into textbook chapter
- Simplified feedback capture with focused categories:
  - `Incorrect / Unclear Definition`
  - `Missing Definition`
  - `Issue With Question`
  - `Bug Report`
  - optional voice transcription append flow in feedback dialog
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

## Voice transcription setup
- Install `frontend/requirements.txt` to get local Whisper support (`faster-whisper`).
- Use the feedback dialog mic recorder and stop recording; transcription auto-runs and appends to feedback text.
- During transcription, the dialog shows chunk progress, elapsed time, and estimated remaining time.
- Long recordings are automatically chunked (10-minute chunks) and appended to the feedback text area.
- Optional provider switching:
  - default: `local_whisper`
  - optional: set `TRANSCRIPTION_PROVIDER=openai_api` to use OpenAI API
  - reserved for future wiring: `TRANSCRIPTION_PROVIDER=azure_openai`

## App docs
- Active handoffs: `frontend/docs/handoffs/`
- Legacy build briefs/prompts: `frontend/docs/handoffs/legacy/`

## Sanity checklist
- App starts and shows `Start Study Session`
- Practice mode works across mixed question types
- Relevant Concepts panel renders glossary cards with clickable term linking
- Textbook mode loads chapters from `data/textbook/textbook.md`
- Deep-link from question context opens the matching textbook chapter
