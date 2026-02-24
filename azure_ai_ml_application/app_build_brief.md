# App Build Brief (Concise)

## User story
As a learner, I want a local practice app where I can repeatedly answer random Azure AI/ML questions, check my answers, and view rationale immediately.

## Core interactions
- Start session
- See random question
- Select/compose answer
- Check answer
- Show reason
- Next random

## Non-functional
- Fast startup
- Robust parsing for mixed question types
- Deterministic grading
- No network dependency

## Data contract notes
- Canonical correctness/rationale: `question_bank.csv`
- Option rendering source: original batch markdown question files
- Key identity: `bank_question_id` and (`source_question_file`, `question_id`)

## Suggested module layout
- `app.py` (UI)
- `data_loader.py` (CSV + markdown parsing)
- `models.py` (question schema)
- `grader.py` (evaluation rules)
- `utils.py` (helpers)

## Launch expectation
- `streamlit run azure_ai_ml_application/app.py`
