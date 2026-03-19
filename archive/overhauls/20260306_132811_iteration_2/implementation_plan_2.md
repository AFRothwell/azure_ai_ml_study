# Implementation Plan 2 (Deep-Research-2 Aligned, DB-Native)

Status: Active execution.

Source of truth for strategy:
- `research_exports/20260304_102752_research_export_2/deep-research-report-2.md`

## 1) Executive objective (aligned to Report 2 §1)

Raise real cognitive difficulty (reasoning, trade-offs, multi-step logic), not just formatting compliance, while keeping strict syllabus scope and DB-native canonical workflow.

## 2) Causal decomposition execution (aligned to Report 2 §2)

We run two hypothesis tracks every cycle:

1. Generation-defect track:
   - Improve prompt + rewrite guidance and test whether score distribution shifts upward.
2. Scoring-calibration track:
   - Verify scoring inputs and type behavior to avoid false fails.

Required rule:
- No acceptance-semantic lowering. If metrics are low, we fix generation/scoring, not the bar.

## 3) Difficulty taxonomy operationalization (aligned to Report 2 §3)

Target level behavior:
- Hard-target items should operate at L4/L5 characteristics:
  - >=2 independent constraints,
  - realistic scenario/code context,
  - plausible same-family distractors,
  - no trivial elimination.

## 4) Section and type hardening focus (aligned to Report 2 §4-§5)

Priority types (current debt):
- `DragDropMatching`
- `DragDropReorder`
- `YesNo`
- `HotspotCodeCompletion`

Hardening rules:
1. `DragDropReorder`: 5-7 dependency-linked steps; avoid obvious chronology.
2. `DragDropMatching`: >=5x5 mappings with semantically close targets.
3. `YesNo`: compound/trade-off statements, never pure definitions.
4. `HotspotCodeCompletion`: multi-line practical code context; confusable options.

## 5) Scoring/rubric calibration controls (aligned to Report 2 §6-§7)

1. Preserve per-type threshold enforcement.
2. Validate parser/input integrity each run.
3. Track anti-pattern classes by type and close highest-volume classes first.

## 6) Intelligent rewrite loop (DB-native)

This replaces blind reruns.

Step A - Target extraction:
1. Build queue (`run_calibration_round.py`).
2. Build DB rewrite worklist (`build_db_rewrite_worklist.py`).
3. Build targeted rewrite prompts from worklist (`build_deep_research_rewrite_prompts.py`).

Step B - Rewrite execution:
1. Edit normalized rows in `rewrite_worklist_items` (CSV is compatibility mirror only).
2. Dry-run apply (`apply_db_rewrite_worklist.py --input-source normalized`).
3. Apply with version tracking (`--apply --input-source normalized`).

Step C - Verification:
1. Re-run difficulty audit.
2. Re-run quality telemetry.
3. Re-run calibration queue.
4. Log per-type deltas in journal.

## 7) Commands (operator-ready)

1. Queue and worklist:
   - `python backend/scripts/migrate_db_overhaul_v2_rewrite_worklist.py --workspace-root .`
   - `python backend/scripts/run_calibration_round.py --workspace-root .`
   - `python backend/scripts/build_db_rewrite_worklist.py --workspace-root . --queue-csv backend/reports/question_calibration_queue.csv --bank-db backend/question_bank.db --top-n 10 --out-csv backend/reports/db_rewrite_worklist.csv --out-md backend/reports/db_rewrite_worklist.md`
   - `python backend/scripts/build_deep_research_rewrite_prompts.py --workspace-root . --input-source normalized --out-md backend/reports/db_rewrite_prompts.md`

2. Apply rewrites:
   - `python backend/scripts/apply_db_rewrite_worklist.py --workspace-root . --bank-db backend/question_bank.db --input-source normalized`
   - `python backend/scripts/apply_db_rewrite_worklist.py --workspace-root . --bank-db backend/question_bank.db --input-source normalized --apply`

3. Re-gate:
   - `python backend/scripts/assess_question_difficulty.py --workspace-root . --bank-db backend/question_bank.db`
   - `python backend/scripts/report_question_bank_quality.py --workspace-root . --bank-db backend/question_bank.db`
   - `python backend/scripts/run_calibration_round.py --workspace-root .`

## 8) Acceptance for this iteration

Iteration remains in progress until:
1. Per-type movement is demonstrated in weak types (not only aggregate score).
2. Anti-pattern/warning pressure drops materially and sustainably.
3. Evidence is captured in generated reports + `implementation_journal_2.md`.

