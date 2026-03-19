# Source Inventory (Provenance Map)

This file maps each export artifact to its source path at the time of export packaging.

| Export file | Source path |
|---|---|
| `10_difficulty_rubric.yaml` | `backend/config/difficulty_rubric.yaml` |
| `11_assess_question_difficulty.py` | `backend/scripts/quality/assess_question_difficulty.py` |
| `12_generation_prompt_template.md` | `backend/config/prompts/generation_prompt_template.md` |
| `13_validation_checklist.md` | `backend/config/validation_checklist.md` |
| `14_question_answer_rubric.yaml` | `backend/config/question_answer_rubric.yaml` |
| `15_glossary_rubric.yaml` | `backend/config/glossary_rubric.yaml` |
| `16_validate_batch.py` | `backend/scripts/quality/validate_batch.py` |
| `17_audit_question_quality.py` | `backend/scripts/quality/audit_question_quality.py` |
| `18_check_answer_distribution_health.py` | `backend/scripts/quality/check_answer_distribution_health.py` |
| `19_report_question_bank_quality.py` | `backend/scripts/quality/report_question_bank_quality.py` |
| `20_definition_quality_rubric.md` | `data/glossary/working_files/definition_quality_rubric.md` |
| `21_test_glossary_definition_quality.py` | `frontend/tests/test_glossary_definition_quality.py` |
| `22_deep-research-report-1.md` | `backend/research_exports/20260304_102745_research_export_1/deep-research-report-1.md` |
| `23_deep-research-report-2.md` | `backend/research_exports/20260304_102752_research_export_2/deep-research-report-2.md` |
| `24_independent_review.md` | `backend/research_exports/20260304_102752_research_export_2/independent_review.md` |
| `25_question_difficulty_summary_verified.md` | `backend/reports/question_difficulty_summary_verified.md` |
| `26_question_quality_dashboard_verified.md` | `backend/reports/question_quality_dashboard_verified.md` |
| `27_question_difficulty_audit_verified.csv` | `backend/reports/question_difficulty_audit_verified.csv` |
| `28_question_difficulty_trends_verified.csv` | `backend/reports/question_difficulty_trends_verified.csv` |
| `29_syllabus.md` | `data/syllabus.md` |
| `30_question_type_style_guide.md` | `data/question_type_style_guide.md` |

## Notes

- Files `01` through `06` are explanatory docs written specifically for this export.
- Files `10` and above are direct snapshots from live project sources.
