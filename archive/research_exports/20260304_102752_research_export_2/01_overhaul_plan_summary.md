# Overhaul Plan Summary (Source: `QUESTION_MAKER_OVERHAUL_PLAN.md`)

## Original objectives
1. Raise difficulty to consistent multi-step reasoning.
2. Keep strict syllabus lock.
3. Keep question types mutable but machine-validated.
4. Block easy-but-valid questions before curation.
5. Use lab-derived realism where useful.

## Planned quality target
- Per-question threshold: score >= 21 (with stricter per-type mins).
- Batch target: >= 80% pass rate at hard target level.
- Hard-fail anti-patterns should block acceptance.

## Planned workstreams
- Difficulty framework + scoring
- Prompt/checklist redesign
- Type-specific hardening policy
- Lab-grounded scenario/code realism
- Curation/ranking upgrades
- Telemetry + governance

## Planned acceptance criteria
- Syllabus alignment preserved.
- Difficulty gate mandatory.
- Hardness pass rates improved materially.
- Shallow-pattern incidents reduced.
- Existing exports remain backward compatible.
