# Textbook Production Standard

## Scope
This standard governs authoring, visuals, naming, compact/full behavior, and continuity for `textbook/textbook.md`.

## Authoring Rules
- Keep canonical content in one file: `textbook/textbook.md`.
- Use `## X.Y.Z [Title]` chapter headings for routable pages.
- Keep blocks concise and purpose-driven.
- Use directive blocks from `FORMATTING_GUIDE.md`.

## Continuity Rules
- Use `callback` directives to create chapter-to-chapter concept flow.
- `callback.kind` must be either:
  - `recall` (look back), or
  - `foreshadow` (look ahead).
- `callback.target` must reference an existing `X.Y.Z` chapter.

## Visual Production Rules
- Visual directive must include:
  - `kind` (`diagram|chart|image`)
  - `path`
  - `alt`
- Prefer deterministic generated assets over ad-hoc one-offs.
- Add visual only when it materially improves comprehension.

## Asset Naming Rules
- Diagram specs: `textbook/visuals/diagram_specs/{ref}_{slug}.mmd`
- Chart specs: `textbook/visuals/chart_specs/{ref}_{slug}.json`
- Chart outputs: `textbook/assets/generated/charts/{ref}_{slug}.png`
- Use lowercase and underscores in `{slug}`.

## Compact vs Full Rules
- Full mode is the teaching surface.
- Compact mode is the scan surface.
- Always visible in compact:
  - `exam-tip`
  - `decision-rule`
  - `warning`
- Summarize all other directive types unless explicitly marked compact-visible.

## Quality Gates
Run before committing chapter updates:
1. `python textbook/scripts/lint_textbook.py`
2. `python textbook/scripts/generate_charts.py` (if chart specs changed)
3. `python textbook/scripts/visual_qa_check.py`
4. `python textbook/scripts/capture_textbook_screenshots.py --base-url http://localhost:8501 --chapters ...` (when running UI regressions)

Checks enforce:
- valid directives and required metadata,
- callback target validity,
- glossary sync for `definition term="..."`,
- chapter structure completeness.

## App Integration Expectations
- Questions deep-link into chapter refs via `subsection_refs`.
- Switching between practice and textbook must not clear question session state.
- Right-rail compact notes must read from textbook nodes when available.
