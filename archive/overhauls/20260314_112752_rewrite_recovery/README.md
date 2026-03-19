# Overhaul: 2026-03-14 Rewrite Recovery

This overhaul package tracks the stabilization pass focused on:
- explanation-quality recovery (`Why Correct`, `Why Others Are Wrong`, `Concept Anchor`)
- glossary structure recovery (`Shorthand`/`Longhand` + example + failure mode)
- chunked rewrite workflow before any question reactivation

## Included Artifacts
- `question_generation_rewrite_playbook.md`
- `question_rewrite_readiness_20260314.md`
- `scripts/rewrite_chunk_rationales.py`

## Chunk-1 Workflow
1. Select failing rows from `backend/reports/question_answer_quality_gate.csv` (hard-fails first, then lowest score).
2. Rewrite rationale sections for the selected chunk.
3. Re-run quality gates.
4. Review results before reactivation.

No reactivation should occur until chunk validation and human review are complete.

