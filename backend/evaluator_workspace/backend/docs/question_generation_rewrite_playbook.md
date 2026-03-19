# Question Generation And Rewrite Playbook

Updated: 2026-03-14

## Purpose
This playbook is the operational contract for generating, rewriting, and reintroducing questions without drifting from the established quality system.

It is designed to protect:
- syllabus alignment
- answer-cardinality correctness
- distractor quality and balance
- long-form explanation quality (`Why Correct`, `Why Others Are Wrong`, `Concept Anchor`)
- glossary quality and relevance

## Canonical References (Do Not Bypass)
- Blueprint and mix targets:
  - `backend/docs/question_blueprint.yaml`
- Validation checklist:
  - `backend/docs/validation_checklist.md`
- Difficulty rubric:
  - `backend/config/difficulty_rubric.yaml`
- Question-answer rubric:
  - `backend/config/question_answer_rubric.yaml`
- Glossary rubric:
  - `backend/config/glossary_rubric.yaml`
- Question type templates:
  - `data/question_type_style_guide.md`
- Syllabus source of truth:
  - `data/syllabus.md`

## Current Baseline (2026-03-14)
From fresh gate runs:

- Content gate: `FAIL`
  - question pass rate: `5.45%` (12/220)
  - glossary pass rate: `3.51%` (6/171)
  - alignment rate: `100.00%`
- Difficulty gate: `PASS`
  - difficulty pass rate: `100.0%` (220/220)
- Answer-distribution health: `PASS`
- Quality dashboard:
  - hardness pass rate: `100.0%`
  - mean difficulty score: `26.03`

Interpretation:
- Difficulty and distribution are healthy.
- Major drift is in explanation depth/structure and glossary richness, not subsection alignment.

## Primary Failure Patterns To Fix First
Question-answer gate dominant warnings:
- `THIN_WHY_OTHERS_WRONG` (216)
- `THIN_WHY_CORRECT` (215)
- `THIN_CONCEPT_ANCHOR` (177)

Question-answer hard-fails (must be zero):
- `CORRECT_OPTION_MENTIONED_AS_WRONG`
- `NONEXISTENT_OPTION_LABEL_REFERENCED`

Glossary gate dominant warnings:
- `MISSING_FAILURE_MODE` (165)
- `MISSING_EXAMPLE` (164)
- `MISSING_LONGHAND_SECTION` (161)
- `MISSING_SHORTHAND_SECTION` (161)

## Non-Negotiable Rewrite Rules
1. Do not activate rewritten questions until chunk gates pass and human review is complete.
2. Keep answer cardinality consistent with selection instruction.
3. Ensure `Why Others Are Wrong` covers non-key options explicitly for option-based questions.
4. Never reference nonexistent option labels in rationale.
5. Do not describe a correct option as wrong.
6. `Concept Anchor` must be transferable (rule/checklist), not topic restatement.
7. For glossary updates, every rewritten term must include:
   - `Shorthand` heading (`## Shorthand` or `**Shorthand**`)
   - `Longhand` heading (`## Longhand` or `**Longhand**`)
   - at least one concrete example
   - at least one risk/failure sentence (for example: "if ...", "without ...", "can break ...")
   - do **not** use the `Common mistake:` label

## Chunk-Based Rewrite Process (No Activation During Drafting)
Use this until content gate rates recover.

### Phase A: Select Chunk
- Chunk size: 20 questions.
- Priority order:
  1. rows with hard-fail codes
  2. lowest total-score rows
  3. highest-severity warning clusters

### Phase B: Rewrite
For each question in chunk:
- rewrite stem/options only if needed for coherence/parallelism
- fully rewrite rationale to satisfy `question_answer_rubric.yaml`
- verify correct-answer labels after rewrite

For mapped glossary terms:
- upgrade terms touched by the chunk to shorthand+longhand quality
- include examples and risk/failure language without using the `Common mistake:` label

### Phase C: Validate Chunk Candidate
Run:
```powershell
.\.venv\Scripts\python.exe backend\scripts\quality\run_content_quality_gate.py --workspace-root . --bank-db backend/question_bank.db --question-rubric-yaml backend/config/question_answer_rubric.yaml --glossary-rubric-yaml backend/config/glossary_rubric.yaml --glossary-md data/glossary/glossary.md --term-refs-json data/glossary/term_refs.json --syllabus data/syllabus.md --out-question-csv backend/reports/question_answer_quality_gate.csv --out-glossary-csv backend/reports/glossary_quality_gate.csv --out-summary-md backend/reports/content_quality_gate_summary.md --persist-mode both
.\.venv\Scripts\python.exe backend\scripts\quality\assess_question_difficulty.py --workspace-root . --bank-db backend/question_bank.db --rubric-yaml backend/config/difficulty_rubric.yaml --out-csv backend/reports/question_difficulty_audit.csv --out-summary-md backend/reports/question_difficulty_summary.md --persist-mode both
.\.venv\Scripts\python.exe backend\scripts\quality\check_answer_distribution_health.py --workspace-root . --bank-db backend/question_bank.db
.\.venv\Scripts\python.exe backend\scripts\quality\report_question_bank_quality.py --workspace-root . --bank-db backend/question_bank.db --difficulty-audit-csv backend/reports/question_difficulty_audit.csv --duplicates-exact-csv backend/reports/question_bank_duplicates_exact.csv --duplicates-smart-csv backend/reports/question_bank_duplicates_smart.csv --out-dashboard-md backend/reports/question_quality_dashboard.md --out-trends-csv backend/reports/question_difficulty_trends.csv --persist-mode both
```

### Phase D: Human Review Gate
Spot-check at least 5 rewritten questions before activation:
- 2 lowest score in chunk
- 2 random
- 1 highest complexity type (`HotspotCodeCompletion`/`DragDrop*`)

### Phase E: Activate Chunk (Later, Explicit Approval)
- only after content gate movement is confirmed and reviewed
- activate rewritten chunk in controlled batches

## Rubric Update Policy
Default: keep rubric thresholds unchanged.

Only update rubric when:
- repeated false positives are proven across representative samples, and
- changes are documented with before/after gate impact.

Current recommendation:
- no threshold softening.
- improve content to meet existing rubric.
