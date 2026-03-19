# Journal

Project: `azure_ai_ml_study`  
Location: `C:\Users\andre\OneDrive\Work\azure_ai_ml_study`

This file is the running change journal.  
Format: newest entries at top, each with local + UTC timestamps.

---

## 2026-03-17 11:54:01 +00:00 (UTC 2026-03-17 11:54:01Z)
- Ran fresh current-state issue verification against `backend/question_bank.db` and wrote outputs to:
  - `backend/reports/20260317_115152_current_issue_check/`
- Executed:
  - `backend/scripts/quality/run_content_quality_gate.py` (file-only, timestamped output paths)
  - `backend/scripts/quality/assess_question_difficulty.py` (file-only, timestamped output paths)
  - `backend/scripts/quality/check_answer_distribution_health.py`
- Added direct DB heuristic checks for issue-pattern persistence:
  - self-labeling distractor phrases in options,
  - repeated stem-bloat boilerplate fragments,
  - option-length standout signal,
  - near-duplicate stem similarity within same subsection.
- Purpose of this run: validate which issue categories from the consolidated issue log remain active vs. resolved in the current bank state.

## 2026-03-17 11:47:14 +00:00 (UTC 2026-03-17 11:47:14Z)
- Created consolidated issue register report:
  - `backend/reports/20260317_114709_consolidated_question_quality_issues_log.md`
- Consolidated issues from:
  - archived research exports (`deep-research-report-1/2`, `independent_review`, `issues_log`),
  - current backend report artifacts (`question_rewrite_readiness`, content gate summary, question/glossary gate CSVs, difficulty summary, quality dashboard).
- Included in one file:
  - critical/high/medium issue classes,
  - concrete counts from current gate CSVs,
  - concrete impacted question examples/IDs,
  - snapshot timeline and open issue questions,
  - operational guidance for keeping the issues log current.

## 2026-03-17 11:43:15 +00:00 (UTC 2026-03-17 11:43:15Z)
- Updated `backend/README.md` flow mapping section to an explicit A/B/C usage matrix.
- Replaced the previous condensed artifact map with a file-level matrix for config/docs/prompts plus canonical DB, including:
  - `Script-consumed at runtime` status,
  - `Primary/Optional/No` usage per Flow A, B, and C,
  - concise role descriptions per file.
- Matrix now explicitly covers:
  - all `backend/config` files listed by current runtime,
  - all `backend/docs` and `backend/docs/prompts` files,
  - `backend/question_bank.db` as cross-flow canonical dependency.

## 2026-03-17 11:19:43 +00:00 (UTC 2026-03-17 11:19:43Z)
- Updated `backend/README.md` scoring/governance documentation to capture only current runtime logic and equations from active config + scripts.
- Replaced high-level prose in the scoring section with implementation-accurate formulas for difficulty, question-answer quality, glossary quality, content-gate verdict thresholds, answer-distribution checks, curation ranking, and quality telemetry metrics.
- Added explicit caveat that glossary hard-fail codes declared in rubric exceed what is currently emitted by the gate implementation.
- Removed historical/path-wiring style references from the scoring section and kept the source list restricted to current normative files.

## 2026-03-17 10:44:17 +00:00 (UTC 2026-03-17 10:44:17Z)
- Rewrote `backend/README.md` structure to remove append-only duplication and align with requested README style.
- New README organization:
  - `Purpose And Scope`
  - `Contents` (table of contents)
  - `Operational Flows` (generate/integrate, rewrite/calibration, export/delivery)
  - runtime command sections for Flows A/B/C
  - `Runtime Options` (`--persist-mode` moved into runtime area)
  - unified `Repository Reference` for config/docs/prompts
  - complete `Full Script Registry` for all Python scripts under `backend/scripts`
- Removed standalone/extraneous sections that were previously separated (for example, old standalone `export vs reports` framing) and consolidated them into the runtime/reference layout.
- Verified current script registry coverage remains complete for all active `.py` files under `backend/scripts`.

## 2026-03-17 10:38:46 +00:00 (UTC 2026-03-17 10:38:46Z)
- Expanded `backend/README.md` into a full file-and-script glossary as requested.
- Added table-based sections for:
  - `backend/config` (all files + script-used status + purpose)
  - `backend/docs` (all files + purpose)
  - `backend/docs/prompts` (all files + purpose)
- Added complete `backend/scripts` inventory section listing every Python script grouped by folder:
  - root, `build`, `calibration`, `db`, `export`, `governance`, `quality`, `reconciliation`
  - each script documented with a one-line functional purpose.
- Updated folder guide script taxonomy to match active subfolders and remove stale/archive path wording.
- Validation checks performed:
  - confirmed all Python script filenames under `backend/scripts` appear in README.
  - confirmed all `backend/config`, `backend/docs`, and `backend/docs/prompts` filenames appear in README.

## 2026-03-17 10:31:33 +00:00 (UTC 2026-03-17 10:31:33Z)
- Simplified backend script entrypoints by removing root-level wrapper launchers under `backend/scripts/*.py`.
- Preserved only real root implementations:
  - `backend/scripts/build_question_bank.py`
  - `backend/scripts/curate_question_bank.py`
- Removed deprecated wrapper documentation file:
  - `backend/scripts/README.md`
- Added script archival location and moved legacy scripts:
  - created `backend/scripts/archive/`
  - moved `backend/scripts/legacy/` -> `backend/scripts/archive/legacy/`
- Updated active operational docs to use categorized script paths (no root wrappers):
  - `backend/docs/validation_checklist.md`
  - `backend/docs/prompts/generation_prompt_template.md`
  - `backend/README.md`
- `backend/README.md` now reflects archived script location (`scripts/archive/`) and removes wrapper compatibility notes.

## 2026-03-17 10:21:17 +00:00 (UTC 2026-03-17 10:21:17Z)
- Reorganized backend authoring/guidance assets out of `backend/config` into a dedicated `backend/docs` location.
- Moved files:
  - `backend/config/question_blueprint.yaml` -> `backend/docs/question_blueprint.yaml`
  - `backend/config/validation_checklist.md` -> `backend/docs/validation_checklist.md`
  - `backend/config/question_generation_rewrite_playbook.md` -> `backend/docs/question_generation_rewrite_playbook.md`
  - `backend/config/prompts/generation_prompt_template.md` -> `backend/docs/prompts/generation_prompt_template.md`
  - `backend/config/prompts/delivery_prompt_template.md` -> `backend/docs/prompts/delivery_prompt_template.md`
  - `backend/config/prompts/hardening_examples.md` -> `backend/docs/prompts/hardening_examples.md`
- Updated docs/path references:
  - `backend/README.md`:
    - Step 0 generation-contract paths now point to `backend/docs/...`
    - Section renamed to `Config And Docs Reference`
    - Authoring/rewrite contract entries now point to `backend/docs/...`
    - Folder guide now has a distinct `docs/` section
    - Practical note link updated to `backend/docs/question_generation_rewrite_playbook.md`
  - `backend/docs/question_generation_rewrite_playbook.md` internal canonical-reference paths updated to `backend/docs/question_blueprint.yaml` and `backend/docs/validation_checklist.md`.

## 2026-03-17 10:09:59 +00:00 (UTC 2026-03-17 10:09:59Z)
- Updated backend runtime documentation to reflect current folder layout and config-file responsibilities.
- Changes made in `backend/README.md`:
  - added a dedicated `Config Reference (What Each File Does)` section covering all files under `backend/config`:
    - runtime-enforced files,
    - generated reference artifacts,
    - authoring/rewrite guidance files.
  - clarified which config files are actively script-consumed versus operator guidance only.
  - updated export command examples to write into `backend/reports/export` (current layout).
  - updated folder guide to reflect `reports/export`, `reports/research_exports`, and `reports/overhauls`.
  - removed stale references to root-level `backend/export`.

