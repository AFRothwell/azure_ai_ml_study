# Glossary Workflow

## Objective
Maintain `data/glossary/glossary.md` so high-value terms/tools used across syllabus and labs are clearly defined.

## Working files
- `data/glossary/working_files/glossary_working.csv`
- `data/glossary/working_files/glossary_enrichment_queue.csv`
- `data/glossary/working_files/tool_service_inventory.csv`
- `data/glossary/working_files/tool_service_inventory.md`
- `data/glossary/working_files/deep_research_tool_service_prompt.md`

## Update loop
1. Pull candidates from `data/syllabus.md` and lab content in `tools/azure_ai_ml_lab_fetcher/`.
2. Draft/refresh term card fields in `glossary_enrichment_queue.csv` with status `draft`.
3. Review terms to `reviewed`, then `approved`.
4. Promote only `approved` rows into `data/glossary/glossary.md`.
5. Check for duplicates/aliases and tighten wording.

## Quality bar
- Plain-English definition first.
- “Why it matters” is decision-focused and exam-practical.
- Include one realistic `Exam trap` and one actionable `Decision rule` per term.
- Include `Related terms` that are actually useful in disambiguation.
- Tool entries include clear “when to use” and one concrete confusion trap.
