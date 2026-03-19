# Question Quality Gate Stack

Primary sources:
- `16_validate_batch.py`
- `17_audit_question_quality.py`
- `18_check_answer_distribution_health.py`
- `19_report_question_bank_quality.py`
- `12_generation_prompt_template.md`
- `13_validation_checklist.md`

## Gate 1: Structural validator (`validate_batch.py`)

What it enforces:
- question file and answer-key row alignment,
- valid `subsection_refs` token format (`x.x.x`, pipe-separated, no duplicates),
- instruction/cardinality correctness by question type,
- rationale section presence:
  - `Correct Answer:`
  - `Why Correct:`
  - `Why Others Are Wrong:`
  - `Concept Anchor:`
- presence of `rationale_links`.

Purpose:
- prevent schema/format errors from entering canonical data.

## Gate 2: Canonical quality audit (`audit_question_quality.py`)

What it enforces:
- syllabus reference existence,
- instruction-type compatibility,
- non-empty stems,
- rationale structural and depth checks.

Important quantitative checks:
- rationale minimum total words,
- minimum words in:
  - `Why Correct`
  - `Why Others Are Wrong`
  - `Concept Anchor`.

Purpose:
- enforce explanation quality and auditability, not just formatting.

## Gate 3: Difficulty gate (`assess_question_difficulty.py`)

What it enforces:
- 6-dimension difficulty scoring model (`0..30`),
- per-type required minimum thresholds,
- hard-fail anti-pattern logic,
- warnings for weak but non-blocking traits.

Purpose:
- ensure questions are cognitively hard, not merely valid.

## Gate 4: Answer-distribution health (`check_answer_distribution_health.py`)

What it enforces:
- minimum label representation percentages by type token set,
- max `A` concentration caps:
  - global option token cap,
  - per-type `A` caps for SingleSelect, MultiSelect, Hotspot.

Purpose:
- reduce key-position guessability bias and distribution skew.

## Gate 5: Telemetry and trend reporting (`report_question_bank_quality.py`)

What it computes:
- hardness pass rate,
- integrity-adjusted pass rate,
- mean/median difficulty,
- short-stem rate,
- duplicate/near-duplicate rates,
- section/type score distributions.

Purpose:
- provide quantitative evidence of quality progress and regressions over time.

## Calibration loop integration

When quality gaps remain:
- build rewrite worklist,
- apply targeted rewrites,
- rerun all gates,
- append trend/history records.

This creates a closed-loop quality-improvement cycle instead of one-pass generation.

## Why this stack is robust

It separates concerns:
- structural correctness,
- explanatory quality,
- cognitive hardness,
- anti-guessing distribution health,
- operational telemetry.

A question should pass all relevant layers to be considered production-ready.