## 9) Current execution status (2026-03-05)

Latest measured snapshot (post `iteration2_round15_ddr_antipattern`):
- pass rate currently `35.0%` (`77/220`)
- mean difficulty score currently `19.07`
- calibration pass-rate delta: `+1.364%` vs prior round
- anti-pattern counts: `(none)=0`
- warning counts: `THROWAWAY_DISTRACTOR=123`, `SHORT_STEM=97`, `LOW_PARALLELISM=24`
- report persistence mode: `db-only` default in core scoring/telemetry scripts
- report persistence mode: `db-only` default in rewrite/report builders (`build_db_rewrite_worklist.py`, `build_deep_research_rewrite_prompts.py`, `build_calibration_rewrite_pack.py`)
- report persistence mode: `db-only` default in acceptance/balance/export scripts (`check_db_overhaul_acceptance.py`, `check_curation_balance_regression.py`, `export_question_bank_query.py`, `export_question_bank_markdown.py`, `export_question_bank_csv_from_sqlite.py`)
- report persistence mode: `db-only` default in remaining report scripts (`update_calibration_history.py`, `audit_question_quality.py`, `reconcile_db_vs_legacy_batches.py`)
- report input/output DB fallback closure completed in residual scripts (`apply_db_rewrite_worklist.py`, `curate_question_bank.py`)
- normalized rewrite worklist migration applied (`db_overhaul_v2_rewrite_worklist`) with canonical tables: `rewrite_worklists`, `rewrite_worklist_items`
- rewrite scripts now support normalized-first input (`--input-source normalized|auto|csv`) with latest worklist auto-selection
- SQLite runtime hardening applied across active DB-only scripts (`foreign_keys=ON`, `busy_timeout=5000`, `journal_mode=WAL` via `connect_db(...)` helpers)
- report filesystem state: `backend/reports/` contains no `.csv`/`.md` artifacts (DB is source of truth)

Recent strict rounds (no rubric/scoring changes):
1. `iteration2_round8_near_pass_conversion`
   - 14-row near-pass apply
   - pass rate `14.1%` -> `20.5%` (`+6.364pp`)
2. `iteration2_round9_warning_focus_conversion`
   - 15-row warning-focused apply
   - pass rate `20.5%` -> `25.5%` (`+5.000pp`)
3. `iteration2_round10_dragdrop_shortstem`
   - 10-row dragdrop-first + `SHORT_STEM` cohort apply
   - pass rate `25.5%` -> `27.3%` (`+1.818pp`)
4. `iteration2_round11_ddm_throwaway`
   - 12-row dragdropmatching-first + `THROWAWAY_DISTRACTOR` cohort apply
   - pass rate `27.3%` -> `30.5%` (`+3.182pp`)
5. `iteration2_round12_yesno_throwaway`
   - 12-row yesno-first + `THROWAWAY_DISTRACTOR` near-pass cohort apply
   - pass rate `30.5%` -> `31.4%` (`+0.909pp`)
6. `iteration2_round13_ss_ms_dragdrop`
   - 12-row single/multi near-pass + mandatory dragdrop representation apply
   - pass rate `31.4%` -> `32.7%` (`+1.363pp`)
7. `iteration2_round14_throwaway_rollback`
   - 12-row throwaway-rollback + mandatory dragdrop representation apply
   - pass rate `32.7%` -> `33.6%` (`+0.909pp`)
8. `iteration2_round15_ddr_antipattern`
   - 12-row dragdropreorder-first + anti-pattern stabilization apply
   - pass rate `33.6%` -> `35.0%` (`+1.364pp`)

Current per-type pass rates:
1. `SingleSelect`: `41.7%`
2. `MultiSelect`: `36.6%`
3. `HotspotCodeCompletion`: `46.2%`
4. `YesNo`: `14.3%`
5. `DragDropReorder`: `18.2%`
6. `DragDropMatching`: `19.0%`

Next targeted focus (highest remaining debt):
1. `YesNo`
2. `DragDropMatching`
3. Throwaway warning rollback (`THROWAWAY_DISTRACTOR`) while preserving drag-drop floor coverage and anti-pattern zero state

Execution rule for upcoming rounds:
- each round must include at least two rows from both `DragDropMatching` and `DragDropReorder`,
- each round must explicitly target one warning class cohort,
- each round must produce per-type and warning-class deltas in `implementation_journal_2.md`.
