# Backend README

`backend/` is the operational layer of `azure_ai_ml_study`. It supports LLM-assisted question generation, quality governance, rewrite/calibration cycles, and canonical storage in `backend/question_bank.db`.

This README covers:
- how backend fits into the project,
- the operational flows (generate, rewrite, export),
- the command sequence for runtime execution,
- a full reference of config/docs files and all scripts.

## Contents

1. [Purpose And Scope](#purpose-and-scope)
2. [Operational Flows](#operational-flows)
3. [Blind Split Runtime Model](#blind-split-runtime-model)
4. [Hard Runtime Contract (Acceptance Mode)](#hard-runtime-contract-acceptance-mode)
5. [Runtime Flow A: Generate And Integrate New Questions](#runtime-flow-a-generate-and-integrate-new-questions)
6. [Runtime Flow B: Rewrite And Calibration](#runtime-flow-b-rewrite-and-calibration)
7. [Runtime Flow C: Export And Study Delivery](#runtime-flow-c-export-and-study-delivery)
8. [Runtime Options](#runtime-options)
9. [Repository Reference](#repository-reference)
10. [Full Script Registry](#full-script-registry)

## Purpose And Scope

- Canonical source of truth: `backend/question_bank.db`.
- LLM generation contracts and operator playbooks: `backend/docs/...`.
- Runtime scoring/gating config: `backend/config/...`.
- Execution logic: `backend/scripts/...`.
- File outputs: `backend/reports/...` (when file persistence is enabled).

## Operational Flows

| Flow | Use when | Primary outputs |
|---|---|---|
| Flow A: Generate + integrate | Creating new questions from prompt contracts and integrating into canonical DB | Validated batch, gate reports, updated canonical DB, telemetry |
| Flow B: Rewrite + calibration | Improving low-quality or failed items already in DB | Calibration queue, rewrite worklist, applied rewrites, refreshed gates |
| Flow C: Export + delivery | Producing study-ready artifacts from canonical DB | CSV exports, markdown exports, filtered query slices |
| Optional governance/reconciliation | Verifying migration/acceptance or handling legacy lineage | Acceptance checks, reconciliation/backfill artifacts |

## Blind Split Runtime Model

Canonical `backend/` stays the source of truth for human editing. AI runtime should use filtered fresh-copy workspaces:

- `backend/generator_workspace`
- `backend/evaluator_workspace`
- `backend/handoff_artifacts` (transfer layer only; not an AI reasoning workspace)

Build and preflight commands:

```powershell
python backend\scripts\build\build_generator_workspace.py --workspace-root .
python backend\scripts\build\build_evaluator_workspace.py --workspace-root .
python backend\scripts\governance\validate_generator_visibility.py --workspace-root .
python backend\scripts\governance\clean_handoff_artifacts.py --workspace-root .
```

Role contract:
- Generator uses `data/syllabus.md` and `data/question_type_style_guide.md` (runtime source paths).
- Evaluator/expander can access rubrics, thresholds, and diagnostics.
- Generator workspace must not contain scoring rubrics, diagnostics, or issue logs.

## Hard Runtime Contract (Acceptance Mode)

Acceptance evidence is valid only for orchestrated runs. Use this entrypoint for acceptance cycles:

```powershell
python backend\scripts\pipeline\run_orchestrated_cycle.py `
  --workspace-root . `
  --questions <questions.md> `
  --key <answer_key.csv>
```

Hard rules:
- Acceptance runs must be orchestrated (`run_mode=orchestrated`, `orchestrator_enforced=true`).
- Downstream acceptance commands hard-fail without signed run context (`run_id`, `scope`, `threshold_set`, `contract_version`, signature).
- `backend/config/pipeline_policy.yaml` is hash-checked per run; mismatch blocks execution.
- Stage order is fail-fast and enforced:
  - workspace/preflight -> shell validate -> shell handoff -> final validate -> gates -> curation -> exemplar -> export/sync -> decision snapshot -> issue register
- Manual override disqualifies clean-cycle status and resets streak progression.
- Missing accepted-pool provenance forces `decision_status=blocked`.

## Runtime Flow A: Generate And Integrate New Questions

### Step 0: Author the batch (LLM/operator step)

Use these generation contracts:
- `backend/docs/prompts/generation_prompt_template.md`
- `backend/docs/validation_checklist.md`
- `backend/docs/question_blueprint.yaml`
- `data/question_type_style_guide.md`
- `data/syllabus.md`

Expected outputs:
- `..._questions.md`
- `..._answer_key.csv`

### Step 1: Validate batch structure

```powershell
python backend\scripts\quality\validate_batch.py --questions <questions.md> --key <answer_key.csv> --stage shell
```

Promote validated shell artifacts into handoff:

```powershell
python backend\scripts\governance\promote_shell_batch.py `
  --workspace-root . `
  --questions <questions.md> `
  --key <answer_key.csv>
```

### Step 2: Sync canonical DB

```powershell
python backend\scripts\db\sync_question_bank_to_sqlite.py --workspace-root .
```

Optional flags:
- `--legacy-import-from-batches`
- `--skip-reconciliation`
- `--skip-markdown-sync`

### Step 3: Run quality gates

After instructional expansion, run final-stage validation before gates:

```powershell
python backend\scripts\quality\validate_batch.py --questions <questions.md> --key <answer_key.csv> --stage final
```

Content quality gate:

```powershell
python backend\scripts\quality\run_content_quality_gate.py `
  --workspace-root . `
  --bank-db backend/question_bank.db `
  --question-rubric-yaml backend/config/question_answer_rubric.yaml `
  --glossary-rubric-yaml backend/config/glossary_rubric.yaml `
  --glossary-md data/glossary/glossary.md `
  --term-refs-json data/glossary/term_refs.json `
  --syllabus data/syllabus.md `
  --out-question-csv backend/reports/question_answer_quality_gate.csv `
  --out-glossary-csv backend/reports/glossary_quality_gate.csv `
  --out-summary-md backend/reports/content_quality_gate_summary.md `
  --persist-mode both
```

Difficulty gate:

```powershell
python backend\scripts\quality\assess_question_difficulty.py `
  --workspace-root . `
  --bank-db backend/question_bank.db `
  --rubric-yaml backend/config/difficulty_rubric.yaml `
  --out-csv backend/reports/question_difficulty_audit.csv `
  --out-summary-md backend/reports/question_difficulty_summary.md `
  --persist-mode both
```

Answer distribution health:

```powershell
python backend\scripts\quality\check_answer_distribution_health.py `
  --workspace-root . `
  --bank-db backend/question_bank.db
```

### Step 4: Refresh telemetry outputs

```powershell
python backend\scripts\quality\report_question_bank_quality.py `
  --workspace-root . `
  --bank-db backend/question_bank.db `
  --difficulty-audit-csv backend/reports/question_difficulty_audit.csv `
  --duplicates-exact-csv backend/reports/question_bank_duplicates_exact.csv `
  --duplicates-smart-csv backend/reports/question_bank_duplicates_smart.csv `
  --out-dashboard-md backend/reports/question_quality_dashboard.md `
  --out-trends-csv backend/reports/question_difficulty_trends.csv `
  --persist-mode both
```

### Step 5: Optional governance checks

```powershell
python backend\scripts\governance\check_db_overhaul_acceptance.py --workspace-root .
```

```powershell
python backend\scripts\quality\check_curation_balance_regression.py `
  --workspace-root . `
  --bank-db backend/question_bank.db
```

Decision snapshot / clean-cycle tracking:

```powershell
python backend\scripts\governance\build_decision_snapshot.py `
  --workspace-root . `
  --blind-preflight-passed `
  --content-eligibility-enforced
```

## Runtime Flow B: Rewrite And Calibration

### Step 1: Build calibration queue

```powershell
python backend\scripts\calibration\run_calibration_round.py `
  --workspace-root . `
  --persist-mode both
```

### Step 2: Build DB rewrite worklist

```powershell
python backend\scripts\calibration\build_db_rewrite_worklist.py `
  --workspace-root . `
  --queue-csv backend/reports/question_calibration_queue.csv `
  --bank-db backend/question_bank.db `
  --top-n 10 `
  --out-csv backend/reports/db_rewrite_worklist.csv `
  --out-md backend/reports/db_rewrite_worklist.md
```

### Step 3: Apply worklist

Dry run:

```powershell
python backend\scripts\calibration\apply_db_rewrite_worklist.py `
  --workspace-root . `
  --bank-db backend/question_bank.db `
  --in-csv backend/reports/db_rewrite_worklist.csv
```

Apply:

```powershell
python backend\scripts\calibration\apply_db_rewrite_worklist.py `
  --workspace-root . `
  --bank-db backend/question_bank.db `
  --in-csv backend/reports/db_rewrite_worklist.csv `
  --apply
```

### Step 4: Re-run Flow A gates

After applying rewrites, run Flow A Step 3 and Step 4 again.

## Runtime Flow C: Export And Study Delivery

Full CSV export:

```powershell
python backend\scripts\export\export_question_bank_csv_from_sqlite.py `
  --workspace-root . `
  --in-db backend/question_bank.db `
  --out-csv ("backend/reports/export/{0}_question_bank_export.csv" -f (Get-Date -Format 'yyyyMMdd_HHmmss')) `
  --persist-mode both
```

By default, exports are content-eligibility filtered (content pass + warning-light). Use `--allow-admin-override` or `--no-require-content-eligibility` only for controlled diagnostics.

Filtered query export:

```powershell
python backend\scripts\export\export_question_bank_query.py `
  --workspace-root . `
  --in-db backend/question_bank.db `
  --section-number 2 `
  --question-type SingleSelect `
  --count 25 `
  --format md `
  --out backend/reports/export/question_bank_section2_singleselect.md `
  --persist-mode both
```

Sync retrieval markdown:

```powershell
python backend\scripts\export\export_question_bank_markdown.py `
  --workspace-root . `
  --in-db backend/question_bank.db `
  --out-md data/question_bank.md `
  --persist-mode both
```

## Runtime Options

### `--persist-mode`

Most reporting scripts support:
- `db-only` (default): write report content into DB report store tables,
- `file-only`: write report files only,
- `both`: write to DB and files.

For file output in the current layout, target:
- `backend/reports`
- `backend/reports/export`

### Runtime notes

- Flow A is the standard generation/integration cycle.
- Flow B is for rewrite/recovery cycles on existing canonical rows.
- Flow C is for consumable exports from canonical DB.

## Scoring Mathematics And Check Functions (Current Logic)

This section is intentionally limited to the currently implemented runtime logic in `backend/config/*.yaml` and `backend/scripts/**/*.py`.

### 1) Notation

- `q`: one question row.
- `t`: one glossary term entry.
- `I(condition)`: indicator function (`1` if true, else `0`).
- `cap_w(x)`: cap score `x` to the configured weight for that dimension.

### 2) Difficulty model (`quality/assess_question_difficulty.py`)

Composite score:

`D(q) = CD + DP + OP + DR + RC + AC`

With:
- `CD` (constraint density), where `r = number_of_requirement_fragments` after connector splitting:
  - `CD = 1` if `r <= 1`
  - `CD = 3` if `r = 2`
  - `CD = 4` if `r = 3`
  - `CD = 5` if `r >= 4`
- `DP` (distractor plausibility):
  - if `option_count < 2`, set anti-pattern `MISSING_OPTIONS` and `DP = 0`
  - structural types (`YesNo`, `DragDropReorder`, `DragDropMatching`, `HotspotCodeCompletion`):
    - `DP = 3` if `option_count <= 2`, else `DP = 5`
  - non-structural option types:
    - `sim_i = |C ∩ W_i| / |C ∪ W_i|`
    - `avg_sim = mean(sim_i over wrong options)`
    - `DP = 1` and warning `THROWAWAY_DISTRACTOR` if `avg_sim < 0.03`
    - `DP = 3` if `0.03 <= avg_sim < 0.08`
    - `DP = 5` if `avg_sim >= 0.08`
- `OP` (option parallelism), with `ratio = min(option_char_len) / max(option_char_len)`:
  - `OP = 1` + warning `LOW_PARALLELISM` if `ratio < 0.25`
  - `OP = 3` + warning `LOW_PARALLELISM` if `0.25 <= ratio < 0.45`
  - `OP = 5` if `ratio >= 0.45`
- `DR` (dependency reasoning):
  - `DR = min(5, min(3, r) + type_bonus)`
  - type bonuses: `SingleSelect=0`, `MultiSelect=1`, `DragDropReorder=1`, `DragDropMatching=1`, `HotspotCodeCompletion=2`, `YesNo=0`
- `RC` (realistic context), with `hits = scenario_token_hits + 2*I(code_fence_present)`:
  - `RC = 1` if `hits <= 0`
  - `RC = 3` if `hits = 1`
  - `RC = 5` if `hits >= 2`
- `AC` (ambiguity control):
  - start `AC = 5`
  - subtract `2` if stem contains `always` or `never`
  - subtract `1` if stem has more than one question mark
  - subtract `1` if stem length `< 80`
  - floor at `1`

Thresholding:
- global pass threshold: `21`
- per-type minimum:
  - `SingleSelect=22`
  - `MultiSelect=23`
  - `DragDropReorder=22`
  - `DragDropMatching=22`
  - `HotspotCodeCompletion=24`
  - `YesNo=21`
- `required(q) = max(21, per_type_min[q.question_type])`

Pass logic:
- `pass_difficulty(q) = I(D(q) >= required(q) and no_hard_fail_anti_pattern)`
- hard-fail anti-pattern set (runtime): `ONE_OPTION_COVERS_ALL`, `MISSING_OPTIONS`, `ALL_OR_NONE_OPTION`

Difficulty levels:
- `L1: 0..10`
- `L2: 11..15`
- `L3: 16..20`
- `L4: 21..25`
- `L5: 26..30`

### 3) Question-answer quality model (`quality/run_content_quality_gate.py`)

Total score:

`Q(q) = S + O + K + WC + WO + CA + CL`

Where the weighted dimensions are from `config/question_answer_rubric.yaml`:
- `S` stem context/constraints (weight 5)
- `O` option quality/parallelism (weight 5)
- `K` key-option alignment (weight 5)
- `WC` Why Correct depth (weight 7)
- `WO` Why Others coverage (weight 7)
- `CA` Concept Anchor instructional value (weight 6)
- `CL` clarity/precision/auditability (weight 5)

Implemented subscore functions:
- `S = cap_5(stem_bucket + connector_bucket + 1)`
  - `stem_bucket = 2` if stem words `>= 75`, else `1` if `>= 45`, else `0`
  - `connector_bucket = 2` if connector count `>= 2`, else `1` if `=1`, else `0`
- `O`:
  - option-based types (`SingleSelect`, `MultiSelect`, `YesNo`):
    - `len_term = 2` if option word-length ratio `>= 0.35`, else `1` if `>= 0.2`, else `0`
    - `overlap_term = 2` if key-vs-nonkey token overlap ratio `>= 0.67`, else `1` if `> 0`, else `0`
    - `O = cap_5(len_term + overlap_term + 1)`
  - non-option-based types:
    - `O = weight_O`
- `K`:
  - `K = weight_K` if no hard-fail code; else `K = 0`
- `WC = cap_7(words_term + paragraphs_term + novelty_term)`
  - `words_term = 3` if Why Correct words `>= 120`, else `2` if `>= 80`, else `1` if `>= 40`, else `0`
  - `paragraphs_term = 2` if paragraph count `>= 2`, else `1`
  - `novelty_term = 2` if lexical novelty vs stem `>= 20`, else `1`
- `WO = cap_7(words_term + coverage_term + causal_term)`
  - `words_term = 2` if Why Others words `>= 100`, else `1` if `>= 60`, else `0`
  - `coverage_term = 3` if non-key label coverage `= 1.0`, else `2` if `>= 0.67`, else `1` if `> 0`, else `0`
  - `causal_term = 2` if causal tokens present (`because|introduces|causes|fails|breaks|conflicts|violates`), else `0`
- `CA = cap_6(words_term + operational_term + structure_term)`
  - `words_term = 2` if Concept Anchor words `>= 40`, else `1` if `>= 25`, else `0`
  - `operational_term = 2` if operational tokens present (`when|if|rule|checklist|ensure|verify|keep|change|use|evaluate`), else `0`
  - `structure_term = 2` if list/line-break markers detected, else `0`
- `CL = max(0, weight_CL - min(3, generic_phrase_hits) - 2*I(CORRECT_OPTION_MENTIONED_AS_WRONG))`

Question hard-fail codes:
- `MISSING_RATIONALE_SECTION`
- `KEY_CARDINALITY_MISMATCH`
- `CORRECT_OPTION_MENTIONED_AS_WRONG`
- `NONEXISTENT_OPTION_LABEL_REFERENCED`

Question pass condition:
- threshold from rubric: `Q >= 32`
- `pass_quality(q) = I(Q(q) >= 32 and no_hard_fail_code)`

### 4) Glossary quality model (`quality/run_content_quality_gate.py`)

Entry score:

`G(t) = SR + LD + EX + FM + AL`

Weights from `config/glossary_rubric.yaml`:
- `SR` shorthand recall trigger (5)
- `LD` longhand conceptual depth (7)
- `EX` operational example quality (6)
- `FM` failure mode coverage (6)
- `AL` syllabus alignment/relevance (6)

Implemented subscore functions:
- `SR` (uses shorthand word count `sw`, min/max from rubric: `18..55`):
  - `SR = 5` if `18 <= sw <= 55`
  - `SR = max(1, 5-2)` if `sw >= max(8, floor(18/2))`
  - else `SR = 0`
- `LD` (uses longhand word count `lw`, min from rubric: `120`):
  - `LD = 7` if `lw >= 120`
  - `LD = max(2, 7-2)` if `lw >= 80`
  - `LD = max(1, 7-4)` if `lw >= 40`
  - else `LD = 0`
- `EX = 6*I(any configured example token appears in longhand)`
- `FM = 6*I(any configured failure-mode token appears in longhand)`
- `AL = min(6, 3*I(mapped_ref intersects syllabus_refs) + 3*I(mapped_ref intersects refs_used_by_questions))`

Glossary pass condition:
- threshold from rubric: `G >= 24`
- `pass_glossary(t) = I(G(t) >= 24 and no_glossary_hard_fail)`

Glossary hard-fails:
- rubric declares: `EMPTY_TERM_ENTRY`, `DEFINITION_INCORRECT`, `OFF_SYLLABUS_CLAIMS`, `CONTRADICTS_CANONICAL_WORKFLOW`
- current gate implementation can emit all configured codes when trigger conditions are met (including ref-mapping and contradiction checks).

### 5) Content gate verdict (`quality/run_content_quality_gate.py`)

Let:
- `q_rate = 100 * question_passed / total_questions`
- `g_rate = 100 * glossary_passed / total_glossary_entries`
- `align_rate = 100 * (total_questions - no_match_questions) / total_questions`

Default runtime thresholds:
- `min_question_pass_rate = 90`
- `min_glossary_pass_rate = 75`
- `min_question_alignment_rate = 99`

Gate status:
- `content_gate_pass = I(q_rate >= 90 and g_rate >= 75 and align_rate >= 99)`

### 6) Answer distribution health (`quality/check_answer_distribution_health.py`)

For any label bucket:

`pct(label) = 100 * count(label) / total_tokens_in_bucket`

Default minima:
- SingleSelect labels (`A,B,C,D`): each `>= 15%`
- MultiSelect token labels (`A,B,C,D`): each `>= 15%`
- Hotspot token labels (`A,B`): each `>= 20%`

Default `A` caps:
- overall option tokens: `A <= 45%`
- SingleSelect: `A <= 35%`
- MultiSelect tokens: `A <= 35%`
- Hotspot tokens: `A <= 55%`

Verdict:

`distribution_pass = I(all_uniform_min_checks and all_A_caps)`

### 7) Curation and ranking (`scripts/curate_question_bank.py`)

Base quality:

`quality_score(q) = type_weight + length_score + code_bonus + multi_subsection_bonus`

Where:
- `type_weight`:
  - `HotspotCodeCompletion=20`
  - `DragDropReorder=16`
  - `DragDropMatching=14`
  - `MultiSelect=12`
  - `SingleSelect=10`
  - `YesNo=8`
- `length_score = floor(min(len(stem_normalized), 260) / 10)`
- `code_bonus = 12` if stem contains code fence, else `0`
- `multi_subsection_bonus = 6` if `subsection_refs` contains `|`, else `0`

Composite rank score:

`composite(q) = quality_score(q) + difficulty_weight*difficulty_score - hard_fail_penalty*I(has_anti_patterns) + 5*I(difficulty_pass)`

Default ranking parameters:
- `difficulty_weight = 2`
- `hard_fail_penalty = 60`

Rewrite priority:
- `none` if `difficulty_pass=true`
- `high` if failed and anti-pattern present
- `medium` if failed and `SCORE_BELOW_THRESHOLD` present
- `low` otherwise

Optional balanced top-window ranking (enabled by default):
- `section_cap = ceil(balance_window / section_count) + section_cap_slack`
- `type_cap = ceil(balance_window / type_count) + type_cap_slack`
- defaults: `balance_window=20`, `section_cap_slack=0`, `type_cap_slack=1`

### 8) Telemetry metrics (`quality/report_question_bank_quality.py`)

- `hardness_pass_rate = 100 * passed_count / total_scored`
- `integrity_adjusted_pass_rate = 100 * integrity_passed_count / total_scored`
  - integrity pass excludes rows with warning `THROWAWAY_DISTRACTOR`
- `mean_difficulty = mean(difficulty_scores)`
- `median_difficulty = median(difficulty_scores)`
- `short_stem_rate = 100 * short_stem_count / total_scored`
- `exact_duplicate_rate = 100 * exact_duplicate_rows / total_bank_rows`
- `near_duplicate_rate = 100 * smart_duplicate_rows / total_bank_rows`

### 9) Flow-to-artifact usage matrix (A/B/C)

Legend:
- `Primary`: core artifact for the flow.
- `Optional`: useful/supporting, but not required on every run.
- `No`: not used by that flow.

| Artifact | Script-consumed at runtime | Flow A (Generate/Integrate) | Flow B (Rewrite/Calibration) | Flow C (Export/Delivery) | Role |
|---|---|---|---|---|---|
| `backend/config/difficulty_rubric.yaml` | Yes | Primary | Primary | No | Difficulty scoring thresholds and anti-pattern hard-fail set. |
| `backend/config/glossary_rubric.yaml` | Yes | Primary | Primary | No | Glossary quality scoring thresholds/weights. |
| `backend/config/lab_snippet_catalog.json` | Yes | Optional | Primary | No | Lab-grounded snippet realism support used in calibration/rewrite cycles. |
| `backend/config/question_answer_rubric.yaml` | Yes | Primary | Primary | No | Question-answer rationale quality scoring thresholds/weights. |
| `backend/config/syllabus_reference_map.csv` | Supporting/generated | Optional | Optional | No | Frozen syllabus map reference artifact. |
| `backend/config/syllabus_reference_map.json` | Supporting/generated | Optional | Optional | No | Frozen syllabus map reference artifact. |
| `backend/docs/prompts/delivery_prompt_template.md` | No (guidance) | No | No | Primary | Prompt contract for delivery/quiz mode from existing bank. |
| `backend/docs/prompts/generation_prompt_template.md` | No (guidance) | Primary | Optional | No | Prompt contract for generating new question batches. |
| `backend/docs/prompts/hardening_examples.md` | No (guidance) | Optional | Primary | No | Rewrite hardening patterns for stronger question quality. |
| `backend/docs/question_blueprint.yaml` | No (guidance) | Primary | Optional | No | Generation distribution/mix policy (sections, difficulty, types). |
| `backend/docs/question_generation_rewrite_playbook.md` | No (guidance) | Optional | Primary | No | Rewrite operations contract and chunked remediation workflow. |
| `backend/docs/validation_checklist.md` | No (guidance) | Primary | Primary | No | Human/LLM acceptance checklist before integration. |
| `backend/question_bank.db` | Yes | Primary | Primary | Primary | Canonical source of truth consumed by export/delivery scripts. |

### 10) Source document corpus used for this math section (current logic only)

Normative current implementation sources:
- `backend/config/difficulty_rubric.yaml`
- `backend/config/question_answer_rubric.yaml`
- `backend/config/glossary_rubric.yaml`
- `backend/scripts/quality/assess_question_difficulty.py`
- `backend/scripts/quality/run_content_quality_gate.py`
- `backend/scripts/quality/check_answer_distribution_health.py`
- `backend/scripts/curate_question_bank.py`

## Repository Reference

### Folder map

| Path | Role |
|---|---|
| `backend/config/` | Runtime rubrics and supporting generated maps |
| `backend/docs/` | Generation policy docs, validation checklist, rewrite playbook |
| `backend/docs/prompts/` | Authoring and delivery prompt templates |
| `backend/scripts/` | All executable backend automation scripts |
| `backend/reports/` | Gate outputs, dashboards, trends, and export artifacts |
| `backend/question_bank.db` | Canonical question bank database |

### `backend/config` file reference

| File | Script-used | Purpose |
|---|---|---|
| `difficulty_rubric.yaml` | Yes | Difficulty scoring model, thresholds, hard-fail anti-patterns (`quality/assess_question_difficulty.py`). |
| `question_answer_rubric.yaml` | Yes | Rationale quality rubric for question-answer evaluation (`quality/run_content_quality_gate.py`). |
| `glossary_rubric.yaml` | Yes | Glossary quality rubric (`quality/run_content_quality_gate.py`). |
| `lab_snippet_catalog.json` | Yes | Syllabus-mapped lab snippets used by calibration/rewrite workflows (`calibration/run_calibration_round.py`). |
| `syllabus_reference_map.json` | Supporting/generated | Frozen syllabus reference map generated by `build/freeze_syllabus_reference_map.py`. |
| `syllabus_reference_map.csv` | Supporting/generated | CSV representation of frozen syllabus reference map. |

### `backend/docs` file reference

| File | Script-used | Purpose |
|---|---|---|
| `question_blueprint.yaml` | No (guidance) | Question generation distribution policy (sections, difficulty, question types). |
| `validation_checklist.md` | No (guidance) | Operator acceptance checklist for generation and integration. |
| `question_generation_rewrite_playbook.md` | No (guidance) | Rewrite/recovery operating playbook. |

### `backend/docs/prompts` file reference

| File | Script-used | Purpose |
|---|---|---|
| `generation_prompt_template.md` | No (guidance) | Prompt template for producing new question batches. |
| `delivery_prompt_template.md` | No (guidance) | Prompt template for delivery/review mode from existing bank. |
| `hardening_examples.md` | No (guidance) | Hardening examples for rewriting weak questions into stronger items. |

## Full Script Registry

### Root scripts

| Script | Purpose |
|---|---|
| `build_question_bank.py` | Legacy raw-bank builder: parses batch markdown and answer keys, emits raw bank and duplicate diagnostics. |
| `curate_question_bank.py` | Curates bank output by resolving duplicates, enforcing content eligibility, and emitting rewrite/advisory/quarantine routing metadata. |

### `scripts/build`

| Script | Purpose |
|---|---|
| `build/build_generator_workspace.py` | Builds filtered generator workspace (fresh copy per run). |
| `build/build_evaluator_workspace.py` | Builds filtered evaluator workspace (fresh copy per run). |
| `build/build_exemplar_pack.py` | Builds strict exemplar pack from content-pass, warning-light, non-duplicate rows. |
| `build/build_lab_snippet_catalog.py` | Builds `backend/config/lab_snippet_catalog.json` from lab content and syllabus overlap. |
| `build/build_tool_service_inventory.py` | Builds tool/service inventory from syllabus and lab content. |
| `build/freeze_syllabus_reference_map.py` | Freezes syllabus sub-subsection metadata into JSON and CSV maps. |

### `scripts/calibration`

| Script | Purpose |
|---|---|
| `calibration/apply_db_rewrite_worklist.py` | Applies approved rewrite worklist updates to canonical DB rows. |
| `calibration/build_calibration_rewrite_pack.py` | Builds rewrite pack markdown from calibration queue artifacts. |
| `calibration/build_db_rewrite_worklist.py` | Builds DB rewrite worklist CSV/markdown from calibration queue. |
| `calibration/build_deep_research_rewrite_prompts.py` | Generates targeted rewrite prompts aligned to deep research findings. |
| `calibration/run_calibration_round.py` | Runs a calibration round and produces queue and summary outputs. |
| `calibration/update_calibration_history.py` | Appends calibration run metrics to historical tracking artifacts. |

### `scripts/db`

| Script | Purpose |
|---|---|
| `db/migrate_add_feedback.py` | Adds base `question_feedback` schema/table support. |
| `db/migrate_db_overhaul_v1.py` | Applies DB overhaul v1 schema migration. |
| `db/migrate_db_overhaul_v2_rewrite_worklist.py` | Applies DB overhaul v2 rewrite-worklist normalization migration. |
| `db/migrate_feedback_categories_tags.py` | Adds feedback category/tag schema elements. |
| `db/migrate_feedback_definition_terms.py` | Adds definition-term feedback schema/table support. |
| `db/sync_question_bank_to_sqlite.py` | Orchestrates DB sync: migrations, optional legacy import/reconciliation, and markdown sync. |

### `scripts/export`

| Script | Purpose |
|---|---|
| `export/export_question_bank_csv_from_sqlite.py` | Exports canonical question rows from SQLite to CSV. |
| `export/export_question_bank_markdown.py` | Exports canonical question bank from DB to markdown retrieval format. |
| `export/export_question_bank_query.py` | Produces filtered/query-driven exports from canonical DB. |

### `scripts/governance`

| Script | Purpose |
|---|---|
| `governance/backfill_bank_runs_from_archive_manifest.py` | Backfills `bank_runs` lineage records from archived manifest CSV files. |
| `governance/build_decision_snapshot.py` | Creates decision snapshot and tracks clean-cycle streak metrics. |
| `governance/build_issue_register.py` | Builds canonical issue register (latest + run copy) with normalized schema fields. |
| `governance/check_db_overhaul_acceptance.py` | Runs DB overhaul acceptance checks over schema/data/report conditions. |
| `governance/clean_handoff_artifacts.py` | Cleans and resets the handoff artifact area layout. |
| `governance/promote_shell_batch.py` | Promotes shell questions/key artifacts into handoff inbox for staged processing. |
| `governance/sync_final_candidates.py` | Syncs final candidates from handoff into canonical reports target. |
| `governance/validate_generator_visibility.py` | Fails preflight when restricted scoring/diagnostic artifacts leak into generator workspace. |

### `scripts/quality`

| Script | Purpose |
|---|---|
| `quality/assess_question_difficulty.py` | Scores difficulty from rubric and emits audit/summary outputs. |
| `quality/audit_question_quality.py` | Audits canonical questions for formatting/instruction/rationale quality issues. |
| `quality/check_answer_distribution_health.py` | Checks answer-label distribution balance and reports underrepresented priorities. |
| `quality/check_curation_balance_regression.py` | Detects section/type balance regressions in curated windows. |
| `quality/detect_near_duplicates.py` | Runs deterministic near-duplicate scoring using policy windowing and thresholds. |
| `quality/report_question_bank_quality.py` | Generates quality dashboard and trends from gate and duplicate reports. |
| `quality/run_content_quality_gate.py` | Executes question-answer and glossary quality gates using rubric thresholds. |
| `quality/validate_batch.py` | Validates incoming batch question/key cardinality and anti-pattern rules (`--stage shell|final`). |

### `scripts/pipeline`

| Script | Purpose |
|---|---|
| `pipeline/run_orchestrated_cycle.py` | Mandatory acceptance orchestrator with fail-fast stage gating and signed run context. |
| `pipeline/runtime_contract.py` | Shared acceptance context signing, validation, stage-state, and policy hash enforcement helpers. |
| `pipeline/replay_hash.py` | Shared canonical replay-invariant hashing helpers for curation/export/sync. |
| `pipeline/check_acceptance_streak.py` | Acceptance harness check for required consecutive clean-cycle rows. |

### `scripts/reconciliation`

| Script | Purpose |
|---|---|
| `reconciliation/import_legacy_batches_to_db.py` | Imports legacy batch lineage/version records into canonical DB tables. |
| `reconciliation/reconcile_db_vs_legacy_batches.py` | Reconciles legacy batch IDs against canonical DB coverage snapshots. |
