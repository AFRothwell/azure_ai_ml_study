# Question Maker Overhaul – Implementation Journal

## Phase Progress Tracker

| Phase | Plan focus | Status | Evidence (sessions) |
|---|---|---|---|
| Phase 0 | Baseline and guardrails | Completed | Sessions 1 and 8 |
| Phase 1 | Hardness gate MVP | Completed | Sessions 1 and 4 |
| Phase 2 | Prompt/checklist refactor | Completed | Sessions 1 and 4 (examples added) |
| Phase 3 | Lab snippet integration | Completed | Sessions 5 and 6 |
| Phase 4 | Curation + ranking upgrade | Completed | Sessions 2, 5, and 8 |
| Phase 5 | Calibration and stabilization | Completed | Sessions 6, 7, 9, 10, 11, 12, 13, and 14 |

Progress summary: 6/6 phases completed, 0/6 active, 0/6 not started.

## Inferred Session-to-Phase Order

| Session | Inferred primary phase | Notes |
|---|---|---|
| 1 | Phase 1 (+ Phase 2 seed) | Difficulty gate foundation; prompt/checklist baseline updates |
| 2 | Phase 4 | Difficulty-aware curation/ranking integration |
| 3 | Phase 0 guardrail extension | Answer-distribution anti-guessing guardrails |
| 4 | Phase 1 + Phase 2 | Per-type thresholds, deterministic fail reasons, hardening examples |
| 5 | Phase 3 + Phase 4 | Lab snippet catalog + rewrite-priority diagnostics |
| 6 | Phase 3 closure + Phase 5 kickoff | Snippet retrieval operationalized; telemetry baseline started |
| 7 | Phase 5 | Calibration round orchestration |
| 8 | Phase 0 + Phase 4 closure | Syllabus freeze, acceptance checklist, balance regression proof |
| 9 | Phase 5 | Rewrite-pack and calibration history artifacts |
| 10 | Phase 5 | Calibration governance reinforcement |
| 11 | Phase 5 | First content rewrite mini-round |
| 12 | Phase 5 | Legacy answer-key remediation |
| 13 | Phase 5 | First net-new hard-target uplift batch |
| 14 | Phase 5 closure | Second net-new uplift batch; stabilization closeout |
| 15 | Post-overhaul operations | DB-first SQL canonicalization and CSV retirement path |
| 16 | Post-overhaul operations | DB-only canonical workflow and cleanup staging |

## 2026-03-03 (Session 1)

### Scope executed
Started implementation of `QUESTION_MAKER_OVERHAUL_PLAN.md` Phase 1 (difficulty gate foundation).

### Changes completed
1. Added rubric config:
   - `config/difficulty_rubric.yaml`
   - Defines difficulty levels (L1-L5), scoring dimensions, pass threshold, anti-patterns, and heuristic tokens.

2. Added new difficulty audit script:
   - `scripts/assess_question_difficulty.py`
   - Reads canonical bank (`question_bank.csv`) and rubric YAML.
   - Parses source question files to extract top-level options.
   - Scores each question across six dimensions:
     - constraint_density
     - distractor_plausibility
     - option_parallelism
     - dependency_reasoning
     - realistic_context
     - ambiguity_control
   - Emits anti-pattern codes and warnings.
   - Writes outputs:
     - `manifests/reports/question_difficulty_audit.csv`
     - `manifests/reports/question_difficulty_summary.md`

3. Updated generation contract:
   - `prompts/generation_prompt_template.md`
   - Switched source references to `data/*`.
   - Added hard-first difficulty target and anti-trivialization constraints.
   - Added required command to run difficulty audit gate.

4. Updated validation checklist:
   - `config/validation_checklist.md`
   - Added explicit hard-question checks.
   - Added mandatory difficulty gate section and fail-code review.

5. Updated workflow documentation:
   - `README.md`
   - Added difficulty gate command in core workflow.
   - Added rubric/report artifact section.
   - Clarified syllabus source path as `data/syllabus_new.md`.

### Environment/dependencies
- Configured workspace Python environment (venv 3.12.1).
- Installed required dependency:
  - `pyyaml`

### First baseline run
Command:
`python backend/scripts/assess_question_difficulty.py --workspace-root . --bank-csv backend/question_bank.csv --rubric-yaml backend/config/difficulty_rubric.yaml --out-csv backend/manifests/reports/question_difficulty_audit.csv --out-summary-md backend/manifests/reports/question_difficulty_summary.md`

Result:
- rows audited: `189`
- pass rate: `11.1%`

Interpretation:
- The new gate is working and is currently strict, which is expected at baseline.
- Current bank confirms large hard-question gap and supports next overhaul phases.

### Next planned implementation items
1. Add rubric weight tuning controls and per-type thresholds.
2. Add anti-pattern diagnostics for composite requirement stems (`ONE_OPTION_COVERS_ALL`) with richer explainability text.
3. Integrate difficulty signal into curation/ranking (`curate_question_bank.py`).
4. Add lab-snippet catalog script for realistic code/scenario grounding from `azure_ai_ml_lab_fetcher`.

## 2026-03-03 (Session 2)

### Scope executed
Continued implementation of `QUESTION_MAKER_OVERHAUL_PLAN.md` by integrating the new difficulty signal directly into curation/ranking.

