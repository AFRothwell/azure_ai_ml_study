# Canonical Bank Difficulty Profile (from `question_bank.csv`)

## Snapshot metrics
- Total rows: 189
- Q19 rows across batches: 10
- Stems under 120 characters: 119
- Stems with multi-constraint signal (`and` / `plus` / `while`): 55

## Question type counts
- SingleSelect: 89
- MultiSelect: 29
- DragDropReorder: 20
- HotspotCodeCompletion: 20
- DragDropMatching: 17
- YesNo: 14

## Top instruction counts
- `Select one answer.`: 103
- `Drag and drop all options into the correct order.`: 20
- `Select the correct option for each placeholder.`: 20
- `Match each concept with its description.`: 17
- `Select all that apply.`: 16
- `Select two answers.`: 13

## Interpretation
- The bank is still SingleSelect-heavy.
- A high number of short stems increases risk of low reasoning depth.
- Repeated cross-batch IDs (e.g., Q19 variants) indicate recurring templates that can become predictable.

## Why this file is included
This gives an external AI a quick empirical signal of where current question difficulty can degrade, without uploading full CSV or DB artifacts.
