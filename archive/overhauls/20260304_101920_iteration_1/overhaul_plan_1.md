# Azure AI/ML Question Maker Overhaul Plan

Date: 2026-03-03
Owner: Question bank pipeline
Scope: `azure_ai_ml_question_maker` overhaul using findings from `research_export/deep-research-report.md`

## 1) Objectives

1. Raise question difficulty from mostly recall/application to consistent multi-step reasoning.
2. Keep content strictly bounded to `data/syllabus_new.md`.
3. Treat question type design as mutable (allowed to evolve) while preserving machine-validated schemas.
4. Add automated gates so easy-but-valid questions fail before curation.
5. Use lab-derived code realism from `azure_ai_ml_lab_fetcher` where useful.

## 2) Non-negotiable constraints

- **Syllabus lock:** Only `Sub-subsection X.Y.Z` content found in `data/syllabus_new.md` is in-scope.
- **No trick wording:** Hardness must come from reasoning, not ambiguity.
- **Deterministic QA:** New hardness checks must produce machine-readable fail reasons.
- **Backward compatibility:** Existing canonical outputs remain readable (`question_bank.csv`, `question_bank.db`, `data/question_bank.md`).

## 3) Target operating model (after overhaul)

1. Generate batch with harder prompt contract.
2. Run structural validator (existing gate).
3. Run **new difficulty gate** (hardness score + anti-pattern checks).
4. Build raw bank + duplicate analysis.
5. Curate and rank with upgraded quality scoring.
6. Run canonical quality audit.
7. Run answer distribution health check.
8. Export markdown + rebuild SQLite.
9. Publish difficulty telemetry report.

## 4) Workstreams

## A. Difficulty Framework + Scoring

### Deliverables
- New config file: `config/difficulty_rubric.yaml`
- New script: `scripts/assess_question_difficulty.py`
- New report output: `manifests/reports/question_difficulty_audit.csv`

### Rubric dimensions (0-5 each)
- Constraint density
- Distractor plausibility
- Option parallelism
- Dependency reasoning
- Realistic context (scenario/code)
- Ambiguity control

### Pass criteria
- Per-question pass threshold: `score >= 21/30`
- Batch threshold: `>= 80%` pass at hard target level
- Any `HARD_FAIL` anti-pattern blocks batch acceptance

### Required anti-pattern checks
- One-option-covers-all-constraints pattern (especially SingleSelect/MultiSelect)
- Obvious throwaway distractor(s)
- Non-parallel options (different semantic families)
- Low-information stems (too short and no scenario signal)

## B. Prompt + Checklist Redesign

### Deliverables
- Update `prompts/generation_prompt_template.md`
- Update `config/validation_checklist.md`
- Add `prompts/hardening_examples.md` (before/after templates by type)

### Required changes
- Default difficulty mode becomes “hard-first”.
- Require multi-constraint stems for hard-labeled items.
- Require distractors to be same-family and plausibly confusable.
- Explicitly ban “All of the above” and “None of the above”.

## C. Question Type Model (Mutable)

### Policy
Question type taxonomy is now mutable for quality reasons. Keep existing types operational, but allow:
- expansion of subtype requirements,
- stricter templates per type,
- optional new type variants if needed.

### Immediate direction
- Keep current base types supported:
  - SingleSelect
  - MultiSelect
  - DragDropReorder
  - DragDropMatching
  - HotspotCodeCompletion
  - YesNo
- Add type-specific hardness constraints in rubric logic.

## D. Lab-grounded realism for scenarios and code

### Sources
- `tools/azure_ai_ml_lab_fetcher/labs_content_data.json`
- `tools/azure_ai_ml_lab_fetcher/labs_data.json`
- `tools/azure_ai_ml_lab_fetcher/lab_bundle/`

### Deliverables
- New script: `scripts/build_lab_snippet_catalog.py`
- New data file: `manifests/lab_snippet_catalog.json`

### Rules
- Snippets/examples must map to syllabus refs.
- Snippets are adapted for exam readability (shortened, context-preserving).
- No off-syllabus lab content can enter accepted questions.

## E. Ranking and curation upgrades

### Deliverables
- Update `scripts/curate_question_bank.py`

### Changes
- Blend current heuristic score with new difficulty score.
- Penalize low-hardness questions even if long/code-heavy.
- Add tie-breakers for section/type coverage only after minimum hardness pass.

## F. Quality telemetry + governance