## 2026-03-17 09:55:02 +00:00 (UTC 2026-03-17 09:55:02Z)
- Follow-up `backend/reports` cleanup per request:
  - Removed all non-timestamped report artifact files.
  - Kept only datetime-prefixed report files plus `README.md`.
  - Normalized suffixed timestamp in report filename:
    - `20260314_105813_question_rewrite_readiness_20260314.md` -> `20260314_105813_question_rewrite_readiness.md`
- Resulting state:
  - `15` timestamp-prefixed report artifacts retained.
  - `15` non-timestamped duplicates removed.
  - `README.md` preserved.

## 2026-03-17 09:52:55 +00:00 (UTC 2026-03-17 09:52:55Z)
- Reviewed `backend/reports` and applied datetime snapshot naming to report artifacts as requested.
- Operation performed:
  - Created datetime-prefixed snapshot copies for all report files except `README.md`.
  - Naming format used: `YYYYMMDD_HHMMSS_<original_filename>`.
  - Kept original canonical filenames intact to avoid breaking existing script defaults and references.
- Result:
  - `15` datetime-stamped files created in `backend/reports`.
  - `README.md` intentionally not duplicated.

## 2026-03-15 12:12:22 +00:00 (UTC 2026-03-15 12:12:22Z)
- Backend documentation overhaul focused on "how new questions are generated and gated" (runtime-first clarity).
- Rewrote `backend/README.md` to prioritize:
  - end-to-end runtime flow (author batch -> validate -> DB sync -> content gate -> difficulty gate -> distribution health -> telemetry -> exports),
  - plain-English purpose of each active stage,
  - clear command blocks using categorized script paths,
  - explicit `export/` vs `reports/` distinction,
  - explicit `--persist-mode` behavior (`db-only`, `file-only`, `both`),
  - practical notes on what is active vs legacy/archive paths.
- Updated `backend/scripts/README.md` with a direct pointer to `backend/README.md` as the single runtime source of truth.

## 2026-03-14 11:45:59 +00:00 (UTC 2026-03-14 11:45:59Z)
- Follow-up alignment pass after glossary-format correction:
  - Updated `backend/config/question_generation_rewrite_playbook.md` rule text to explicitly ban `Common mistake:` wording and accept both shorthand/longhand heading styles.
  - Added same rule in chunk rewrite guidance.
- Re-ran content quality gate (`file-only`) after parser/rubric updates and term rewrites:
  - `backend/reports/question_answer_quality_gate.csv`
  - `backend/reports/glossary_quality_gate.csv`
  - `backend/reports/content_quality_gate_summary.md`
  - Snapshot: question pass `13.18%`, glossary pass `6.43%`, alignment `100%`.
- Verified targeted concept chunk status (`Q13` mapped concepts):
  - all 10 targeted terms now pass glossary gate in report output.

## 2026-03-14 11:44:59 +00:00 (UTC 2026-03-14 11:44:59Z)
- Corrected glossary implementation to match requested concept style and behavior:
  - Updated the 10 targeted Q13 concepts to use the requested section format with:
    - `**Shorthand**`
    - `**Longhand**`
    - separator `---` between sections
  - Terms updated:
    - `Artifact`
    - `Command job`
    - `Curated environment`
    - `Dependency pinning`
    - `Environment`
    - `Environment isolation`
    - `Image build cache`
    - `Job lifecycle`
    - `Reproducibility`
    - `Source snapshot`
- Removed the unwanted “common mistake” pattern from glossary content (no remaining occurrences in `data/glossary/glossary.md`).
- Rendering/parser compatibility fix for concept cards:
  - `frontend/app.py` now recognizes both heading styles for section parsing:
    - `## Shorthand / ## Longhand`
    - `**Shorthand** / **Longhand**`
  - Prevents empty expanded concept content when using the bold section format.
- Loader compatibility fix:
  - `frontend/data_loader.py` now preserves markdown card content when shorthand/longhand sections are present in either heading style.
- Export normalization fix:
  - `frontend/app.py` concept export now outputs `definition_raw` as cleaned prose (no section markers/code-fence wrappers).
- Quality gate alignment changes:
  - Updated `backend/scripts/quality/run_content_quality_gate.py` section extractor to support both heading styles.
  - Updated `backend/config/glossary_rubric.yaml` hierarchy text and token heuristics to match the current glossary format (including `examples:` and non-`common mistake` failure-mode cues).
- Validation:
  - `.\.venv\Scripts\python.exe -m py_compile frontend\app.py frontend\data_loader.py backend\scripts\quality\run_content_quality_gate.py`
  - Re-ran content gate (`file-only`) and verified all 10 targeted concepts now pass in `backend/reports/glossary_quality_gate.csv`.

## 2026-03-14 11:34:09 +00:00 (UTC 2026-03-14 11:34:09Z)
- Applied the requested glossary concept updates in `data/glossary/glossary.md` for the exact terms discussed:
  - `Artifact`
  - `Command job`
  - `Curated environment`
  - `Dependency pinning`
  - `Environment`
  - `Environment isolation`
  - `Image build cache`
  - `Job lifecycle`
  - `Reproducibility`
  - `Source snapshot`
- Each updated term now uses richer `## Shorthand` + `## Longhand` markdown content with practical examples/file examples (and code blocks where relevant), so concept detail expansion and `relevant_concepts_export_v2` payloads include meaningful longhand structure.
- Fixed glossary data corruption at `### Variant ID` where a full Tools table had been accidentally inlined into a single term definition. Restored clean term line and preserved the real `## Tools & Services` section.
- Validation checks run:
  - `.\.venv\Scripts\python.exe -m py_compile frontend\app.py frontend\data_loader.py`
  - Parser/load smoke checks confirmed all 10 updated terms parse with explicit shorthand/longhand sections.
  - Active question (`batch_20260223_06::Q13`) now maps the updated concept set: `Command job`, `Curated environment`, `Dependency pinning`, `Environment`, `Environment isolation`, `Image build cache`, `Job lifecycle`, `Reproducibility`, `Source snapshot`, `Artifact`.
  - Export payload smoke check confirms `relevant_concepts_export_v2` + longhand object keys (`definition`, `distinction`, `examples`, `example_files`, `code_example`, `operational_note`).
- Note: `pytest` is not installed in current Python environments (`C:\Python312` and project `.venv`), so unit test commands could not be executed in this pass.

## 2026-03-14 11:27:52 +00:00 (UTC 2026-03-14 11:27:52Z)
- Rewrite-recovery archival backfill added from:
  - `backend/reports/overhauls/20260314_112752_rewrite_recovery/README.md`
  - `backend/reports/overhauls/20260314_112752_rewrite_recovery/question_generation_rewrite_playbook.md`
  - `backend/reports/overhauls/20260314_112752_rewrite_recovery/question_rewrite_readiness_20260314.md`
  - `backend/reports/overhauls/20260314_112752_rewrite_recovery/chunk_01_rewrite_log.md`
  - `backend/reports/overhauls/20260314_112752_rewrite_recovery/scripts/rewrite_chunk_rationales.py`
- Rewrite-recovery objective captured:
  - stabilize explanation quality (`Why Correct`, `Why Others Are Wrong`, `Concept Anchor`) and glossary structure quality before any reactivation
  - enforce chunked rewrite workflow (`select -> rewrite -> re-gate -> human review`) with explicit no-reactivation rule until validation passes
- Readiness baseline captured from recovery package:
  - content gate: `FAIL` (`question_pass_rate=5.45%`, `glossary_pass_rate=3.51%`, alignment `100%`)
  - difficulty gate: `PASS` (`100%`)
  - answer distribution: `PASS`
  - quality dashboard hardness pass: `100%` (`mean difficulty=26.03`)
