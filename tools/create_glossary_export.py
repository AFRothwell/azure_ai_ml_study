from __future__ import annotations

import argparse
import json
import re
import sqlite3
from collections import Counter
from datetime import datetime
from pathlib import Path


def _workspace_root() -> Path:
    return Path(__file__).resolve().parents[1]


def _slugify(value: str) -> str:
    cleaned = re.sub(r"[^a-z0-9]+", "-", value.strip().lower())
    return cleaned.strip("-") or "export"


def _extract_section(markdown: str, header: str, next_header: str | None = None) -> str:
    start = markdown.find(header)
    if start < 0:
        return ""
    start += len(header)
    if next_header:
        end = markdown.find(next_header, start)
        if end < 0:
            end = len(markdown)
    else:
        end = len(markdown)
    return markdown[start:end].strip()


def _question_bank_stats(db_path: Path) -> tuple[int, dict[str, int], list[tuple[str, int]]]:
    if not db_path.exists():
        return 0, {}, []

    with sqlite3.connect(db_path) as conn:
        conn.row_factory = sqlite3.Row
        total = conn.execute("SELECT COUNT(*) AS c FROM questions").fetchone()["c"]

        by_type_rows = conn.execute(
            """
            SELECT question_type, COUNT(*) AS c
            FROM questions
            GROUP BY question_type
            ORDER BY c DESC, question_type ASC
            """
        ).fetchall()
        by_type = {str(row["question_type"]): int(row["c"]) for row in by_type_rows}

        ref_rows = conn.execute(
            """
            SELECT subsection_refs
            FROM questions
            WHERE subsection_refs IS NOT NULL AND TRIM(subsection_refs) <> ''
            """
        ).fetchall()

    ref_counter: Counter[str] = Counter()
    for row in ref_rows:
        raw = str(row["subsection_refs"])
        for token in re.split(r"[|,]", raw):
            token = token.strip()
            if re.match(r"^\d+\.\d+\.\d+$", token):
                ref_counter[token] += 1

    return int(total), by_type, ref_counter.most_common(25)


def _build_prompt_file() -> str:
    return """# Prompt For External AI: Expand Glossary Definitions

You are helping improve an Azure AI/ML study glossary.
Your task is to rewrite and expand glossary definitions so they are more useful for real understanding.

## Goal
- Keep format simple: term + definition only.
- Expand each definition into clear, practical, medium-length explanations.
- Make definitions teach the concept, not just label it.

## Required Output Format
For every term, output exactly:

### <Term>
<Definition paragraph(s)>

Do not add extra headings, metadata columns, tags, or tables.
Do not include sections like "Exam trap", "Decision rule", "Related terms", or "Where it appears".

## Writing Standard
Each definition should:
1. Be technically correct in Azure AI/ML context.
2. Use plain language without losing precision.
3. Explain practical significance (where/why it matters in workflows).
4. Distinguish the term from commonly confused terms when useful.
5. Be substantive (typically 2-4 sentences, not one-liners).

## Style Constraints
- No answer keys.
- No quiz tone.
- No filler.
- No repeated template phrasing across every term.
- Keep wording human and varied.

## Inputs You Will Receive
- A glossary terms file (term + current definition).
- Optional syllabus context and question-type style guide.

## Output Expectations
- Return one markdown block containing all rewritten terms.
- Preserve all existing term names exactly.
- Do not drop or rename terms.
"""


def _build_exports_readme() -> str:
    return """# Exports

This folder is a timestamped export library.
Each subfolder is one export package.

## Naming convention
- `YYYYMMDD_HHMMSS_<export-name>`
- Example: `20260312_191530_glossary-expansion-pack`

## What belongs here
- Prompt packs for external AI workflows
- Data snapshots for handoff or research
- Context bundles (syllabus, glossary, style guides, stats)

## Generate a new glossary expansion export
From workspace root:

```powershell
python tools/create_glossary_export.py --name glossary-expansion-pack
```
"""


