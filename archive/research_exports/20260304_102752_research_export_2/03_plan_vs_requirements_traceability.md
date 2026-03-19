# Plan vs Requirements Traceability

## Status legend
- Implemented: mechanism exists and is wired.
- Partially met: mechanism exists but target effect is weak.
- Not met: requirement outcome is clearly not achieved.

## Traceability matrix

1) Difficulty gate that fails easy-but-valid items
- Status: **Implemented**
- Evidence: `assess_question_difficulty.py`, fail reasons, anti-patterns, per-type minimums.

2) Prompt/checklist hard-first behavior
- Status: **Implemented (artifact level)**
- Evidence: updated generation prompt/checklist artifacts and runbook commands.

3) Lab-grounded realism integration
- Status: **Implemented**
- Evidence: `build_lab_snippet_catalog.py`, `manifests/lab_snippet_catalog.json`.

4) Curation/ranking should prioritize hardness
- Status: **Implemented**
- Evidence: composite scoring, hard-fail penalties, rewrite-priority output.

5) Calibration loop with trend/governance
- Status: **Implemented**
- Evidence: calibration queue, rewrite pack, history CSV, telemetry trend rows.

6) Target outcome: >= 80% hard-target pass rate
- Status: **Not met**
- Evidence: latest pass rate ~10.0% (21/209).

7) Reduction of shallow patterns to acceptable levels
- Status: **Partially met / Not met for several warning classes**
- Evidence: high warning counts (`THROWAWAY_DISTRACTOR`, `SHORT_STEM`).

## Conclusion
The program is feature-complete enough for enforcement and monitoring, but not outcome-complete for hardness quality.
