# Glossary Schema (Single Markdown File)

Create one file: `glossary.md`

## Section 1: Terms
Use this table shape:

| Term | Plain-English definition | Why it matters in questions | Where it appears |
|---|---|---|---|
| Primary metric | The single score used to choose the best tuning trial. | Wrong metric selects wrong model. | 2.3.3, 2.1.4, 2.1.5 |

Rules:
- Canonical term name in first column.
- Include aliases in parentheses only when needed.
- Keep definitions short and stable.

## Section 2: Tools & Services
Use this table shape:

| Tool/Service | What it is | When to use | Common confusion |
|---|---|---|---|
| Azure ML Sweep job | Service for hyperparameter trial runs. | Use when exploring parameter space. | It optimizes only the configured primary metric. |

Rules:
- Prefer official product names.
- Focus on practical decision boundaries.
- Keep "Common confusion" to one line.

## Coverage rule
Every term or tool used materially in `revision_guide.md` should exist in `glossary.md`.