def _write_file(path: Path, content: str) -> None:
    path.write_text(content.rstrip() + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Create a timestamped glossary expansion export package.")
    parser.add_argument("--name", default="glossary-expansion-pack", help="Human-friendly export name.")
    args = parser.parse_args()

    root = _workspace_root()
    exports_root = root / "exports"
    exports_root.mkdir(parents=True, exist_ok=True)

    exports_readme = exports_root / "README.md"
    if not exports_readme.exists():
        _write_file(exports_readme, _build_exports_readme())

    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    slug = _slugify(args.name)
    export_dir = exports_root / f"{stamp}_{slug}"
    export_dir.mkdir(parents=True, exist_ok=False)

    glossary_path = root / "data" / "glossary" / "glossary.md"
    term_refs_path = root / "data" / "glossary" / "term_refs.json"
    syllabus_path = root / "data" / "syllabus.md"
    style_guide_path = root / "data" / "question_type_style_guide.md"
    rubric_path = root / "data" / "glossary" / "working_files" / "definition_quality_rubric.md"
    frontend_readme_path = root / "frontend" / "README.md"
    root_readme_path = root / "README.md"
    db_path = root / "backend" / "question_bank.db"

    glossary_text = glossary_path.read_text(encoding="utf-8") if glossary_path.exists() else ""
    terms_section = _extract_section(glossary_text, "## Terms", "## Tools & Services")
    tools_section = _extract_section(glossary_text, "## Tools & Services")

    term_refs_text = ""
    if term_refs_path.exists():
        payload = json.loads(term_refs_path.read_text(encoding="utf-8"))
        if isinstance(payload, dict):
            rows = []
            for term in sorted(payload.keys(), key=lambda item: item.lower()):
                refs = payload[term]
                refs_display = ", ".join(refs) if isinstance(refs, list) else str(refs)
                rows.append(f"- **{term}**: {refs_display}")
            term_refs_text = "\n".join(rows)

    total_questions, by_type, top_refs = _question_bank_stats(db_path)
    by_type_lines = "\n".join([f"- `{k}`: {v}" for k, v in by_type.items()]) if by_type else "- Not available"
    top_ref_lines = (
        "\n".join([f"- `{ref}`: {count}" for ref, count in top_refs]) if top_refs else "- Not available"
    )

    export_readme = f"""# Export Package: {args.name}

Created: {stamp}
Package folder: `{export_dir.name}`

## Purpose
This export is designed for external AI (for example ChatGPT Deep Research) to expand glossary definitions with higher verbosity and creativity while preserving technical accuracy.

## Included files
1. `01_project_context.md`
2. `02_glossary_terms_source.md`
3. `03_glossary_tools_services_source.md`
4. `04_term_reference_map.md`
5. `05_syllabus_source.md`
6. `06_question_type_style_guide.md`
7. `07_question_bank_snapshot.md`
8. `08_definition_quality_rubric.md`
9. `09_frontend_context.md`
10. `10_prompt_glossary_expansion.md`

## Suggested use
1. Load files 01-09 as context.
2. Use file 10 as the system/task prompt.
3. Ask the external AI to output full rewritten glossary terms markdown.
"""

    _write_file(export_dir / "00_README.md", export_readme)

    project_context = root_readme_path.read_text(encoding="utf-8") if root_readme_path.exists() else ""
    _write_file(export_dir / "01_project_context.md", project_context or "# Project Context\n\nNot available.")

    glossary_terms_content = f"# Glossary Terms Source\n\n{terms_section}" if terms_section else "# Glossary Terms Source\n\nNot available."
    _write_file(export_dir / "02_glossary_terms_source.md", glossary_terms_content)

    glossary_tools_content = (
        f"# Glossary Tools & Services Source\n\n{tools_section}"
        if tools_section
        else "# Glossary Tools & Services Source\n\nNot available."
    )
    _write_file(export_dir / "03_glossary_tools_services_source.md", glossary_tools_content)

    _write_file(
        export_dir / "04_term_reference_map.md",
        f"# Term Reference Map\n\n{term_refs_text or 'Not available.'}",
    )

    syllabus_content = syllabus_path.read_text(encoding="utf-8") if syllabus_path.exists() else "Not available."
    _write_file(export_dir / "05_syllabus_source.md", f"# Syllabus Source\n\n{syllabus_content}")

    style_guide_content = style_guide_path.read_text(encoding="utf-8") if style_guide_path.exists() else "Not available."
    _write_file(export_dir / "06_question_type_style_guide.md", style_guide_content)

    snapshot = f"""# Question Bank Snapshot

## Total questions
- {total_questions}

## By question type
{by_type_lines}

## Most frequent subsection refs (top 25)
{top_ref_lines}
"""
    _write_file(export_dir / "07_question_bank_snapshot.md", snapshot)

    rubric_content = rubric_path.read_text(encoding="utf-8") if rubric_path.exists() else "Not available."
    _write_file(export_dir / "08_definition_quality_rubric.md", rubric_content)

    frontend_context = (
        frontend_readme_path.read_text(encoding="utf-8") if frontend_readme_path.exists() else "Not available."
    )
    _write_file(export_dir / "09_frontend_context.md", frontend_context)

    _write_file(export_dir / "10_prompt_glossary_expansion.md", _build_prompt_file())

    print(str(export_dir))


if __name__ == "__main__":
    main()
