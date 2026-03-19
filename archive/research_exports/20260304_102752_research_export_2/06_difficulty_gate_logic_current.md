# Current Difficulty Gate Logic (`assess_question_difficulty.py`)

## What is scored
Six dimensions (0–5 each):
- Constraint density
- Distractor plausibility
- Option parallelism
- Dependency reasoning
- Realistic context
- Ambiguity control

## Pass conditions
- Global threshold baseline + per-type minimum required score.
- `passed` boolean output per row.
- Deterministic `fail_reasons` output (machine-readable).

## Anti-pattern checks
- Includes hard-fail-style pattern detection such as:
  - `ONE_OPTION_COVERS_ALL`
  - `ALL_OR_NONE_OPTION`

## Warnings tracked
- `THROWAWAY_DISTRACTOR`
- `SHORT_STEM`
- `LOW_PARALLELISM`

## Current limitation signal
- Gate diagnostics are strong, but generation output still frequently trips the same warnings at high counts.
