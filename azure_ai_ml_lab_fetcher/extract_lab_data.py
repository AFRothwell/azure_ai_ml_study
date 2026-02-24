#!/usr/bin/env python3
from __future__ import annotations

import csv
import json
import re
from dataclasses import asdict, dataclass
from pathlib import Path

KNOWN_REPOS = ["mslearn-azure-ml", "mslearn-ai-studio"]


@dataclass
class LabData:
    order: int
    repo: str
    local_file: str
    lab_file: str
    title: str
    included_in_original_list: bool
    section_headers: list[str]
    numbered_steps: list[str]
    markdown_text: str


def parse_order_repo_lab(local_name: str) -> tuple[int, str, str]:
    match = re.match(r"^(\d+)-(.+)\.md$", local_name)
    if not match:
        raise ValueError(f"Unexpected file format: {local_name}")

    order = int(match.group(1))
    remainder = match.group(2)

    repo = ""
    slug = ""
    for candidate in KNOWN_REPOS:
        prefix = f"{candidate}-"
        if remainder.startswith(prefix):
            repo = candidate
            slug = remainder[len(prefix):]
            break

    if not repo or not slug:
        raise ValueError(f"Unable to parse repo/slug from: {local_name}")

    lab_file = f"{slug}.md"
    return order, repo, lab_file


def parse_title(text: str, fallback: str) -> str:
    yaml_match = re.search(r"(?s)^---\s*\n.*?\n\s*title:\s*['\"]?(.*?)['\"]?\s*\n.*?\n---", text)
    if yaml_match:
        return yaml_match.group(1).strip()

    for line in text.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return fallback


def parse_headers(text: str) -> list[str]:
    headers: list[str] = []
    for line in text.splitlines():
        if re.match(r"^#{1,6}\s+", line):
            headers.append(re.sub(r"^#{1,6}\s+", "", line).strip())
    return headers


def parse_numbered_steps(text: str) -> list[str]:
    steps: list[str] = []
    in_code_block = False

    for raw_line in text.splitlines():
        line = raw_line.rstrip()
        if line.strip().startswith("```"):
            in_code_block = not in_code_block
            continue
        if in_code_block:
            continue

        match = re.match(r"^\s*\d+\.\s+(.*)", line)
        if match:
            step_text = match.group(1).strip()
            if step_text:
                steps.append(step_text)

    return steps


def parse_included_from_readme(readme_text: str) -> dict[str, bool]:
    included_map: dict[str, bool] = {}
    for line in readme_text.splitlines():
        if not line.startswith("|") or "|" not in line:
            continue
        parts = [p.strip() for p in line.strip().strip("|").split("|")]
        if len(parts) < 6:
            continue
        if not parts[0].isdigit():
            continue
        local_file = parts[4]
        status = parts[3]
        if local_file.endswith(".md"):
            included_map[local_file] = status == "✅"
    return included_map


def build_dataset(bundle_dir: Path) -> list[LabData]:
    readme_path = bundle_dir / "README.md"
    included_map = parse_included_from_readme(readme_path.read_text(encoding="utf-8"))

    labs: list[LabData] = []
    for file_path in sorted(bundle_dir.glob("*.md")):
        if file_path.name == "README.md":
            continue

        order, repo, lab_file = parse_order_repo_lab(file_path.name)
        text = file_path.read_text(encoding="utf-8")
        title = parse_title(text, fallback=lab_file)
        headers = parse_headers(text)
        steps = parse_numbered_steps(text)

        labs.append(
            LabData(
                order=order,
                repo=repo,
                local_file=file_path.name,
                lab_file=lab_file,
                title=title,
                included_in_original_list=included_map.get(file_path.name, False),
                section_headers=headers,
                numbered_steps=steps,
                markdown_text=text,
            )
        )

    labs.sort(key=lambda x: x.order)
    return labs


def write_outputs(root: Path, labs: list[LabData]) -> None:
    json_path = root / "labs_content_data.json"
    csv_path = root / "labs_content_data.csv"

    json_payload = [asdict(l) for l in labs]
    json_path.write_text(json.dumps(json_payload, ensure_ascii=False, indent=2), encoding="utf-8")

    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=[
                "order",
                "repo",
                "local_file",
                "lab_file",
                "title",
                "included_in_original_list",
                "section_headers",
                "numbered_steps_count",
                "numbered_steps",
                "markdown_text",
            ],
        )
        writer.writeheader()
        for l in labs:
            writer.writerow(
                {
                    "order": l.order,
                    "repo": l.repo,
                    "local_file": l.local_file,
                    "lab_file": l.lab_file,
                    "title": l.title,
                    "included_in_original_list": l.included_in_original_list,
                    "section_headers": " | ".join(l.section_headers),
                    "numbered_steps_count": len(l.numbered_steps),
                    "numbered_steps": " || ".join(l.numbered_steps),
                    "markdown_text": l.markdown_text,
                }
            )


def main() -> int:
    root = Path(__file__).resolve().parent
    bundle_dir = root / "lab_bundle"
    if not bundle_dir.exists():
        raise FileNotFoundError(f"Bundle folder not found: {bundle_dir}")

    labs = build_dataset(bundle_dir)
    write_outputs(root, labs)

    print(f"Extracted lab data for {len(labs)} labs")
    print(f"JSON: {root / 'labs_content_data.json'}")
    print(f"CSV:  {root / 'labs_content_data.csv'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
