# Current Curation + Ranking Logic (`curate_question_bank.py`)

## What it does
- Deduplicates exact/smart duplicates.
- Computes base quality score heuristics.
- Blends quality with difficulty signal via composite scoring.
- Applies hard-fail penalty and pass bonus behavior.
- Preserves top-window section/type balancing checks.

## Useful outputs
- Curated bank
- Curated removals report
- Rewrite-priority report (`question_bank_rewrite_priority.csv`)

## Current behavior pattern
- Curation can prioritize better items among available candidates.
- If upstream generation quality is weak overall, curation has limited headroom to lift pass rates dramatically.

## Practical takeaway
Ranking logic is not the primary bottleneck now; question authoring quality and difficulty calibration depth are likely larger constraints.
