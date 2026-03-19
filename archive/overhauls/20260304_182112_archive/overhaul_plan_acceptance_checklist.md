# Overhaul Plan Acceptance Checklist

Use this checklist to verify readiness against `QUESTION_MAKER_OVERHAUL_PLAN.md`.

## Scope guardrails (Phase 0)

- [ ] Baseline metrics snapshot is available from canonical bank reports.
- [ ] Frozen syllabus reference map exists in manifests (`syllabus_reference_map.json`/`syllabus_reference_map.csv`).
- [ ] Syllabus lock to `data/syllabus_new.md` is enforced in generation/validation workflow.

## Difficulty gate (Phase 1)

- [ ] `config/difficulty_rubric.yaml` is present and versioned.
- [ ] `scripts/assess_question_difficulty.py` runs and writes audit + summary reports.
- [ ] Hard-fail anti-patterns are emitted as deterministic machine-readable codes.

## Prompt + checklist hardening (Phase 2)

- [ ] Generation prompt contract is hard-first by default.
- [ ] Validation checklist includes objective hard-question checks.
- [ ] Authoring examples exist (`prompts/hardening_examples.md`).

## Lab-grounded realism (Phase 3)

- [ ] `scripts/build_lab_snippet_catalog.py` builds `config/lab_snippet_catalog.json`.
- [ ] Generation instructions require snippet `syllabus_refs` overlap with question refs.
- [ ] Off-syllabus lab detail leakage is explicitly prohibited.

## Curation and ranking (Phase 4)

- [ ] Curation uses difficulty signal in composite ranking.
- [ ] Rewrite-priority diagnostics are generated for failed difficulty items.
- [ ] Balance regression check report indicates pass (`question_balance_regression_check.md`).

## Calibration and stabilization (Phase 5)

- [ ] Quality dashboard + trend reports are generated each run.
- [ ] Calibration queue and round summary can be generated from rewrite priorities.
- [ ] At least one calibration round has been executed and logged in journal.

## Final acceptance gate

- [ ] All phase statuses in `IMPLEMENTATION_JOURNAL.md` are updated in order of execution.
- [ ] Evidence sessions are listed for each phase in the Phase Progress Tracker.
- [ ] Canonical outputs (`question_bank.csv`, markdown sync, SQLite flow compatibility) remain intact.