- Dominant failure profile captured for recovery prioritization:
  - question warnings: `THIN_WHY_OTHERS_WRONG`, `THIN_WHY_CORRECT`, `THIN_CONCEPT_ANCHOR`
  - question hard-fails: `CORRECT_OPTION_MENTIONED_AS_WRONG`, `NONEXISTENT_OPTION_LABEL_REFERENCED`
  - glossary warnings: missing shorthand/longhand/example/failure-mode sections
- Chunk-01 execution artifacts captured:
  - selected rows: `20` (hard-fails first, then lowest scores)
  - outputs:
    - `chunk_01_selection.csv`
    - `chunk_01_before_after.csv`
    - `chunk_01_rewrite_log.md`
  - coverage included mixed types (`SingleSelect`, `MultiSelect`, `DragDropMatching`, `DragDropReorder`, `HotspotCodeCompletion`)
- Automation behavior captured from rewrite script:
  - `rewrite_chunk_rationales.py` selects failing rows from `question_answer_quality_gate.csv` with hard-fail-first sorting
  - rewrites `rationale_text` into explicit long-form sections and records before/after snapshots for human review
  - designed as a controlled remediation utility rather than activation workflow
- Archive-context note:
  - this folder preserves the transitional recovery runbook/logs that preceded subsequent in-place updates under `backend/docs/question_generation_rewrite_playbook.md` and later quality-gate improvements.

## 2026-03-14 10:58:54 +00:00 (UTC 2026-03-14 10:58:54Z)
- Built a new portable GPT study dataset export:
  - `exports/20260314_105813_gpt-study-dataset/`
- Package includes:
  - `00_README.md` (counts + structure + format rationale)
  - `dataset/01_questions_current_part_01..04.md` (220 current questions)
  - `dataset/05_questions_deactivated_versions_part_01..04.md` (374 deactivated/historical versions from `question_versions`)
  - `dataset/09_glossary.md`
  - `dataset/10_question_type_style_guide.md`
  - `dataset/11_syllabus.md`
  - `dataset/12_how_to_use_in_gpt.md` (upload batching + starter instruction)
- Export characteristics:
  - Markdown-first format optimized for GPT reasoning.
  - Stable per-question schema (`Identity`, `Stem`, `Selection Instruction`, `Options`, `Correct`, `Explanation`, `Rationale Links`).
  - Includes deactivated versions as requested.
  - Historical option payload caveat documented (`question_versions` does not store versioned options; options are sourced from current `questions` rows for the same `bank_question_id`).

## 2026-03-14 10:58:32 +00:00 (UTC 2026-03-14 10:58:32Z)
- Export UX update in `frontend/app.py`:
  - Changed **all relevant concepts export** (header `⧉`) from direct clipboard copy to an overlay dialog, matching question-export UX.
  - Added `Export Relevant Concepts` dialog with JSON preview and `Download Concepts JSON`.
  - Kept per-concept inline copy button (between expand arrow and `?`) for one-click single-concept JSON copy.
- Export schema alignment:
  - `question_export_v1` now excludes concept context payload.
  - relevant-concept exports use `relevant_concepts_export_v2`.
  - Added structured longhand object derivation (`definition`, `distinction`, `examples`, `example_files`, `code_example`, `operational_note`) for concept exports.
- Quality/rubric readiness review (no question activation/rewrite applied yet):
  - Ran content gate, difficulty audit, answer distribution health, and quality dashboard telemetry with persisted outputs.
  - Snapshot outcomes:
    - content gate: `FAIL` (question pass `5.45%`, glossary pass `3.51%`, alignment `100%`)
    - difficulty gate: `PASS` (`100%`)
    - answer distribution health: `PASS`
  - Added readiness report:
    - `backend/reports/question_rewrite_readiness_20260314.md`
  - Added rewrite process runbook:
    - `backend/config/question_generation_rewrite_playbook.md`
- Explicit status:
  - Did **not** activate/re-activate any question rows.
  - Did **not** apply bulk question rewrites in this pass.

## 2026-03-14 10:47:34 +00:00 (UTC 2026-03-14 10:47:34Z)
- Export schema alignment pass in `frontend/app.py` based on provided target examples:
  - Updated **question export** payload (`question_export_v1`) to remove concept-context block and keep only:
    - `question_identity`
    - `question_content`
    - `answer`
    - `edit_instructions`
  - Updated **relevant concepts export** to `relevant_concepts_export_v2`.
  - Added structured `longhand` object generation per concept with keys:
    - `definition`
    - `distinction`
    - `examples`
    - `example_files`
    - `code_example`
    - `operational_note`
  - Updated per-concept copy payload to use the same v2 schema shape (`relevant_concepts` array with one item).
- Added markdown-to-structured heuristics for concept exports:
  - inline markdown cleanup
  - bullet extraction
  - code fence extraction
  - file/example token extraction
- Validation:
  - `python -m py_compile frontend\app.py frontend\data_loader.py frontend\feedback.py`
  - `14` unit tests passing.
- Review check (no DB changes applied):
  - Inspected `batch_20260223_06::Q13` current row in SQLite for type/answers/rationale alignment against supplied target format.

## 2026-03-14 10:24:35 +00:00 (UTC 2026-03-14 10:24:35Z)
- Added inactive-question support without deleting any rows from `backend/question_bank.db`.
  - New DB-backed question state columns are now ensured automatically:
    - `is_archived`
    - `archived_utc`
    - `archive_reason`
  - Practice mode now loads only active questions by default.
  - All question rows remain in the canonical database.
- Added question-browser/admin UI in `frontend/app.py`:
  - New sidebar view: `Question Browser`
  - Shows tabular question metadata including:
    - active/inactive status
    - question ID
    - type
    - subsection refs
    - quality rank / quality score
    - correct answer tokens
    - archive reason
  - Added actions:
    - `Open In Practice`
    - `Mark Active` / `Mark Inactive`
    - `Keep Only This Active`
- Applied focused review state for exemplar question:
  - `batch_20260223_06::Q13` is now the only active question.
  - Verified counts:
    - active: `1`
    - inactive: `219`
- Refined `Q13` display formatting in DB:
  - stem split into multiple paragraphs for better readability
  - answer details updated to markdown-friendly structure with bold emphasis and bullets
- Validation:
  - `python -m py_compile frontend\\app.py frontend\\data_loader.py frontend\\models.py`
  - Loader verification confirms active question set contains only `batch_20260223_06::Q13`.

## 2026-03-13 12:10:20 +00:00 (UTC 2026-03-13 12:10:20Z)
- Focused `Q13` fix pass to address “updated in DB but not visible in app” behavior.
- Frontend cache invalidation improvements in `frontend/app.py`:
  - Added file-signature-based cache keys for question/textbook loaders so DB/glossary edits invalidate cached data immediately.
  - `get_questions` now depends on signatures for:
    - `backend/question_bank.db`
    - `data/glossary/glossary.md`
    - `data/glossary/term_refs.json`
    - `data/syllabus.md`
    - `archive/revision_guide_archive/deep-research-report.md`
    - `data/textbook/textbook.md`
- Answer-details parser fix in `frontend/app.py`:
  - `_format_rationale_sections` now correctly parses long-form marker sections (`Correct Answer`, `Why Correct`, `Why Others Are Wrong`, `Concept Anchor`) instead of flattening into one segment.
  - Retained fallback support for legacy pipe-delimited rationale format.
- Relevant-concepts extraction fix in `frontend/data_loader.py`:
  - `_extract_glossary_terms_section` no longer terminates at in-term `## Shorthand` / `## Longhand` headings.
  - This restores later glossary terms in parsing and enables proper ref-based concept selection.
- Targeted glossary enrichment for `Q13` refs (`3.1.3|3.1.6`) in `data/glossary/glossary.md`:
  - Upgraded terms to shorthand/longhand structure:
    - `Job lifecycle`
    - `Command job`
    - `Environment`
    - `Dependency pinning`
    - `Reproducibility`
    - `Source snapshot`
