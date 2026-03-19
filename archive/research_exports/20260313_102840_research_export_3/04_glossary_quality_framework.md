# Glossary Quality Framework

Primary sources:
- `15_glossary_rubric.yaml`
- `20_definition_quality_rubric.md`
- `21_test_glossary_definition_quality.py`
- `12_generation_prompt_template.md`
- `13_validation_checklist.md`

## 1) Rubric model for glossary quality

Glossary entries are scored with a rubric (`max_total = 30`, `pass_threshold = 24`).

Dimensions:
- shorthand recall trigger (`weight: 5`)
- longhand conceptual depth (`weight: 7`)
- operational example quality (`weight: 6`)
- failure mode coverage (`weight: 6`)
- syllabus alignment and relevance (`weight: 6`)

## 2) Required entry structure

Hierarchy requirement:
- `### <Term>`
- `## Shorthand`
- `## Longhand`

This supports the app behavior where concise and expanded concept modes are both needed.

## 3) Hard-fail and warning signals

Hard-fail codes:
- `EMPTY_TERM_ENTRY`
- `DEFINITION_INCORRECT`
- `OFF_SYLLABUS_CLAIMS`
- `CONTRADICTS_CANONICAL_WORKFLOW`

Warnings:
- `MISSING_SHORTHAND_SECTION`
- `MISSING_LONGHAND_SECTION`
- `MISSING_EXAMPLE`
- `MISSING_FAILURE_MODE`
- `WEAK_SUBSECTION_ALIGNMENT`

## 4) Heuristic quality rules

Heuristic constraints include:
- shorthand word range (`18..55`),
- longhand minimum words (`>=120`),
- explicit example tokens (for example/e.g.),
- explicit failure-mode tokens (pitfall/failure mode/anti-pattern),
- required term-ref mapping in `term_refs.json`.

Concept relevance selection priority:
1. exact reference overlap,
2. same subtopic overlap,
3. same section fallback.

## 5) Plain-definition quality baseline

The definition-quality rubric (`20_definition_quality_rubric.md`) enforces:
- technical accuracy,
- plain-English clarity,
- practical usefulness,
- distinction from similar terms,
- completeness (usually 2+ sentences),
- neutral reference tone (no exam-trap/decision-template phrasing).

## 6) Automated test signals

`21_test_glossary_definition_quality.py` enforces:
- no old template field markers in glossary terms section,
- minimum substantive definition length per term,
- no exam-trap or generic template phrasing in final term text.

## 7) Why glossary quality affects question quality

Glossary quality is not separate from item quality:
- weak definitions degrade concept anchoring in rationales,
- poor term distinction increases ambiguous distractors,
- bad ref alignment weakens relevance in study-context panels.

The glossary rubric and tests protect the conceptual layer that question generation depends on.