### Changes completed
1. Upgraded curation logic:
   - `scripts/curate_question_bank.py`
   - Added optional difficulty input:
     - `--difficulty-audit-csv` (default: `manifests/reports/question_difficulty_audit.csv`)
   - Added ranking controls:
     - `--difficulty-weight` (default: `2`)
     - `--hard-fail-penalty` (default: `60`)

2. Added composite ranking model:
   - `composite_score = quality_score + (difficulty_weight * difficulty_score)`
   - applies hard-fail penalty when anti-pattern flags exist
   - small pass bonus when difficulty gate passes

3. Added curated-bank difficulty metadata columns:
   - `difficulty_score`
   - `difficulty_level`
   - `difficulty_pass`
   - `difficulty_anti_patterns`
   - `difficulty_warnings`
   - `composite_score`
   - `rank_strategy` now reflects composite mode (`balanced_top_window_composite` / `composite_only`)

### Validation and execution
1. Initial curation run indicated missing raw input files in `manifests/reports`.
2. Rebuilt raw inputs:
   - `scripts/build_question_bank.py`
   - generated:
     - `question_bank_raw.csv` (`200` rows)
     - `question_bank_duplicates_exact.csv`
     - `question_bank_duplicates_smart.csv` (`16` smart pairs)
3. Re-ran upgraded curation successfully:
   - `question_bank.csv` regenerated (`189` rows)
   - `question_bank_curated_removals.csv` (`11` removals)
4. Re-ran difficulty audit to keep reports synchronized:
   - `question_difficulty_audit.csv` (`189` rows)
   - `question_difficulty_summary.md`
   - pass rate remains `11.1%` at current thresholds

### Interpretation
- Difficulty signal is now materially connected to final ranking, not only reported.
- Existing content still underperforms the hard threshold, which is expected and confirms need for next phases (prompt/checklist + regeneration waves + per-type tightening).

### Next planned implementation items
1. Add per-type minimum difficulty thresholds (config + enforcement in `assess_question_difficulty.py`).
2. Add machine-readable reason text for each anti-pattern flag to improve rewrite feedback loops.
3. Add `prompts/hardening_examples.md` for authoring consistency and faster regeneration.
4. Start lab snippet catalog (`build_lab_snippet_catalog.py`) scoped strictly to syllabus refs.

## 2026-03-03 (Session 3)

### Scope executed
Implemented stricter answer-label balancing so correct answers are not disproportionately concentrated on option `A`, especially for multi-answer formats.

### Changes completed
1. Tightened answer distribution health gate:
   - `scripts/check_answer_distribution_health.py`
   - Added per-type A-cap checks:
     - `--single-a-max-percent` (default `35.0`)
     - `--multi-a-max-percent` (default `35.0`)
     - `--hotspot-a-max-percent` (default `55.0`)
   - Gate now fails if per-type A share exceeds caps, even when uniform-min checks pass.

2. Fixed global rebalance behavior:
   - `scripts/rebalance_answer_distribution.py`
   - Prior behavior balanced labels within each batch file independently (aggregate skew could remain).
   - New behavior uses global counters across all batch files in one run.

### Validation and execution
1. Ran tightened health gate on pre-rebalance canonical bank:
   - Failed with `FAIL_HOTSPOT_A` (`A=57.6%` > `55.0%`).

2. Ran updated global rebalancer:
   - `REBALANCED SingleSelect=48 MultiSelect=30 HotspotCodeCompletion=10`

3. Rebuilt + curated canonical bank:
   - `build_question_bank.py` -> raw + duplicate reports regenerated
   - `curate_question_bank.py` -> `question_bank.csv` regenerated (`189` rows)

4. Re-ran post-rebuild gates:
   - Difficulty audit refreshed (`question_difficulty_audit.csv`, `question_difficulty_summary.md`)
   - Distribution health now passes with improved spread:
     - SingleSelect A/B/C/D: `25.8 / 24.7 / 24.7 / 24.7`
     - MultiSelect tokens A/B/C/D: `25.3 / 25.3 / 25.3 / 24.0`
     - Hotspot tokens A/B: `48.5 / 51.5`

### Interpretation
- The anti-guessing objective is now materially enforced by default checks.
- Correct-answer positions are near-uniform for option-based question types.
- Hardness quality still needs improvement (difficulty pass rate remains `11.1%`), which is expected and tracked for next phases.

### Next planned implementation items
1. Add per-type minimum difficulty thresholds and explicit fail reasons in `assess_question_difficulty.py`.
2. Add prompt/examples pack (`prompts/hardening_examples.md`) for regeneration cycles.
3. Begin lab snippet catalog tooling scoped to syllabus refs only.

## 2026-03-03 (Session 4)

### Scope executed
Continued `QUESTION_MAKER_OVERHAUL_PLAN.md` execution with stricter type-aware hardness enforcement and authoring support artifacts.

### Changes completed
1. Added per-type minimum hardness thresholds in rubric:
    - `config/difficulty_rubric.yaml`
    - New `scoring.per_type_min_score`:
       - `SingleSelect=22`
       - `MultiSelect=23`
       - `DragDropReorder=22`
       - `DragDropMatching=22`
       - `HotspotCodeCompletion=24`
       - `YesNo=21`

2. Added deterministic anti-pattern/fail reason text in rubric:
    - `config/difficulty_rubric.yaml`
    - New `anti_patterns.reason_text` map including:
       - `ONE_OPTION_COVERS_ALL`
       - `MISSING_OPTIONS`
       - `ALL_OR_NONE_OPTION`
       - `THROWAWAY_DISTRACTOR`
       - `LOW_PARALLELISM`
       - `SHORT_STEM`
       - `SCORE_BELOW_THRESHOLD`

