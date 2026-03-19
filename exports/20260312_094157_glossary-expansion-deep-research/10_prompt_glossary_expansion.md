# Prompt For External AI: Expand Glossary Definitions

You are helping improve an Azure AI/ML study glossary.
Your task is to rewrite and expand glossary definitions so they are more useful for real understanding.

## Goal
- Keep format simple: term + definition only.
- Expand each definition into clear, practical, medium-length explanations.
- Make definitions teach the concept, not just label it.

## Required Output Format
For every term, output exactly:

### <Term>
<Definition paragraph(s)>

Do not add extra headings, metadata columns, tags, or tables.
Do not include sections like "Exam trap", "Decision rule", "Related terms", or "Where it appears".

## Writing Standard
Each definition should:
1. Be technically correct in Azure AI/ML context.
2. Use plain language without losing precision.
3. Explain practical significance (where/why it matters in workflows).
4. Distinguish the term from commonly confused terms when useful.
5. Be substantive (typically 2-4 sentences, not one-liners).

## Style Constraints
- No answer keys.
- No quiz tone.
- No filler.
- No repeated template phrasing across every term.
- Keep wording human and varied.

## Inputs You Will Receive
- A glossary terms file (term + current definition).
- Optional syllabus context and question-type style guide.

## Output Expectations
- Return one markdown block containing all rewritten terms.
- Preserve all existing term names exactly.
- Do not drop or rename terms.
