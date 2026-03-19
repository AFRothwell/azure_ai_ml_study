# Verified Metrics Snapshot (Current Evidence)

Source files:
- `25_question_difficulty_summary_verified.md`
- `26_question_quality_dashboard_verified.md`
- `27_question_difficulty_audit_verified.csv`
- `28_question_difficulty_trends_verified.csv`

## Snapshot date

- Difficulty dashboard generation time: `2026-03-08 12:21:56Z`
- Trend row timestamp: `2026-03-08T12:21:56Z`

## Headline outcomes

- Total bank rows: `220`
- Hardness pass rate: `100.0% (220/220)`
- Integrity-adjusted hardness pass rate: `100.0% (220/220)`
- Mean difficulty score: `26.04`
- Median difficulty score: `26.00`
- Anti-pattern count: `0`

## Type-level difficulty means (verified)

- `DragDropMatching`: `28.14`
- `DragDropReorder`: `26.64`
- `HotspotCodeCompletion`: `28.19`
- `MultiSelect`: `25.59`
- `SingleSelect`: `25.06`
- `YesNo`: `25.93`

## Residual warning profile

- `LOW_PARALLELISM`: `38`
- `SHORT_STEM`: `2`

Interpretation:
- Hard-gate pass and anti-pattern removal are complete in this snapshot.
- Some warning-level style debt remains (mainly parallelism tuning), even with full pass status.

## Duplication profile

- Exact duplicate rate: `3.6% (8/220)`
- Near-duplicate rate: `7.3% (16/220)`

## Why this snapshot matters for external AI

This gives a concrete target state:
- high hardness scores,
- zero hard anti-patterns,
- known residual warning classes for incremental quality polishing rather than foundational redesign.