- Validation:
  - `python -m py_compile frontend\\app.py frontend\\data_loader.py`
  - Local `load_questions()` verification now returns `Q13` relevant concepts aligned to refs, including:
    - `Environment`, `Dependency pinning`, `Source snapshot`, `Reproducibility`, `Command job`, `Job lifecycle`.

## 2026-03-13 11:34:56 +00:00 (UTC 2026-03-13 11:34:56Z)
- Applied long-form answer-detail rewrite style to the next 10 weakest question items (post-`Q13` exemplar), preserving existing keys/options and replacing `rationale_text` with:
  - explicit `Correct Answer`
  - deeper two-paragraph `Why Correct`
  - label-specific `Why Others Are Wrong`
  - operational `Concept Anchor`
- Updated question IDs:
  - `batch_20260223_05::Q1`
  - `batch_20260223_01::Q12`
  - `batch_20260223_02::Q14`
  - `batch_20260223_04::Q20`
  - `batch_20260223_01::Q2`
  - `batch_20260223_01::Q20`
  - `batch_20260223_02::Q17`
  - `batch_20260223_02::Q2`
  - `batch_20260223_03::Q18`
  - `batch_20260223_02::Q20`
- Re-ran content gate after updates:
  - All 10 targeted items now pass threshold (`>=32`) with no hard-fail contradictions.
  - Global question pass rate moved from `0.91% (2/220)` to `5.45% (12/220)`.
  - Glossary gate remains failing (`0.00%`) pending glossary-structure rewrite work.

## 2026-03-13 10:55:46 +00:00 (UTC 2026-03-13 10:55:46Z)
- Updated exemplar question `batch_20260223_06::Q13` directly in `backend/question_bank.db` to match new answer-detail quality expectations.
  - Rewrote stem into a higher-constraint production scenario (reproducibility + rollback + audit).
  - Rewrote all options for stronger parallel plausibility.
  - Replaced minimal rationale with full structured long-form sections:
    - `Correct Answer`
    - `Why Correct` (deep causal explanation)
    - `Why Others Are Wrong` (explicit non-key analysis)
    - `Concept Anchor` (transferable operational checklist)
  - Fixed prior contradiction bug where `Why Others Are Wrong` referenced a key option as wrong.
- Re-ran content gate after update:
  - `batch_20260223_06::Q13` now scores `37/40` and passes with no hard-fail/warning codes.
  - Overall question pass rate improved from `0.45%` to `0.91%` (still globally failing as expected until broader rewrite pass).

## 2026-03-13 10:32:04 +00:00 (UTC 2026-03-13 10:32:04Z)
- Completed end-to-end content quality pass-gate implementation in `backend/scripts/quality/run_content_quality_gate.py`.
  - Fixed Python syntax failure in summary generation (replaced invalid starred-conditional unpack with explicit line-list assembly).
  - Corrected persist-mode behavior so `file-only` writes files without DB upserts, and DB writes occur only for `db-only`/`both`.
  - Verified script compiles: `python -m py_compile backend\scripts\quality\run_content_quality_gate.py`.
  - Verified gate runs against live bank/glossary and writes outputs to DB + files (`--persist-mode both`).
- New report outputs generated:
  - `backend/reports/question_answer_quality_gate.csv`
  - `backend/reports/glossary_quality_gate.csv`
  - `backend/reports/content_quality_gate_summary.md`
- Baseline gate outcome (current content quality snapshot):
  - `question_pass_rate`: `0.45%` (`1/220`)
  - `glossary_pass_rate`: `0.00%` (`0/171`)
  - `question_glossary_alignment_rate`: `100.00%`
  - Gate verdict: `FAIL` (expected at this stage; gating is now correctly surfacing structural depth gaps).
- Top failure profile observed:
  - Questions: `THIN_WHY_CORRECT`, `THIN_WHY_OTHERS_WRONG`, `THIN_CONCEPT_ANCHOR`.
  - Glossary: widespread missing rubric hierarchy (`Shorthand`/`Longhand`) and missing example/failure-mode coverage.

## 2026-03-13 10:28:57 +00:00 (UTC 2026-03-13 10:28:57Z)
- Created `backend/research_exports/export_3` as a dedicated AI handoff bundle for difficulty science/rubric/governance context.
- Export includes two layers:
  - Explanatory synthesis docs:
    - `EXPORT_3.md`
    - `01_system_overview_and_read_order.md`
    - `02_difficulty_scoring_mathematics.md`
    - `03_question_quality_gate_stack.md`
    - `04_glossary_quality_framework.md`
    - `05_verified_metrics_snapshot.md`
    - `06_source_inventory.md`
  - Source snapshots copied from canonical project files:
    - rubric/config contracts (`difficulty_rubric`, `question_answer_rubric`, `glossary_rubric`)
    - scoring/validation/audit/distribution/telemetry scripts
    - glossary quality rubric + test
    - deep-research reports + independent review
    - latest verified difficulty/quality reports and trend CSVs
    - syllabus + question-type style guide
- Package intent:
  - Provide implementation-accurate math/logic for how hardness is scored.
  - Provide deterministic gate behavior for structural quality and anti-guessing controls.
  - Provide glossary quality model and current-state evidence metrics for external AI context.

## 2026-03-13 10:19:41 +00:00 (UTC 2026-03-13 10:19:40Z)
- Added formal quality rubric for question + answer detail content:
  - New file: `backend/config/question_answer_rubric.yaml`
  - Includes scoring dimensions, pass threshold, hard-fail contradiction checks, and long-form explanation minimums.
- Added formal glossary quality rubric:
  - New file: `backend/config/glossary_rubric.yaml`
  - Enforces shorthand/longhand hierarchy, example + failure-mode requirements, and ref-alignment rules.
- Wired rubric usage into generation and validation flow:
  - Updated `backend/config/prompts/generation_prompt_template.md` to require both rubric files and apply their constraints.
  - Updated `backend/config/validation_checklist.md` with:
    - `Answer-detail rubric gate`
    - `Glossary quality gate`
    - explicit anti-contradiction and concept-alignment checks.

## 2026-03-13 10:11:41 +00:00 (UTC 2026-03-13 10:11:41Z)
- Relevant Concepts export enhancements in `frontend/app.py`:
  - Added copy-to-clipboard icon in the Relevant Concepts header to export **all currently mapped relevant concepts** as JSON.
  - Added per-concept copy-to-clipboard icon in each concept card header (positioned between expand arrow and `?`) to export that single concept as JSON.
  - Copy actions now run inline (no dialog/page open) and include quick visual success/failure indicator (`✓` / `!`).
- Export payload improvements:
  - Added helper payload builders for:
    - single concept export (`relevant_concept_export_v1`)
    - all relevant concepts export (`relevant_concepts_export_v1`)
  - Concept export includes shorthand, longhand, and raw definition text.
- Validation:
  - `python -m py_compile frontend\app.py frontend\data_loader.py`
  - `14` unit tests passing.

## 2026-03-13 10:04:12 +00:00 (UTC 2026-03-13 10:04:12Z)
- Added question export workflow in `frontend/app.py`:
  - Added compact export icon button (`⧉`) beside the question-level report button.
  - Added `Export Question` dialog that builds a structured JSON payload for the currently displayed question.
  - Export JSON includes:
    - identity/meta (`question id`, `subsection refs`, type)
    - question content (`instruction`, stem, options, matching/hotspot structures)
    - answer data (`correct answers`, expanded answer mapping, answer details sections, rationale raw text/links)
    - relevant concept context and source file metadata
    - edit instructions for round-trip AI rewrite workflows
  - Added in-dialog download action (`Download JSON`) for file export.
- Updated question action controls:
  - Report button changed to compact `?` icon-style control with hover help text and report count.
- Validation:
  - `python -m py_compile frontend\app.py frontend\data_loader.py frontend\feedback.py`
  - `14` unit tests passing.

