#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
from pathlib import Path


def read_rows(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def main() -> int:
    parser = argparse.ArgumentParser(description="Export canonical question bank CSV to markdown retrieval format")
    parser.add_argument("--workspace-root", default=".", help="Workspace root path")
    parser.add_argument(
        "--in-csv",
        default="azure_ai_ml_question_maker/manifests/question_bank.csv",
        help="Input question bank CSV path relative to workspace root",
    )
    parser.add_argument(
        "--out-md",
        default="study_materials_new/question_bank.md",
        help="Output markdown path relative to workspace root",
    )
    args = parser.parse_args()

    root = Path(args.workspace_root).resolve()
    in_path = root / args.in_csv
    out_path = root / args.out_md

    if not in_path.exists():
        print(f"ERROR missing input: {in_path.as_posix()}")
        return 2

    rows = read_rows(in_path)

    lines: list[str] = []
    lines.append("# Question Bank (ChatGPT Retrieval Format)")
    lines.append("")
    lines.append(f"Total questions: {len(rows)}")
    lines.append("")

    for row in rows:
        qid = (row.get("bank_question_id") or "").strip()
        refs = (row.get("subsection_refs") or "").strip()
        title = (row.get("subsection_titles") or "").strip()
        qtype = (row.get("question_type") or "").strip()
        stem = (row.get("stem_text") or "").strip()
        selection = (row.get("selection_instruction") or "").strip()
        answers = (row.get("correct_answers") or "").strip()
        count = (row.get("correct_count") or "").strip()

        lines.append(f"## {qid}")
        if refs:
            lines.append(f"Sub-subsection refs: {refs}")
        if title:
            lines.append(f"Topic title: {title}")
        if qtype:
            lines.append(f"Type: {qtype}")
        lines.append("")
        lines.append(stem if stem else "[No stem captured]")
        lines.append(selection if selection else "Select one answer.")
        lines.append("")
        lines.append(f"Answer key (internal): {answers} | count={count}")
        lines.append("")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n".join(lines), encoding="utf-8")

    print(f"WROTE {out_path.as_posix()} (rows={len(rows)})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
