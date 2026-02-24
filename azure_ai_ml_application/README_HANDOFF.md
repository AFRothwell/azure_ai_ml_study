# Azure AI/ML Quiz Application Handoff

This folder contains instructions for another AI agent to build a local application for practicing the Azure AI/ML question bank.

## Objective
Build a launchable local app that lets the user:
- get a random question
- answer it interactively
- click to check answer
- view explanation/rationale
- move to next random question
- continue indefinitely

## Explicit scope decisions
- No microphone button or voice controls.
- Must include answer reveal with rationale/explanation.
- Must support existing question types in the bank.
- Must use local files only (no external API dependency required).

## Canonical data sources
1. `azure_ai_ml_question_maker/manifests/question_bank.csv` (canonical structured bank)
2. `study_materials_new/question_bank.md` (human-readable retrieval export)
3. `azure_ai_ml_question_maker/batches/*_questions.md` (option text source)
4. `azure_ai_ml_question_maker/batches/*_answer_key.csv` (raw key rows)

## Recommended build strategy
- Parse canonical bank for core metadata and answer/rationale.
- Parse source question markdown files to recover rendered options for interactive UI.
- Build an in-memory normalized question model.
- Drive UI from normalized model.

## Minimum UX requirements
1. Start screen with "Start Practice".
2. Main practice screen:
   - question id
   - subsection refs/title
   - stem
   - answer controls by question type
3. Buttons:
   - `Check Answer`
   - `Show Reason`
   - `Next Random`
4. Status panel:
   - total answered
   - correct count
   - streak (optional but recommended)
5. Never auto-show answer before user checks.

## Question type support (required)
- SingleSelect
- MultiSelect
- YesNo
- HotspotCodeCompletion
- DragDropMatching
- DragDropReorder

## Correctness rules
- Use `correct_answers` and `correct_count` from canonical bank.
- For multi-answer types, exact-match evaluation.
- For reorder/matching, evaluate full sequence/mapping.
- Show rationale from `rationale_text` when requested.

## Deliverables expected from builder agent
- runnable app code inside `azure_ai_ml_application/`
- dependency file
- launch instructions
- brief test checklist

## Acceptance criteria
- App launches locally in one command.
- Random question flow works repeatedly.
- Answer checking works for all required types.
- Rationale display works.
- No crashes when moving through mixed question types.
