# DB Overhaul Implementation Journal

## Session 1 - 2026-03-04 (Phase 1 kickoff)

### Scope completed in this session
- Started implementation of Phase 1 from `overhaul_plan_db.md`.
- Added three foundational scripts:
	1. `backend/scripts/migrate_db_overhaul_v1.py`
	2. `backend/scripts/backfill_bank_runs_from_archive_manifest.py`
	3. `backend/scripts/reconcile_db_vs_legacy_batches.py`

### Database migration executed
- Command:
	- `python backend/scripts/migrate_db_overhaul_v1.py --workspace-root .`
- Result:
	- Migration applied: `db_overhaul_v1`
	- Tables created/confirmed:
		- `schema_migrations`
		- `question_versions`
		- `question_lineage`
		- `bank_runs`
		- `rubric_versions`
		- `question_difficulty_scores`
		- `report_snapshots`

### Governance backfill executed
- Dry-run command:
	- `python backend/scripts/backfill_bank_runs_from_archive_manifest.py --workspace-root . --dry-run`
- Apply command:
	- `python backend/scripts/backfill_bank_runs_from_archive_manifest.py --workspace-root .`
- Source:
	- `archive/bank_manifest.csv`
- Result:
	- Rows read: `11`
	- Inserted: `11`
	- Updated: `0`

### Legacy reconciliation executed
- Command:
	- `python backend/scripts/reconcile_db_vs_legacy_batches.py --workspace-root .`
- Outputs written:
	- `backend/reports/20260304_160038_legacy_batch_reconciliation.csv`
	- `backend/reports/20260304_160038_legacy_batch_reconciliation_summary.md`
- Reported counts:
	- `total=240`
	- `present_current=209`
	- `present_noncurrent_version=0`
	- `retired_origin=0`
	- `missing=31`

### Validation
- Static diagnostics (`get_errors`) on all new scripts: no errors.

### Notes
- Reconciliation is currently baseline-only against existing `questions` table because `question_versions`/`question_lineage` are newly introduced and not yet populated.
- This is expected at this stage and will be addressed by the legacy import and lineage population phase.

### Next actions (Session 2)
1. Implement `import_legacy_batches_to_db.py` to populate `question_lineage` and `question_versions`.
2. Re-run reconciliation and reduce `missing` by classifying legacy entries into current/noncurrent/retired lineage categories.
3. Start DB-first scaffold update in `sync_question_bank_to_sqlite.py` with compatibility switch.

## Session 2 - 2026-03-04 (Legacy import + DB-first sync scaffold)

### Scope completed in this session
1. Added legacy import script:
	- `backend/scripts/import_legacy_batches_to_db.py`
2. Updated reconciliation behavior for retired batch classification:
	- `backend/scripts/reconcile_db_vs_legacy_batches.py`
3. Refactored sync orchestrator to DB-first scaffold with compatibility flag:
	- `backend/scripts/sync_question_bank_to_sqlite.py`

### Legacy import implementation details
- Script behavior:
  - Imports legacy records from `batches/` using `build_question_bank.build_records`.
  - Inserts missing rows into `questions` as `legacy_import_unranked` to satisfy FK integrity and ensure coverage.
  - Populates `question_lineage` (`legacy::<bank_question_id>` IDs).
  - Populates `question_versions`:
	 - `v1` from legacy snapshot,
	 - optional `v2` current DB snapshot when current payload differs.
  - Supports modes: `append`, `upsert`, `dry-run`.

### Commands executed
1. Dry-run import:
	- `python backend/scripts/import_legacy_batches_to_db.py --workspace-root . --mode dry-run`
2. Applied import:
	- `python backend/scripts/import_legacy_batches_to_db.py --workspace-root . --mode upsert`
3. Reconciliation rerun (before retired classification patch):
	- `python backend/scripts/reconcile_db_vs_legacy_batches.py --workspace-root .`
4. Reconciliation rerun (after retired classification patch):
	- `python backend/scripts/reconcile_db_vs_legacy_batches.py --workspace-root .`
5. Sync smoke test (new DB-first scaffold):
	- `python backend/scripts/sync_question_bank_to_sqlite.py --workspace-root . --skip-markdown-sync`

