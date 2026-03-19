# Current Health Snapshot (Latest Reports)

## Source artifacts
- `manifests/reports/question_difficulty_summary.md`
- `manifests/reports/question_quality_dashboard.md`
- `manifests/reports/question_difficulty_trends.csv`

## Latest headline metrics
- Bank rows: 209
- Hardness pass rate: 10.0% (21/209)
- Mean difficulty score: 17.67
- Median difficulty score: 17.00
- Short-stem rate: 55.5% (116/209)
- Exact duplicate rate: 3.8% (8/209)
- Near-duplicate rate: 7.7% (16/209)

## Per-type pass rates
- SingleSelect: 14.6% (14/96)
- MultiSelect: 13.2% (5/38)
- HotspotCodeCompletion: 9.1% (2/22)
- DragDropReorder: 0.0% (0/22)
- DragDropMatching: 0.0% (0/17)
- YesNo: 0.0% (0/14)

## Anti-pattern and warning load
- Anti-patterns:
  - `ALL_OR_NONE_OPTION`: 9
  - `ONE_OPTION_COVERS_ALL`: 3
- Warnings:
  - `THROWAWAY_DISTRACTOR`: 123
  - `SHORT_STEM`: 116
  - `LOW_PARALLELISM`: 30

## Trend direction (same day progression)
- Hardness pass rate: 5.291% -> 10.048%
- Mean score: 16.942 -> 17.665
- Short-stem rate: 62.963% -> 55.502%

## Key conclusion
- Direction improved, but absolute quality remains far from target.