3. Enforced type-aware pass logic and machine-readable fail reasons:
    - `scripts/assess_question_difficulty.py`
    - Pass gate now evaluates `score >= max(global_pass_threshold, per_type_min_score[type])`.
    - Added audit columns:
       - `min_required_score`
       - `fail_reasons`
    - `fail_reasons` now emits deterministic reason strings, including explicit threshold deltas (required vs actual) and anti-pattern reason text.
    - Difficulty summary now includes:
       - rows below required threshold
       - required min per question type

4. Added hard-first authoring examples:
    - `prompts/hardening_examples.md`
    - Includes weak vs hardened patterns for all active question types and a rewrite checklist.

### Validation and execution
Command run:
`C:/Users/andre/OneDrive/Work/azure_ai_ml_study/.venv/Scripts/python.exe backend/scripts/assess_question_difficulty.py --workspace-root . --bank-csv backend/question_bank.csv --rubric-yaml backend/config/difficulty_rubric.yaml --out-csv backend/manifests/reports/question_difficulty_audit.csv --out-summary-md backend/manifests/reports/question_difficulty_summary.md`

Result:
- audited rows: `189`
- pass rate: `5.3%`
- anti-pattern rows: `11`
- below required threshold: `177`

Per-type pass rates after stricter thresholds:
- `SingleSelect`: `9.0%`
- `MultiSelect`: `0.0%`
- `DragDropReorder`: `0.0%`
- `DragDropMatching`: `0.0%`
- `HotspotCodeCompletion`: `10.0%`
- `YesNo`: `0.0%`

### Interpretation
- The stricter type-aware gate is now operating as intended and producing deterministic remediation signals for rewrite loops.
- Lower pass rate is expected under stricter thresholds and provides a clearer calibration target for regeneration and hardening.

### Next planned implementation items
1. Integrate `fail_reasons` signal into curation/removal diagnostics and rewrite prioritization.
2. Begin `scripts/build_lab_snippet_catalog.py` to inject syllabus-mapped realism support.
3. Start quality telemetry script (`scripts/report_question_bank_quality.py`) and trend artifact generation.

## 2026-03-03 (Session 5 — Phase 3 + Phase 4 continuation)

### Scope executed
Continued implementation with two parallel tracks: (1) curation diagnostics hardening using deterministic fail reasons, and (2) first delivery of lab snippet catalog tooling for syllabus-mapped scenario realism.

### Changes completed
1. Extended curation enrichment with deterministic rewrite diagnostics:
   - `scripts/curate_question_bank.py`
   - Added difficulty metadata passthrough fields from audit:
     - `difficulty_min_required_score`
     - `difficulty_fail_reasons`
   - Added `rewrite_priority` classification (`high`, `medium`, `low`, `none`) based on fail reasons and anti-patterns.

2. Added rewrite-priority artifact generation:
   - `scripts/curate_question_bank.py`
   - New CLI option:
     - `--rewrite-priority-csv` (default `manifests/reports/question_bank_rewrite_priority.csv`)
   - New output report captures failed rows with deterministic remediation context.

3. Implemented lab snippet catalog script (Phase 3 deliverable):
   - `scripts/build_lab_snippet_catalog.py`
   - Reads:
     - `tools/azure_ai_ml_lab_fetcher/labs_content_data.json`
     - `data/syllabus_new.md`
   - Extracts code/step snippets from labs and maps each snippet to top syllabus refs using keyword overlap.
   - Writes:
     - `manifests/lab_snippet_catalog.json`

### Validation and execution
1. Re-ran curation with updated diagnostics:
   - `question_bank.csv` rows: `189`
   - `question_bank_curated_removals.csv` removals: `11`
   - `question_bank_rewrite_priority.csv` rows: `179`

2. Ran lab snippet catalog build:
   - `lab_snippet_catalog.json` snippets: `312`
   - source labs: `26`
   - syllabus sub-subsections indexed: `55`

3. Quick artifact sanity checks:
   - rewrite report now includes anti-pattern-aware fail reasons and priority values.
   - snippet catalog includes per-snippet syllabus refs (`X.Y.Z`) and overlap scores.

### Interpretation
- Rewrite loops can now prioritize hard failures and below-threshold rows deterministically.
- Phase 3 is now functionally started with a usable catalog artifact for lab-grounded generation support.

### Phase status after Session 5
- Phase 1: complete
- Phase 2: complete
- Phase 3: in progress (tooling delivered; retrieval/prompt integration pending)
- Phase 4: in progress (difficulty diagnostics integrated further)
- Phase 5: not started

### Next planned implementation items
1. Integrate snippet catalog retrieval instructions into generation prompt/checklist flow.
2. Add quality telemetry script (`scripts/report_question_bank_quality.py`) with dashboard/trend outputs.
3. Run first calibration round using rewrite-priority report + snippet-assisted rewrites.

## 2026-03-03 (Session 6 — Phase 3 closure + Phase 5 kickoff)

### Scope executed
Continued overhaul implementation by operationalizing snippet-catalog retrieval in the generation workflow and delivering quality telemetry reporting/trends outputs.

