# How To Use This Dataset In GPT

## Recommended upload batches

If your chat interface allows around 10 files per upload, use this pattern:

1. Upload all `01_questions_current_part_*` files + `09_glossary.md` + `10_question_type_style_guide.md`.
2. In a second upload, add `05_questions_deactivated_versions_part_*` + `11_syllabus.md`.

## Starter instruction you can paste

Use this dataset as the full study knowledge base.

Quiz me one question at a time.
Track my mistakes by question_type and subsection_refs.
Prioritize weak areas and previously missed concepts.
When I answer, give short feedback first, then a deeper explanation if I ask.

## File semantics

- `01_questions_current_part_*`: current canonical questions from `questions` table.
- `05_questions_deactivated_versions_part_*`: historical/deactivated versions from `question_versions` where `is_current=0`.
- `09_glossary.md`: concept definitions.
- `10_question_type_style_guide.md`: interaction-format spec.
- `11_syllabus.md`: exam scope map.

## Note on deactivated versions

Historical rows preserve stem/instruction/key/rationale, but option payload is not versioned in `question_versions`.
When shown, options are pulled from the current `questions` snapshot for the same `bank_question_id` and may differ from older versions.
