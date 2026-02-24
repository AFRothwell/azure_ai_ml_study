#!/usr/bin/env python3
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CONTENT_ROOT = ROOT / "repo_content"
REPOS = ["mslearn-azure-ml", "mslearn-ai-studio"]


def sort_key(file_path: Path) -> tuple[int, str, str, str]:
    stem = file_path.stem
    match = re.match(r"^(\d+)([A-Za-z]?)", stem)
    if match:
        num = int(match.group(1))
        letter = match.group(2).lower()
    else:
        num = 999
        letter = ""
    archive_rank = 1 if "archive" in file_path.as_posix().lower() else 0
    return (num, letter, archive_rank, file_path.as_posix().lower())


def build_index(repo: str) -> None:
    repo_dir = CONTENT_ROOT / repo
    instructions_dir = repo_dir / "Instructions"
    if not instructions_dir.exists():
        return

    labs = [p for p in instructions_dir.rglob("*.md") if p.name.lower() != "readme.md"]
    labs.sort(key=sort_key)

    lines: list[str] = []
    lines.append(f"# {repo} Lab Order")
    lines.append("")
    lines.append("Complete labs in this order:")
    lines.append("")
    lines.append("| Order | Lab file | Path |")
    lines.append("|---:|---|---|")

    for idx, lab in enumerate(labs, start=1):
        rel = lab.relative_to(repo_dir).as_posix()
        lines.append(f"| {idx} | {lab.name} | {rel} |")

    (repo_dir / "LAB_ORDER.md").write_text("\n".join(lines), encoding="utf-8")


def main() -> int:
    for repo in REPOS:
        build_index(repo)
    print("Generated LAB_ORDER.md for each repo content folder")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
