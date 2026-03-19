from __future__ import annotations

import json
from pathlib import Path

import matplotlib.pyplot as plt


def _project_root() -> Path:
    return Path(__file__).resolve().parents[2]


def _chart_spec_dir() -> Path:
    return _project_root() / "textbook" / "visuals" / "chart_specs"


def _chart_output_dir() -> Path:
    return _project_root() / "textbook" / "assets" / "generated" / "charts"


def _load_specs() -> list[Path]:
    spec_dir = _chart_spec_dir()
    if not spec_dir.exists():
        return []
    return sorted(spec_dir.glob("*.json"))


def _render_spec(path: Path, output_dir: Path) -> Path:
    payload = json.loads(path.read_text(encoding="utf-8"))
    ref = str(payload.get("ref", "unknown")).strip()
    slug = str(payload.get("slug", path.stem)).strip()
    title = str(payload.get("title", f"{ref} {slug}")).strip()
    x_label = str(payload.get("x_label", "x")).strip()
    y_label = str(payload.get("y_label", "y")).strip()
    series = payload.get("series", [])

    if not isinstance(series, list) or not series:
        raise ValueError(f"{path.name}: series must be a non-empty list")

    plt.figure(figsize=(7, 4.4), dpi=180)
    for item in series:
        label = str(item.get("label", "series")).strip()
        x_values = item.get("x", [])
        y_values = item.get("y", [])
        if len(x_values) != len(y_values):
            raise ValueError(f"{path.name}: x and y lengths must match for '{label}'")
        plt.plot(x_values, y_values, marker="o", linewidth=2.0, label=label)

    plt.title(title)
    plt.xlabel(x_label)
    plt.ylabel(y_label)
    plt.grid(alpha=0.28)
    plt.legend()
    plt.tight_layout()

    file_name = f"{ref}_{slug}.png"
    output_path = output_dir / file_name
    plt.savefig(output_path, format="png")
    plt.close()
    return output_path


def main() -> int:
    output_dir = _chart_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    specs = _load_specs()
    if not specs:
        print("No chart specs found.")
        return 0

    rendered = []
    for spec in specs:
        out = _render_spec(spec, output_dir)
        rendered.append(out)
        print(f"Rendered: {out}")

    print(f"Generated {len(rendered)} chart(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
