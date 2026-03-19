# Current Generation Contract (What is Already Asked of the Generator)

## Existing contract highlights
- Hard-first target and strict syllabus lock.
- Strict template compliance by question type.
- No answer key leakage into learner-facing output.
- Regenerate on formatting/reference/cardinality failures.
- Explicit rationale schema requirements in answer key.
- Pre/post answer-distribution health checks.
- Required validator pass before acceptance.

## DB-only workflow alignment
- Operational scripts now use DB canonical input.
- Markdown retrieval bank regenerated from DB canonical source.

## Key issue
- Contract quality is strong on paper, but generated output still fails hardness thresholds at high rates.

## Research need
- Improve prompt mechanics so constraints are behaviorally effective, not only declarative.