## 2026-03-13 10:00:28 +00:00 (UTC 2026-03-13 10:00:28Z)
- Documentation consolidation pass across `backend/overhauls`, backend runbooks, frontend runbooks, and existing journal artifacts.
- Hardwired project-history timeline added for orientation:
  - `2026-03-03` — Overhaul Iteration 1 (`backend/overhauls/iteration_1/implementation_journal_1.md`):
    - Difficulty rubric and hardness scoring gate shipped.
    - Anti-pattern checks and per-type thresholds introduced.
    - Lab snippet catalog + retrieval integrated into calibration flow.
    - Calibration queue/pack/history tooling added.
    - Initial DB-first cutover started (sync + DB-only script path).
  - `2026-03-04` — DB Overhaul (`backend/overhauls/db_overhaul/implementation_journal_db.md`):
    - DB migration/reconciliation/import scaffolding shipped.
    - DB-first exports and timestamped report snapshots added.
    - Acceptance automation added and legacy batch dependency removed.
  - `2026-03-04` to `2026-03-05` — Overhaul Iteration 2 (`backend/overhauls/iteration_2/implementation_journal_2.md`):
    - Deep-Research-2-aligned execution loop implemented.
    - DB-native rewrite worklist build/apply flow with normalized schema and version lineage.
    - SQLite runtime hardening (`foreign_keys`, `busy_timeout`, `WAL`) across active scripts.
    - Report persistence shifted to DB report store (`db-only` default with optional file persistence).
    - Integrity and drift audits added after uplift rounds.
  - `2026-03-06` to `2026-03-08` — Overhaul Iteration 3 (`backend/overhauls/iteration_3/implementation_journal_3.md`):
    - Integrity-first closeout policy applied (no rubric softening).
    - Structural scorer/rubric correction for non-classic distractor formats.
    - Residual failure waves closed with targeted normalized worklists.
    - Final single-item closure executed and re-gated.
  - `2026-03-08` to `2026-03-13` — App/textbook + UX phases:
    - Textbook integration baseline established (`data/textbook/IMPLEMENTATION_JOURNAL.md`).
    - Frontend practice/textbook and glossary UX iterated rapidly (concept cards, answer details, feedback UX, transcription flow).
- Hardwired backend feature inventory (current-state anchors):
  - Canonical data store: `backend/question_bank.db`.
  - DB-first orchestration: `backend/scripts/sync_question_bank_to_sqlite.py`.
  - Difficulty and quality gates:
    - `backend/scripts/quality/assess_question_difficulty.py`
    - `backend/scripts/quality/report_question_bank_quality.py`
    - `backend/scripts/quality/check_answer_distribution_health.py`
    - `backend/scripts/quality/check_curation_balance_regression.py`
  - DB-native rewrite/calibration workflow:
    - build worklist -> build prompts/rewrite pack -> apply worklist -> run calibration -> append history.
  - Governance/acceptance automation:
    - `backend/scripts/governance/check_db_overhaul_acceptance.py`
  - Export surfaces:
    - canonical CSV export,
    - filtered query export (CSV/Markdown),
    - markdown bank regeneration.
  - Persistence model:
    - DB report store default (`db-only`),
    - optional file materialization via `--persist-mode file-only|both`.
- Hardwired frontend feature inventory (current-state anchors):
  - Streamlit dual-surface app (`practice` + `textbook`) in `frontend/app.py`.
  - Supported exam interaction types:
    - `SingleSelect`
    - `MultiSelect`
    - `YesNo`
    - `HotspotCodeCompletion`
    - `DragDropMatching`
    - `DragDropReorder`
  - Loader architecture in `frontend/data_loader.py`:
    - DB-first question loading with compatibility fallbacks.
    - Glossary relevance mapping by subsection refs.
    - Textbook directive parsing with compact/full node selection.
  - Relevant Concepts panel:
    - shorthand/longhand-aware definition parsing,
    - inline longhand expand/collapse,
    - cross-term linkification.
  - Feedback workflow:
    - category/tag support persisted to SQLite,
    - quick concept-level issue reporting,
    - question-linked submission tracking.
  - Voice transcription:
    - default `local_whisper`,
    - optional `openai_api` provider,
    - chunked transcription with progress and append behavior.
- Hardwired navigation docs to avoid context loss:
  - Overhaul journals: `backend/overhauls/**/implementation_journal_*.md`
  - Backend runbooks: `backend/README.md`, `backend/scripts/README.md`
  - Frontend runbook + handoffs: `frontend/README.md`, `frontend/docs/handoffs/`
  - Textbook journal: `data/textbook/IMPLEMENTATION_JOURNAL.md`
  - Export pack workflow: `tools/create_glossary_export.py`, `exports/`

## 2026-03-13 09:52:20 +00:00 (UTC 2026-03-13 09:52:20Z)
- Concept details interaction cleanup in `frontend/app.py`:
  - Removed the `Open` overlay button for concept cards.
  - Removed overlay dialog flow for concepts.
  - Replaced expander row (`Expand concept details`) with a compact top-right arrow toggle button (`▸` / `▾`) using the same tertiary-style interaction pattern as the `?` button.
  - Longhand content now appears inline under a divider when expanded, keeping alignment with the main concept card text.
- Validation:
  - `python -m py_compile frontend\app.py frontend\data_loader.py`
  - `14` unit tests passing.

## 2026-03-12 15:39:05 +00:00 (UTC 2026-03-12 15:39:05Z)
- Relevant Concepts interaction upgrade in `frontend/app.py`:
  - Added concept overlay dialog (`Open`) so a concept can expand over the question area for focused reading.
  - Switched concept cards to:
    - concise inline shorthand summary
    - expandable `Expand concept details` section for longhand markdown content
  - Kept quick issue-report (`?`) action on each concept card.
  - Added parser logic in app to recognize glossary-authored `## Shorthand` and `## Longhand` sections.
- Glossary parsing update in `frontend/data_loader.py`:
  - If a term block contains explicit `Shorthand/Longhand` headings, preserve markdown (including code fences) instead of flattening to one line.
- Content enrichment pass in `data/glossary/glossary.md`:
  - Upgraded these terms with authored shorthand + longhand + examples:
    - `Artifact path`
    - `Component versioning`
    - `Cache reuse`
    - `Child job`
- Tests:
  - Added parser coverage for shorthand/longhand markdown blocks in `frontend/tests/test_glossary_upgrade.py`.
  - Validation completed:
    - `python -m py_compile frontend\app.py frontend\data_loader.py frontend\glossary_utils.py`
    - `14` unit tests passing.

## 2026-03-12 15:33:36 +00:00 (UTC 2026-03-12 15:33:36Z)
- Relevant Concepts and layout enhancement in `frontend/app.py`:
  - Changed practice page split to a true 50/50 layout for question panel vs concepts panel.
  - Added two reading modes per concept card using tabs:
    - `Shorthand` (compressed definition + importance sentence)
    - `Longhand` (full definition text)
  - Kept cross-term linkification active in both modes.
- Validation:
  - `python -m py_compile frontend\app.py frontend\data_loader.py`
  - `13` unit tests passing.

## 2026-03-12 12:06:14 +00:00 (UTC 2026-03-12 12:06:14Z)
- Follow-up practice-page polish in `frontend/app.py`:
  - Moved metadata row (`Question ID` + `Subsection Refs`) to directly under the `Question` header.
  - Fixed `Show/Hide Answer Details` toggle state mismatch:
    - button label now matches behavior immediately
    - click updates state and reruns to keep text/action in sync
  - Updated toggle button style from tertiary to secondary for clearer border/contrast.
  - Improved `Answer Details` formatting:
    - rationale parser now normalizes labels and orders sections (`Correct answer`, `Why correct`, `Why others are wrong`, `Concept anchor`)
    - each section now renders as a bold heading on its own line with detail text below.
