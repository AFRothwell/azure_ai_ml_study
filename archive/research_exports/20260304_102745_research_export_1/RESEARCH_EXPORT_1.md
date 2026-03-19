# Research Export (Compact, AI-Upload Friendly)

This package is intentionally compressed for upload limits.

## Package shape
- 1 main file (this file)
- 10 source files under `sources/`
- Total files: 11
- Format preference: Markdown-only

## What was removed on purpose
- Raw `.db` file
- App handoff docs (`SQLITE_HANDOVER`, `TEXTBOOK_APP_HANDOFF`)
- Per-item Q19 dump files
- Manifest/report files with little additional signal for difficulty redesign
- Raw Python script files (replaced with focused logic summaries)

## Why this is better for deep-research AI
- Less noise and no binary files.
- Core policy + enforcement logic + syllabus/style inputs are still present.
- Difficulty-specific profile is included as a compact evidence source.

## Upload priority order (if you can’t upload all 12)
1. `sources/01_question_blueprint.md`
2. `sources/02_validation_checklist.md`
3. `sources/03_generation_prompt_template.md`
4. `sources/05_validate_batch_logic.md`
5. `sources/06_audit_question_quality_logic.md`
6. `sources/07_curation_ranking_logic.md`
7. `sources/12_question_bank_difficulty_profile.md`
8. `sources/10_question_type_style_guide.md`
9. `sources/09_syllabus_scope.md`
10. `sources/11_project_instructions.md`

## Source file list
- `sources/01_question_blueprint.md`
- `sources/02_validation_checklist.md`
- `sources/03_generation_prompt_template.md`
- `sources/05_validate_batch_logic.md`
- `sources/06_audit_question_quality_logic.md`
- `sources/07_curation_ranking_logic.md`
- `sources/08_answer_distribution_health_logic.md`
- `sources/09_syllabus_scope.md`
- `sources/10_question_type_style_guide.md`
- `sources/11_project_instructions.md`
- `sources/12_question_bank_difficulty_profile.md`

## Core diagnosis (one-paragraph)
Current workflow has strong structural compliance checks (format, cardinality, refs, rationale sections) and useful answer-label balancing, but no hard automated gate that measures cognitive difficulty quality (plausible distractors, option parallelism, multi-step reasoning depth, and anti-patterns like obvious “do both requirements” dominance). As a result, easy-but-valid questions can pass all current gates.

## Suggested deep-research ask
Ask the external AI to design a measurable difficulty rubric and a new required gate that scores and fails low-hardness items by question type.
