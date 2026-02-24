# Glossary Workflow (Set up, Sock em, Knock em Down)

## Objective
Build and maintain `revision_guide/glossary.md` so every high-value term/tool used in `revision_guide/revision_guide.md` is present, clear, and exam-useful.

## Final Output Rules
- Final study artifact is Markdown: `revision_guide/glossary.md`.
- Working QA artifact is CSV: `revision_guide/glossary_working.csv`.
- CSV is allowed to be noisy/in-progress; Markdown must be clean and learner-facing.

## Format Settings (Writing Standard)
For **Terms** rows:
- Term: canonical name first (aliases in parentheses only if needed).
- Plain-English definition: one stable sentence, no fluff.
- Why it matters in questions: exam decision impact, not generic value.
- Where it appears: subsection refs like `2.3.3, 2.2.6`.

For **Tools & Services** rows:
- Use official product names.
- “When to use” must define decision boundary.
- “Common confusion” must be one-line and specific.

## Inclusion Priority
### Tier 1 (must-have)
- Metrics/objectives and evaluation terms.
- Core AML/MLOps entities (workspace, datastore, data asset, compute, pipeline, model registry).
- RAG/fine-tuning/prompt flow core terms.

### Tier 2 (high-value)
- Troubleshooting terms and artifact/logging concepts.
- Responsible AI operational terms.

### Tier 3 (nice-to-have)
- Secondary aliases and advanced nuances.

## Execution Loop (Rock em Sock em)
1. Extract candidate terms from `revision_guide/revision_guide.md`.
2. Add each candidate to `glossary_working.csv` with status.
3. Mark row as:
   - `include`
   - `merge-into-existing`
   - `exclude` (with explicit reason)
4. Promote `include` rows into `glossary.md`.
5. Run coverage check: spot-check terms from each major section (1.x, 2.x, 3.x, 4.x).
6. Final pass for duplicates, naming consistency, and plain-English clarity.

## Quality Gate (Definition of Done)
- No obvious high-value term missing from revision guide usage.
- No vague “why it matters” text.
- Metric family includes classification + regression + forecasting essentials.
- RAI + RAG + fine-tuning terminology present.
- Glossary remains scannable (avoid bloated duplicate rows).

## Change Control
- Add terms in CSV first.
- Promote to Markdown in batches.
- Keep deleted/merged rationale in CSV notes for traceability.

## Cadence
- After each glossary update batch, run a quick gap review against revision guide sections.
- Do one “final exam lens” review focused on traps and metric selection terms.
