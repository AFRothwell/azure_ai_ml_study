# GPT Study Dataset Export

- export_generated_utc: 2026-03-14 10:58:13Z
- source_db: `backend/question_bank.db`
- output_folder: `exports/20260314_105813_gpt-study-dataset`

## Contents

- `dataset/01_questions_current_part_01.md` .. `dataset/01_questions_current_part_04.md`
- `dataset/05_questions_deactivated_versions_part_01.md` .. `dataset/05_questions_deactivated_versions_part_04.md`
- `dataset/09_glossary.md`
- `dataset/10_question_type_style_guide.md`
- `dataset/11_syllabus.md`
- `dataset/12_how_to_use_in_gpt.md`

## Counts

- current questions: 220
- deactivated/historical versions: 374
- total question records exported: 594
- question markdown files: 8

## Format choices

- Markdown-first for reasoning quality.
- Chunked files to match practical multi-file upload limits.
- Stable section schema per question:
  - `Identity`
  - `Stem`
  - `Selection Instruction`
  - `Options`
  - `Correct`
  - `Explanation`
  - `Rationale Links`
