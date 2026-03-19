# Answer Distribution Health Logic (`check_answer_distribution_health.py`)

## What it enforces
- Label-token distribution health for:
  - `SingleSelect` (A/B/C/D)
  - `MultiSelect` token labels
  - `HotspotCodeCompletion` token labels
- Optional cap on overall `A` token share.

## What it improves
- Reduces key-pattern bias (e.g., too many A/B answers).

## What it does not improve
- Intrinsic question hardness.
- Distractor plausibility.
- Scenario reasoning depth.

## Difficulty implication
Balanced answer keys can still correspond to easy questions.