- Validation:
  - `python -m py_compile frontend\app.py frontend\feedback.py frontend\voice_transcription.py`
  - `13` unit tests passing.

## 2026-03-12 12:00:38 +00:00 (UTC 2026-03-12 12:00:38Z)
- Practice UI layout tidy in `frontend/app.py`:
  - Aligned header action area and made `Report Issue` fill its action column for cleaner right-edge alignment.
  - Reworked the answer action row so `Next Random` stays right-aligned and visually distinct from the other controls.
  - Put `Question ID` and `Subsection Refs` on one inline metadata row.
- Answer details UX improvements:
  - Replaced `Show Reason` with a toggle button:
    - `Show Answer Details`
    - `Hide Answer Details`
  - Render answer details inside a bordered box and formatted rationale text into labeled sections.
- Relevant Concepts card polish:
  - Adjusted title/action column ratio so the quick-action button sits cleaner in the top-right.
  - Switched the concept quick-action button to tertiary style for a tidier look.
- Validation:
  - `python -m py_compile frontend\app.py frontend\feedback.py frontend\voice_transcription.py`
  - `13` unit tests passing.

## 2026-03-12 11:55:57 +00:00 (UTC 2026-03-12 11:55:57Z)
- UI polish pass for concept-card quick feedback control in `frontend/app.py`:
  - Reworked card header layout column sizing for better visual balance.
  - Replaced cramped edit icon with a cleaner compact `?` action button.
  - Removed forced full-width behavior on that button to avoid clipping/pushed-right appearance.
- Validation:
  - `13` unit tests passing.

## 2026-03-12 11:46:12 +00:00 (UTC 2026-03-12 11:46:12Z)
- Feedback dialog layout and behavior updates in `frontend/app.py`:
  - Moved `Feedback` text box above the voice transcription section.
  - Fixed append-vs-overwrite behavior by restoring queued append flow:
    - transcript queued to `feedback_dialog_pending_append::<id>`
    - applied before text widget render on next dialog rerun
  - Kept dialog open after transcription by using one-time reopen flag:
    - `feedback_dialog_reopen::<id>`
- Relevant concept feedback improvements:
  - Concept selector options are now sorted A→Z.
  - Added concept-card quick action button (`✎`) on each relevant concept card.
  - Clicking concept quick action opens `Send Feedback` prefilled to:
    - category `Incorrect / Unclear Definition`
    - matching concept term
- Validation:
  - `13` unit tests passing.
  - Streamlit startup smoke check passed.

## 2026-03-12 11:30:15 +00:00 (UTC 2026-03-12 11:30:15Z)
- Feedback UX refinement:
  - Updated `Incorrect / Unclear Definition` concept selector to require explicit user choice.
  - Added placeholder option `Choose a concept...` instead of auto-selecting first concept.

## 2026-03-12 11:29:45 +00:00 (UTC 2026-03-12 11:29:45Z)
- Feedback dialog transcription behavior refined in `frontend/app.py`:
  - Fixed dialog-closing side effect by removing rerun-based append flow.
  - Auto transcription now processes a newly stopped clip in-place and keeps dialog open.
  - Transcribed text now appends to existing feedback content (no overwrite) before rendering feedback box.
  - Added clip hash guard (`feedback_voice_last_processed_hash::<id>`) to prevent duplicate processing of the same clip.
- Simplified voice UI per request:
  - Removed `Auto-transcribe when recording stops` checkbox.
  - Removed `Transcribe Recording Again` button.
  - Keep only record/stop behavior with automatic transcription.
- Added progress/timeline updates:
  - chunk progress
  - elapsed time
  - estimated remaining time
- Category form updates in feedback dialog:
  - Merged to `Incorrect / Unclear Definition` category behavior.
  - `Missing Definition` now uses free-text `Missing term` input (no suggestion dropdown).
  - `Incorrect / Unclear Definition` now prompts for `Relevant concept` from mapped concepts.
  - All categories share the same feedback box for text/voice append.
- Backend/default category update:
  - `frontend/feedback.py` default categories now include `incorrect_unclear_definition`.
- Performance tuning:
  - Changed default local Whisper model to `tiny` in `frontend/voice_transcription.py`.
- Validation:
  - `13` unit tests passing.
  - Streamlit startup smoke check passed.

## 2026-03-12 11:00:10 +00:00 (UTC 2026-03-12 11:00:10Z)
- Fixed Streamlit session-state crash in feedback dialog:
  - Error was caused by updating `feedback_dialog_text::<id>` after the text widget was already instantiated.
  - Implemented queued-append flow:
    - queue transcript text in `feedback_dialog_pending_append::<id>`
    - apply pending text before creating the text widget on rerun
- Updated transcription UX in `frontend/app.py`:
  - Removed `Auto-transcribe when recording stops` checkbox.
  - Removed `Transcribe Recording Again` button.
  - Recording stop now triggers automatic transcription flow only.
  - Added progress/timeline status during transcription:
    - chunk progress
    - elapsed time
    - estimated remaining time
- Tuning/perf:
  - Changed default local Whisper model from `base` to `tiny` for faster response.
- Validation:
  - `13` unit tests passing.
  - Streamlit startup smoke check passed.

## 2026-03-12 10:46:33 +00:00 (UTC 2026-03-12 10:46:33Z)
- Created this journal file at repo root to track ongoing work.
- Agreed workflow: append entries for changes/findings as work is completed.

## 2026-03-12 10:45:00 +00:00 (UTC 2026-03-12 10:45:00Z)
- Installed local transcription dependencies in `.venv`:
  - `faster-whisper==1.2.1`
  - supporting runtime deps (`ctranslate2`, `onnxruntime`, `av`, etc.)
- Verified install with:
  - `.venv\Scripts\python.exe -c "import faster_whisper; print(faster_whisper.__version__)"`

## 2026-03-12 10:44:00 +00:00 (UTC 2026-03-12 10:44:00Z)
- Updated feedback voice flow in `frontend/app.py`:
  - Stop-recording now auto-transcribes and appends to feedback text.
  - Added duplicate-guard hash so the same clip is not auto-transcribed repeatedly.
  - Kept manual retry with `Transcribe Recording Again`.
- Restored right-side independent scrolling for Relevant Concepts:
  - Put concepts back in a fixed-height container so question stays in frame.
- Removed in-question textbook jump button that was unexpectedly switching views.

## 2026-03-12 10:38:00 +00:00 (UTC 2026-03-12 10:38:00Z)
- Switched transcription backend from OpenAI-only to provider-based architecture in `frontend/voice_transcription.py`:
  - Default provider: `local_whisper`
  - Optional provider: `openai_api`
  - Reserved provider stub: `azure_openai` (not yet wired)
- Updated `frontend/requirements.txt`:
  - Removed `openai`
  - Added `faster-whisper>=1.1.0`
- Updated docs in `frontend/README.md` to reflect local-whisper default.
- Added/updated tests in `frontend/tests/test_voice_transcription.py`.

## 2026-03-12 09:48:00 +00:00 (UTC 2026-03-12 09:48:00Z)
- Added initial voice-transcription feature in feedback dialog:
  - Mic input
  - Transcribe button
  - Append-not-overwrite behavior
  - Chunked transcription for long recordings
- Added transcription module and tests.

## 2026-03-12 09:41:57 +00:00 (UTC 2026-03-12 09:41:57Z)
- Added export workflow:
  - Created `exports/` base folder with `exports/README.md`.
  - Added generator script: `tools/create_glossary_export.py`.
  - Generated export pack:
    - `exports/20260312_094157_glossary-expansion-deep-research`
    - Includes prompt/context markdown bundle for external AI glossary expansion.

## 2026-03-06 13:52:06 +00:00 (UTC 2026-03-06 13:52:06Z)
- Iteration 3 archival backfill added from:
  - `backend/reports/overhauls/20260306_135206_iteration_3/implementation_journal_3.md`
  - `backend/reports/overhauls/20260306_135206_iteration_3/implementation_plan_3.md`
