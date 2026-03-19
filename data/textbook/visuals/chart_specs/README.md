# Chart Specs

Chart specs are JSON files consumed by `textbook/scripts/generate_charts.py`.

Naming:
- `{ref}_{slug}.json`

Required fields:
- `ref`
- `slug`
- `title`
- `x_label`
- `y_label`
- `series` (list of `{label, x, y}`)