### Deliverables
- New script: `scripts/report_question_bank_quality.py`
- New outputs:
  - `manifests/reports/question_quality_dashboard.md`
  - `manifests/reports/question_difficulty_trends.csv`

### Metrics to track each run
- Hardness pass rate
- Mean/median difficulty score by section
- Mean/median difficulty score by type
- Anti-pattern hit counts
- Short-stem rate
- Duplicate/near-duplicate rates

## 5) Implementation phases

## Phase 0 (Day 0-1): Baseline and guardrails

1. Snapshot baseline metrics from canonical bank.
2. Freeze syllabus reference map from `syllabus_new.md`.
3. Add plan acceptance checklist to repo.

**Exit criteria:** baseline report committed; no content scope ambiguity.

## Phase 1 (Week 1): Hardness gate MVP

1. Create `config/difficulty_rubric.yaml`.
2. Build `scripts/assess_question_difficulty.py` with scoring + hard fails.
3. Wire gate into batch workflow docs.

**Exit criteria:** batch can fail for hardness reasons with explicit diagnostics.

## Phase 2 (Week 1-2): Prompt/checklist refactor

1. Rewrite generation prompt to hard-first mode.
2. Rewrite validation checklist with objective hardness checks.
3. Add examples file for consistent item authoring.

**Exit criteria:** new batches are generated against revised contracts.

## Phase 3 (Week 2-3): Lab snippet integration

1. Build lab snippet catalog extraction script.
2. Add metadata linking snippets to syllabus refs.
3. Add optional snippet retrieval step in generation instructions.

**Exit criteria:** code/scenario questions can draw from vetted lab-grounded snippets.

## Phase 4 (Week 3-4): Curation + ranking upgrade

1. Modify curation scoring to include difficulty outputs.
2. Ensure low-hardness items are de-prioritized/flagged.
3. Validate no regression in section/type balance logic.

**Exit criteria:** final ranked bank reflects hardness-first quality.

## Phase 5 (Week 4-6): Calibration and stabilization

1. Run 2 calibration rounds (sample review of newly generated items).
2. Tune thresholds and anti-pattern heuristics.
3. Publish trend dashboards and finalize SOP.

**Exit criteria:** stable acceptance criteria with measurable improvement.

## 6) File-level change plan

## New files
- `config/difficulty_rubric.yaml`
- `scripts/assess_question_difficulty.py`
- `scripts/build_lab_snippet_catalog.py`
- `scripts/report_question_bank_quality.py`
- `prompts/hardening_examples.md`

## Modified files
- `prompts/generation_prompt_template.md`
- `config/validation_checklist.md`
- `scripts/curate_question_bank.py`
- `README.md`

## New reports/artifacts
- `manifests/reports/question_difficulty_audit.csv`
- `manifests/reports/question_quality_dashboard.md`
- `manifests/reports/question_difficulty_trends.csv`
- `manifests/lab_snippet_catalog.json`

## 7) Acceptance criteria for the overhaul

- 100% of accepted items remain syllabus-referenced and in-scope.
- Difficulty gate is mandatory and executable in CI/local runs.
- At least 80% of new hard-target batches pass rubric thresholds.
- Reduction in shallow-pattern incidents (track by anti-pattern counts).
- New bank versions show improved difficulty metrics without breaking existing exports.

## 8) Risks and mitigations

1. **Risk:** Over-hardening creates ambiguous questions.
   - Mitigation: ambiguity-control rubric dimension + manual calibration samples.

2. **Risk:** Lab snippets introduce off-syllabus details.
   - Mitigation: enforce syllabus-ref mapping before snippet approval.

3. **Risk:** New type constraints reduce generation throughput.
   - Mitigation: phased thresholds (strict final target, gradual rollout).

4. **Risk:** Ranking favors verbosity over reasoning.
   - Mitigation: weight dependency reasoning and anti-pattern checks above stem length.

## 9) Immediate next 5 tasks (execution starter)

1. Create `config/difficulty_rubric.yaml` skeleton with scoring weights.
2. Implement `scripts/assess_question_difficulty.py` MVP with JSON/CSV outputs.
3. Patch generation prompt and validation checklist for hard-first constraints.
4. Add rubric execution step to README workflow commands.
5. Run pilot on last 2-3 batches and produce first difficulty audit report.

---

This plan explicitly allows question-type evolution and pipeline changes while preserving one strict boundary: all assessed knowledge and scenarios must map back to `data/syllabus_new.md`.