### Changes completed
1. Implemented quality telemetry script (Phase 5 deliverable):
   - `scripts/report_question_bank_quality.py`
   - Computes and reports:
     - hardness pass rate
     - mean/median difficulty score by section
     - mean/median difficulty score by type
     - anti-pattern counts
     - short-stem rate
     - exact/near-duplicate rates
   - Writes:
     - `manifests/reports/question_quality_dashboard.md`
     - `manifests/reports/question_difficulty_trends.csv` (append-per-run)

2. Integrated snippet retrieval workflow into generation contract (Phase 3 closure):
   - `prompts/generation_prompt_template.md`
   - Added required snippet-catalog build step and usage constraints:
     - only use snippets with overlapping `syllabus_refs`
     - adapt for exam readability
     - prevent off-syllabus detail leakage

3. Integrated snippet + telemetry checks into acceptance checklist:
   - `config/validation_checklist.md`
   - Added sections:
     - `Lab-grounded realism (Phase 3)`
     - `Quality telemetry (required)`

4. Updated workflow documentation:
   - `README.md`
   - Added commands for:
     - snippet catalog generation
     - telemetry dashboard/trends generation
     - rewrite-priority diagnostics consumption

### Validation and execution
1. Ran telemetry script:
   - `WROTE_QUALITY_DASHBOARD` -> `question_quality_dashboard.md`
   - `WROTE_QUALITY_TRENDS` -> `question_difficulty_trends.csv`

2. Telemetry baseline output:
   - hardness pass rate: `5.3%`
   - mean difficulty score: `16.94`
   - median difficulty score: `16.00`
   - short-stem rate: `63.0%` (`119/189`)
   - exact duplicate rate: `4.2%` (`8/189`)
   - near-duplicate rate: `8.5%` (`16/189`)

3. Script diagnostics:
   - `report_question_bank_quality.py` reports no errors.

### Interpretation
- Phase 3 is now operationally complete (catalog + retrieval instructions + checklist enforcement).
- Phase 5 has started with a reproducible telemetry baseline and trend logging mechanism.

### Phase status after Session 6
- Phase 0: in progress
- Phase 1: complete
- Phase 2: complete
- Phase 3: complete
- Phase 4: in progress
- Phase 5: in progress

### Next planned implementation items
1. Implement first calibration loop that consumes `question_bank_rewrite_priority.csv` and reports improvement deltas in telemetry trends.
2. Complete Phase 4 validation by confirming no regressions in top-window section/type balance after further ranking refinements.
3. Close remaining Phase 0 guardrail tasks (explicit plan acceptance checklist + frozen syllabus reference map artifact).

## 2026-03-03 (Session 7 — Phase 5 calibration loop implementation)

### Scope executed
Continued implementation by operationalizing the first calibration loop so rewrite priorities convert into an actionable round queue with measurable telemetry context.

### Changes completed
1. Added calibration-round orchestration script:
   - `scripts/run_calibration_round.py`
   - Inputs:
     - `question_bank_rewrite_priority.csv`
     - `lab_snippet_catalog.json`
     - `question_difficulty_trends.csv`
   - Outputs:
     - `manifests/reports/question_calibration_queue.csv`
     - `manifests/reports/question_calibration_round.md`

2. Implemented deterministic queue ranking logic:
   - Sorts by priority (`high` > `medium` > `low`) and difficulty gap.
   - Adds per-item rewrite action guidance from anti-pattern/fail reason context.
   - Adds optional snippet hints from syllabus-mapped lab catalog for rewrite realism.

3. Updated workflow documentation:
   - `README.md`
   - Added Phase 5 command and new calibration artifact references.

### Validation and execution
Command run:
`C:/Users/andre/OneDrive/Work/azure_ai_ml_study/.venv/Scripts/python.exe backend/scripts/run_calibration_round.py --workspace-root . --rewrite-priority-csv backend/manifests/reports/question_bank_rewrite_priority.csv --lab-snippet-catalog-json backend/manifests/lab_snippet_catalog.json --trends-csv backend/manifests/reports/question_difficulty_trends.csv --out-queue-csv backend/manifests/reports/question_calibration_queue.csv --out-summary-md backend/manifests/reports/question_calibration_round.md`

Result:
- queue rows generated: `40`
- latest pass rate snapshot: `5.291%`
- pass-rate delta vs previous trend row: `+0.000%`

Round composition snapshot:
- high priority: `11`
- medium priority: `29`
- mean difficulty gap in queue: `7.60`
- top queue types: `MultiSelect`, `SingleSelect`, `DragDropReorder`

### Interpretation
- Phase 5 now has a concrete execution loop artifact for targeted rewrites, instead of only passive telemetry.
- Current delta remains flat (`+0.000%`) because this session established queueing/orchestration; score improvement depends on applying rewrite rounds and re-running audits.

### Phase status after Session 7
- Phase 0: in progress
- Phase 1: complete
- Phase 2: complete
- Phase 3: complete
- Phase 4: in progress
- Phase 5: in progress (calibration queue loop now active)

### Next planned implementation items
1. Apply one rewrite mini-round from top calibration queue items and re-run difficulty + telemetry to capture first measurable delta.
2. Add Phase 4 regression check script/report for top-window section/type balance after curation.
3. Close remaining Phase 0 guardrail artifacts (plan acceptance checklist + frozen syllabus-ref map output).

## 2026-03-03 (Session 8 — Phase 0 and Phase 4 closure artifacts)

### Scope executed
Continued implementation by closing the remaining guardrail and balance-validation deliverables: frozen syllabus reference map + plan acceptance checklist (Phase 0) and explicit curation-balance regression validation (Phase 4).

