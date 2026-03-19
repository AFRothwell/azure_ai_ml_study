#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import json
import re
from pathlib import Path

SUBSUBSECTION_RE = re.compile(r"^####\s+Sub-subsection\s+(\d+\.\d+\.\d+):\s+(.+?)\s*$", re.MULTILINE)


def parse_refs(syllabus_text: str) -> list[dict[str, str]]:
    matches = list(SUBSUBSECTION_RE.finditer(syllabus_text))
    rows: list[dict[str, str]] = []
    for index, match in enumerate(matches):
        ref = match.group(1).strip()
        title = match.group(2).strip()
        start = match.end()
        end = matches[index + 1].start() if index + 1 < len(matches) else len(syllabus_text)
        section_text = syllabus_text[start:end]

        section_match = re.search(r"##\s+Section\s+(\d+):", syllabus_text[: match.start()], re.MULTILINE)
        section_number = section_match.group(1).strip() if section_match else ""

        rows.append(
            {
                "subsection_ref": ref,
                "subsection_title": title,
                "section_number": section_number,
                "content_char_count": str(len(section_text.strip())),
            }
        )
    return rows


def write_csv(path: Path, rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["subsection_ref", "subsection_title", "section_number", "content_char_count"],
        )
        writer.writeheader()
        writer.writerows(rows)


def main() -> int:
    parser = argparse.ArgumentParser(description="Freeze syllabus reference map from syllabus markdown")
    parser.add_argument("--workspace-root", default=".")
    parser.add_argument("--syllabus-md", default="data/syllabus.md")
    parser.add_argument(
        "--out-json",
        default="backend/config/syllabus_reference_map.json",
    )
    parser.add_argument(
        "--out-csv",
        default="backend/config/syllabus_reference_map.csv",
    )
    args = parser.parse_args()

    root = Path(args.workspace_root).resolve()
    syllabus_path = root / args.syllabus_md
    out_json = root / args.out_json
    out_csv = root / args.out_csv

    if not syllabus_path.exists():
        print(f"ERROR missing syllabus markdown: {syllabus_path.as_posix()}")
        return 2

    syllabus_text = syllabus_path.read_text(encoding="utf-8")
    refs = parse_refs(syllabus_text)

    payload = {
        "version": 1,
        "source_syllabus_path": args.syllabus_md,
        "total_refs": len(refs),
        "refs": refs,
    }

    out_json.parent.mkdir(parents=True, exist_ok=True)
    out_json.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    write_csv(out_csv, refs)

    print(f"WROTE_SYLLABUS_MAP_JSON {out_json.as_posix()} refs={len(refs)}")
    print(f"WROTE_SYLLABUS_MAP_CSV {out_csv.as_posix()} refs={len(refs)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
