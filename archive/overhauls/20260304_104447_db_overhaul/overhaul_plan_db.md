# DB Overhaul Plan (Execution-Ready)

Status: Planning complete; implementation not started in this document.

## 0) What changed in workspace (validated)

Current structure already reflects part of the intended cleanup:
- `config/prompts/` now contains prompt templates.
- `config/` now contains `lab_snippet_catalog.json`, `syllabus_reference_map.json`, and `syllabus_reference_map.csv`.
- `reports/` is at project root (`backend/reports/`).
- `manifests/` is removed.
- Historical `bank_manifest.csv` is in archive (`archive/bank_manifest.csv`).

## 1) Goals and non-goals

## 1.1 Goals
- Make `question_bank.db` the source and starting point for all active workflows.
- Ensure all legacy batch question content is represented in DB lineage, with updated versions handled explicitly.
- Move governance/log metadata (formerly `bank_manifest.csv`) into DB tables.
- Keep audits/reports as timestamped snapshots (disposable/regenerable).
- Allow `batches/` to be fully movable to archive after cutover.

## 1.2 Non-goals (for this phase)
- Hardening question quality process and stabilization SOP tuning (deferred).
- Rewriting difficulty logic/rubric semantics (only persistence and versioning are in scope).

## 2) Current-state findings that drive this plan

1. Core rebuild is still batch-first:
   - `scripts/sync_question_bank_to_sqlite.py` calls batch-based builders.
   - `scripts/build_question_bank.py` reads `batches/*_questions.md` + `*_answer_key.csv`.

2. DB is not a full raw mirror of all batch questions:
   - Legacy reconciliation observed `240` expected batch IDs vs `209` rows in DB, with exclusions/dedupe/curation effects.

3. README and checklist paths are stale after folder moves:
   - References still point to `manifests/*`, `manifests/reports/*`, and top-level `prompts/*`.

## 3) Target architecture

## 3.1 Source of truth
- `question_bank.db` is canonical for:
  - active questions
  - lineage/versioning
  - governance/run metadata
  - audit/report registry metadata

## 3.2 File role model
- `config/`: static config/reference inputs (rubric, prompts, maps, snippet catalog).
- `reports/`: generated timestamped outputs only.
- `batches/`: legacy import source only until cutover; then archive.

## 4) Database changes (explicit)

A migration script will extend SQLite schema.

## 4.1 New tables

1. `question_versions`
- Purpose: preserve updated versions without overwriting history.
- Columns (planned):
  - `version_id` TEXT PK
  - `bank_question_id` TEXT FK -> `questions.bank_question_id`
  - `version_number` INTEGER
  - `is_current` INTEGER (0/1)
  - `change_reason` TEXT
  - `created_utc` TEXT
  - `author` TEXT
  - `stem_text`, `selection_instruction`, `correct_answers`, `correct_count`, `question_type`, `subsection_refs`, `rationale_text`, `rationale_links`

2. `question_lineage`
- Purpose: represent original source and migration provenance.
- Columns (planned):
  - `lineage_id` TEXT PK
  - `bank_question_id` TEXT FK
  - `origin_type` TEXT (`legacy_batch`, `db_native`, `import_patch`)
  - `origin_batch_id` TEXT
  - `origin_question_id` TEXT
  - `origin_question_file` TEXT
  - `origin_answer_key_file` TEXT
  - `ingested_utc` TEXT
  - `is_retired_origin` INTEGER

3. `bank_runs`
- Purpose: replace operational use of `bank_manifest.csv`.
- Columns (planned):
  - `run_id` TEXT PK
  - `created_utc` TEXT
  - `source_syllabus_path` TEXT
  - `status` TEXT (`draft`, `validated`, `retired`, `archived`)
  - `notes` TEXT
  - `question_count` INTEGER
  - `section1_ratio`, `section2_ratio`, `section3_ratio`, `section4_ratio` REAL
  - `easy_ratio`, `medium_ratio`, `hard_ratio` REAL