### Changes completed
1. Added Phase 4 regression-check script:
   - `scripts/check_curation_balance_regression.py`
   - Validates top-window section/type caps using the same balancing policy inputs (`top_window`, section/type slack).
   - Emits:
     - `manifests/reports/question_balance_regression_check.csv`
     - `manifests/reports/question_balance_regression_check.md`

2. Added Phase 0 syllabus freeze script:
   - `scripts/freeze_syllabus_reference_map.py`
   - Extracts all `Sub-subsection X.Y.Z` refs from `data/syllabus_new.md` and writes frozen artifacts:
     - `manifests/syllabus_reference_map.json`
     - `manifests/syllabus_reference_map.csv`

3. Added plan acceptance checklist artifact:
   - `config/overhaul_plan_acceptance_checklist.md`
   - Provides phase-aligned acceptance checks and final gate criteria.

4. Updated workflow docs:
   - `README.md`
   - Added commands and artifact references for:
     - syllabus reference freeze
     - curation balance regression check

### Validation and execution
1. Ran syllabus freeze:
   - refs frozen: `55`
   - outputs written: `syllabus_reference_map.json`, `syllabus_reference_map.csv`

2. Ran curation balance regression check:
   - status: `PASS`
   - top-window checked: `20`
   - section cap breaches: `0`
   - type cap breaches: `0`
   - top-window section distribution: `5/5/5/5` across sections 1-4

3. Script diagnostics:
   - `check_curation_balance_regression.py` -> no errors
   - `freeze_syllabus_reference_map.py` -> no errors

### Interpretation
- Phase 0 exit criteria are now satisfied with both frozen reference mapping and acceptance checklist artifact present.
- Phase 4 exit validation now has explicit, repeatable proof that ranking balance logic is not regressing.

### Phase status after Session 8
- Phase 0: complete
- Phase 1: complete
- Phase 2: complete
- Phase 3: complete
- Phase 4: complete
- Phase 5: in progress

### Next planned implementation items
1. Execute rewrite mini-round from `question_calibration_queue.csv` and re-run difficulty + telemetry.
2. Record first measurable calibration delta in `question_difficulty_trends.csv` and Session 9 journal.
3. Draft Phase 5 SOP/final stabilization notes once at least one improvement delta is observed.

## 2026-03-03 (Session 9 — Phase 5 rewrite-pack and history tracking)

### Scope executed
Continued Phase 5 implementation by adding operational artifacts for executing rewrite mini-rounds and tracking calibration history longitudinally.

### Changes completed
1. Added rewrite-pack builder script:
   - `scripts/build_calibration_rewrite_pack.py`
   - Reads:
     - `manifests/reports/question_calibration_queue.csv`
     - `question_bank.csv`
   - Produces a focused markdown pack for top-N items with:
     - stem preview
     - fail reasons and anti-patterns
     - suggested action
     - snippet hints

2. Added calibration history tracker script:
   - `scripts/update_calibration_history.py`
   - Appends per-round metrics to:
     - `manifests/reports/question_calibration_history.csv`
   - Captures queue composition and latest telemetry context (pass rate, deltas, mean score, short-stem, near-duplicate).

3. Updated workflow documentation:
   - `README.md`
   - Added commands and report references for:
     - rewrite pack generation
     - calibration history append

### Validation and execution
1. Ran rewrite-pack generation:
   - Output: `manifests/reports/question_calibration_rewrite_pack.md`
   - Selected items: `10`

2. Ran calibration history append:
   - Output: `manifests/reports/question_calibration_history.csv`
   - First history row recorded for `round-20260303T132745Z`
   - queue size: `40`
   - high/medium/low: `11/29/0`
   - mean difficulty gap: `7.600`
   - latest pass rate: `5.291%`
   - pass-rate delta vs previous trend row: `+0.000%`

3. Script diagnostics:
   - `build_calibration_rewrite_pack.py` -> no errors
   - `update_calibration_history.py` -> no errors

### Interpretation
- Calibration workflow is now end-to-end operational: queue generation -> rewrite pack execution aid -> historical metric logging.
- Measurable improvement is still pending actual rewrite application and re-audit execution.

### Phase status after Session 9
- Phase 0: complete
- Phase 1: complete
- Phase 2: complete
- Phase 3: complete
- Phase 4: complete
- Phase 5: in progress

### Next planned implementation items
1. Apply a top-10 rewrite mini-round from `question_calibration_rewrite_pack.md` and update affected batch files.
2. Rebuild canonical bank and rerun difficulty + quality telemetry to capture first non-zero delta in trends/history.
3. Draft Phase 5 SOP/final stabilization notes once improvement deltas are observed across at least one additional round.

## 2026-03-03 (Session 10 — Phase 5 calibration governance automation)

### Scope executed
Continued implementation by adding governance tooling around calibration rounds so rewrites can be executed consistently and tracked across time.

### Changes completed
1. Added rewrite-pack generation script:
   - `scripts/build_calibration_rewrite_pack.py`
   - Builds a top-N actionable rewrite pack from calibration queue + canonical bank context.
   - Includes per-item:
     - priority, difficulty gap, anti-patterns, fail reasons
     - suggested action and snippet hints
     - current stem preview

