# Current Pipeline Architecture (DB-Only Canonical)

## Canonical storage
- SQLite DB is canonical: `backend/question_bank.db`
- CSV is optional export compatibility only.

## Orchestration
- Main sync script: `scripts/sync_question_bank_to_sqlite.py`
- Default behavior now cleans intermediate CSV artifacts.
- Markdown bank export reads from DB (`--in-db`) not CSV.

## DB-native operational scripts
- `assess_question_difficulty.py` (`--bank-db`)
- `audit_question_quality.py` (`--bank-db`)
- `report_question_bank_quality.py` (`--bank-db`)
- `check_curation_balance_regression.py` (`--bank-db`)
- `check_answer_distribution_health.py` (`--bank-db`)
- `build_calibration_rewrite_pack.py` (`--bank-db`)
- `export_question_bank_markdown.py` (`--in-db`)

## Why this matters for Deep Research 2
- Research recommendations should assume DB-native runtime and avoid introducing CSV fallback as canonical behavior.
