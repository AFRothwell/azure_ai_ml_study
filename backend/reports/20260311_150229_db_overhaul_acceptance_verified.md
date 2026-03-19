# DB Overhaul Acceptance Check

- generated_utc: 2026-03-08T12:22:04Z
- source_db: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/backend/question_bank.db
- generator_script: check_db_overhaul_acceptance.py
- overall_status: PARTIAL
- passed: 6/7

| Criterion | Status | Details |
|---|---|---|
| C1 - Active DB-first workflow ready (schema present) | PASS | required tables present |
| C3 - bank_runs migrated from archive manifest | PASS | bank_runs rows=11 |
| C4 - Difficulty scores persisted with rubric linkage | PASS | rubric_versions=2, question_difficulty_scores=660 |
| C5 - Reports registered in report_snapshots | PASS | report_snapshots rows=241 |
| C6 - DB exports can be generated under export/ | PASS | export files=4 |
| C2 - Legacy reconciliation has zero unresolved missing | PASS | {"missing": "1", "present_current": "0", "present_noncurrent_version": "0", "retired_origin": "0"} |
| C7 - README/checklist reflect current paths and process | FAIL | docs still contain stale process/path references |