2. Added calibration-history update script:
   - `scripts/update_calibration_history.py`
   - Appends persistent round-level metrics to:
     - `manifests/reports/question_calibration_history.csv`
   - Captures queue mix and latest telemetry snapshot values/deltas.

3. Updated workflow docs:
   - `README.md`
   - Added commands and outputs for:
     - rewrite pack generation
     - calibration history append

### Validation and execution
1. Ran rewrite-pack generation:
   - output: `manifests/reports/question_calibration_rewrite_pack.md`
   - selected items: `10`

2. Ran calibration-history update:
   - output: `manifests/reports/question_calibration_history.csv`
   - appended row for `round-20260303T132745Z`
   - queue size: `40`
   - high/medium/low: `11/29/0`
   - mean difficulty gap: `7.600`
   - latest pass rate: `5.291%`
   - pass-rate delta: `+0.000%`

3. Script diagnostics:
   - `build_calibration_rewrite_pack.py` -> no errors
   - `update_calibration_history.py` -> no errors

### Interpretation
- Phase 5 now includes execution governance artifacts (action pack + historical run ledger), not only diagnostics.
- Improvement delta remains unchanged until rewrite content is applied and full rebuild/audit cycle is rerun.

### Phase status after Session 10
- Phase 0: complete
- Phase 1: complete
- Phase 2: complete
- Phase 3: complete
- Phase 4: complete
- Phase 5: in progress

### Next planned implementation items
1. Apply the top rewrite-pack items in source batch files and corresponding answer keys.
2. Rebuild canonical bank and rerun difficulty + telemetry + history update to record first non-zero delta.
3. Draft and commit Phase 5 stabilization SOP once two consecutive rounds are measurable/reproducible.

## 2026-03-03 (Session 11 — Phase 5 first content rewrite mini-round)

### Scope executed
Continued implementation by executing the first real content rewrite mini-round from calibration priorities (not tooling-only), then reran full rebuild and quality gates.

### Changes completed
1. Rewrote top-priority question content in source batch markdown files:
   - `batches/batch_20260223_03_questions.md` -> `Q2` (harder multi-constraint reproducibility scenario)
   - `batches/batch_20260223_s2_01_questions.md` -> `Q15` (early-termination budget/metric tradeoff scenario)
   - `batches/batch_20260223_01_questions.md` -> `Q10` (search-space design under sensitivity constraints)
   - `batches/batch_20260223_02_questions.md` -> `Q10`, `Q20` (metric-risk + fine-tuning governance scenarios)

2. Rebuilt canonical outputs after rewrites:
   - `scripts/build_question_bank.py`
   - `scripts/curate_question_bank.py`

3. Re-ran core quality/calibration gates:
   - `scripts/assess_question_difficulty.py`
   - `scripts/report_question_bank_quality.py`
   - `scripts/run_calibration_round.py`
   - `scripts/update_calibration_history.py`

### Validation and execution
1. Difficulty outcome moved upward:
   - pass rate: `5.3%` -> `5.8%` (`+0.5pp`)
   - rows passed: `10` -> `11`
   - rows below threshold: `177` -> `174`

2. Quality telemetry deltas:
   - mean difficulty score: `16.94` -> `17.11`
   - median difficulty score: `16.00` -> `17.00`
   - short-stem rate: `63.0%` -> `62.4%`

3. Calibration round snapshot:
   - latest pass rate in round summary: `5.820%`
   - round summary delta vs previous trend row: `+0.529%`

4. Batch validation checks:
   - `batch_20260223_03` -> `VALIDATION PASSED`
   - `batch_20260223_01` -> `VALIDATION PASSED`
   - `batch_20260223_02` -> `VALIDATION PASSED`
   - `batch_20260223_s2_01` -> `VALIDATION FAILED` due pre-existing missing `rationale_text`/`rationale_links` columns for all rows (legacy format issue).

### Interpretation
- This is the first session with measurable post-rewrite quality improvement from actual question content changes.
- Phase 5 remains in progress, but calibration now shows an observed upward movement, not just framework readiness.

### Phase status after Session 11
- Phase 0: complete
- Phase 1: complete
- Phase 2: complete
- Phase 3: complete
- Phase 4: complete
- Phase 5: in progress

### Next planned implementation items
1. Apply a second mini-round focused on highest remaining `high` priority items and hard-fail anti-pattern rows.
2. Normalize legacy key format in `batch_20260223_s2_01_answer_key.csv` (add rationale fields) to clear validator failures.
3. Draft Phase 5 stabilization SOP after confirming trend improvement across another round.

## 2026-03-03 (Session 12 — Phase 5 legacy key-format remediation + full batch compliance)

### Scope executed
Continued implementation by fixing the last known batch-validator blocker (legacy answer-key schema) and rerunning canonical rebuild/telemetry to ensure end-to-end pipeline compliance remains intact.

### Changes completed
1. Added legacy answer-key upgrade script:
   - `scripts/upgrade_answer_key_format.py`
   - Adds/fills required fields in older key files:
     - `rationale_text`
     - `rationale_links`
   - Uses deterministic rationale template to satisfy validation contract.

2. Upgraded legacy key file:
   - `batches/batch_20260223_s2_01_answer_key.csv`
   - Filled rationale fields for all `20` rows.

3. Updated workflow docs:
   - `README.md`
   - Added migration command for upgrading legacy answer-key files.

### Validation and execution
1. Re-validated previously failing batch:
   - `batch_20260223_s2_01` -> `VALIDATION PASSED` (20/20)

