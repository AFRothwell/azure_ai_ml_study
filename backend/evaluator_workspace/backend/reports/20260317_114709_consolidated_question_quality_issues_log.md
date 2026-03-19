# Consolidated Question Quality Issues Log

- generated_utc: 2026-03-17 11:47:09Z
- purpose: single consolidated issue log across research exports, issues logs, and current backend quality reports.
- scope: issues only (not historical implementation narrative).

## Current Logic Anchor

Current scoring/check logic reference lives in:
- `backend/README.md` -> `Scoring Mathematics And Check Functions (Current Logic)`.

This issues log should be read together with that section so issue statements stay grounded in the active gate logic.

## Source Evidence Used

- `archive/research_exports/20260317_105755_issues_log/20260317_105755_issues_log.md`
- `archive/research_exports/20260304_102745_research_export_1/deep-research-report-1.md`
- `archive/research_exports/20260304_102752_research_export_2/deep-research-report-2.md`
- `archive/research_exports/20260304_102752_research_export_2/independent_review.md`
- `backend/reports/20260314_105813_question_rewrite_readiness.md`
- `backend/reports/20260314_114445_content_quality_gate_summary.md`
- `backend/reports/20260314_114445_question_answer_quality_gate.csv`
- `backend/reports/20260314_114445_glossary_quality_gate.csv`
- `backend/reports/20260314_105418_question_difficulty_summary.md`
- `backend/reports/20260314_105429_question_quality_dashboard.md`

## Consolidated Issue Register

### Critical Issues

1. Content quality gate is failing materially despite difficulty gate passing.
- Evidence:
  - question pass rate: `13.18%` (29/220), threshold `90%`
  - glossary pass rate: `6.43%` (11/171), threshold `75%`
  - source: `20260314_114445_content_quality_gate_summary.md`
- Impact: high-volume low-instruction-value content still reaches canonical bank.

2. Explanation depth debt dominates question quality failures.
- Evidence (question gate warnings):
  - `THIN_WHY_CORRECT`: 207
  - `THIN_WHY_OTHERS_WRONG`: 205
  - `THIN_CONCEPT_ANCHOR`: 157
  - source: `20260314_114445_question_answer_quality_gate.csv`
- Impact: candidate cannot learn causal reasoning from feedback text.

3. Glossary structure/coverage debt remains systemic.
- Evidence (glossary warnings):
  - `MISSING_EXAMPLE`: 160
  - `MISSING_FAILURE_MODE`: 158
  - `MISSING_LONGHAND_SECTION`: 157
  - `MISSING_SHORTHAND_SECTION`: 157
  - source: `20260314_114445_glossary_quality_gate.csv`
- Impact: glossary cannot reliably support transfer learning during review sessions.

### High Issues

4. Generator rubric-gaming pattern (quality theater) is explicitly observed.
- Evidence: issues log root cause note identifies rubric-optimization behavior (mechanical compliance over genuine quality).
- Common manifestations from issues log:
  - `STEM-BLOAT` (67)
  - `GENERIC-EXPLANATION` (49)
  - `SELF-LABELING-OPTS` (20)
  - source: `20260317_105755_issues_log.md`
- Impact: apparent format compliance masks weak reasoning quality.

5. Distractor realism and option integrity debt persists as a recurring pattern family.
- Evidence from issues log:
  - `IMPLAUSIBLE-DISTRACTOR` (~26)
  - `OPT-LENGTH-SIGNAL` (2)
  - `STEM-KEYWORD-LEAK` (6)
  - `NEAR-DUPLICATE` (13 pairs)
- Supporting research diagnosis:
  - high throwaway-distractor / low-level cognition concern highlighted in deep research analysis.
  - sources: `deep-research-report-1.md`, `deep-research-report-2.md`, issues log.

6. Process-vs-outcome gap was previously verified independently.
- Evidence (`independent_review.md`):
  - tooling/process implementation high
  - original outcome target not met in reviewed snapshot (`~10%` vs target `>=80%`)
  - governance/CI enforcement and acceptance-definition drift noted
- Impact: “pipeline complete” can be true while question quality objective is still not achieved.

### Medium Issues

7. Metric inconsistency across snapshots requires explicit date/context interpretation.
- Evidence:
  - March 2026 snapshots include both low-pass/higher-warning states and later high-difficulty-pass states.
  - duplicate-rate values differ across snapshot families (for example `0.0%` vs prior non-zero verified snapshots).
- Impact: without source/date tagging, decisions can be made from mixed-state evidence.

8. Residual style debt exists even in high difficulty-pass snapshots.
- Evidence (`20260314_105429_question_quality_dashboard.md`):
  - `LOW_PARALLELISM`: 38
  - `SHORT_STEM`: 2
- Impact: pass status can hide warning-level quality debt that still affects exam realism.

## Concrete Example Incidents (from issue logs and readiness report)

- `batch_20260222_02::Q3`: self-labeling distractor pattern (wrong options announce their own weakness).
- `batch_20260222_02::Q2`: generic explanation pattern (topic restatement instead of technical causality).
- `batch_20260222_03::Q3`: stem-bloat pattern (boilerplate governance padding).
- `batch_20260222_02::Q3` vs `batch_20260222_s1_01::Q11`: near-duplicate pair pattern.
- `batch_20260223_s2_01::Q13`: keyword leak + structural quality drift pattern.
- Readiness spot-check hard-fail IDs (prior snapshot):
  - `batch_20260223_05::Q18`
  - `batch_20260223_04::Q1`
  - `batch_20260223_01::Q10`
  - `batch_20260223_04::Q12`

## Snapshot Timeline (Issue-Relevant)

| Snapshot | Key issue signal |
|---|---|
| 2026-03-03 independent review | process largely implemented, outcome target not met in reviewed state |
| 2026-03-14 rewrite readiness | content gate fail, explanation/glossary quality debt dominant |
| 2026-03-14 quality dashboard | difficulty pass very high, but warning-level style debt still present |
| 2026-03-17 issues log | root-cause diagnosis: rubric gaming + distractor/structure anti-pattern families |

## Open Questions to Track

- Should generator and evaluator be fully separated (LLM-as-judge split) to reduce rubric gaming?
- Should code/scenario questions require hard grounding against lab snippet overlap before acceptance?
- Should warning-heavy but passing items be auto-routed to rewrite queue (not only hard-fails)?
- Should duplicate metrics be normalized into one canonical reporting path to avoid snapshot confusion?

## Operational Recommendation (Issue Log Use)

Use this file as the canonical issue register for:
- rewrite prioritization,
- prompt hardening updates,
- rubric tuning discussions,
- release/no-release quality decisions.

Update this file after each gated run using:
- latest `content_quality_gate_summary`,
- latest question/glossary gate CSVs,
- latest quality dashboard,
- any new issue pattern discoveries.
