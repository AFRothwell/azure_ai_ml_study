# Generation Prompt Template

Use this template to generate a validated batch.

---

Read and apply these files before generating:
- `data/syllabus.md`
- `data/question_type_style_guide.md`
- `archive/project_instructions.md`
- `data/question_bank.md`
- `backend/config/question_answer_rubric.yaml`
- `backend/config/glossary_rubric.yaml`
- `archive/advanced_voice_mode_protocol.md` (only if voice mode is invoked)

Generate {{BATCH_SIZE}} exam-style questions using one selected mode:
- `full_exam_mix` mode:
	- Section weighting: S1 20%, S2 25%, S3 25%, S4 30%
- `single_section_focus` mode:
	- Generate 100% of items from one target section only (`S1` or `S2` or `S3` or `S4`).
	- Do not include any sub-subsection outside the selected section.
- Difficulty target (hard-first): Easy 10%, Medium 30%, Hard 60%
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
12. For option-based items, avoid trivial elimination patterns:
	- no throwaway distractors
	- no `All of the above` / `None of the above`
	- options should be same-family and reasonably parallel in detail
13. For hard-target items, include at least two independent constraints in the stem and require multi-step reasoning.
14. For scenario/code-heavy items, ground at least part of the context in lab-derived snippets mapped to the same syllabus refs.
15. Rationale quality must satisfy `backend/config/question_answer_rubric.yaml`:
	- no contradiction between `correct_answers` and `Why Others Are Wrong`
	- `Why Correct` teaches causal reasoning (not restatement)
	- option-based items analyze non-key options explicitly
16. When glossary definitions are created/updated, satisfy `backend/config/glossary_rubric.yaml`:
	- include `Shorthand` recall trigger and `Longhand` depth
	- include at least one concrete example and one failure mode
	- keep refs aligned to question subsection overlap priority

Required lab-snippet preparation (Phase 3):
- Build or refresh snippet catalog:
	`python backend/scripts/build/build_lab_snippet_catalog.py --workspace-root . --labs-content-json tools/azure_ai_ml_lab_fetcher/labs_content_data.json --syllabus-md data/syllabus.md --out-json backend/config/lab_snippet_catalog.json`
- For each new scenario/code question:
	- select 1-2 snippets from `backend/config/lab_snippet_catalog.json`
	- use only snippets whose `syllabus_refs` overlap the question `subsection_refs`
	- adapt wording for exam readability while preserving technical intent
	- do not import off-syllabus details even if present in a lab

Type-specific hard constraints (Iteration 2 required):
- `DragDropReorder`:
	- use 5-7 steps with at least two near-plausible adjacent swaps
	- do not use trivially chronological wording (`first`, `then`, `finally`) in every option
- `DragDropMatching`:
	- minimum 5 items and 5 targets
	- each wrong mapping must remain domain-plausible
- `YesNo`:
	- use compound claim with at least two conditions or one explicit trade-off
	- avoid pure definition checks
- `HotspotCodeCompletion`:
	- include at least 6 lines of context per snippet
	- placeholders must require API/flow understanding, not token recall only

Required pre-generation balance gate:
- Run:
	`python backend/scripts/quality/check_answer_distribution_health.py --workspace-root . --bank-db backend/question_bank.db`
- Read `UNDERREPRESENTED_PRIORITY` and bias new answer-key construction toward underrepresented labels for:
	- `SingleSelect`
	- `MultiSelect` (token-level)
	- `HotspotCodeCompletion` (placeholder token-level)
- Do not force balancing for `YesNo`; keep semantic correctness first.

Required technical validation gate (must pass before finalizing):
- Run:
	`python backend/scripts/quality/validate_batch.py --questions <questions.md> --key <answer_key.csv>`
- If validation fails, regenerate/fix and re-run until `VALIDATION PASSED`.

Required difficulty gate (must pass before finalizing):
- Run:
	`python backend/scripts/quality/assess_question_difficulty.py --workspace-root . --bank-db backend/question_bank.db --rubric-yaml backend/config/difficulty_rubric.yaml --out-csv backend/reports/question_difficulty_audit.csv --out-summary-md backend/reports/question_difficulty_summary.md`
- Review hard-fail anti-patterns in `question_difficulty_audit.csv` and revise flagged items before acceptance.

Post-generation integration (recommended standard step):
- Rebuild consolidated raw bank + duplicate reports:
	`python backend/scripts/build_question_bank.py --workspace-root .`
- Rebuild final transformed bank then canonical SQLite:
	`python backend/scripts/curate_question_bank.py --workspace-root .`
	`python backend/scripts/db/sync_question_bank_to_sqlite.py --workspace-root .`
- Keep near-duplicate contexts when `question_type` differs.

Required post-generation balance verification:
- Run health check again on updated `question_bank.db`.
- If status is `FAIL`, prioritize underrepresented labels in the next batch or revise newly added items where semantically safe.

Required markdown sync for retrieval:
- After `question_bank.db` is updated, regenerate markdown retrieval bank:
	`python backend/scripts/export/export_question_bank_markdown.py --workspace-root . --in-db backend/question_bank.db --out-md data/question_bank.md`

Required quality telemetry refresh:
- Run:
	`python backend/scripts/quality/report_question_bank_quality.py --workspace-root . --bank-db backend/question_bank.db --difficulty-audit-csv backend/reports/question_difficulty_audit.csv --duplicates-exact-csv backend/reports/question_bank_duplicates_exact.csv --duplicates-smart-csv backend/reports/question_bank_duplicates_smart.csv --out-dashboard-md backend/reports/question_quality_dashboard.md --out-trends-csv backend/reports/question_difficulty_trends.csv`

DB-native rewrite round (when source batch markdown is unavailable):
- Build rewrite worklist directly from queue + canonical DB:
	`python backend/scripts/calibration/build_db_rewrite_worklist.py --workspace-root . --queue-csv backend/reports/question_calibration_queue.csv --bank-db backend/question_bank.db --top-n 10 --out-csv backend/reports/db_rewrite_worklist.csv --out-md backend/reports/db_rewrite_worklist.md`
- Edit `db_rewrite_worklist.csv` (stem/options/answers/rationale fields), then dry-run apply:
	`python backend/scripts/calibration/apply_db_rewrite_worklist.py --workspace-root . --bank-db backend/question_bank.db --in-csv backend/reports/db_rewrite_worklist.csv`
- Apply updates with version tracking:
	`python backend/scripts/calibration/apply_db_rewrite_worklist.py --workspace-root . --bank-db backend/question_bank.db --in-csv backend/reports/db_rewrite_worklist.csv --apply`

Output format:
- File 1: question-only markdown (`..._questions.md`)
- File 2: internal answer-key CSV (`..._answer_key.csv`) with columns:
	`question_id,question_type,selection_instruction,correct_answers,correct_count,subsection_refs,rationale_text,rationale_links`
- Clean formatting, no commentary.
- Acceptance rule: do not treat the batch as complete until both files exist, validator status is pass, and `data/question_bank.md` is refreshed from the canonical bank.

Naming convention for section-focused batches:
- Questions: `batch_YYYYMMDD_s{section_number}_NN_questions.md`
- Key: `batch_YYYYMMDD_s{section_number}_NN_answer_key.csv`