### Key results
- Import dry-run:
  - `RECORDS_TOTAL=220`
  - `QUESTIONS inserted=11 existing=209`
  - `LINEAGE inserted=220 existing=0`
  - `VERSIONS inserted=209 existing=0`

- Import applied:
  - `RECORDS_TOTAL=220`
  - `QUESTIONS inserted=11 existing=209`
  - `LINEAGE inserted=220 existing=0`
  - `VERSIONS inserted=220 existing=0`

- Important interpretation:
  - Legacy parser ingest count is `220` (not `240`) because `batch_20260222_01` has empty answer key and therefore cannot yield full keyed record payloads.
  - Reconciliation still tracks full expected legacy header count (`240`).

- Reconciliation after patch:
  - `total=240`
  - `present_current=220`
  - `present_noncurrent_version=0`
  - `retired_origin=20`
  - `missing=0`

### Reconciliation artifacts generated in this session
- `backend/reports/20260304_160309_legacy_batch_reconciliation.csv`
- `backend/reports/20260304_160309_legacy_batch_reconciliation_summary.md`
- `backend/reports/20260304_160333_legacy_batch_reconciliation.csv`
- `backend/reports/20260304_160333_legacy_batch_reconciliation_summary.md`
- `backend/reports/20260304_160400_legacy_batch_reconciliation.csv`
- `backend/reports/20260304_160400_legacy_batch_reconciliation_summary.md`

### Sync orchestrator refactor notes
- `sync_question_bank_to_sqlite.py` now:
  1. applies migration baseline,
  2. optionally imports legacy batches with `--legacy-import-from-batches`,
  3. generates reconciliation snapshot (unless `--skip-reconciliation`),
  4. syncs markdown (unless `--skip-markdown-sync`).
- Legacy CSV cleanup tied to removed `manifests/reports` paths was removed.

### Validation
- No static errors reported for modified/added scripts via diagnostics.
- Sync smoke test completed successfully.

### Next actions (Session 3)
1. Add DB difficulty snapshot persistence wiring (`assess_question_difficulty.py` -> `rubric_versions` + `question_difficulty_scores`).
2. Update report scripts to root `reports/` defaults and register outputs in `report_snapshots`.
3. Begin README path/workflow corrections to reflect DB-first + new folder structure.

## Session 3 - 2026-03-04 (DB difficulty persistence + path migration + docs alignment)

### Scope completed in this session
1. Added DB persistence for difficulty snapshots and rubric versioning:
	- `backend/scripts/assess_question_difficulty.py`
2. Rebuilt and validated quality reporting script with DB-backed difficulty sourcing:
	- `backend/scripts/report_question_bank_quality.py`
3. Migrated script defaults from legacy `manifests/reports` to root `reports/` and moved static references to `config/` where applicable:
	- `run_calibration_round.py`
	- `build_calibration_rewrite_pack.py`
	- `update_calibration_history.py`
	- `build_lab_snippet_catalog.py`
	- `freeze_syllabus_reference_map.py`
	- `curate_question_bank.py`
	- `check_curation_balance_regression.py`
	- `audit_question_quality.py`
4. Updated docs to match current folder model and command paths:
	- `backend/README.md`
	- `backend/config/overhaul_plan_acceptance_checklist.md`

### Implementation details
- Difficulty script now writes:
	- rubric fingerprints/versions into `rubric_versions`
	- per-question score snapshots into `question_difficulty_scores`
	- report artifact metadata into `report_snapshots`
- Quality report now reads latest difficulty state from DB snapshots instead of relying on transient CSV-only assumptions.
- Script defaults now consistently target:
	- reports: `backend/reports/*`
	- static reference outputs: `backend/config/*`

### Commands executed (validation/smoke)
1. Diagnostics on modified scripts:
	- `get_errors` on all targeted Session 3 script files
	- Result: no static errors found.

2. Difficulty run (DB-backed):
	- `python backend/scripts/assess_question_difficulty.py --workspace-root . --bank-db backend/question_bank.db`
	- Result highlights:
		- wrote `reports/question_difficulty_audit.csv` (`rows=220`)
		- wrote `reports/question_difficulty_summary.md`
		- `RUBRIC_VERSION_ID=rubric::5b139bb934d50dd8`
		- `DB_DIFFICULTY_ROWS_WRITTEN=220`

