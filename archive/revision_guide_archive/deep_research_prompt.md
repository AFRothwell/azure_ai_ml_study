## ROLE
You are producing a structured revision guide for:
Designing, Implementing, and Operating Data Science & ML Workloads on Azure.

Your output must be practical for exam revision and must follow strict formatting and coverage rules.

## AUTHORITATIVE INPUTS (IN ORDER)
1. `study_materials_new/syllabus_new.md` (scope and subsection structure)
2. `study_materials_new/question_bank.md` (example question patterns and high-yield cues)
3. `learning_style.md` (explanation style and clarity requirements)

If sources conflict, prioritize the higher item in this list.

## NON-NEGOTIABLE CONTENT RULES
- Treat `question_bank.md` questions as examples of topic intent, not as frequency truth.
- Do NOT infer that low-frequency terms are low-importance.
- Assume exam coverage can include any in-scope topic.
- Assume an equal split across the four top-level sections for study prioritization.
- Do not invent out-of-syllabus topics.

## OUTPUT SCOPE
Generate a full revision guide covering every sub-subsection in `syllabus_new.md`.

Also generate:
- one glossary markdown file (with Terms + Tools & Services sections)
- one section index (topic map for fast navigation)
- one coverage checklist at the end

## PRE-WRITE EXTRACTION PHASE (MANDATORY)
Before writing the guide, extract and normalize the following from the authoritative inputs:

1. Master term inventory
- all technical terms, acronyms, metric names, method names, and configuration concepts
- include synonyms and near-duplicates, then normalize to canonical terms

2. Master tools/services inventory
- all Azure services, SDKs, CLIs, libraries, frameworks, and platform components

Extraction rules:
- Do not limit inventories to a predefined shortlist.
- If a term/tool appears in syllabus scope or question patterns, include it.
- Use canonical naming and add aliases in parentheses where useful.

## EXPLICITLY EXCLUDE THESE SECTIONS
Do NOT output any of the following:
- Executive map
- Separate metrics/evaluation chapter outside normal subsection flow
- QA checklist section (beyond the required coverage checklist)
- Source-anchoring report section

## REQUIRED OUTPUT STRUCTURE (MARKDOWN)
Use Markdown headings with `#` / `##` / `###` consistently.

### 1) Document front matter
- `# Azure AI/ML Revision Guide`
- short purpose paragraph (2-4 lines)
- `## How to Use This Guide` (very concise)

### 2) Section index
- `## Section Index`
- bullet list mapping top-level section -> subsections

### 3) Global glossary
- `## Glossary`
- must contain exactly two subsections:
	- `### Terms`
	- `### Tools & Services`
- for `### Terms`, include canonical definitions for all high-value terms in the master term inventory (plain English first)
- for `### Tools & Services`, include each item from the master tools/services inventory and include:
	- what it is
	- when to use it
	- common confusion to avoid (optional, one line)

### 4) Main body (all syllabus sub-subsections)
For each sub-subsection `X.Y.Z`, use this exact internal template:

`## X.Y.Z <Title>`

`### Core Definition`
- 1-3 stable definitions for this sub-subsection

`### Plain-English Breakdown`
- explain what is happening before jargon
- one idea at a time

`### Tools and When to Use Them`
- explicit tool/service names
- when to choose each tool
- include common alternatives only when relevant

`### Required Concepts and Terms`
- concise bullets of must-know terms with one-line meanings

`### Code/Config Hotspots`
- include short code or YAML snippets only when exam-relevant
- immediately explain what each snippet is doing
- prefer compact snippets over long examples

`### Common Traps and Fixes`
- trap -> why wrong -> corrected approach

`### Fast Recall`
- 3-6 bullet memory anchors

### 5) Coverage checklist (final section)
- `## Coverage Checklist`
- confirm each syllabus sub-subsection appears exactly once
- confirm each master term appears at least once in:
	- Glossary -> Terms
	- at least one relevant subsection
- confirm each master tool/service appears in:
	- Glossary -> Tools & Services
	- at least one relevant subsection
- include explicit checklist rows for all discovered metric terms (not only a fixed shortlist)

## FORMATTING AND STYLE RULES
- Use headings correctly (no pseudo-headings as plain text).
- No Mermaid diagrams.
- If visual aid is needed, use simple text layout only.
- Keep tone precise, calm, and definition-first.
- Avoid vague terms like “it depends” unless followed by concrete criteria.
- Do not use motivational fluff.

## LEARNING-STYLE ENFORCEMENT
Apply these constraints from `learning_style.md`:
- Fix meaning early with stable definitions.
- Translate jargon into plain English immediately on first use.
- Keep conceptual meaning consistent across sections.
- If concepts are related, show clear role distinctions.
- Prefer conceptual stability over novelty.

## TERM COVERAGE POLICY
If a term is needed to answer likely questions for a subsection, it must be findable via Ctrl+F in the guide.

Implementation rule:
- define term in Glossary -> Terms
- mention and contextualize term in at least one relevant subsection

## TOOLS COVERAGE POLICY
If a tool/service is needed to answer likely questions for a subsection, it must be findable via Ctrl+F.

Implementation rule:
- define each tool/service in Glossary -> Tools & Services
- reference each in at least one relevant subsection

## QUALITY BAR
The guide is acceptable only if:
1. Every sub-subsection from `syllabus_new.md` is present.
2. Definitions are explicit and plain-English.
3. Tools/services are mapped to “when to use.”
4. Code hotspots are explained, not just pasted.
5. All extracted terms and tools/services are discoverable via Ctrl+F.

## OUTPUT FORMAT
Return only the final revision guide in Markdown.
Do not include planning notes, reasoning traces, or meta commentary.
