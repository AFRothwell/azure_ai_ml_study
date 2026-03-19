# Current Quality Gate Logic (Validator + Quality Audit + Distribution)

## Structural validator (`validate_batch.py`)
Enforces:
- question ↔ key mapping consistency
- subsection ref format (`x.x.x` pipe-separated)
- answer cardinality consistency by instruction/type
- rationale section structure requirements

Does not enforce deeply:
- distractor plausibility
- cognitive hardness depth
- nuanced option parallelism quality

## Canonical quality audit (`audit_question_quality.py`)
Enforces:
- syllabus reference existence
- instruction/type compatibility
- non-empty stem/rationale presence
- optional auto-fix for certain rationale/link hygiene cases

Does not directly enforce:
- measured hardness score targets
- deep reasoning complexity

## Answer distribution health (`check_answer_distribution_health.py`)
Enforces:
- label/token spread for SingleSelect, MultiSelect, Hotspot
- anti-pattern key-position skew reduction

Does not enforce:
- intrinsic item difficulty or distractor realism

## Implication
Strong compliance and anti-guessing mechanics exist, but they do not by themselves produce hard questions.