3. Quality report run (DB-backed):
	- `python backend/scripts/report_question_bank_quality.py --workspace-root . --bank-db backend/question_bank.db`
	- Result highlights:
		- wrote `reports/question_quality_dashboard.md`
		- wrote `reports/question_difficulty_trends.csv`
		- `QUALITY_METRICS pass_rate=9.5% mean=17.63 median=17.00`

4. Calibration defaults smoke test:
	- `python backend/scripts/run_calibration_round.py --workspace-root .`
	- Result highlights:
		- wrote `reports/question_calibration_queue.csv` (`rows=40`)
		- wrote `reports/question_calibration_round.md`
		- `CALIBRATION_LATEST_PASS_RATE=9.545%`

5. Calibration history append smoke test:
	- `python backend/scripts/update_calibration_history.py --workspace-root . --round-notes "Session3 smoke validation"`
	- Result highlights:
		- appended `reports/question_calibration_history.csv`
		- recorded `round-20260304T161338Z`

### Documentation alignment outcomes
- Removed stale `manifests/` path references from updated README/checklist guidance.
- Standardized prompt and support paths to `config/prompts/*` and report outputs to root `reports/*`.

### Blockers and deviations
- No user-blocking blockers in this session.
- One intermediate script corruption occurred during iterative patching of `report_question_bank_quality.py`; resolved by full clean rebuild and revalidation in the same session.

### Session 3 close status
- Phase thread for Session 3 objectives is complete:
	1. Difficulty persistence: complete.
	2. Report path migration and snapshot registration: complete.
	3. Docs/workflow alignment: complete.

## Session 4 - 2026-03-04 (Phase 3 DB-first exports + runtime batch decoupling)

### Scope completed in this session
1. Added query-driven DB export script:
	- `backend/scripts/export_question_bank_query.py`
2. Updated existing full-bank exporters for timestamped `export/` defaults and snapshot registry:
	- `backend/scripts/export_question_bank_csv_from_sqlite.py`
	- `backend/scripts/export_question_bank_markdown.py`
3. Reduced implicit batch runtime dependency in sync orchestration:
	- `backend/scripts/sync_question_bank_to_sqlite.py`
	- behavior: reconciliation auto-skips when legacy `batches/` folder is absent.
4. README alignment for new export flow and runtime behavior:
	- `backend/README.md`

### Implementation details
- New `export_question_bank_query.py` supports DB-filtered exports with:
	- filters: `section_number`, `question_type`, `primary_subsection_ref`, `subsection_ref_contains`, `rank_lte`, `min_difficulty_score`, `passed_only`, `count`
	- output formats: `csv` or `md`
	- default output path: `backend/export/YYYYMMDD_HHMMSS_question_bank_query_export.<ext>`
	- `report_snapshots` registration with `filters_applied` JSON payload.

- `export_question_bank_csv_from_sqlite.py` now:
	- defaults to timestamped file under `export/` when `--out-csv` omitted
	- inserts `question_bank_csv_export` row into `report_snapshots`.

- `export_question_bank_markdown.py` now:
	- defaults to timestamped file under `export/` when `--out-md` omitted
	- adds metadata header block (`generated_utc`, `source_db`, `generator_script`, `filters_applied`)
	- inserts `question_bank_markdown_export` row into `report_snapshots`.

- `sync_question_bank_to_sqlite.py` now:
	- preserves reconciliation behavior when legacy batches exist
	- auto-skips reconciliation with explicit message when `batches/` folder is not present.

### Commands executed (validation/smoke)
1. Static diagnostics:
	- `get_errors` for:
		- `export_question_bank_query.py`
		- `export_question_bank_csv_from_sqlite.py`
		- `export_question_bank_markdown.py`
		- `sync_question_bank_to_sqlite.py`
	- Result: no static errors after final fix.

2. Query export (CSV):
	- `python backend/scripts/export_question_bank_query.py --workspace-root . --section-number 2 --question-type SingleSelect --count 10 --format csv`
	- Result:
		- wrote `backend/export/20260304_162047_question_bank_query_export.csv`
		- `rows=10`

