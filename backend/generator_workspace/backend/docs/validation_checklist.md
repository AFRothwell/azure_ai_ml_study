# Validation Checklist

Use this checklist before accepting a generated question set.

## Scope & labels

- [ ] Every referenced `Sub-subsection X.Y.Z: Title` exists verbatim in `data/syllabus.md`.
- [ ] No out-of-scope tools/services are introduced.
- [ ] Coverage aligns with selected generation mode:
	- `full_exam_mix` -> exam-like section weighting (20/25/25/30)
	- `single_section_focus` -> 100% of items from the selected section only

## Template compliance

- [ ] Each question follows its exact type template from `data/question_type_style_guide.md`.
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

## Answer-detail rubric gate (required)

- [ ] `rationale_text` satisfies `backend/config/question_answer_rubric.yaml`.
- [ ] `Why Correct` includes deep causal explanation (minimum two paragraphs).
- [ ] `Why Others Are Wrong` evaluates non-key options explicitly for option-based items.
- [ ] No correct option label is described as wrong in `Why Others Are Wrong`.
- [ ] `Concept Anchor` gives a transferable operational rule/checklist (not just topic restatement).

## Quality

- [ ] Distractors are plausible and same-family where relevant.
- [ ] No obvious throwaway options.
- [ ] Difficulty matches target mix.
- [ ] No duplicate or near-duplicate stems in the same batch.
- [ ] Hard-target items include at least two independent constraints in the stem.
- [ ] Option-based items avoid `All of the above` / `None of the above`.
- [ ] At least two non-key options remain plausible after first-pass elimination.
- [ ] For `DragDropReorder`, each item has 5-7 steps and at least two steps are plausibly confusable.
- [ ] For `DragDropMatching`, each item has minimum 5 items and 5 targets in same domain family.
- [ ] For `YesNo`, each item uses compound conditions/trade-off framing (not single-fact definition checks).
- [ ] For `HotspotCodeCompletion`, snippet context is >=6 lines and blanks require flow/API reasoning.

## Code question quality

- [ ] Code items test realistic exam-relevant patterns.
- [ ] Code snippets are concise and syntactically coherent.
- [ ] Avoid trivia-only code questions.

## Lab-grounded realism (Phase 3)

- [ ] Snippet catalog exists and is refreshed when labs/syllabus inputs change:
	`python backend/scripts/build/build_lab_snippet_catalog.py --workspace-root . --labs-content-json tools/azure_ai_ml_lab_fetcher/labs_content_data.json --syllabus-md data/syllabus.md --out-json backend/config/lab_snippet_catalog.json`
- [ ] Scenario/code-heavy items are grounded in snippet patterns whose `syllabus_refs` overlap item `subsection_refs`.
- [ ] Adapted snippets preserve technical intent and remain exam-readable.
- [ ] No off-syllabus details are introduced from lab material.

## Glossary quality gate (required when glossary is updated)

- [ ] Updated glossary entries satisfy `backend/config/glossary_rubric.yaml`.
- [ ] Entries follow hierarchy: `### Term`, `## Shorthand`, `## Longhand`.
- [ ] Longhand includes at least one concrete example and one common failure mode.
- [ ] `data/glossary/term_refs.json` mapping is present/updated for changed terms.
- [ ] Concept selection favors exact subsection overlap first, then same-subtopic, then same-section fallback.

## Output hygiene

- [ ] No answer keys/explanations in learner-facing question-only output.
- [ ] No meta commentary (e.g., "Style reference", process notes).
- [ ] Spacing/formatting is clean and consistent.
- [ ] `data/question_bank.md` is regenerated from `backend/question_bank.db` after curation.

## Answer distribution health

- [ ] Before generation, run:
	`python backend/scripts/quality/check_answer_distribution_health.py --workspace-root . --bank-db backend/question_bank.db`
- [ ] Use the `UNDERREPRESENTED_PRIORITY` output to bias new answer-key label placement for `SingleSelect`, `MultiSelect`, and `HotspotCodeCompletion`.
- [ ] After integration/curation, rerun the same health check and confirm status is `PASS` or improving toward pass.

## Automated gate (required)

- [ ] Run validator command:
	`python backend/scripts/quality/validate_batch.py --questions <questions.md> --key <answer_key.csv>`
- [ ] Validator returns `VALIDATION PASSED`.

## Difficulty gate (required)

- [ ] Run difficulty audit command:
	`python backend/scripts/quality/assess_question_difficulty.py --workspace-root . --bank-db backend/question_bank.db --rubric-yaml backend/config/difficulty_rubric.yaml --out-csv backend/reports/question_difficulty_audit.csv --out-summary-md backend/reports/question_difficulty_summary.md`
- [ ] No `HARD_FAIL` anti-patterns remain (`ONE_OPTION_COVERS_ALL`, `MISSING_OPTIONS`, `ALL_OR_NONE_OPTION`).
- [ ] Batch pass rate moves toward or exceeds the hard threshold target in the rubric.
- [ ] `DragDropMatching`, `DragDropReorder`, and `YesNo` show non-zero pass rates in current evaluation cycle.

## Quality telemetry (required)

- [ ] Run quality telemetry command:
	`python backend/scripts/quality/report_question_bank_quality.py --workspace-root . --bank-db backend/question_bank.db --difficulty-audit-csv backend/reports/question_difficulty_audit.csv --duplicates-exact-csv backend/reports/question_bank_duplicates_exact.csv --duplicates-smart-csv backend/reports/question_bank_duplicates_smart.csv --out-dashboard-md backend/reports/question_quality_dashboard.md --out-trends-csv backend/reports/question_difficulty_trends.csv`
- [ ] `question_quality_dashboard.md` is updated in the current run.
- [ ] `question_difficulty_trends.csv` has a new appended row for the current run.

