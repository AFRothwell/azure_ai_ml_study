# SQLite Data Handover for Application Team

This handover provides everything needed to update the app to use the new SQLite data layer.

## What has already been done (data side)

A SQLite database has been created from the canonical bank and enriched with option payloads parsed from source markdown.

- Canonical CSV: `backend/question_bank.csv`
- New SQLite DB: `backend/question_bank.db`
- Current row count: 189 questions

### New data scripts added
- `backend/scripts/build_question_bank_sqlite.py`
  - Builds SQLite from canonical CSV
  - Parses source question markdown to capture:
    - main options
    - matching items
    - matching targets
    - hotspot placeholder option groups
- `backend/scripts/export_question_bank_csv_from_sqlite.py`
  - Exports canonical CSV from SQLite `questions` table

## Database schema (current)

### `questions`
Primary row per question, includes canonical fields plus payload JSON columns:
- `bank_question_id` (PK)
- `batch_id`, `question_id`, `question_type`, `selection_instruction`
- `correct_answers`, `correct_count`
- `subsection_refs`, `primary_subsection_ref`, `section_number`, `subsection_titles`
- `stem_text`, `stem_normalized`
- `rationale_text`, `rationale_links`
- `source_question_file`, `source_key_file`
- `quality_score`, `quality_rank`, `rank_strategy`
- `main_options_json`
- `matching_items_json`
- `matching_targets_json`
- `hotspot_placeholders_json`

### `question_refs`
- `bank_question_id`
- `ref`
- `ref_order`

### `question_options`
Normalized option records for all option-bearing interactions:
- `bank_question_id`
- `option_scope` (`main`, `matching_item`, `matching_target`, `hotspot`)
- `option_group` (placeholder id for hotspot, else null)
- `option_label`
- `option_text`
- `position`

## Why this matters for app migration
Previously, app logic depended on reading:
- canonical CSV
- per-batch markdown files

Now the app can read everything needed from SQLite:
- question metadata
- grading keys
- rationale
- options/matching/hotspot payloads

This removes runtime dependence on batch markdown parsing.

## Required app updates (for the app agent)

### 1) Data source switch
Update `frontend/data_loader.py` to use SQLite (`question_bank.db`) as primary source.

Recommended query baseline:
```sql
SELECT
  bank_question_id, batch_id, question_id, question_type, selection_instruction,
  correct_answers, correct_count, subsection_refs, subsection_titles,
  stem_text, rationale_text, source_question_file, source_key_file,
  main_options_json, matching_items_json, matching_targets_json, hotspot_placeholders_json
FROM questions
ORDER BY COALESCE(quality_rank, 999999), bank_question_id;
```

### 2) Payload decoding
Decode JSON payload fields to populate existing model fields:
- `option_map` from `main_options_json`
- `matching_items` from `matching_items_json`
- `matching_targets` from `matching_targets_json`
- `hotspot_placeholders` from `hotspot_placeholders_json`

### 3) Fallback behavior
If DB file is missing, optional fallback to CSV is acceptable for resilience.

### 4) No grading logic changes required
Existing grader should continue to use:
- `question_type`
- `correct_answers`
- `correct_count`

## Quick validation checklist for app team
- App launches with DB-backed loader.
- Random question flow works across all required types.
- Matching/reorder/hotspot controls render correctly from DB payloads.
- Check Answer + Show Reason work unchanged.
- No runtime reads from `batches/*_questions.md` are required.

## Relevant context from prior decisions
- Canonical output path moved to top-level:
  - `backend/question_bank.csv`
- Quality gate is now canonical-bank based (not batch-scanning by default).
- `data/question_bank.md` remains a generated export target.
- Batches may still exist as generation artifacts, but app runtime should not depend on them.

## Data maintenance commands

Rebuild DB from canonical CSV:
```powershell
C:/Users/andre/OneDrive/Work/azure_ai_ml_study/.venv/Scripts/python.exe backend/scripts/build_question_bank_sqlite.py --workspace-root . --in-csv backend/question_bank.csv --out-db backend/question_bank.db
```

Export CSV from DB:
```powershell
C:/Users/andre/OneDrive/Work/azure_ai_ml_study/.venv/Scripts/python.exe backend/scripts/export_question_bank_csv_from_sqlite.py --workspace-root . --in-db backend/question_bank.db --out-csv backend/question_bank.csv
```

Export markdown retrieval bank:
```powershell
C:/Users/andre/OneDrive/Work/azure_ai_ml_study/.venv/Scripts/python.exe backend/scripts/export_question_bank_markdown.py --workspace-root . --in-csv backend/question_bank.csv --out-md data/question_bank.md
```

## Open note
I intentionally did not modify UI/application behavior here beyond data prep and handover. This keeps app-side implementation ownership with the separate application agent as requested.
