# Textbook Formatting Guide (Directive Contract)

## Purpose
Define a stable authoring contract for a web-first textbook experience rendered in two modes:
- `full`: dedicated textbook page.
- `compact`: right-rail relevant notes on the question page.

## Core Principles
- Author semantically, not visually.
- Keep rendering/styling decisions in app logic and CSS.
- Keep one source of truth in `textbook/textbook.md`.
- Keep every `X.Y.Z` chapter routable and deep-linkable.

## Chapter Structure
Each chapter starts with:
- `## X.Y.Z [Title]`

Recommended authoring order per chapter:
1. `overview`
2. `goals`
3. one or more `definition`
4. `mental-model`
5. `example`
6. `exam-tip` and/or `decision-rule`
7. `quick-check` (optional but encouraged)
8. `bridge`

## Directive Syntax
Directive blocks use:

`:::directive key="value" key2="value2"`
`...body...`
`:::end`

Unknown directives must not crash parsing. They should render as generic content blocks.

## Supported Directives

### `overview`
- Purpose: chapter context and framing.
- Compact behavior: first 2 sentences.

### `goals`
- Purpose: explicit learning outcomes.
- Compact behavior: up to 4 bullets.

### `definition`
- Required meta: `term`.
- Purpose: canonical concept definition.
- Compact behavior: term + first sentence.

### `mental-model`
- Purpose: intuition and memory hooks.
- Compact behavior: first paragraph.

### `example`
- Optional meta: `title`.
- Purpose: worked practical scenario.
- Compact behavior: condensed summary.

### `exam-tip`
- Purpose: high-yield exam pattern.
- Compact behavior: always fully visible.

### `decision-rule`
- Purpose: if/then decision logic.
- Compact behavior: always fully visible.

### `warning`
- Purpose: common pitfalls and failure modes.
- Compact behavior: always fully visible.

### `callback`
- Required meta: `target`, `kind` (`recall` or `foreshadow`).
- Purpose: concept continuity across chapters.
- Compact behavior: brief line + target.

### `visual`
- Required meta: `kind` (`diagram|chart|image`), `path`, `alt`.
- Optional meta: `id`, `visibility`.
- Purpose: embed visual assets or diagram specs.
- Compact behavior: condensed summary unless explicitly hidden.

### `quick-check`
- Optional meta: `answer`.
- Purpose: short active recall check.
- Compact behavior: short prompt only.

### `bridge`
- Optional meta: `next`.
- Purpose: transition to next chapter.
- Compact behavior: typically hidden unless explicitly marked visible.

## Visibility Rules
Directive meta may include:
- `visibility="full"`
- `visibility="compact"`
- `visibility="both"`

Defaults:
- All directives default to `full`.
- `exam-tip`, `decision-rule`, `warning` are forced visible in compact mode regardless.

## Parser Output Contract
Each parsed node must normalize to:
- `type`: directive type.
- `ref`: owning chapter ref (`X.Y.Z`).
- `node_id`: stable id (`meta.id` or generated fallback).
- `title`: optional human title.
- `meta`: dictionary of parsed metadata.
- `body`: markdown body.
- `visibility`: `full|compact|both`.

Chapter objects should expose:
- `ref`
- `title`
- `nodes[]`

## Deep-Linking Contract
- Every chapter `X.Y.Z` is a navigable page route.
- Question `subsection_refs` deep-link into textbook chapter refs.
- `callback.target` refs must resolve to existing chapters.

## Visual Asset Contract
- Diagrams (source): `textbook/visuals/diagram_specs/`
- Chart specs (source): `textbook/visuals/chart_specs/`
- Generated assets: `textbook/assets/generated/`

Use deterministic names:
- Diagram spec: `{ref}_{slug}.mmd`
- Chart spec: `{ref}_{slug}.json`
- Chart output: `{ref}_{slug}.png`

## Compact Mode Defaults
- Always show: `exam-tip`, `decision-rule`, `warning`.
- Summarize: `overview`, `goals`, `definition`, `mental-model`, `example`, `quick-check`.
- Show `callback` target and one-line context.
- Hide `bridge` by default unless `visibility="both"` or `compact`.

## Authoring Example

`## 2.1.1 Use automated machine learning for tabular data`

`:::overview id="2-1-1-overview" visibility="both"`
AutoML for tabular data helps create strong baselines quickly with reproducible setup.
`:::end`

`:::definition term="Primary metric" id="2-1-1-primary-metric"`
The optimization target used to rank candidate runs.
`:::end`

`:::visual kind="chart" path="textbook/assets/generated/charts/2.1.1_metric_tradeoff.png" alt="Metric tradeoff curve" visibility="both"`
Use this chart to explain why accuracy can be misleading under class imbalance.
`:::end`

`:::callback target="2.1.2" kind="foreshadow" visibility="both"`
You will reuse this metric-selection logic in computer vision AutoML.
`:::end`
