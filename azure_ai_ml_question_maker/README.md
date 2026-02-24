# Azure AI/ML Question Maker

This workspace is dedicated to generating, validating, and tracking exam-style question banks.

## Goals

- Generate high-quality question batches from `study_materials/syllabus_new.md`.
- Enforce strict formatting and validation before accepting questions into a bank.
- Maintain balanced coverage across syllabus sections using exam-like weighting.

## Exam-like section weighting

- Section 1: 20%
- Section 2: 25%
- Section 3: 25%
- Section 4: 30%

## Folder layout

- `config/` generation blueprint and validation checklist
- `prompts/` reusable generation and delivery prompt templates
- `manifests/` core files (`question_bank.csv`, `bank_manifest.csv`, `review_log.csv`)
- `manifests/reports/` raw build output and duplicate analysis reports
- `batches/` generated question sets (versioned)

## Suggested workflow

1. Pick a batch size and run generation using `prompts/generation_prompt_template.md`.
2. Produce two outputs for each batch:
	 - question-only markdown file
	 - internal answer-key CSV file
3. Validate with `config/validation_checklist.md` (including answer-cardinality checks).
4. Run validator:
	- `python azure_ai_ml_question_maker/scripts/validate_batch.py --questions <questions.md> --key <answer_key.csv>`
	- The validator checks question-key mapping, answer cardinality by type/instruction, and `subsection_refs` format (`x.x.x` pipe-separated).
5. Record metadata in `manifests/bank_manifest.csv` only after validator pass.
6. Record failed/rejected items in `manifests/review_log.csv`.
7. Save accepted output in `batches/` with a timestamped filename.

## Consolidated question bank

- Build merged raw CSV + duplicate analysis from all batches:
	- `python azure_ai_ml_question_maker/scripts/build_question_bank.py --workspace-root .`
- Outputs:
	- `azure_ai_ml_question_maker/manifests/reports/question_bank_raw.csv`
	- `azure_ai_ml_question_maker/manifests/reports/question_bank_duplicates_exact.csv`
	- `azure_ai_ml_question_maker/manifests/reports/question_bank_duplicates_smart.csv`
- Duplicate reports include exact normalized-text collisions and similarity-based near-duplicate pairs.
- Smart duplicate pairing is type-aware: near-duplicates with different `question_type` are kept to reinforce learning through varied formats.
- `question_bank_raw.csv` includes answer and rationale fields for bulk processing:
	- `correct_answers`, `correct_count`
	- `rationale_text`, `rationale_links`
	- `rationale_text` structure:
		- `Correct Answer:`
		- `Why Correct:`
		- `Why Others Are Wrong:`
		- `Concept Anchor:`

## Curated question bank

- Create the final transformed bank from the raw consolidated bank:
	- `python azure_ai_ml_question_maker/scripts/curate_question_bank.py --workspace-root .`
- Optional ranking controls:
	- `--no-balanced-ranking` for pure quality ordering
	- `--balance-window <N>` to control top-N balancing window
- Outputs:
	- `azure_ai_ml_question_maker/manifests/question_bank.csv`
	- `azure_ai_ml_question_maker/manifests/reports/question_bank_curated_removals.csv`
- Curation removes smart-duplicate clusters by keeping one deterministic best candidate and logging each removal.
- `manifests/question_bank.csv` is always the final, transformed output (dedupe + ranking applied) and includes:
	- `quality_score` (deterministic heuristic score)
	- `quality_rank` (1 = highest ranked)
	- `rank_strategy` (`balanced_top_window` or `quality_only`)

- Default ranking behavior balances section/type representation in the top ranked window while remaining quality-first.

## Markdown retrieval sync

- After updating `manifests/question_bank.csv`, regenerate retrieval markdown used by study materials:
	- `python azure_ai_ml_question_maker/scripts/export_question_bank_markdown.py --workspace-root . --in-csv azure_ai_ml_question_maker/manifests/question_bank.csv --out-md study_materials_new/question_bank.md`
- Treat markdown sync as part of the completion criteria for any bank update.

## Generation modes

- `full_exam_mix`: uses exam-like section weighting (20/25/25/30).
- `single_section_focus`: generates a batch from one section only (S1 or S2 or S3 or S4).
- Suggested naming for section-focused files:
	- `batch_YYYYMMDD_s{section}_NN_questions.md`
	- `batch_YYYYMMDD_s{section}_NN_answer_key.csv`

## Answer-key policy

- Keep answer keys separate from learner-facing question files.
- Do not include answer keys in question-only markdown outputs.
- Ensure cardinality is valid:
	- `Select one answer.` -> exactly one correct answer
	- `Select all that apply.` / `Select two answers.` -> correct count must match instruction