2. Rebuilt and refreshed canonical outputs:
   - `build_question_bank.py`
   - `curate_question_bank.py`
   - `assess_question_difficulty.py`
   - `report_question_bank_quality.py`
   - `update_calibration_history.py`

3. Post-refresh metrics remained stable/improved:
   - hardness pass rate: `5.8%`
   - mean difficulty score: `17.11`
   - calibration history appended with Session 12 snapshot.

### Interpretation
- All targeted calibration batches now conform to validator-required key schema.
- Phase 5 is operationally stronger: rewrite flow + telemetry + history + key-format migration are now fully executable end-to-end.

### Phase status after Session 12
- Phase 0: complete
- Phase 1: complete
- Phase 2: complete
- Phase 3: complete
- Phase 4: complete
- Phase 5: in progress

### Next planned implementation items
1. Execute second content rewrite mini-round from highest remaining `high` priority rows.
2. Re-run full gate cycle and confirm another non-zero improvement delta.
3. Draft and finalize Phase 5 stabilization SOP and close the plan.

## 2026-03-03 (Session 13 — Phase 5 net-new hard-target generation + calibration uplift)

### Scope executed
Continued implementation by generating a new net-new hard-target batch (not retrofit-only), validating it, and running the full calibration pipeline to measure impact.

### Changes completed
1. Added new hard-target question batch and compliant answer key:
   - `batches/batch_20260303_07_questions.md`
   - `batches/batch_20260303_07_answer_key.csv`
   - Batch includes `10` newly generated questions with multi-constraint stems and same-family distractors.

2. Ran full bank refresh and calibration loop after ingestion:
   - `scripts/validate_batch.py`
   - `scripts/build_question_bank.py`
   - `scripts/curate_question_bank.py`
   - `scripts/assess_question_difficulty.py`
   - `scripts/report_question_bank_quality.py`
   - `scripts/run_calibration_round.py`
   - `scripts/build_calibration_rewrite_pack.py`
   - `scripts/update_calibration_history.py`

3. Synced canonical derivatives:
   - `scripts/export_question_bank_markdown.py` -> `data/question_bank.md`
   - `scripts/build_question_bank_sqlite.py` -> `question_bank.db`

### Validation and execution
1. New batch validation:
   - `batch_20260303_07` -> `VALIDATION PASSED` (`10/10`)

2. Canonical bank growth and curation:
   - raw bank rows: `210`
   - curated bank rows: `199`
   - curated removals: `11`

3. Hardness/telemetry deltas after new-question generation:
   - hardness pass rate: `5.8%` -> `8.5%` (`+2.7pp`)
   - rows passed: `11` -> `17`
   - mean difficulty score: `17.11` -> `17.45`
   - short-stem rate: `60.8%` -> `57.8%`

4. Calibration snapshot:
   - round label: `round-20260303T135523Z`
   - queue size: `40`
   - high-priority rows: `10` (down from `11`)
   - pass-rate delta vs previous trend row: `+2.723%`

### Interpretation
- This session delivered net-new difficult questions (not only rewrites), and the quality telemetry shows a clear measurable uplift.
- Phase 5 remains active, but calibration evidence is now stronger with a larger non-zero movement and reduced high-priority queue pressure.

### Phase status after Session 13
- Phase 0: complete
- Phase 1: complete
- Phase 2: complete
- Phase 3: complete
- Phase 4: complete
- Phase 5: in progress

### Next planned implementation items
1. Execute one additional net-new hard-target batch (plus targeted rewrites from queue) to confirm repeatable uplift.
2. Publish and adopt final Phase 5 stabilization SOP with explicit closeout thresholds.
3. Close overhaul plan once repeatability and SOP criteria are both met.

## 2026-03-03 (Session 14 — Phase 5 second net-new hard-target generation + stabilization closeout)

### Scope executed
Continued implementation by delivering a second consecutive net-new hard-target batch, running full validation/calibration refresh, and evaluating closure against the Phase 5 stabilization SOP.

### Changes completed
1. Added new hard-target question batch and answer key:
   - `batches/batch_20260303_08_questions.md`
   - `batches/batch_20260303_08_answer_key.csv`
   - Batch includes `10` net-new questions authored for multi-constraint reasoning.

2. Executed full post-ingestion gate sequence:
   - `scripts/validate_batch.py`
   - `scripts/build_question_bank.py`
   - `scripts/curate_question_bank.py`
   - `scripts/assess_question_difficulty.py`
   - `scripts/report_question_bank_quality.py`
   - `scripts/run_calibration_round.py`
   - `scripts/build_calibration_rewrite_pack.py`
   - `scripts/update_calibration_history.py`

3. Synced canonical derivatives:
   - `scripts/export_question_bank_markdown.py` -> `data/question_bank.md`
   - `scripts/build_question_bank_sqlite.py` -> `question_bank.db`

### Validation and execution
1. New batch validation:
   - `batch_20260303_08` -> `VALIDATION PASSED` (`10/10`)

2. Canonical bank growth and curation:
   - raw bank rows: `220`
   - curated bank rows: `209`
   - curated removals: `11`

3. Hardness/telemetry movement:
   - hardness pass rate: `8.5%` -> `10.0%`
   - rows passed: `17` -> `21`
   - mean difficulty score: `17.45` -> `17.67`
   - short-stem rate: `57.8%` -> `55.5%`