4. `rubric_versions`
- Purpose: track difficulty-rubric changes over time.
- Columns (planned):
  - `rubric_version_id` TEXT PK
  - `rubric_path` TEXT
  - `rubric_hash` TEXT
  - `created_utc` TEXT
  - `notes` TEXT

5. `question_difficulty_scores`
- Purpose: persist scoring snapshots in DB (instead of only CSV report).
- Columns (planned):
  - `score_id` TEXT PK
  - `bank_question_id` TEXT FK
  - `rubric_version_id` TEXT FK
  - `difficulty_score` INTEGER
  - `difficulty_level` TEXT
  - `min_required_score` INTEGER
  - `passed` INTEGER
  - `fail_reasons` TEXT
  - `anti_patterns` TEXT
  - `warnings` TEXT
  - `scored_utc` TEXT

6. `report_snapshots`
- Purpose: register generated snapshot files and provenance.
- Columns (planned):
  - `snapshot_id` TEXT PK
  - `report_type` TEXT
  - `file_path` TEXT
  - `generated_utc` TEXT
  - `generator_script` TEXT
  - `source_db` TEXT
  - `row_count` INTEGER

## 4.2 Keep existing tables
- Keep `questions`, `question_refs`, `question_options` as active query surface.
- Preserve `questions.quality_*` fields for compatibility while adding versioned score history tables.

## 5) Script-by-script change plan

## 5.1 New scripts to add

1. `scripts/migrate_db_overhaul_v1.py`
- Creates new tables/indexes and idempotent schema migration markers.

2. `scripts/import_legacy_batches_to_db.py`
- One-time importer reading `batches/` into DB lineage/version tables.
- Supports `--mode append|upsert|dry-run`.
- Captures origin metadata in `question_lineage`.

3. `scripts/backfill_bank_runs_from_archive_manifest.py`
- Reads `archive/bank_manifest.csv`.
- Inserts into `bank_runs` with status mapping.

4. `scripts/reconcile_db_vs_legacy_batches.py`
- Generates parity report for all legacy IDs.
- Categories: `present_current`, `present_noncurrent_version`, `retired_origin`, `missing`.

5. `scripts/export_question_bank_query.py`
- Query-driven exporter from DB to markdown/csv.
- Filters: section/ref/type/rank/difficulty/count.
- Output target folder: `backend/export/`.

## 5.2 Existing scripts to modify

1. `scripts/sync_question_bank_to_sqlite.py`
- Replace batch build orchestration with DB-first orchestration.
- New default behavior:
  - run migration check
  - run optional audits
  - run report generation
  - run markdown sync
- Keep temporary compatibility flag: `--legacy-import-from-batches`.

2. `scripts/build_question_bank.py`
- Mark as legacy importer utility (not canonical builder).
- Optional deprecation warning when used directly.

3. `scripts/build_question_bank_sqlite.py`
- Repurpose or deprecate:
  - either keep only for legacy CSV imports,
  - or route to migration/import pathways.

4. `scripts/assess_question_difficulty.py`
- Add DB write path for `question_difficulty_scores`.
- Keep CSV/MD report export as snapshot output.

5. `scripts/report_question_bank_quality.py`
- Update default paths to root `reports/`.
- Write `report_snapshots` entries for generated outputs.

6. `scripts/run_calibration_round.py`, `scripts/build_calibration_rewrite_pack.py`, `scripts/update_calibration_history.py`
- Update default input/output paths from old `manifests/reports/` to `reports/`.

7. `scripts/build_lab_snippet_catalog.py`, `scripts/freeze_syllabus_reference_map.py`
- Keep outputs in `config/` (already moved), ensure defaults match current structure.

8. `scripts/export_question_bank_markdown.py` and `scripts/export_question_bank_csv_from_sqlite.py`
- Add timestamp/header metadata support.
- Route default output to `export/` for ad-hoc exports (keep explicit `--out-*` override).

## 6) README and docs updates required

