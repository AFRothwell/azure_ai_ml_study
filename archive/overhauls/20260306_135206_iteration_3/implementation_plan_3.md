# Implementation Plan 3 (Integrity-First Hardness Closure)

Status: Active execution.

Source of truth references:
- `research_exports/20260304_102752_research_export_2/deep-research-report-2.md`
- `research_exports/20260304_102752_research_export_2/independent_review.md`
- `overhauls/20260306_132811_iteration_2/implementation_journal_2.md` (latest baseline and integrity instrumentation)

## 1) Iteration objective

Deliver true hardness closure without score inflation.

Primary objective:
- maximize **integrity-adjusted pass rate** (warning-aware) while preserving strict rubric semantics.

Secondary objective:
- keep raw pass telemetry visible, but never treat raw-only gains as completion evidence.

## 2) Baseline at Iteration 3 start (from latest validated state)

- total questions: `220`
- raw pass: `169/220` (`76.818%`)
- integrity-adjusted pass: `96/220` (`43.636%`)
- raw minus integrity gap: `33.182pp`
- passed rows still carrying `THROWAWAY_DISTRACTOR`: `73`

## 3) Non-negotiable guardrails

1. No rubric softening:
   - no threshold reductions,
   - no per-type minimum reductions,
   - no anti-pattern hard-fail removals,
   - no dimension cap increases.
2. No closure by raw pass alone.
3. Every round must report both raw and integrity tracks.
4. Any increase in raw-minus-integrity gap is treated as drift risk.

## 4) Pass semantics for this iteration

A question is considered **iteration-acceptable hard** only when:
1. it passes rubric gate (`score >= required` and no hard-fail anti-pattern), and
2. it does **not** pass with unresolved `THROWAWAY_DISTRACTOR` warning.

Operationally:
- Keep raw pass as diagnostic.
- Use integrity-adjusted pass for acceptance and progression decisions.

## 5) Lever health spec (iteration-level)

Track these KPIs each round:
1. `raw_pass_rate`
2. `integrity_pass_rate`
3. `drift_gap_pp = raw_pass_rate - integrity_pass_rate`
4. `passed_with_td_warning_count`
5. warning retirement by code (`THROWAWAY_DISTRACTOR`, `SHORT_STEM`, `LOW_PARALLELISM`)
6. per-type integrity pass rates
7. per-round lever effectiveness:
   - `effectiveness = delta(integrity_pass_rate_pp) / edited_rows`

Signal bands:
- Green: drift gap shrinking and integrity improving.
- Amber: integrity flat, drift gap unchanged.
- Red: raw rises while integrity stalls or drops.

## 6) Priority policy for rewrite rounds

Round selection priority (highest to lowest):
1. pass rows with `THROWAWAY_DISTRACTOR` warning (convert shallow pass to true pass),
2. fail rows with `THROWAWAY_DISTRACTOR` warning near threshold,
3. type debt with integrity floor below target (especially `YesNo`, `DragDropReorder`, `DragDropMatching`, `HotspotCodeCompletion`),
4. secondary warnings (`SHORT_STEM`, `LOW_PARALLELISM`) after TD pressure is reduced.

## 7) Iteration execution loop

For each round:

Step A - queue and targeting
1. run quality + calibration telemetry,
2. select cohort by integrity debt and warning class,
3. build normalized worklist and targeted prompts.

Step B - rewrite and apply
1. rewrite with warning-specific constraints,
2. dry-run apply,
3. apply to DB with version lineage.

Step C - verify and decide
1. run full re-gate,
2. compute lever health KPIs,
3. continue, tighten, or rollback depending on drift signal.

## 8) Commands (DB-only)

1. Difficulty + quality + calibration + history:
- `python backend/scripts/assess_question_difficulty.py --workspace-root . --bank-db backend/question_bank.db --persist-mode db-only`
- `python backend/scripts/report_question_bank_quality.py --workspace-root . --bank-db backend/question_bank.db --difficulty-audit-csv backend/reports/question_difficulty_audit.csv --duplicates-exact-csv backend/reports/question_bank_duplicates_exact.csv --duplicates-smart-csv backend/reports/question_bank_duplicates_smart.csv --out-dashboard-md backend/reports/question_quality_dashboard.md --out-trends-csv backend/reports/question_difficulty_trends.csv --persist-mode db-only`
- `python backend/scripts/run_calibration_round.py --workspace-root . --persist-mode db-only`
- `python backend/scripts/update_calibration_history.py --workspace-root . --persist-mode db-only --round-notes "iteration3_roundX"`

2. Rewrite loop:
- `python backend/scripts/build_db_rewrite_worklist.py --workspace-root . --bank-db backend/question_bank.db --persist-mode db-only`
- `python backend/scripts/build_deep_research_rewrite_prompts.py --workspace-root . --input-source normalized`
- `python backend/scripts/apply_db_rewrite_worklist.py --workspace-root . --bank-db backend/question_bank.db --input-source normalized --apply`

## 9) Staged targets

Stage 1 - Integrity stabilization:
- keep raw stable,
- reduce drift gap,
- reduce passed-with-TD count.

Stage 2 - Type floor closure:
- raise per-type integrity pass floors (especially weakest types).

Stage 3 - Full-bank closure trajectory:
- continue until integrity-adjusted pass is near-complete and warning debt is materially retired.

## 10) Completion criteria (Iteration 3)

Iteration 3 can be marked complete only when all are true:
1. integrity-adjusted pass is sustainably high across consecutive runs,
2. drift gap is low and non-worsening,
3. no major per-type integrity debt remains,
4. warning pressure (especially `THROWAWAY_DISTRACTOR`) is materially reduced with evidence,
5. results are documented in `implementation_journal_3.md` with per-round deltas.