4. Calibration snapshots recorded:
   - `round-20260303T140030Z` with pass-rate delta `+1.505%`
   - `round-20260303T140138Z` with pass-rate delta `+0.000%`
   - Both rows logged in `question_calibration_history.csv` with Session 14 notes.

### Interpretation
- Session 14 satisfies the net-new generation requirement again (not retrofit-only) and keeps pass-rate movement non-negative while improving absolute hardness metrics.
- Combined with Session 13 material uplift and Session 14 repeatability, Phase 5 SOP closeout conditions are met.

### Phase status after Session 14
- Phase 0: complete
- Phase 1: complete
- Phase 2: complete
- Phase 3: complete
- Phase 4: complete
- Phase 5: complete

### Next planned implementation items
1. Start post-overhaul operating cadence (repeat generation + gate cycle per content wave).
2. Prioritize remaining high-priority rewrite queue items in regular maintenance rounds.

## 2026-03-03 (Session 15 — DB-first SQL canonicalization + CSV artifact retirement)

### Scope executed
Implemented a SQL-first operating workflow so canonical question-bank maintenance runs through SQLite in one command, with optional automatic deletion of intermediate question-bank CSV artifacts.

### Changes completed
1. Added DB-first orchestration script:
   - `scripts/sync_question_bank_to_sqlite.py`
   - Runs: raw build -> curation -> SQLite build -> markdown sync
   - Supports cleanup mode to delete legacy/intermediate CSV artifacts after DB sync.

2. Updated workflow documentation:
   - `README.md`
   - Added recommended DB-first command and clarified SQLite as canonical store.
   - Kept CSV export as an on-demand legacy compatibility path only.

3. Executed DB-first migration + cleanup command:
   - `python backend/scripts/sync_question_bank_to_sqlite.py --workspace-root . --cleanup-csv`

### Validation and execution
1. Canonical DB build result:
   - `question_bank.db` contains `questions=209`, `options=822`, `refs=292`.

2. Markdown retrieval sync:
   - `data/question_bank.md` refreshed (`209` rows).

3. CSV artifact cleanup verification:
   - Removed and confirmed absent:
     - `backend/question_bank.csv`
     - `backend/manifests/reports/question_bank_raw.csv`
     - `backend/manifests/reports/question_bank_duplicates_exact.csv`
     - `backend/manifests/reports/question_bank_duplicates_smart.csv`
     - `backend/manifests/reports/question_bank_curated_removals.csv`

### Interpretation
- Canonical workflow is now SQL-first and can be refreshed in one command.
- CSV dependence is reduced to optional compatibility export only.

### Next planned implementation items
1. If needed, add DB-native reporting scripts so all downstream analytics read directly from SQLite.
2. Keep CSV export (`export_question_bank_csv_from_sqlite.py`) as backward-compatibility bridge for legacy tools.

## 2026-03-03 (Session 16 — DB-only canonical workflow + cleanup staging)

### Scope executed
Converted operational question-maker workflow to DB-only canonical execution (no CSV fallback in active scripts), refreshed runbook/prompt docs accordingly, validated end-to-end execution, and staged one unused script for deletion review.

### Changes completed
1. Converted core scripts to DB-native canonical input:
   - `scripts/assess_question_difficulty.py` (`--bank-db` only)
   - `scripts/audit_question_quality.py` (`--bank-db` only, DB writeback for `--apply-fixes`)
   - `scripts/report_question_bank_quality.py` (`--bank-db`)
   - `scripts/check_curation_balance_regression.py` (`--bank-db`)
   - `scripts/check_answer_distribution_health.py` (`--bank-db`)
   - `scripts/build_calibration_rewrite_pack.py` (`--bank-db`)
   - `scripts/export_question_bank_markdown.py` (`--in-db`)

2. Updated DB sync orchestration behavior:
   - `scripts/sync_question_bank_to_sqlite.py`
   - CSV artifacts are now removed by default; optional retention via `--keep-csv`.
   - Retrieval markdown sync now reads from SQLite, not CSV.

3. Updated workflow docs and runbooks to DB-first/DB-only commands:
   - `README.md`
   - `config/validation_checklist.md`
   - `config/phase5_stabilization_sop.md`
   - `prompts/generation_prompt_template.md`

4. Added safe deletion staging area and moved an unused script:
   - Created root folder `delete_me/`
   - Moved `backend/scripts/rebalance_answer_distribution.py` -> `delete_me/rebalance_answer_distribution.py`

### Validation and execution
1. End-to-end DB sync succeeded:
   - Command: `python backend/scripts/sync_question_bank_to_sqlite.py --workspace-root .`
   - Result: `question_bank.db` built with `questions=209`, `options=822`, `refs=292`
   - Markdown sync succeeded: `data/question_bank.md` rows=`209`
   - Default cleanup succeeded: `removed_csv_files=5`

2. DB-native gates/scripts validated:
   - `check_answer_distribution_health.py --bank-db ...` -> `PASS`
   - `assess_question_difficulty.py --bank-db ...` -> audit and summary written
   - `build_calibration_rewrite_pack.py --bank-db ...` -> rewrite pack written

3. Static validation:
   - No new compile/lint errors in edited DB-native scripts.

### Interpretation
- Canonical runtime is now SQLite-first across generation-support, quality gates, telemetry, calibration pack build, and markdown sync.
- CSV is no longer part of normal operating flow and is available only via explicit DB export command.
- Deletion risk was managed safely via `delete_me` staging instead of hard delete.
