# Glossary + Revision Guide Handoff Pack

This folder is a self-contained handoff for another AI agent to build the revision guide and glossary without access to prior chat context.

## Goal
Produce a high-quality revision guide from `study_materials_new/syllabus_new.md` and `study_materials_new/question_bank.md`, with a **single Markdown glossary** that includes:
- Terms
- Tools & Services

## Source files to use
1. `study_materials_new/syllabus_new.md`
2. `study_materials_new/question_bank.md`
3. `learning_style.md`
4. `revision_guide/deep_research_prompt.md` (optional reference only)

## Required output files
1. `revision_guide/glossary/glossary.md`
   - Section: `## Terms`
   - Section: `## Tools & Services`
2. `revision_guide/glossary/revision_guide.md`
   - Full coverage across all syllabus sub-subsections
3. `revision_guide/glossary/coverage_check.md`
   - Checklist confirming all sub-subsections and glossary terms are covered

## Critical constraints
- Do not add an Executive Map section.
- Do not add a standalone QA checklist chapter (except the required `coverage_check.md`).
- Do not add a source-anchoring report chapter.
- Use proper Markdown headings (`#`, `##`, `###`) consistently.
- Keep explanations definition-first and plain English first.
- Treat question bank entries as examples of topic intent, not frequency truth.
- Do not infer low importance from low frequency in bank examples.
- Assume exam can ask anything in syllabus scope.
- Assume balanced preparation across the four top-level sections.

## Suggested build order
1. Build/normalize glossary terms and tools from syllabus + bank.
2. Draft revision guide per sub-subsection using the format spec.
3. Run coverage check and fill any gaps.
4. Final polish for clarity and consistency.

## Acceptance criteria
- Every syllabus sub-subsection appears in `revision_guide.md` exactly once.
- Every high-value term used in guide is present in `glossary.md`.
- Every major Azure tool/service referenced in guide is present in `glossary.md`.
- Formatting follows `revision_guide/glossary/revision_guide_format_spec.md`.
