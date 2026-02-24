# Validation Checklist

Use this checklist before accepting a generated question set.

## Scope & labels

- [ ] Every referenced `Sub-subsection X.Y.Z: Title` exists verbatim in `study_materials/syllabus_new.md`.
- [ ] No out-of-scope tools/services are introduced.
- [ ] Coverage aligns with selected generation mode:
	- `full_exam_mix` -> exam-like section weighting (20/25/25/30)
	- `single_section_focus` -> 100% of items from the selected section only

## Template compliance

- [ ] Each question follows its exact type template from `study_materials/question_type_style_guide.md`.
- [ ] Selection instruction is present and cardinality is correct.
- [ ] No missing placeholders or malformed option labels.

## Answer key validation

- [ ] Separate answer-key file exists for the batch.
- [ ] Every question in the batch has exactly one corresponding answer-key row.
- [ ] `Select one answer.` questions have exactly one correct answer.
- [ ] `Select all that apply.` / `Select two answers.` questions have matching correct-answer counts.
- [ ] Drag/drop and matching items use explicit ordered/mapped key format.
- [ ] `subsection_refs` uses only pipe-separated `x.x.x` values, with no invalid tokens or duplicates.
- [ ] `rationale_text` is present for every question.
- [ ] `rationale_text` includes: Correct Answer, Why Correct, Why Others Are Wrong, Concept Anchor.
- [ ] `rationale_links` is present (use `[]` when no links are provided).

## Quality

- [ ] Distractors are plausible and same-family where relevant.
- [ ] No obvious throwaway options.
- [ ] Difficulty matches target mix.
- [ ] No duplicate or near-duplicate stems in the same batch.

## Code question quality

- [ ] Code items test realistic exam-relevant patterns.
- [ ] Code snippets are concise and syntactically coherent.
- [ ] Avoid trivia-only code questions.

## Output hygiene

- [ ] No answer keys/explanations in learner-facing question-only output.
- [ ] No meta commentary (e.g., "Style reference", process notes).
- [ ] Spacing/formatting is clean and consistent.
- [ ] `study_materials_new/question_bank.md` is regenerated from `azure_ai_ml_question_maker/manifests/question_bank.csv` after curation.

## Answer distribution health

- [ ] Before generation, run:
	`python azure_ai_ml_question_maker/scripts/check_answer_distribution_health.py --workspace-root . --bank-csv azure_ai_ml_question_maker/manifests/question_bank.csv`
- [ ] Use the `UNDERREPRESENTED_PRIORITY` output to bias new answer-key label placement for `SingleSelect`, `MultiSelect`, and `HotspotCodeCompletion`.
- [ ] After integration/curation, rerun the same health check and confirm status is `PASS` or improving toward pass.

## Automated gate (required)

- [ ] Run validator command:
	`python azure_ai_ml_question_maker/scripts/validate_batch.py --questions <questions.md> --key <answer_key.csv>`
- [ ] Validator returns `VALIDATION PASSED`.
