# Prompt for Other Agent (Copy/Paste)

You are creating study materials for Azure AI/ML from local workspace files.

## Inputs to read first
1. `study_materials_new/syllabus_new.md`
2. `study_materials_new/question_bank.md`
3. `learning_style.md`
4. `revision_guide/glossary/README.md`
5. `revision_guide/glossary/handoff_context.md`
6. `revision_guide/glossary/revision_guide_format_spec.md`
7. `revision_guide/glossary/glossary_schema.md`

## Task
Produce three files:
1. `revision_guide/glossary/glossary.md`
2. `revision_guide/glossary/revision_guide.md`
3. `revision_guide/glossary/coverage_check.md`

## Non-negotiable constraints
- No Executive Map section.
- No source-anchoring report chapter.
- No separate giant QA chapter.
- Use correct Markdown headings everywhere.
- Keep structure consistent per sub-subsection.
- Terms and tools must be easy to find via Ctrl+F.
- Treat question bank as pattern/context source, not frequency truth.
- Assume all syllabus topics are testable.

## Glossary requirements
- Single glossary markdown file with two sections:
  - `## Terms`
  - `## Tools & Services`
- Follow table formats from `revision_guide/glossary/glossary_schema.md`.

## Revision guide requirements
- Cover every sub-subsection in syllabus order.
- Use exact template from `revision_guide/glossary/revision_guide_format_spec.md`.
- In each section include clear definitions, tool choices, and traps/fixes.

## Coverage check requirements
- List all syllabus sub-subsections and mark present/missing.
- List glossary coverage for high-value terms and tools used in guide.
- End with PASS/FAIL summary and missing-item list.

## Output quality bar
Return only the final file contents in Markdown form; no process notes.
