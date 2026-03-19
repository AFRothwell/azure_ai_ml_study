# Export 3: Difficulty Science, Rubrics, and Quality Enforcement

This package is the third external-AI handoff bundle.

It is focused on:
- the mathematical and heuristic logic behind question difficulty scoring,
- the operational gate stack used to enforce question quality,
- the glossary quality framework,
- the latest verified metrics from the current pipeline.

## Why this export exists

You already have generation templates. This export provides the underlying scoring and governance system that determines whether generated questions are truly hard, valid, and instructionally useful.

## Suggested read order

1. `01_system_overview_and_read_order.md`
2. `02_difficulty_scoring_mathematics.md`
3. `03_question_quality_gate_stack.md`
4. `04_glossary_quality_framework.md`
5. `05_verified_metrics_snapshot.md`
6. `06_source_inventory.md`
7. Source files `10_*` onward as needed for exact implementation details

## Package structure

- Explanatory docs:
  - `01_system_overview_and_read_order.md`
  - `02_difficulty_scoring_mathematics.md`
  - `03_question_quality_gate_stack.md`
  - `04_glossary_quality_framework.md`
  - `05_verified_metrics_snapshot.md`
  - `06_source_inventory.md`
- Source snapshots:
  - `10_difficulty_rubric.yaml`
  - `11_assess_question_difficulty.py`
  - `12_generation_prompt_template.md`
  - `13_validation_checklist.md`
  - `14_question_answer_rubric.yaml`
  - `15_glossary_rubric.yaml`
  - `16_validate_batch.py`
  - `17_audit_question_quality.py`
  - `18_check_answer_distribution_health.py`
  - `19_report_question_bank_quality.py`
  - `20_definition_quality_rubric.md`
  - `21_test_glossary_definition_quality.py`
  - `22_deep-research-report-1.md`
  - `23_deep-research-report-2.md`
  - `24_independent_review.md`
  - `25_question_difficulty_summary_verified.md`
  - `26_question_quality_dashboard_verified.md`
  - `27_question_difficulty_audit_verified.csv`
  - `28_question_difficulty_trends_verified.csv`
  - `29_syllabus.md`
  - `30_question_type_style_guide.md`

## Intended use with another AI

Use this as evidence-backed context for:
- generating hard Microsoft-style Azure ML questions,
- auditing whether generated items are truly difficult (not just formatted correctly),
- improving glossary quality and relevance alignment,
- preserving consistency with your current DB-first governance model.
