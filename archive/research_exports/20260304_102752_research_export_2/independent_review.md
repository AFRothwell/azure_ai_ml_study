# Independent Review: Question Maker Overhaul

Date: 2026-03-03
Reviewer: Codex (independent evidence-based review)
Scope reviewed:
- `backend/QUESTION_MAKER_OVERHAUL_PLAN.md`
- `backend/IMPLEMENTATION_JOURNAL.md`
- `backend/README.md`
- `backend/config/*` and `scripts/*`
- Latest artifacts under `backend/manifests/reports/*`

## Executive summary
The overhaul is materially implemented at the tooling/process level, but it is not complete against the original plan acceptance bar. The current state is best described as:
- Implementation coverage: high (all major planned deliverables exist and are in use).
- Operational maturity: medium (full generation -> validation -> telemetry -> calibration loop is present).
- Outcome maturity vs original target: low-to-medium (difficulty quality has improved, but remains far below plan target).

Bottom line: the project appears "done" only against the Phase 5 SOP closeout criteria introduced later, not against the original overhaul plan acceptance criteria.

## What has been implemented (plan coverage)

### A. Difficulty framework + scoring
Implemented:
- `config/difficulty_rubric.yaml`
- `scripts/assess_question_difficulty.py`
- `manifests/reports/question_difficulty_audit.csv`
- `manifests/reports/question_difficulty_summary.md`

Observed behavior:
- Deterministic outputs include `passed`, `fail_reasons`, `anti_patterns`, `min_required_score`.
- Type-specific minimum thresholds are configured and applied.

Assessment: implemented.

### B. Prompt + checklist redesign
Implemented:
- Updated `prompts/generation_prompt_template.md` (hard-first contract and gate steps)
- Updated `config/validation_checklist.md`
- Added `prompts/hardening_examples.md`

Assessment: implemented.

### C. Mutable question type model
Implemented:
- Base types remain supported.
- Type-aware hardness thresholds and logic are active in rubric/audit.

Assessment: implemented.

### D. Lab-grounded realism
Implemented:
- `scripts/build_lab_snippet_catalog.py`
- `manifests/lab_snippet_catalog.json`
- Prompt/checklist integration for snippet usage and syllabus overlap

Assessment: implemented.

### E. Ranking + curation upgrades
Implemented:
- `scripts/curate_question_bank.py` updated to blend quality + difficulty and apply hard-fail penalties.
- Rewrite-priority output: `manifests/reports/question_bank_rewrite_priority.csv`.
- Balance regression checker delivered: `scripts/check_curation_balance_regression.py` with PASS artifact.

Assessment: implemented.

### F. Quality telemetry + governance
Implemented:
- `scripts/report_question_bank_quality.py`
- `manifests/reports/question_quality_dashboard.md`
- `manifests/reports/question_difficulty_trends.csv`
- Calibration governance scripts (`run_calibration_round.py`, `build_calibration_rewrite_pack.py`, `update_calibration_history.py`)

Assessment: implemented.

## Evidence of progress (outcomes, not just tooling)
From `question_difficulty_trends.csv`:
- Hardness pass rate improved from `5.291%` to `10.048%`.
- Mean difficulty improved from `16.942` to `17.665`.
- Short-stem rate improved from `62.963%` to `55.502%`.

From latest quality dashboard (`2026-03-03 14:01:18Z`):
- Bank rows: `209`
- Hardness pass rate: `10.0% (21/209)`
- Mean difficulty: `17.67`
- Short-stem rate: `55.5% (116/209)`
- Exact duplicate rate: `3.8%`
- Near-duplicate rate: `7.7%`

Assessment: clear directional improvement is real and measurable.

## Likely shortfalls (risk-ranked)

### 1) Critical: original acceptance target not met
Original plan target is `>= 80%` hard-target pass rate. Current measured pass rate is `10.048%`.

Impact:
- The central outcome criterion of the overhaul remains unmet by a large margin.

### 2) High: hard-fail policy appears softened in practice
Rubric defines hard-fail codes (`ONE_OPTION_COVERS_ALL`, `MISSING_OPTIONS`, `ALL_OR_NONE_OPTION`) and says hard-fails should block acceptance. Current difficulty audit still contains `11` hard-fail rows in the canonical bank.

Impact:
- Quality gate intent (hard reject) is not fully enforced at final-bank acceptance level.

### 3) High: definition-of-done drift
Journal marks Phase 5 and overall plan complete, but closure relies on `phase5_stabilization_sop.md` criteria (two non-negative sessions + >=1pp increase) rather than original plan acceptance criteria (notably 80% pass threshold).

Impact:
- "Done" status is true under revised local criteria, but not true under the original overhaul contract.

### 4) Medium: CI enforcement gap
Plan acceptance specifies difficulty gate must be mandatory in CI/local runs. Local workflow is documented, but no project CI workflow was found in repo root (`.github/workflows` absent for this project).

Impact:
- Gate compliance depends on operator discipline, not automated enforcement.

### 5) Medium: backward-compatibility output drift
Original non-negotiable listed canonical readability for `question_bank.csv`, `question_bank.db`, and markdown export. Current workspace contains DB and markdown, but `backend/question_bank.csv` is absent.

Impact:
- Legacy/report tooling that expects the CSV may break unless CSV export is regenerated first.

### 6) Medium: unresolved type-specific difficulty debt
Latest summary shows low/zero pass rates for several types:
- DragDropMatching: `0.0%`
- DragDropReorder: `0.0%`
- YesNo: `0.0%`
- HotspotCodeCompletion: `9.1%`

Impact:
- Hardness uplift is concentrated and not yet balanced across question types.

### 7) Low-to-medium: telemetry/history hygiene issues
Trends/history include repeated near-identical rows and append-only behavior without dedupe/idempotency checks.

Impact:
- Delta interpretation can be noisy and easier to misread during closure decisions.

## Independent conclusion
The implementation plan has been executed strongly at the infrastructure/process level. However, declaring the overhaul fully complete against the original plan is not currently defensible because the headline quality target remains unmet and some acceptance semantics were effectively relaxed during execution.

Recommended status call:
- Process implementation: complete.
- Original-plan outcome acceptance: not yet complete.
- Practical operating readiness: usable, with known quality debt and governance gaps.
