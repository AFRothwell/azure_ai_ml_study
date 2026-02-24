# Revision Guide Handover

This folder is the primary workspace for producing the final revision guide deliverables.

## Why this handover exists
There is overlap in the workspace:
- `revision_guide/glossary/` now contains glossary outputs and related templates.
- `revision_guide/` should be treated as the canonical location for prompt + final revision-guide generation workflow.

This handover prevents scope drift and duplicate work.

## Canonical ownership
- Prompt and revision-guide orchestration: `revision_guide/`
- Glossary production assets and glossary-specific templates: `revision_guide/glossary/`

If content is produced in both locations, treat `revision_guide/` outputs as authoritative for the final run.

## Required inputs
1. `study_materials_new/syllabus_new.md`
2. `study_materials_new/question_bank.md`
3. `learning_style.md`
4. `revision_guide/deep_research_prompt.md`
5. `revision_guide/glossary/glossary.md` (as supporting glossary source)

## Immediate objective
Use the prompt in `revision_guide/deep_research_prompt.md` to generate the revision guide with:
- strict subsection formatting
- glossary-aware terminology use
- no executive map / no extra report-only sections

## Scope boundaries (important)
- Do not redesign glossary schema in this step.
- Do not move files between folders unless explicitly requested.
- Do not add extra chapters outside syllabus-driven flow.
- Keep one clear output path for revision-guide artifacts in `revision_guide/`.

## Suggested run sequence
1. Validate prompt is up to date in `revision_guide/deep_research_prompt.md`.
2. Use `revision_guide/glossary/glossary.md` as terminology reference.
3. Generate revision guide content.
4. Save final output in `revision_guide/` (recommended: `revision_guide/final_revision_guide.md`).
5. Add a short completion note with any known gaps.

## Quality gate checklist
- Every syllabus sub-subsection is covered.
- Heading structure is consistent.
- Terms are plain-English first.
- Tools/services are explained with "when to use" guidance.
- Content does not include disallowed sections.

## Handoff prompt (copy/paste)
Use this if you are delegating to another AI system:

"Read `revision_guide/deep_research_prompt.md` and generate the full revision guide from `study_materials_new/syllabus_new.md` and `study_materials_new/question_bank.md`. Use `learning_style.md` for style constraints and `revision_guide/glossary/glossary.md` for canonical terms. Keep output in `revision_guide/`. Do not add executive-map/report chapters. Follow strict heading structure and cover every sub-subsection exactly once."