1. `README.md`
- Replace stale `manifests/*` and `prompts/*` paths with current `config/*`, `config/prompts/*`, and `reports/*`.
- Add DB-first workflow section with no batch dependency.
- Add “legacy import mode” section for one-time reconciliation.
- Add timestamp naming policy.

2. `config/overhaul_plan_acceptance_checklist.md`
- Replace `manifests` references with `config`/`reports` equivalents.
- Add DB governance acceptance checks (`bank_runs`, lineage, rubric score history).

## 7) 240-question reconciliation and update handling plan

This is mandatory before declaring DB-first cutover complete.

## 7.1 Reconciliation dataset
- Build expected legacy key set from all `batches/*_questions.md` question headers:
  - key format: `<batch_id>::<Qn>`.

## 7.2 Mapping rules
- If key exists in `questions` current row -> `present_current`.
- If not current but exists in `question_versions`/lineage -> `present_noncurrent_version`.
- If lineage marks source run retired -> `retired_origin`.
- Else -> `missing` (must be resolved).

## 7.3 Updated version behavior
- If a question was revised, do not overwrite original lineage.
- Insert new `question_versions` row and set `is_current=1` for latest version.
- Preserve source batch linkage in lineage table.

## 7.4 Completion gate
- Zero unresolved `missing` rows unless explicitly accepted in retirement registry.
- Produce signed reconciliation report in `reports/`.

## 8) File structure changes to finalize

## 8.1 Keep
- `config/` with:
  - `difficulty_rubric.yaml`
  - `question_blueprint.yaml`
  - `validation_checklist.md`
  - `prompts/*`
  - canonical reference data (`lab_snippet_catalog.json`, `syllabus_reference_map.json`)

## 8.2 Add
- `export/` (new): query-based user-facing exports.

## 8.3 Archive after cutover
- `batches/` to archive once no runtime dependency remains.
- Legacy scripts marked deprecated once reconciliation is complete.

## 9) Snapshot/report naming policy (required)

## 9.1 Filename format
- UTC timestamp prefix:
  - `YYYYMMDD_HHMMSS_<name>.<ext>`
- Example:
  - `20260304_211500_question_difficulty_audit.csv`

## 9.2 Embedded metadata header
- For markdown: top block with
  - `generated_utc`
  - `source_db`
  - `generator_script`
  - `filters_applied`
- For CSV: companion metadata row/block where practical, else in `report_snapshots` table.

## 10) Execution phases

## Phase 1 — Preflight and migration scaffolding
- Add DB migration script and new tables.
- Add path constants helper for `config/reports/export`.
- No cutover yet.

## Phase 2 — Legacy import + reconciliation
- Import all legacy batches to lineage/version tables.
- Backfill `bank_runs` from archived manifest.
- Run reconciliation report for 240-question completeness.

## Phase 3 — DB-first workflow cutover
- Refactor sync/orchestration to DB-first.
- Update report defaults to `reports/`.
- Add export query script and `export/` folder.

## Phase 4 — Docs and acceptance
- Update README + checklist.
- Run acceptance suite.
- Archive `batches/` only after all gates pass.

## 11) Acceptance criteria (must all pass)

1. Active workflow executes with `question_bank.db` as source and without reading `batches/`.
2. Reconciliation report confirms all legacy keys resolved (`present_current` / `present_noncurrent_version` / approved `retired_origin`).
3. `bank_runs` has migrated governance history from archived manifest.
4. Difficulty scores are persisted in DB with rubric version linkage.
5. Reports are written to `reports/` with timestamp naming + registry entries.
6. Exports can be generated on demand from DB to `export/`.
7. README and checklist reflect actual current paths and process.

## 12) Immediate next action after plan approval

Start Phase 1 implementation in this order:
1. `scripts/migrate_db_overhaul_v1.py`
2. `scripts/backfill_bank_runs_from_archive_manifest.py`
3. `scripts/reconcile_db_vs_legacy_batches.py` (dry-run first)
4. Update `sync_question_bank_to_sqlite.py` with compatibility flag and DB-first default scaffold
