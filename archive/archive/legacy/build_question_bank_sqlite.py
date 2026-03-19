#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import json
import re
import sqlite3
import sys
from pathlib import Path
from typing import Any

QUESTION_HEADER_RE = re.compile(r"^##\s+Q(\d+)\s*$", re.MULTILINE)
OPTION_RE = re.compile(r"^(\s*)-\s+([A-Z])\.\s+(.+)$")
TARGET_RE = re.compile(r"^\s*-\s*(\d+)\.\s+(.+)$")
PLACEHOLDER_RE = re.compile(r"^\s*-\s*(___\d+___)\s*$")


def read_csv_rows(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def split_question_blocks(markdown_text: str) -> dict[str, str]:
    blocks: dict[str, str] = {}
    matches = list(QUESTION_HEADER_RE.finditer(markdown_text))
    for index, match in enumerate(matches):
        qid = f"Q{match.group(1)}"
        start = match.end()
        end = matches[index + 1].start() if index + 1 < len(matches) else len(markdown_text)
        blocks[qid] = markdown_text[start:end].strip("\n")
    return blocks


def parse_question_payload(block_text: str) -> dict[str, Any]:
    lines = block_text.splitlines()
    main_options: list[dict[str, Any]] = []
    matching_items: list[dict[str, Any]] = []
    matching_targets: list[dict[str, Any]] = []
    hotspot_placeholders: dict[str, list[dict[str, Any]]] = {}

    section = "main"
    current_placeholder: str | None = None

    for index, line in enumerate(lines):
        stripped = line.strip()

        if stripped.lower() == "items:":
            section = "items"
            current_placeholder = None
            continue
        if stripped.lower() == "targets:":
            section = "targets"
            current_placeholder = None
            continue

        placeholder_match = PLACEHOLDER_RE.match(line)
        if placeholder_match:
            section = "hotspot"
            current_placeholder = placeholder_match.group(1)
            if current_placeholder is not None:
                hotspot_placeholders.setdefault(current_placeholder, [])
            continue

        target_match = TARGET_RE.match(line)
        if section == "targets" and target_match:
            matching_targets.append(
                {
                    "label": target_match.group(1),
                    "text": target_match.group(2).strip(),
                    "position": len(matching_targets) + 1,
                }
            )
            continue

        option_match = OPTION_RE.match(line)
        if option_match:
            indent = option_match.group(1)
            label = option_match.group(2)
            text = option_match.group(3).strip()

            if section == "items":
                matching_items.append({"label": label, "text": text, "position": len(matching_items) + 1})
                continue

            if section == "hotspot" and current_placeholder is not None:
                if len(indent) >= 2:
                    hotspot_placeholders[current_placeholder].append(
                        {
                            "label": label,
                            "text": text,
                            "position": len(hotspot_placeholders[current_placeholder]) + 1,
                        }
                    )
                    continue

            if len(indent) == 0:
                main_options.append({"label": label, "text": text, "position": len(main_options) + 1})
                section = "main"
                current_placeholder = None

        if section == "hotspot" and stripped == "":
            current_placeholder = None

    return {
        "main_options": main_options,
        "matching_items": matching_items,
        "matching_targets": matching_targets,
        "hotspot_placeholders": hotspot_placeholders,
    }


def create_schema(conn: sqlite3.Connection) -> None:
    conn.executescript(
        """
        PRAGMA journal_mode = WAL;
        PRAGMA foreign_keys = ON;

        CREATE TABLE IF NOT EXISTS questions (
            bank_question_id TEXT PRIMARY KEY,
            batch_id TEXT,
            question_id TEXT,
            question_type TEXT,
            selection_instruction TEXT,
            correct_answers TEXT,
            correct_count INTEGER,
            subsection_refs TEXT,
            primary_subsection_ref TEXT,
            section_number TEXT,
            subsection_titles TEXT,
            stem_text TEXT,
            stem_normalized TEXT,
            rationale_text TEXT,
            rationale_links TEXT,
            source_question_file TEXT,
            source_key_file TEXT,
            quality_score INTEGER,
            quality_rank INTEGER,
            rank_strategy TEXT,
            main_options_json TEXT,
            matching_items_json TEXT,
            matching_targets_json TEXT,
            hotspot_placeholders_json TEXT,
            created_utc TEXT DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS question_refs (
            bank_question_id TEXT NOT NULL,
            ref TEXT NOT NULL,
            ref_order INTEGER NOT NULL,
            PRIMARY KEY (bank_question_id, ref_order),
            FOREIGN KEY (bank_question_id) REFERENCES questions(bank_question_id) ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS question_options (
            bank_question_id TEXT NOT NULL,
            option_scope TEXT NOT NULL,
            option_group TEXT,
            option_label TEXT NOT NULL,
            option_text TEXT NOT NULL,
            position INTEGER NOT NULL,
            FOREIGN KEY (bank_question_id) REFERENCES questions(bank_question_id) ON DELETE CASCADE
        );

        CREATE INDEX IF NOT EXISTS idx_questions_type ON questions(question_type);
        CREATE INDEX IF NOT EXISTS idx_questions_section ON questions(section_number);
        CREATE INDEX IF NOT EXISTS idx_question_refs_ref ON question_refs(ref);
        CREATE INDEX IF NOT EXISTS idx_question_options_scope ON question_options(option_scope);
        """
    )


def rebuild_from_csv(conn: sqlite3.Connection, rows: list[dict[str, str]], workspace_root: Path) -> None:
    conn.execute("DELETE FROM question_options")
    conn.execute("DELETE FROM question_refs")
    conn.execute("DELETE FROM questions")

    question_file_cache: dict[Path, dict[str, dict[str, Any]]] = {}

    insert_question_sql = """
        INSERT INTO questions (
            bank_question_id,batch_id,question_id,question_type,selection_instruction,
            correct_answers,correct_count,subsection_refs,primary_subsection_ref,section_number,
            subsection_titles,stem_text,stem_normalized,rationale_text,rationale_links,
            source_question_file,source_key_file,quality_score,quality_rank,rank_strategy,
            main_options_json,matching_items_json,matching_targets_json,hotspot_placeholders_json
        ) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
    """

    for row in rows:
        bank_question_id = (row.get("bank_question_id") or "").strip()
        if not bank_question_id:
            continue

        source_question_file_raw = (row.get("source_question_file") or "").strip()
        question_id = (row.get("question_id") or "").strip()

        payload = {
            "main_options": [],
            "matching_items": [],
            "matching_targets": [],
            "hotspot_placeholders": {},
        }

        if source_question_file_raw and question_id:
            source_path = Path(source_question_file_raw)
            if not source_path.is_absolute():
                source_path = (workspace_root / source_question_file_raw).resolve()

            if source_path.exists():
                if source_path not in question_file_cache:
                    question_file_cache[source_path] = {
                        qid: parse_question_payload(block)
                        for qid, block in split_question_blocks(source_path.read_text(encoding="utf-8")).items()
                    }
                payload = question_file_cache[source_path].get(question_id, payload)

        correct_count_raw = (row.get("correct_count") or "").strip()
        try:
            correct_count = int(correct_count_raw) if correct_count_raw else None
        except ValueError:
            correct_count = None

        quality_score_raw = (row.get("quality_score") or "").strip()
        try:
            quality_score = int(quality_score_raw) if quality_score_raw else None
        except ValueError:
            quality_score = None

        quality_rank_raw = (row.get("quality_rank") or "").strip()
        try:
            quality_rank = int(quality_rank_raw) if quality_rank_raw else None
        except ValueError:
            quality_rank = None

        conn.execute(
            insert_question_sql,
            (
                bank_question_id,
                row.get("batch_id"),
                row.get("question_id"),
                row.get("question_type"),
                row.get("selection_instruction"),
                row.get("correct_answers"),
                correct_count,
                row.get("subsection_refs"),
                row.get("primary_subsection_ref"),
                row.get("section_number"),
                row.get("subsection_titles"),
                row.get("stem_text"),
                row.get("stem_normalized"),
                row.get("rationale_text"),
                row.get("rationale_links"),
                row.get("source_question_file"),
                row.get("source_key_file"),
                quality_score,
                quality_rank,
                row.get("rank_strategy"),
                json.dumps(payload["main_options"], ensure_ascii=False),
                json.dumps(payload["matching_items"], ensure_ascii=False),
                json.dumps(payload["matching_targets"], ensure_ascii=False),
                json.dumps(payload["hotspot_placeholders"], ensure_ascii=False),
            ),
        )

        refs = [r.strip() for r in (row.get("subsection_refs") or "").split("|") if r.strip()]
        for idx, ref in enumerate(refs, start=1):
            conn.execute(
                "INSERT INTO question_refs (bank_question_id, ref, ref_order) VALUES (?, ?, ?)",
                (bank_question_id, ref, idx),
            )

        for item in payload["main_options"]:
            conn.execute(
                """
                INSERT INTO question_options (
                    bank_question_id, option_scope, option_group, option_label, option_text, position
                ) VALUES (?, 'main', NULL, ?, ?, ?)
                """,
                (
                    bank_question_id,
                    item.get("label"),
                    item.get("text"),
                    item.get("position"),
                ),
            )

        for item in payload["matching_items"]:
            conn.execute(
                """
                INSERT INTO question_options (
                    bank_question_id, option_scope, option_group, option_label, option_text, position
                ) VALUES (?, 'matching_item', NULL, ?, ?, ?)
                """,
                (
                    bank_question_id,
                    item.get("label"),
                    item.get("text"),
                    item.get("position"),
                ),
            )

        for item in payload["matching_targets"]:
            conn.execute(
                """
                INSERT INTO question_options (
                    bank_question_id, option_scope, option_group, option_label, option_text, position
                ) VALUES (?, 'matching_target', NULL, ?, ?, ?)
                """,
                (
                    bank_question_id,
                    item.get("label"),
                    item.get("text"),
                    item.get("position"),
                ),
            )

        for placeholder, options in payload["hotspot_placeholders"].items():
            for item in options:
                conn.execute(
                    """
                    INSERT INTO question_options (
                        bank_question_id, option_scope, option_group, option_label, option_text, position
                    ) VALUES (?, 'hotspot', ?, ?, ?, ?)
                    """,
                    (
                        bank_question_id,
                        placeholder,
                        item.get("label"),
                        item.get("text"),
                        item.get("position"),
                    ),
                )


def main() -> int:
    parser = argparse.ArgumentParser(description="[LEGACY] Build SQLite question bank from canonical CSV + source markdown payloads")
    parser.add_argument("--workspace-root", default=".")
    parser.add_argument("--in-csv", default="backend/question_bank.csv")
    parser.add_argument("--out-db", default="backend/question_bank.db")
    parser.add_argument(
        "--suppress-legacy-warning",
        action="store_true",
        help="Suppress legacy deprecation warning",
    )
    args = parser.parse_args()

    if not args.suppress_legacy_warning:
        print(
            "LEGACY_WARNING build_question_bank_sqlite.py is CSV-compatibility tooling; canonical workflow is DB-first via sync_question_bank_to_sqlite.py",
            file=sys.stderr,
        )

    root = Path(args.workspace_root).resolve()
    in_csv = root / args.in_csv
    out_db = root / args.out_db

    if not in_csv.exists():
        print(f"ERROR missing input csv: {in_csv.as_posix()}")
        return 2

    rows = read_csv_rows(in_csv)
    out_db.parent.mkdir(parents=True, exist_ok=True)

    with sqlite3.connect(out_db) as conn:
        create_schema(conn)
        rebuild_from_csv(conn, rows, root)
        conn.commit()

        q_count = conn.execute("SELECT COUNT(*) FROM questions").fetchone()[0]
        o_count = conn.execute("SELECT COUNT(*) FROM question_options").fetchone()[0]
        r_count = conn.execute("SELECT COUNT(*) FROM question_refs").fetchone()[0]

    print(f"WROTE_DB {out_db.as_posix()} questions={q_count} options={o_count} refs={r_count}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
