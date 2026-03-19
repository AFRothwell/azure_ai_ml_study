# System Overview and Read Order

## What this scoring system is

The question pipeline uses a DB-first quality architecture:

1. Validate structural correctness (`validate_batch.py`).
2. Audit canonical quality/rationale quality (`audit_question_quality.py`).
3. Score cognitive hardness (`assess_question_difficulty.py`) using a 6-dimension rubric.
4. Check answer-label distribution health (`check_answer_distribution_health.py`) to reduce guessability bias.
5. Build quality telemetry (`report_question_bank_quality.py`) and trend history.
6. Use rewrite/calibration rounds when gaps remain.

## Why this matters

A question can be structurally valid but still easy. This system separates:
- format correctness,
- explanation quality,
- actual cognitive hardness.

## Where the "science" is encoded

- Rubric and thresholds:
  - `10_difficulty_rubric.yaml`
- Scoring algorithm:
  - `11_assess_question_difficulty.py`
- Authoring contract:
  - `12_generation_prompt_template.md`
  - `13_validation_checklist.md`
- Answer explanation quality rubric:
  - `14_question_answer_rubric.yaml`
- Glossary quality rubric:
  - `15_glossary_rubric.yaml`

## Outcome evidence in this export

- Difficulty summary and dashboard:
  - `25_question_difficulty_summary_verified.md`
  - `26_question_quality_dashboard_verified.md`
- Per-question audit and trends:
  - `27_question_difficulty_audit_verified.csv`
  - `28_question_difficulty_trends_verified.csv`

## External-AI usage guidance

When asking another AI to generate questions, anchor it to:
- the scoring formula in `02_difficulty_scoring_mathematics.md`,
- required gate behavior in `03_question_quality_gate_stack.md`,
- glossary-quality constraints in `04_glossary_quality_framework.md`,
- scope/style constraints in:
  - `29_syllabus.md`
  - `30_question_type_style_guide.md`.
