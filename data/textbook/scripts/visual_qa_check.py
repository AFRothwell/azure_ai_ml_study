from __future__ import annotations

import re
import shlex
from pathlib import Path


CHAPTER_RE = re.compile(r"^##\s+((?:\d+\.){2}\d+)\s+(.+)$")
DIRECTIVE_RE = re.compile(r"^:::\s*([A-Za-z0-9_-]+)(.*)$")


def _project_root() -> Path:
    return Path(__file__).resolve().parents[2]


def _textbook_path() -> Path:
    return _project_root() / "textbook" / "textbook.md"


def _parse_meta(raw: str) -> dict[str, str]:
    cleaned = raw.strip()
    if not cleaned:
        return {}
    try:
        tokens = shlex.split(cleaned, posix=True)
    except ValueError:
        tokens = cleaned.split()
    out: dict[str, str] = {}
    for token in tokens:
        if "=" not in token:
            continue
        key, value = token.split("=", 1)
        out[key.strip().lower()] = value.strip().strip('"').strip("'")
    return out


def main() -> int:
    path = _textbook_path()
    if not path.exists():
        print(f"Missing textbook source: {path}")
        return 1

    lines = path.read_text(encoding="utf-8").splitlines()
    current_ref = ""
    issues: list[str] = []
    warnings: list[str] = []

    idx = 0
    while idx < len(lines):
        line = lines[idx]
        chapter_match = CHAPTER_RE.match(line)
        if chapter_match:
            current_ref = chapter_match.group(1).strip()
            idx += 1
            continue

        directive_match = DIRECTIVE_RE.match(line.strip())
        if not directive_match:
            idx += 1
            continue

        directive = directive_match.group(1).strip().lower()
        if directive == "end":
            idx += 1
            continue

        meta = _parse_meta(directive_match.group(2))
        body_lines: list[str] = []
        idx += 1
        while idx < len(lines) and not lines[idx].strip().startswith(":::end"):
            body_lines.append(lines[idx])
            idx += 1
        body = "\n".join(body_lines).strip()

        if directive == "visual":
            raw_path = meta.get("path", "").strip()
            if not raw_path:
                issues.append(f"{current_ref}: visual directive missing path")
            else:
                full = Path(raw_path)
                if not full.is_absolute():
                    full = _project_root() / full
                if not full.exists():
                    issues.append(f"{current_ref}: missing visual asset {raw_path}")

        if directive in {"overview", "mental-model", "example"} and len(body) > 1400:
            warnings.append(
                f"{current_ref}: {directive} block exceeds 1400 chars (possible wall-of-text risk)"
            )

        if idx < len(lines) and lines[idx].strip().startswith(":::end"):
            idx += 1

    if warnings:
        print("Visual QA warnings:")
        for warning in warnings:
            print(f"- {warning}")

    if issues:
        print("Visual QA failed:")
        for issue in issues:
            print(f"- {issue}")
        return 1

    print("Visual QA passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
