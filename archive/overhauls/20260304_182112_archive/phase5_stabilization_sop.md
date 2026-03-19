# Phase 5 Stabilization SOP (Calibration and Closure)

## Purpose
Define the repeatable operating procedure to close Phase 5 of the overhaul with measurable evidence.

## Trigger
Run this SOP after each new-question generation/rewrite mini-round.

## Required inputs
- `backend/manifests/reports/question_bank_rewrite_priority.csv`
- `backend/manifests/lab_snippet_catalog.json`
- `backend/manifests/reports/question_difficulty_trends.csv`
- Canonical bank files under `backend/batches/`

## Mandatory run sequence
1. Validate new/edited batch files:
   - `python backend/scripts/validate_batch.py --questions <questions.md> --key <answer_key.csv>`
2. Rebuild and curate canonical bank:
   - `python backend/scripts/build_question_bank.py --workspace-root .`
   - `python backend/scripts/curate_question_bank.py --workspace-root . --difficulty-audit-csv backend/manifests/reports/question_difficulty_audit.csv --rewrite-priority-csv backend/manifests/reports/question_bank_rewrite_priority.csv`
3. Recompute difficulty and telemetry:
   - `python backend/scripts/assess_question_difficulty.py --workspace-root . --bank-db backend/question_bank.db --rubric-yaml backend/config/difficulty_rubric.yaml --out-csv backend/manifests/reports/question_difficulty_audit.csv --out-summary-md backend/manifests/reports/question_difficulty_summary.md`
   - `python backend/scripts/report_question_bank_quality.py --workspace-root . --bank-db backend/question_bank.db --difficulty-audit-csv backend/manifests/reports/question_difficulty_audit.csv --duplicates-exact-csv backend/manifests/reports/question_bank_duplicates_exact.csv --duplicates-smart-csv backend/manifests/reports/question_bank_duplicates_smart.csv --out-dashboard-md backend/manifests/reports/question_quality_dashboard.md --out-trends-csv backend/manifests/reports/question_difficulty_trends.csv`
4. Rebuild calibration queue and history:
   - `python backend/scripts/run_calibration_round.py --workspace-root . --rewrite-priority-csv backend/manifests/reports/question_bank_rewrite_priority.csv --lab-snippet-catalog-json backend/manifests/lab_snippet_catalog.json --trends-csv backend/manifests/reports/question_difficulty_trends.csv --out-queue-csv backend/manifests/reports/question_calibration_queue.csv --out-summary-md backend/manifests/reports/question_calibration_round.md`
   - `python backend/scripts/build_calibration_rewrite_pack.py --workspace-root . --queue-csv backend/manifests/reports/question_calibration_queue.csv --bank-db backend/question_bank.db --top-n 10 --out-md backend/manifests/reports/question_calibration_rewrite_pack.md`
   - `python backend/scripts/update_calibration_history.py --workspace-root . --queue-csv backend/manifests/reports/question_calibration_queue.csv --trends-csv backend/manifests/reports/question_difficulty_trends.csv --history-csv backend/manifests/reports/question_calibration_history.csv --round-notes "<session notes>"`
5. Sync downstream canonical artifacts:
   - `python backend/scripts/export_question_bank_markdown.py --workspace-root . --in-db backend/question_bank.db --out-md data/question_bank.md`
   - `python backend/scripts/sync_question_bank_to_sqlite.py --workspace-root .`

## Closure criteria for Phase 5
Phase 5 can be marked complete only when all are true:
1. Two consecutive sessions include net-new hard-target generation and show non-negative pass-rate delta.
2. At least one of those sessions shows a material pass-rate increase (>= +1.0 percentage point).
3. `question_calibration_history.csv` includes explicit round notes and no missing metrics columns.
4. Validator passes for all batches modified in the closure window.
5. Journal entry records metrics delta, queue movement, and closeout decision.

## Session logging requirements
Each session entry in `IMPLEMENTATION_JOURNAL.md` must include:
- Scope executed (new generation vs rewrite scope)
- Files added/modified
- Commands run
- Before/after metrics (pass rate, mean score, short-stem rate)
- Calibration queue delta (high/medium/low counts)
- Explicit next steps or closure statement
