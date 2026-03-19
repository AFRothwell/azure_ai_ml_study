# Canonical Quality Audit Logic (`audit_question_quality.py`)

## What it enforces
- Syllabus reference exists in syllabus doc.
- Selection instruction is valid for the question type.
- Stem is non-empty.
- Rationale has required sections.
- Optional auto-fix for missing rationale structure and empty rationale links.

## What it does not enforce
- Difficulty mix compliance (`easy/medium/hard`) in measured terms.
- Distractor quality and ambiguity checks.
- Multi-step reasoning depth in scenario questions.

## Difficulty implication
The quality audit is a strong formatting/compliance gate, not a hardness gate.