3. Query export (Markdown):
	- `python backend/scripts/export_question_bank_query.py --workspace-root . --subsection-ref-contains 4.3 --passed-only --format md --count 8`
	- Result:
		- wrote `backend/export/20260304_162047_question_bank_query_export.md`
		- `rows=5`

4. Full markdown export defaults:
	- `python backend/scripts/export_question_bank_markdown.py --workspace-root . --in-db backend/question_bank.db`
	- Result:
		- wrote `backend/export/20260304_162056_question_bank_retrieval.md`
		- `rows=220`

5. Sync orchestration smoke:
	- `python backend/scripts/sync_question_bank_to_sqlite.py --workspace-root . --skip-markdown-sync`
	- Result:
		- migration step OK
		- reconciliation step OK (`missing=0`)
		- sync completed successfully

6. Full CSV export defaults (after fix):
	- `python backend/scripts/export_question_bank_csv_from_sqlite.py --workspace-root . --in-db backend/question_bank.db`
	- Result:
		- wrote `backend/export/20260304_162116_question_bank_export.csv`
		- `rows=220`

### Blockers and deviations
- One implementation issue occurred:
	- `IndentationError` in `export_question_bank_csv_from_sqlite.py` during first smoke run.
	- Resolution: corrected indentation in the `report_snapshots` insert block and revalidated successfully.
- No user-blocking blocker remains.

### Session 4 close status
- Phase 3 implementation moved forward with query export capability and DB-first runtime decoupling from legacy batches.
- Export outputs now consistently support timestamped `export/` snapshots with DB registry metadata.

## Session 5 - 2026-03-04 (Timestamped report snapshots for core quality artifacts)

### Scope completed in this session
1. Added timestamped snapshot-copy behavior for core difficulty reports:
	- `backend/scripts/assess_question_difficulty.py`
2. Added timestamped snapshot-copy behavior for core quality telemetry outputs:
	- `backend/scripts/report_question_bank_quality.py`

### Implementation details
- Both scripts now keep canonical stable filenames for downstream compatibility and additionally write UTC-prefixed snapshot copies:
	- canonical examples:
		- `reports/question_difficulty_audit.csv`
		- `reports/question_difficulty_summary.md`
		- `reports/question_quality_dashboard.md`
		- `reports/question_difficulty_trends.csv`
	- snapshot examples:
		- `reports/YYYYMMDD_HHMMSS_question_difficulty_audit.csv`
		- `reports/YYYYMMDD_HHMMSS_question_quality_dashboard.md`

- Snapshot files are also registered into `report_snapshots` with dedicated report types:
	- `question_difficulty_audit_csv_snapshot`
	- `question_difficulty_summary_md_snapshot`
	- `question_quality_dashboard_md_snapshot`
	- `question_difficulty_trends_csv_snapshot`

### Commands executed (validation/smoke)
1. Diagnostics:
	- `get_errors` for modified scripts
	- final result: no static errors.

2. Difficulty script run:
	- `python backend/scripts/assess_question_difficulty.py --workspace-root . --bank-db backend/question_bank.db`
	- Result highlights:
		- canonical outputs written
		- timestamped snapshot outputs written
		- `RUBRIC_VERSION_ID=rubric::5b139bb934d50dd8`

3. Quality script run:
	- `python backend/scripts/report_question_bank_quality.py --workspace-root . --bank-db backend/question_bank.db`
	- Result highlights:
		- canonical outputs written
		- timestamped snapshot outputs written
		- metrics emitted successfully (`pass_rate=9.5%`).

### Blockers and deviations
- One critical regression occurred during this session:
	- `assess_question_difficulty.py` returned `RUBRIC_VERSION_ID None` due to misplaced return statement during snapshot refactor.
	- Immediate fix applied: restored `return rubric_version_id` inside `upsert_rubric_version`.
	- Revalidation passed; regression closed in-session.

### Session 5 close status
- Timestamped report snapshot policy is now implemented for core difficulty/quality scripts without breaking existing stable file paths.
- No open blocker remains from this session.

## Session 6 - 2026-03-04 (Phase 4 acceptance automation + legacy deprecation hardening)

### Scope completed in this session
1. Added DB overhaul acceptance checker script:
	- `backend/scripts/check_db_overhaul_acceptance.py`
