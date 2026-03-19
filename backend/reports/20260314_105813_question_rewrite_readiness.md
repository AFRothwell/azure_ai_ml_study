# Question Rewrite Readiness Report

Date: 2026-03-14 (UTC)

## Objective
Establish whether question generation/rewrite quality is ready for controlled reintroduction of inactive questions.

## Commands Executed
- `python backend/scripts/quality/run_content_quality_gate.py ... --persist-mode both`
- `python backend/scripts/quality/assess_question_difficulty.py ... --persist-mode both`
- `python backend/scripts/quality/check_answer_distribution_health.py ...`
- `python backend/scripts/quality/report_question_bank_quality.py ... --persist-mode both`

## Headline Results
- Content gate: **FAIL**
  - question pass rate: `5.45%` (12/220)
  - glossary pass rate: `3.51%` (6/171)
  - alignment rate: `100.00%`
- Difficulty gate: **PASS**
  - pass rate: `100.0%`
- Answer distribution: **PASS**
- Quality dashboard:
  - hardness pass: `100.0%`
  - mean difficulty: `26.03`

## Interpretation
Generation has **not** drifted on subsection alignment, answer-label distribution, or headline difficulty scoring.

Generation **has** drifted on explanation quality and glossary depth:
- rationale sections are often too thin to meet the answer-quality rubric
- glossary entries often miss required shorthand/longhand/example/failure-mode structure

## Dominant Failure Codes
Question-answer warnings:
- `THIN_WHY_OTHERS_WRONG` = 216
- `THIN_WHY_CORRECT` = 215
- `THIN_CONCEPT_ANCHOR` = 177

Question-answer hard-fails (must be zero):
- `CORRECT_OPTION_MENTIONED_AS_WRONG` = 2
- `NONEXISTENT_OPTION_LABEL_REFERENCED` = 2

Glossary warnings:
- `MISSING_FAILURE_MODE` = 165
- `MISSING_EXAMPLE` = 164
- `MISSING_LONGHAND_SECTION` = 161
- `MISSING_SHORTHAND_SECTION` = 161

## Spot-Check Findings
Hard-fail questions:
- `batch_20260223_05::Q18` (`HotspotCodeCompletion`) -> `NONEXISTENT_OPTION_LABEL_REFERENCED`
- `batch_20260223_04::Q1` (`MultiSelect`) -> `CORRECT_OPTION_MENTIONED_AS_WRONG`
- `batch_20260223_01::Q10` (`SingleSelect`) -> `CORRECT_OPTION_MENTIONED_AS_WRONG`
- `batch_20260223_04::Q12` (`HotspotCodeCompletion`) -> `NONEXISTENT_OPTION_LABEL_REFERENCED`

Random non-hard-fail sample still shows thin explanations:
- `batch_20260223_s2_01::Q14` -> thin correct/wrong/anchor sections
- `batch_20260223_03::Q8` -> thin correct/wrong/anchor sections
- `batch_20260223_s2_01::Q17` -> thin correct/wrong/anchor sections
- `batch_20260222_03::Q2` -> thin correct/wrong sections
- `batch_20260223_04::Q14` -> thin correct/wrong/anchor sections

High-quality reference currently in bank:
- `batch_20260223_06::Q13` scored `39/40` (pass) with only `THIN_WHY_OTHERS_WRONG` warning.

## Activation Recommendation
Do **not** reintroduce inactive questions yet.

Required before activation:
1. Zero hard-fails in question-answer gate.
2. Improve explanation depth so chunk-level question pass rate trends upward materially.
3. Upgrade glossary entries tied to rewritten chunks to satisfy shorthand/longhand/example/failure-mode requirements.
4. Run human spot-check pass per chunk before activation.

## Next Controlled Step
Begin chunked rewrite pilot (20 questions), prioritizing hard-fails and lowest-scoring rows, then re-run all gates before any activation.

