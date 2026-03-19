# Glossary Workspace

This folder is the active glossary workspace for study content.

## Primary inputs
- `data/syllabus.md`
- `data/question_bank.md` (if present) or backend exports
- `archive/learning_style.md` (style constraints/history)

## Primary outputs
- `data/glossary/glossary.md` (learner-facing glossary)
- `data/glossary/working_files/*.csv` and `*.md` (working artifacts, audits, prompts)

## Current intent
- Keep `glossary.md` exam-decision focused and concept-first for in-app use.
- Maintain `## Terms` as structured term cards:
  - `### <Term>`
  - `**Definition:**`
  - `**Why it matters:**`
  - `**Exam trap:**`
  - `**Decision rule:**`
  - `**Related terms:**`
  - `**Where it appears:**`
- Keep `## Tools & Services` in table format for now.
- Treat `working_files/` as staging; move terms through `draft -> reviewed -> approved` before promotion.