2. Marked legacy builders as deprecated-at-runtime with explicit warning messages:
	- `backend/scripts/build_question_bank.py`
	- `backend/scripts/build_question_bank_sqlite.py`
3. Fixed legacy builder output defaults to current folder model (`reports/` not removed `manifests/reports`):
	- `build_question_bank.py`
4. Updated README with acceptance-check command and legacy tooling status:
	- `backend/README.md`

### Acceptance checker details
- New script validates criteria and writes timestamped artifacts in `reports/`:
	- `*_db_overhaul_acceptance_check.csv`
	- `*_db_overhaul_acceptance_check.md`
- Checked criteria map to plan acceptance items:
	- schema readiness for DB-first tables
	- reconciliation `missing=0`
	- `bank_runs` populated
	- rubric + difficulty score persistence
	- `report_snapshots` population
	- DB export artifact existence
	- README/checklist path/process sanity

### Commands executed (validation/smoke)
1. Static diagnostics:
	- `get_errors` for new/modified scripts
	- Result: no static errors.

2. Acceptance checker run:
	- `python backend/scripts/check_db_overhaul_acceptance.py --workspace-root .`
	- Outputs:
		- `reports/20260304_162603_db_overhaul_acceptance_check.csv`
		- `reports/20260304_162603_db_overhaul_acceptance_check.md`
	- Result:
		- `ACCEPTANCE_STATUS PASS passed=7/7`

3. Legacy builder smoke (deprecated script still functional):
	- `python backend/scripts/build_question_bank.py --workspace-root . --suppress-legacy-warning`
	- Outputs:
		- `reports/question_bank_raw.csv`
		- `reports/question_bank_duplicates_exact.csv`
		- `reports/question_bank_duplicates_smart.csv`

4. Legacy CSV->SQLite compatibility smoke:
	- `python backend/scripts/build_question_bank_sqlite.py --workspace-root . --in-csv backend/reports/question_bank_raw.csv --out-db backend/question_bank_legacy_test.db --suppress-legacy-warning`
	- Result:
		- `WROTE_DB .../question_bank_legacy_test.db questions=220 options=872 refs=304`

### Blockers and deviations
- One critical inconsistency discovered and resolved in-session:
	- `build_question_bank.py` still wrote to `manifests/reports/*` (removed path model).
	- Fixed defaults to `backend/reports/*` and added explicit `--reports-dir` argument.
- No user-blocking blocker remains.

### Session 6 close status
- Phase 4 acceptance automation is now in place with reproducible PASS/FAIL artifacts.
- Legacy scripts are now explicitly marked compatibility-only and aligned with current folder structure.

## Session 7 - 2026-03-04 (Physical legacy cutover: `batches/` removal)

### Scope completed in this session
1. Physically removed legacy source folder:
	- `backend/batches`
2. Validated DB-first sync behavior after removal:
	- `backend/scripts/sync_question_bank_to_sqlite.py`
3. Re-ran acceptance automation post-cutover:
	- `backend/scripts/check_db_overhaul_acceptance.py`

### Commands executed (cutover + validation)
1. Legacy folder removal:
	- conditional PowerShell remove of `backend/batches`
	- Result: `BATCHES_REMOVED`

2. DB-first sync smoke after removal:
	- `python backend/scripts/sync_question_bank_to_sqlite.py --workspace-root . --skip-markdown-sync`
	- Result highlights:
		- migration baseline already applied (`db_overhaul_v1`)
		- legacy import skipped (DB-first mode)
		- reconciliation auto-skipped (`legacy batches folder not found`)
		- sync completed successfully against `question_bank.db`

3. Acceptance checker post-cutover:
	- `python backend/scripts/check_db_overhaul_acceptance.py --workspace-root .`
	- Outputs:
		- `reports/20260304_163001_db_overhaul_acceptance_check.csv`
		- `reports/20260304_163001_db_overhaul_acceptance_check.md`
	- Result:
		- `ACCEPTANCE_STATUS PASS passed=7/7`

### Blockers and deviations
- No critical blockers encountered.
- No regressions observed in DB-first runtime flow after physical legacy folder removal.

### Session 7 close status
- Physical legacy cutover is complete (`batches/` removed).
- DB-first operations and acceptance criteria remain green post-cutover.

