# Prompt for Other Agent (Azure AI/ML Application Build)

You are building a local quiz application in this workspace.

## Build location
- `azure_ai_ml_application/`

## Data sources (must use)
- `azure_ai_ml_question_maker/manifests/question_bank.csv` (canonical)
- `azure_ai_ml_question_maker/batches/*_questions.md` (option text)
- `study_materials_new/question_bank.md` (reference only)

## Product requirements
Build an app that allows the user to:
1. Start practice session.
2. Get one random question at a time.
3. Submit answer.
4. Click `Check Answer` and see correct/incorrect.
5. Click `Show Reason` to see rationale/explanation.
6. Click `Next Random` to continue.

No microphone/voice feature.

## Required question-type support
- SingleSelect
- MultiSelect
- YesNo
- HotspotCodeCompletion
- DragDropMatching
- DragDropReorder

## UI requirements
- Clear question panel with:
  - bank question id
  - sub-subsection refs/title
  - stem
- Type-specific answer controls.
- Buttons: `Check Answer`, `Show Reason`, `Next Random`.
- Session stats panel (answered/correct).

## Data/evaluation rules
- Parse and normalize question/option structures from markdown + canonical csv.
- Use `correct_answers` and `correct_count` for grading.
- Exact-match grading for multi-answer, matching, and reorder types.
- Do not reveal answer until user clicks `Check Answer`.

## Implementation constraints
- Keep implementation local and self-contained.
- Prefer simple maintainable stack.
- Include setup + run instructions in app README.
- Add a small parser module and keep UI module separate.

## Recommended stack
- Python + Streamlit (preferred for speed of delivery)

## Required deliverables
1. app source code in `azure_ai_ml_application/`
2. `requirements.txt`
3. `README.md` with launch steps
4. basic sanity checks documented

## Done criteria
- Launch command works.
- Random question loop works.
- Checking answers works for all required types.
- Rationale display works.
- No hard dependency on online services.
