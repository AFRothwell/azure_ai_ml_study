# Curation and Ranking Logic (`curate_question_bank.py`)

## What it does
- Removes smart duplicates from clusters (keeps one deterministic candidate).
- Computes `quality_score` from heuristics:
  - question type weight,
  - stem length,
  - code bonus,
  - multi-subsection bonus.
- Applies optional top-window balancing by section/type.

## Key limitation
`quality_score` is a proxy for richness/variety, not a direct measure of exam reasoning difficulty.

## Difficulty implication
Longer stems or code blocks can rank higher even when distractors remain too obvious.