- Iteration 3 objective and governance contract captured:
  - integrity-first hardness closure (warning-aware) with strict no-softening policy
  - primary progression metric: integrity-adjusted pass rate
  - drift monitoring enforced: `raw_pass_rate - integrity_pass_rate`
  - completion disallowed on raw-only gains
- Baseline and debt state at Iteration 3 kickoff captured:
  - total questions: `220`
  - raw pass: `76.818%` (`169/220`)
  - integrity-adjusted pass: `43.636%` (`96/220`)
  - drift gap: `33.182pp`
  - passed rows with `THROWAWAY_DISTRACTOR`: `73`
- Key execution arc captured from session history:
  - Round 1 retired pass+TD debt in `SingleSelect`/`MultiSelect` with integrity uplift and stable raw
  - hotspot TD attempt exposed quality trade-off (`LOW_PARALLELISM` regression) and was rolled back immediately
  - structural blocker diagnostics proved deterministic TD inflation in constrained formats (notably `YesNo`) under lexical-similarity assumptions
  - approved scorer/rubric correction introduced structural-type distractor handling for:
    - `YesNo`
    - `DragDropReorder`
    - `DragDropMatching`
    - `HotspotCodeCompletion`
  - strict thresholds and hard-fail anti-pattern checks remained intact
- Post-correction closure waves captured:
  - weak-type near-threshold structural uplift
  - residual `SingleSelect`/`MultiSelect` closeout
  - low-parallelism residual wave
  - final micro-waves (`final12`, `final9`, `final4`) and single-item closeout (`batch_20260223_s2_01::Q13`)
- Final Iteration 3 outcome captured:
  - `DIFFICULTY_PASS_RATE 100.0%`
  - quality/integrity convergence: `pass_rate=100.0%`, `integrity_pass_rate=100.0%`
  - calibration latest pass/integrity pass: `100.000%`
  - remaining fails: `0`
  - closure achieved under integrity-first semantics with no rubric-softening pathway

## 2026-03-06 13:28:11 +00:00 (UTC 2026-03-06 13:28:11Z)
- Iteration 2 archival backfill added from:
  - `backend/reports/overhauls/20260306_132811_iteration_2/implementation_journal_2.md`
  - `backend/reports/overhauls/20260306_132811_iteration_2/implementation_plan_2.md`
- Iteration 2 strategy contract captured (Deep-Research-2 aligned):
  - objective: raise true cognitive difficulty without lowering acceptance semantics
  - dual-track execution: generation hardening + scoring-calibration validation
  - priority weak types: `DragDropMatching`, `DragDropReorder`, `YesNo`, `HotspotCodeCompletion`
- Major execution pivot captured:
  - switched from missing batch-markdown rewrite dependency to DB-native rewrite workflow
  - added DB rewrite tooling and flow:
    - `build_db_rewrite_worklist.py`
    - `apply_db_rewrite_worklist.py`
    - `build_deep_research_rewrite_prompts.py`
  - preserved governance lineage through `question_versions` + `question_lineage` updates during apply rounds
- Key implementation milestones captured from session log:
  - resolved difficulty-audit DB option parsing regression (invalid `0.0%` baseline recovery)
  - extended type-aware option extraction (`main`, `matching_item`, `hotspot`, implicit `Yes/No`)
  - fixed BOM-related apply defect by switching worklist decode to `utf-8-sig` for reliable DB updates
  - closed residual `MISSING_OPTIONS` debt via targeted DB repair worklist
  - normalized rewrite worklist model introduced (`rewrite_worklists`, `rewrite_worklist_items`) and normalized-first input path adopted
  - SQLite runtime hardening applied broadly (`foreign_keys=ON`, `busy_timeout=5000`, `journal_mode=WAL`)
  - report persistence defaults migrated to DB store (`db-only`) with optional `file-only|both`
- Measured uplift trajectory recorded (strict rounds, no rubric-softening):
  - early corrected baseline: pass rate `8.6%` (`19/220`)
  - first intelligent DB-native apply: `8.6% -> 13.2%` (`+4.546pp`)
  - sustained rounds through `iteration2_round15_ddr_antipattern` reached:
    - pass rate `35.0%` (`77/220`)
    - mean difficulty `19.07`
    - anti-pattern count `(none)=0`
- Iteration 2 residual debt and targeting rules captured:
  - remaining pressure concentrated in warning classes (`THROWAWAY_DISTRACTOR`, `SHORT_STEM`) and low-pass types (`YesNo`, drag-drop family)
  - per-round guardrail: include drag-drop floor coverage, explicit warning-cohort target, and before/after per-type deltas

## 2026-03-04 18:21:12 +00:00 (UTC 2026-03-04 18:21:12Z)
- Archive-folder operational docs backfill added from:
  - `backend/reports/overhauls/20260304_182112_archive/overhaul_plan_acceptance_checklist.md`
  - `backend/reports/overhauls/20260304_182112_archive/phase5_stabilization_sop.md`
- Acceptance-checklist controls captured (overhaul closeout framing):
  - scope guardrails (`syllabus lock`, baseline snapshot presence, frozen reference map)
  - phase gates for:
    - difficulty rubric + deterministic hard-fail diagnostics
    - hard-first prompt/checklist enforcement
    - lab-snippet realism mapping + off-syllabus leak prevention
    - difficulty-aware curation + rewrite-priority output
    - calibration telemetry and phase journal evidence
  - final acceptance expectations:
    - phase tracker/evidence completeness
    - canonical output compatibility intact (`question_bank.csv`, markdown sync, SQLite workflow)
- Phase 5 stabilization SOP captured as formal runbook:
  - mandatory command sequence structure documented:
    1. validate edited batches
    2. rebuild/curate canonical bank
    3. recompute difficulty + quality telemetry
    4. rebuild calibration queue/history and rewrite pack
    5. sync downstream canonical artifacts
  - closure criteria documented:
    - consecutive non-negative pass-rate sessions
    - at least one material uplift (`>= +1.0pp`)
    - calibration history completeness
    - validator pass on closure-window changes
    - explicit journaled closeout decision
  - session logging standard documented:
    - scope, files changed, commands, before/after metrics, queue delta, next-step/closure signal
- Archive-context note:
  - these docs preserve the historical gate/SOP contract from the pre-path-migration period and include legacy path conventions (`manifests/*`, `batches/*`) that were later replaced by DB-first and `backend/reports/*` runtime defaults.

## 2026-03-04 10:44:47 +00:00 (UTC 2026-03-04 10:44:47Z)
- DB Overhaul archival backfill added from:
  - `backend/reports/overhauls/20260304_104447_db_overhaul/implementation_journal_db.md`
  - `backend/reports/overhauls/20260304_104447_db_overhaul/overhaul_plan_db.md`
- DB-first plan intent captured:
  - make `backend/question_bank.db` the runtime source of truth
  - preserve legacy batch history via lineage/version tables (not overwrite)
  - migrate governance metadata from archived manifest into DB tables
  - standardize generated outputs to timestamped `backend/reports/*` snapshots
  - decouple runtime operations from physical `backend/batches` dependency
- Migration/governance foundation recorded (Session 1):
  - added migration + governance scripts:
    - `backend/scripts/db/migrate_db_overhaul_v1.py`
    - `backend/scripts/governance/backfill_bank_runs_from_archive_manifest.py`
    - `backend/scripts/reconciliation/reconcile_db_vs_legacy_batches.py`
  - migration established DB-overhaul schema tables including:
    - `schema_migrations`, `question_versions`, `question_lineage`, `bank_runs`, `rubric_versions`, `question_difficulty_scores`, `report_snapshots`
  - backfilled `bank_runs` from `archive/bank_manifest.csv`
