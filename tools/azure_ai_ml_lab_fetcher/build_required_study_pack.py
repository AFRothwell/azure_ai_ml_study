#!/usr/bin/env python3
from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent
INPUT_JSON = ROOT / "labs_content_data.json"
OUTPUT_DIR = ROOT / "required_labs_study_pack"

LANG_EXT = {
    "python": "py",
    "py": "py",
    "bash": "sh",
    "sh": "sh",
    "shell": "sh",
    "azurecli": "sh",
    "powershell": "ps1",
    "pwsh": "ps1",
    "yaml": "yml",
    "yml": "yml",
    "json": "json",
    "sql": "sql",
    "javascript": "js",
    "js": "js",
    "text": "txt",
}


@dataclass
class CodeBlock:
    language: str
    code: str


def slugify(text: str) -> str:
    return re.sub(r"[^a-zA-Z0-9]+", "-", text).strip("-").lower()


def extract_intro(markdown_text: str) -> str:
    lines = markdown_text.splitlines()
    cleaned: list[str] = []
    started = False
    for line in lines:
        stripped = line.strip()
        if stripped.startswith("# "):
            started = True
            continue
        if not started:
            continue
        if stripped.startswith("## "):
            break
        if stripped.startswith(">"):
            continue
        if stripped.startswith("```"):
            continue
        if stripped:
            cleaned.append(stripped)
    return " ".join(cleaned)[:600]


def extract_code_blocks(markdown_text: str) -> list[CodeBlock]:
    pattern = re.compile(r"^\s*```([a-zA-Z0-9_-]*)\s*\n(.*?)^\s*```", re.MULTILINE | re.DOTALL)
    blocks: list[CodeBlock] = []
    for match in pattern.finditer(markdown_text):
        language = (match.group(1) or "text").strip().lower()
        code = match.group(2).rstrip()
        if code:
            blocks.append(CodeBlock(language=language, code=code))
    return blocks


def load_required_labs() -> list[dict[str, Any]]:
    payload = json.loads(INPUT_JSON.read_text(encoding="utf-8"))
    required = [item for item in payload if item.get("included_in_original_list") is True]
    required.sort(key=lambda x: int(x.get("order", 9999)))
    return required


def write_per_lab_file(lab: dict[str, Any], code_dir: Path) -> tuple[str, int]:
    order = int(lab["order"])
    title = str(lab.get("title", "Untitled"))
    local_file = str(lab.get("local_file", ""))
    section_headers = lab.get("section_headers", []) or []
    steps = lab.get("numbered_steps", []) or []
    markdown_text = str(lab.get("markdown_text", ""))

    intro = extract_intro(markdown_text)
    code_blocks = extract_code_blocks(markdown_text)

    lab_slug = slugify(f"{order:03d}-{title}")
    lab_code_dir = code_dir / lab_slug
    lab_code_dir.mkdir(parents=True, exist_ok=True)

    code_file_lines: list[str] = []
    for idx, block in enumerate(code_blocks, start=1):
        ext = LANG_EXT.get(block.language, "txt")
        filename = f"snippet_{idx:02d}.{ext}"
        (lab_code_dir / filename).write_text(block.code + "\n", encoding="utf-8")
        code_file_lines.append(f"- {filename} ({block.language})")

    out_lines: list[str] = []
    out_lines.append(f"# {order:02d} - {title}")
    out_lines.append("")
    out_lines.append(f"- Source file: {local_file}")
    out_lines.append(f"- Code snippets extracted: {len(code_blocks)}")
    out_lines.append("")
    out_lines.append("## Lab overview")
    out_lines.append("")
    out_lines.append(intro if intro else "No overview text found.")
    out_lines.append("")
    out_lines.append("## Key sections")
    out_lines.append("")
    if section_headers:
        for h in section_headers:
            out_lines.append(f"- {h}")
    else:
        out_lines.append("- No section headers detected")
    out_lines.append("")
    out_lines.append("## Practice steps")
    out_lines.append("")
    if steps:
        for i, step in enumerate(steps, start=1):
            out_lines.append(f"{i}. {step}")
    else:
        out_lines.append("1. No numbered steps detected")
    out_lines.append("")
    out_lines.append("## Extracted code snippets")
    out_lines.append("")
    if code_file_lines:
        out_lines.extend(code_file_lines)
    else:
        out_lines.append("- No fenced code blocks were found in this lab")

    lab_filename = f"{order:03d}-{slugify(title)}.md"
    lab_doc_path = OUTPUT_DIR / "labs" / lab_filename
    lab_doc_path.write_text("\n".join(out_lines) + "\n", encoding="utf-8")

    return lab_filename, len(code_blocks)


def build_master_docs(required_labs: list[dict[str, Any]], per_lab_info: list[tuple[dict[str, Any], str, int]]) -> None:
    readme_lines: list[str] = []
    readme_lines.append("# Required Labs Study Pack")
    readme_lines.append("")
    readme_lines.append("This pack includes only labs marked as required from your original selection.")
    readme_lines.append("")
    readme_lines.append("| Order | Lab | Study Note | Code Snippets |")
    readme_lines.append("|---:|---|---|---:|")

    master_lines: list[str] = []
    master_lines.append("# Required Labs - Combined Notes")
    master_lines.append("")

    for lab, filename, snippets in per_lab_info:
        order = int(lab["order"])
        title = str(lab.get("title", "Untitled"))
        steps = lab.get("numbered_steps", []) or []
        headers = lab.get("section_headers", []) or []

        readme_lines.append(f"| {order} | {title} | labs/{filename} | {snippets} |")

        master_lines.append(f"## {order:02d} - {title}")
        master_lines.append("")
        master_lines.append("**Key sections**")
        master_lines.append("")
        for h in headers:
            master_lines.append(f"- {h}")
        if not headers:
            master_lines.append("- No section headers detected")

        master_lines.append("")
        master_lines.append("**Practice steps**")
        master_lines.append("")
        for i, step in enumerate(steps, start=1):
            master_lines.append(f"{i}. {step}")
        if not steps:
            master_lines.append("1. No numbered steps detected")
        master_lines.append("")

    (OUTPUT_DIR / "README.md").write_text("\n".join(readme_lines) + "\n", encoding="utf-8")
    (OUTPUT_DIR / "required_labs_combined_notes.md").write_text("\n".join(master_lines) + "\n", encoding="utf-8")


def main() -> int:
    if not INPUT_JSON.exists():
        raise FileNotFoundError(f"Missing input: {INPUT_JSON}")

    if OUTPUT_DIR.exists():
        for child in OUTPUT_DIR.iterdir():
            if child.is_file():
                child.unlink()
            else:
                for sub in child.rglob("*"):
                    if sub.is_file():
                        sub.unlink()
                for sub in sorted(child.rglob("*"), reverse=True):
                    if sub.is_dir():
                        sub.rmdir()
                child.rmdir()

    (OUTPUT_DIR / "labs").mkdir(parents=True, exist_ok=True)
    code_dir = OUTPUT_DIR / "code_snippets"
    code_dir.mkdir(parents=True, exist_ok=True)

    required_labs = load_required_labs()

    per_lab_info: list[tuple[dict[str, Any], str, int]] = []
    for lab in required_labs:
        filename, snippet_count = write_per_lab_file(lab, code_dir)
        per_lab_info.append((lab, filename, snippet_count))

    build_master_docs(required_labs, per_lab_info)

    print(f"Generated study pack for {len(required_labs)} required labs")
    print(f"Output: {OUTPUT_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
