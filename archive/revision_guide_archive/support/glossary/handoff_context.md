# Handoff Context (From Prior Work)

## What was fixed already
- Answer-key distribution was rebalanced across option-based question types.
- Canonical bank was updated at:
  - `azure_ai_ml_question_maker/manifests/question_bank.csv`
- Markdown retrieval bank was regenerated at:
  - `study_materials_new/question_bank.md`

## Why this handoff exists
A previous revision-guide output was not useful enough because it included extra report sections and inconsistent structure. This handoff enforces a practical, study-first format.

## User preferences captured
- Wants structured headings and predictable format.
- Wants definition-first explanations.
- Wants plain-English meaning before deep jargon.
- Wants tools/services explicitly called out and when to use them.
- Wants concise examples and code snippets only when useful.
- Wants common traps/fixes and fast-recall anchors.
- Does not want bloated meta sections.

## Important interpretation rules
- Question bank content should guide topic style, not frequency weighting.
- Do not assume that sparse topics are low importance.
- Include terms so they are easy to find via Ctrl+F.

## Glossary direction
- Keep one glossary file (`glossary.md`) with two sections:
  - Terms
  - Tools & Services
- No separate "artifacts" glossary required.