- Legacy import + reconciliation milestone recorded (Session 2):
  - added `backend/scripts/reconciliation/import_legacy_batches_to_db.py`
  - populated lineage/version surfaces and reconciled legacy IDs to DB state
  - reconciliation converged to `missing=0` with explicit retired-origin classification
  - `backend/scripts/db/sync_question_bank_to_sqlite.py` refactored to DB-first scaffold with compatibility flag behavior
- DB persistence and path migration milestone recorded (Session 3):
  - `backend/scripts/quality/assess_question_difficulty.py` updated to persist rubric/versioned difficulty snapshots into DB
  - `backend/scripts/quality/report_question_bank_quality.py` updated for DB-backed difficulty sourcing
  - defaults migrated from legacy `manifests/reports/*` to `backend/reports/*` and static references aligned to `backend/config/*`
- Export/runtime decoupling milestone recorded (Session 4):
  - added query export surface:
    - `backend/scripts/export/export_question_bank_query.py`
  - enhanced exporters:
    - `backend/scripts/export/export_question_bank_csv_from_sqlite.py`
    - `backend/scripts/export/export_question_bank_markdown.py`
  - sync orchestration now auto-skips reconciliation when legacy `batches/` folder is absent
- Snapshot and acceptance automation milestones recorded (Sessions 5-6):
  - core quality/difficulty scripts emit stable + timestamped report snapshots and register snapshot metadata
  - added acceptance checker:
    - `backend/scripts/governance/check_db_overhaul_acceptance.py`
  - acceptance checks reported PASS (`7/7`) in DB-overhaul run artifacts
  - legacy builder scripts marked compatibility-only and aligned to current `backend/reports/*` structure
- Physical cutover completion recorded (Session 7):
  - removed legacy runtime folder: `backend/batches`
  - validated DB-first sync behavior after removal (reconciliation auto-skip path)
  - post-cutover acceptance rerun remained PASS (`7/7`)

## 2026-03-04 10:19:20 +00:00 (UTC 2026-03-04 10:19:20Z)
- Iteration 1 archival backfill added from:
  - `backend/reports/overhauls/20260304_101920_iteration_1/implementation_journal_1.md`
  - `backend/reports/overhauls/20260304_101920_iteration_1/overhaul_plan_1.md`
- Iteration 1 phase status captured (as recorded in source journal):
  - `Phase 0` baseline/guardrails: completed
  - `Phase 1` hardness gate MVP: completed
  - `Phase 2` prompt/checklist refactor: completed
  - `Phase 3` lab snippet integration: completed
  - `Phase 4` curation/ranking upgrade: completed
  - `Phase 5` calibration/stabilization kickoff: completed in Iteration 1 tracker
- Core plan objectives captured:
  - enforce hard-first, multi-step reasoning quality
  - keep strict syllabus lock to `data/syllabus_new.md`
  - allow mutable question-type hardening with deterministic QA outputs
  - keep backward compatibility for canonical outputs (`question_bank.csv`, `question_bank.db`, `data/question_bank.md`)
- Non-negotiable controls captured:
  - no off-syllabus drift
  - no ambiguity-based trick hardness
  - machine-readable fail reasons for gating
- Workstreams recorded from Iteration 1 plan:
  - `Difficulty Framework + Scoring`
  - `Prompt + Checklist Redesign`
  - `Question Type Model (Mutable)`
  - `Lab-grounded realism` from lab fetcher assets
  - `Ranking/Curation upgrades`
  - `Quality telemetry + governance`
- Implemented artifacts and scripts recorded in Iteration 1:
  - `backend/config/difficulty_rubric.yaml`
  - `backend/scripts/quality/assess_question_difficulty.py`
  - `backend/scripts/build/build_lab_snippet_catalog.py`
  - `backend/scripts/quality/report_question_bank_quality.py`
  - prompt/checklist updates and hardening examples (`hardening_examples.md`)
- Iteration 1 output/report artifacts recorded:
  - `backend/manifests/reports/question_difficulty_audit.csv`
  - `backend/manifests/reports/question_difficulty_summary.md`
  - `backend/manifests/reports/question_quality_dashboard.md`
  - `backend/manifests/reports/question_difficulty_trends.csv`
  - `backend/manifests/reports/question_bank_rewrite_priority.csv`
  - `backend/manifests/lab_snippet_catalog.json`
- Baseline and calibration metrics captured from Iteration 1 implementation log:
  - initial difficulty pass baseline: `11.1%` (189 rows)
  - stricter per-type threshold pass snapshot: `5.3%`
  - short-stem and duplicate telemetry baseline captured in dashboard/trends outputs
  - answer-distribution balancing tightened and revalidated (post-rebalance per-type spread near-uniform)
- Iteration 1 closure notes captured:
  - difficulty signal integrated into curation ranking via composite score and hard-fail penalty
  - deterministic `fail_reasons` and rewrite-priority diagnostics introduced to drive rewrite loops
  - lab snippet catalog + syllabus-ref overlap mapping operationalized for generation realism constraints

## Validation Notes
- Unit tests currently passing:
  - `python -m unittest discover -s frontend\tests -p "test*.py" -v`
- Streamlit startup smoke checks passing on recent runs.


## 2026-03-17 13:10:00 +00:00 (UTC 2026-03-17 13:10:00Z)
- Implemented strict blind-split workspace tooling and transfer-layer controls:
  - added `backend/scripts/build/build_generator_workspace.py`
  - added `backend/scripts/build/build_evaluator_workspace.py`
  - added `backend/scripts/governance/validate_generator_visibility.py`
  - added `backend/scripts/governance/clean_handoff_artifacts.py`
  - added `backend/scripts/governance/promote_shell_batch.py`
  - added `backend/scripts/governance/sync_final_candidates.py`
  - added `backend/handoff_artifacts/README.md`
- Implemented clean-cycle governance snapshot automation:
  - added `backend/scripts/governance/build_decision_snapshot.py`
  - clean-cycle criteria now emitted with streak tracking (`decision_snapshot.md`, `decision_snapshot_history.csv`)
- Implemented exemplar hardening workflow:
  - added `backend/scripts/build/build_exemplar_pack.py`
  - admission logic enforces content-pass + warning-light + dedupe + section/type balancing caps
  - enhanced script to read bank/gate inputs from DB report store when files are absent
- Implemented staged validation and anti-pattern enforcement:
  - `backend/scripts/quality/validate_batch.py` supports `--stage shell|final`
  - shell-stage detectors include self-labeling distractors, stem-bloat boilerplate, option-length signaling, keyword leak, banned all/none option wording
- Implemented content-gate policy alignment updates:
  - `backend/scripts/quality/run_content_quality_gate.py` now supports configured glossary hard-fail code emission for off-syllabus/ref-mapping and contradiction checks
- Implemented content-first curation/routing enforcement:
  - `backend/scripts/curate_question_bank.py` now enforces content eligibility by default before curated output promotion
  - added warning-heavy routing behavior (`advisory`/`quarantine`) and route tagging (`routing_target`)
  - added blocked-content output: `backend/reports/question_bank_content_blocked.csv`
  - rewrite-priority rows now include content-gate state columns and routing targets
- Implemented export-side eligibility defaults (Flow C hardening):
  - updated `backend/scripts/export/export_question_bank_csv_from_sqlite.py`
  - updated `backend/scripts/export/export_question_bank_query.py`
  - updated `backend/scripts/export/export_question_bank_markdown.py`
  - all three now require content eligibility by default and support explicit override flags
- Updated backend operational docs to match runtime:
  - updated `backend/README.md` with blind-split model, staged validation commands, governance snapshot command, and expanded script registry
- Smoke checks run successfully:
  - compile pass: `python -m compileall backend/scripts`
  - preflight/tooling smoke: generator/evaluator workspace builds, visibility preflight pass, handoff cleanup, decision snapshot generation
  - export smoke with eligibility defaults executed successfully
