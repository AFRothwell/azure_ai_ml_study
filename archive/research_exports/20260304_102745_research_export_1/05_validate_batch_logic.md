# Validation Gate Logic (`validate_batch.py`)

## What it enforces
- Question file ↔ answer key row mapping must match exactly.
- `subsection_refs` must be valid `x.x.x` tokens (pipe-separated).
- Cardinality by type/instruction (`SingleSelect`, `MultiSelect`, matching/hotspot/reorder).
- Rationale structure sections must exist (`Correct Answer`, `Why Correct`, `Why Others Are Wrong`, `Concept Anchor`).

## What it does not enforce
- Distractor plausibility.
- Cognitive difficulty level.
- Option parallelism / semantic closeness of wrong answers.

## Why this matters for difficulty
This gate blocks malformed questions, but easy questions still pass if they are structurally valid.
