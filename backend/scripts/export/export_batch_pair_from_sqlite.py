#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import json
import sqlite3
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Export a stored SQLite batch cohort into questions markdown plus answer-key CSV"
    )
    parser.add_argument("--workspace-root", default=".")
    parser.add_argument("--in-db", default="backend/question_bank.db")
    parser.add_argument("--batch-id", required=True)
    parser.add_argument(
        "--out-questions",
        default="",
        help="Output markdown path relative to workspace root. Defaults under backend/handoff_artifacts/db_reconstructed/.",
    )
    parser.add_argument(
        "--out-key",
        default="",
        help="Output CSV path relative to workspace root. Defaults under backend/handoff_artifacts/db_reconstructed/.",
    )
    return parser.parse_args()


def load_rows(db_path: Path, batch_id: str) -> list[dict[str, str]]:
    with sqlite3.connect(db_path) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute(
            """
            SELECT
              batch_id,
              question_id,
              question_type,
              selection_instruction,
              correct_answers,
              COALESCE(correct_count, '') AS correct_count,
              subsection_refs,
              COALESCE(subsection_titles, '') AS subsection_titles,
              COALESCE(rationale_text, '') AS rationale_text,
              COALESCE(rationale_links, '') AS rationale_links,
              COALESCE(stem_text, '') AS stem_text,
              COALESCE(main_options_json, '[]') AS main_options_json,
              COALESCE(matching_items_json, '[]') AS matching_items_json,
              COALESCE(matching_targets_json, '[]') AS matching_targets_json,
              COALESCE(hotspot_placeholders_json, '{}') AS hotspot_placeholders_json
            FROM questions
            WHERE batch_id = ?
            ORDER BY CAST(SUBSTR(question_id, 2) AS INTEGER), question_id
            """,
            (batch_id,),
        ).fetchall()
    return [{key: ("" if row[key] is None else str(row[key])) for key in row.keys()} for row in rows]


def parse_json_list(raw: str) -> list[dict[str, object]]:
    try:
        value = json.loads(raw or "[]")
    except json.JSONDecodeError:
        return []
    return value if isinstance(value, list) else []


def parse_json_map(raw: str) -> dict[str, list[dict[str, object]]]:
    try:
        value = json.loads(raw or "{}")
    except json.JSONDecodeError:
        return {}
    return value if isinstance(value, dict) else {}


def sort_option_rows(rows: list[dict[str, object]]) -> list[dict[str, object]]:
    return sorted(
        rows,
        key=lambda row: (
            int(row.get("position", 9999)) if str(row.get("position", "")).isdigit() else 9999,
            str(row.get("label", "")),
        ),
    )


def append_subsection_lines(lines: list[str], refs_raw: str, titles_raw: str) -> None:
    refs = [part.strip() for part in refs_raw.split("|") if part.strip()]
    titles = [part.strip() for part in titles_raw.split("|") if part.strip()]
    for index, ref in enumerate(refs):
        title = titles[index] if index < len(titles) else ""
        if title:
            lines.append(f"Sub-subsection {ref}: {title}")
        else:
            lines.append(f"Sub-subsection {ref}: [Title unavailable]")


def append_standard_options(lines: list[str], options_raw: str, question_type: str) -> None:
    options = sort_option_rows(parse_json_list(options_raw))
    if options:
        for option in options:
            label = str(option.get("label", "")).strip()
            text = str(option.get("text", "")).strip()
            if label and text:
                lines.append(f"- {label}. {text}")
        return

    if question_type == "YesNo":
        lines.append("- Yes")
        lines.append("- No")


def append_matching_options(lines: list[str], items_raw: str, targets_raw: str) -> None:
    items = sort_option_rows(parse_json_list(items_raw))
    targets = sort_option_rows(parse_json_list(targets_raw))
    if items:
        lines.append("Items:")
        for item in items:
            label = str(item.get("label", "")).strip()
            text = str(item.get("text", "")).strip()
            if label and text:
                lines.append(f"- {label}. {text}")
    if targets:
        lines.append("Targets:")
        for target in targets:
            label = str(target.get("label", "")).strip()
            text = str(target.get("text", "")).strip()
            if label and text:
                lines.append(f"- {label}. {text}")


def append_hotspot_options(lines: list[str], placeholders_raw: str) -> None:
    placeholders = parse_json_map(placeholders_raw)
    for placeholder in sorted(placeholders.keys()):
        lines.append(f"Placeholder {placeholder}:")
        options = sort_option_rows(placeholders.get(placeholder) or [])
        for option in options:
            label = str(option.get("label", "")).strip()
            text = str(option.get("text", "")).strip()
            if label and text:
                lines.append(f"- {label}. {text}")


def render_questions_markdown(rows: list[dict[str, str]]) -> str:
    lines: list[str] = []
    for row in rows:
        lines.append(f"## {row['question_id']}")
        lines.append("")
        append_subsection_lines(lines, row.get("subsection_refs", ""), row.get("subsection_titles", ""))
        if row.get("subsection_refs", ""):
            lines.append("")
        stem_text = (row.get("stem_text") or "").strip()
        lines.append(stem_text if stem_text else "[No stem captured]")
        selection = (row.get("selection_instruction") or "").strip() or "Select one answer."
        lines.append(selection)
        lines.append("")

        question_type = (row.get("question_type") or "").strip()
        if question_type == "DragDropMatching":
            append_matching_options(lines, row.get("matching_items_json", "[]"), row.get("matching_targets_json", "[]"))
        elif question_type == "HotspotCodeCompletion":
            append_hotspot_options(lines, row.get("hotspot_placeholders_json", "{}"))
        else:
            append_standard_options(lines, row.get("main_options_json", "[]"), question_type)

        lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def write_answer_key(path: Path, rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = [
        "question_id",
        "question_type",
        "selection_instruction",
        "correct_answers",
        "correct_count",
        "subsection_refs",
        "rationale_text",
        "rationale_links",
    ]
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            writer.writerow(
                {
                    "question_id": row.get("question_id", ""),
                    "question_type": row.get("question_type", ""),
                    "selection_instruction": row.get("selection_instruction", ""),
                    "correct_answers": row.get("correct_answers", ""),
                    "correct_count": row.get("correct_count", ""),
                    "subsection_refs": row.get("subsection_refs", ""),
                    "rationale_text": row.get("rationale_text", ""),
                    "rationale_links": row.get("rationale_links", "") or "[]",
                }
            )


def main() -> int:
    args = parse_args()
    root = Path(args.workspace_root).resolve()
    db_path = root / args.in_db
    if not db_path.exists():
        print(f"ERROR missing database: {db_path.as_posix()}")
        return 2

    rows = load_rows(db_path, args.batch_id)
    if not rows:
        print(f"ERROR batch_id not found in database: {args.batch_id}")
        return 2

    default_root = root / "backend" / "handoff_artifacts" / "db_reconstructed"
    questions_path = (
        root / args.out_questions
        if args.out_questions.strip()
        else default_root / f"{args.batch_id}_questions.md"
    )
    key_path = (
        root / args.out_key
        if args.out_key.strip()
        else default_root / f"{args.batch_id}_answer_key.csv"
    )

    questions_path.parent.mkdir(parents=True, exist_ok=True)
    questions_path.write_text(render_questions_markdown(rows), encoding="utf-8")
    write_answer_key(key_path, rows)

    print(f"EXPORTED_BATCH_ID {args.batch_id}")
    print(f"QUESTIONS {questions_path.as_posix()}")
    print(f"KEY {key_path.as_posix()}")
    print(f"ROW_COUNT {len(rows)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())