# Generation Prompt Template

Use this template to generate a validated batch.

---

Read and apply these files before generating:
- `study_materials/syllabus_new.md`
- `study_materials/question_type_style_guide.md`
- `study_materials/project_instructions.md`
- `study_materials/questions_bank.csv`
- `study_materials/advanced_voice_mode_protocol.md` (only if voice mode is invoked)

Generate {{BATCH_SIZE}} exam-style questions using one selected mode:
- `full_exam_mix` mode:
	- Section weighting: S1 20%, S2 25%, S3 25%, S4 30%
- `single_section_focus` mode:
	- Generate 100% of items from one target section only (`S1` or `S2` or `S3` or `S4`).
	- Do not include any sub-subsection outside the selected section.
- Difficulty: Easy 15%, Medium 45%, Hard 40%
- Type mix: SingleSelect-heavy with scenario + code + hotspot coverage

Hard constraints:
1. Use only in-scope syllabus content.
2. Every `Sub-subsection X.Y.Z: Title` must match syllabus text verbatim.
3. Follow exact question-type templates.
4. Do not include answer keys in learner-facing question markdown.
5. Avoid near-duplicates.
6. Regenerate any item that fails formatting, subsection validation, quality checks, or answer-cardinality checks.
7. Enforce cardinality:
	 - `Select one answer.` => exactly one correct answer
	 - multi-answer instructions => correct count must match instruction
8. `subsection_refs` in the answer-key must be pipe-separated `x.x.x` values only (for example `2.3.1|2.3.3`).
9. Every answer-key row must include a full rationale in `rationale_text` with this structure:
	- `Correct Answer:`
	- `Why Correct:`
	- `Why Others Are Wrong:` (for option-based items)
	- `Concept Anchor:`
10. `rationale_links` is optional; when unavailable, use `[]`.
11. Before generating a new batch, run answer-distribution health check on the current bank and use it to steer answer-label placement in new items.

Required pre-generation balance gate:
- Run:
	`python azure_ai_ml_question_maker/scripts/check_answer_distribution_health.py --workspace-root . --bank-csv azure_ai_ml_question_maker/manifests/question_bank.csv`
- Read `UNDERREPRESENTED_PRIORITY` and bias new answer-key construction toward underrepresented labels for:
	- `SingleSelect`
	- `MultiSelect` (token-level)
	- `HotspotCodeCompletion` (placeholder token-level)
- Do not force balancing for `YesNo`; keep semantic correctness first.

Required technical validation gate (must pass before finalizing):
- Run:
	`python azure_ai_ml_question_maker/scripts/validate_batch.py --questions <questions.md> --key <answer_key.csv>`
- If validation fails, regenerate/fix and re-run until `VALIDATION PASSED`.

Post-generation integration (recommended standard step):
- Rebuild consolidated raw bank + duplicate reports:
	`python azure_ai_ml_question_maker/scripts/build_question_bank.py --workspace-root .`
- Rebuild final transformed bank (`manifests/question_bank.csv`):
	`python azure_ai_ml_question_maker/scripts/curate_question_bank.py --workspace-root .`
- Keep near-duplicate contexts when `question_type` differs.

Required post-generation balance verification:
- Run health check again on updated `manifests/question_bank.csv`.
- If status is `FAIL`, prioritize underrepresented labels in the next batch or revise newly added items where semantically safe.

Required markdown sync for retrieval:
- After `manifests/question_bank.csv` is updated, regenerate markdown retrieval bank:
	`python azure_ai_ml_question_maker/scripts/export_question_bank_markdown.py --workspace-root . --in-csv azure_ai_ml_question_maker/manifests/question_bank.csv --out-md study_materials_new/question_bank.md`

Output format:
- File 1: question-only markdown (`..._questions.md`)
- File 2: internal answer-key CSV (`..._answer_key.csv`) with columns:
	`question_id,question_type,selection_instruction,correct_answers,correct_count,subsection_refs,rationale_text,rationale_links`
- Clean formatting, no commentary.
- Acceptance rule: do not treat the batch as complete until both files exist, validator status is pass, and `study_materials_new/question_bank.md` is refreshed from the canonical bank.

Naming convention for section-focused batches:
- Questions: `batch_YYYYMMDD_s{section_number}_NN_questions.md`
- Key: `batch_YYYYMMDD_s{section_number}_NN_answer_key.csv`
