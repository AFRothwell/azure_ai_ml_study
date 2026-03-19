# Prompt for Other Agent (Glossary Enrichment)

You are improving the glossary for the Azure AI/ML study app.

## Read these inputs first
1. `data/syllabus.md`
2. `data/question_bank.md` (if available)
3. `data/glossary/glossary.md`
4. `data/glossary/working_files/tool_service_inventory.md`
5. `archive/learning_style.md`

## Target output
Update `data/glossary/working_files/glossary_enrichment_queue.csv` with richer term content for review.

## Required format per row
- `term`
- `status` (`draft`, `reviewed`, `approved`)
- `definition`
- `why_it_matters`
- `exam_trap`
- `decision_rule`
- `related_terms` (comma-separated)
- `where_appears` (`X.Y.Z` refs, comma-separated)
- `review_notes`

## Writing rules
- Keep wording plain-English and exam-practical.
- Do not add off-syllabus claims.
- `Exam trap` should describe a realistic confusion.
- `Decision rule` should be an actionable selection rule.
- Related terms should help disambiguate concept choices.

## Completion rule
- Return only CSV rows ready to append/replace in `glossary_enrichment_queue.csv`.
