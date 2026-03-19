#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import io
import json
import sqlite3
from datetime import datetime, timezone
from pathlib import Path


def connect_db(db_path: Path) -> sqlite3.Connection:
    conn = sqlite3.connect(db_path)
    conn.execute("PRAGMA foreign_keys = ON")
    conn.execute("PRAGMA busy_timeout = 5000")
    conn.execute("PRAGMA journal_mode = WAL")
    return conn


def utc_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def read_csv_from_report_store(conn: sqlite3.Connection, workspace_root: Path, file_path: Path) -> list[dict[str, str]]:
    rel_path = file_path.relative_to(workspace_root).as_posix()
    row = conn.execute(
        "SELECT content FROM report_file_store WHERE file_path = ?",
        (rel_path,),
    ).fetchone()
    if not row or not row[0]:
        return []
    return list(csv.DictReader(io.StringIO(row[0])))


def table_exists(conn: sqlite3.Connection, table_name: str) -> bool:
    row = conn.execute(
        "SELECT 1 FROM sqlite_master WHERE type='table' AND name=?",
        (table_name,),
    ).fetchone()
    return row is not None


def read_normalized_worklist_rows(
    conn: sqlite3.Connection,
    worklist_id: str | None,
) -> tuple[list[dict[str, str]], str | None]:
    if not table_exists(conn, "rewrite_worklist_items"):
        return [], None

    selected_worklist_id = (worklist_id or "").strip()
    if not selected_worklist_id:
        latest = conn.execute(
            "SELECT worklist_id FROM rewrite_worklists ORDER BY generated_utc DESC, worklist_id DESC LIMIT 1"
        ).fetchone()
        if latest is None or not latest[0]:
            return [], None
        selected_worklist_id = str(latest[0])

    fetched = conn.execute(
        """
        SELECT
          bank_question_id,
          COALESCE(rewrite_priority, '') AS rewrite_priority,
          COALESCE(CAST(difficulty_score AS TEXT), '') AS difficulty_score,
          COALESCE(CAST(difficulty_min_required_score AS TEXT), '') AS difficulty_min_required_score,
          COALESCE(CAST(difficulty_gap AS TEXT), '') AS difficulty_gap,
          COALESCE(difficulty_fail_reasons, '') AS difficulty_fail_reasons,
          COALESCE(suggested_action, '') AS suggested_action,
          COALESCE(question_type, '') AS question_type,
          COALESCE(selection_instruction, '') AS selection_instruction,
          COALESCE(correct_answers, '') AS correct_answers,
          COALESCE(CAST(correct_count AS TEXT), '') AS correct_count,
          COALESCE(subsection_refs, '') AS subsection_refs,
          COALESCE(stem_text, '') AS stem_text,
          COALESCE(rationale_text, '') AS rationale_text,
          COALESCE(rationale_links, '') AS rationale_links,
          COALESCE(main_options_json, '') AS main_options_json,
          COALESCE(matching_items_json, '') AS matching_items_json,
          COALESCE(matching_targets_json, '') AS matching_targets_json,
          COALESCE(hotspot_placeholders_json, '') AS hotspot_placeholders_json,
          COALESCE(rewrite_notes, '') AS rewrite_notes
        FROM rewrite_worklist_items
        WHERE worklist_id = ?
        ORDER BY item_order ASC, item_id ASC
        """,
        (selected_worklist_id,),
    ).fetchall()

    columns = [
        "bank_question_id",
        "rewrite_priority",
        "difficulty_score",
        "difficulty_min_required_score",
        "difficulty_gap",
        "difficulty_fail_reasons",
        "suggested_action",
        "question_type",
        "selection_instruction",
        "correct_answers",
        "correct_count",
        "subsection_refs",
        "stem_text",
        "rationale_text",
        "rationale_links",
        "main_options_json",
        "matching_items_json",
        "matching_targets_json",
        "hotspot_placeholders_json",
        "rewrite_notes",
    ]
    rows = [dict(zip(columns, [str(value or "") for value in row])) for row in fetched]
    return rows, selected_worklist_id


def parse_int(value: object | None) -> int | None:
    if isinstance(value, int):
        return value
    if isinstance(value, float):
        return int(value)
    text = str(value or "").strip()
    if not text:
        return None
    try:
        return int(float(text))
    except ValueError:
        return None


def get_current_payload(conn: sqlite3.Connection, bank_question_id: str) -> dict[str, str | int | None] | None:
    row = conn.execute(
        """
        SELECT
          stem_text,
          selection_instruction,
          correct_answers,
          correct_count,
          question_type,
          subsection_refs,
          rationale_text,
          rationale_links
        FROM questions
        WHERE bank_question_id = ?
        """,
        (bank_question_id,),
    ).fetchone()
    if row is None:
        return None
    return {
        "stem_text": row[0],
        "selection_instruction": row[1],
        "correct_answers": row[2],
        "correct_count": row[3],
        "question_type": row[4],
        "subsection_refs": row[5],
        "rationale_text": row[6],
        "rationale_links": row[7],
    }


def get_next_version_number(conn: sqlite3.Connection, bank_question_id: str) -> int:
    row = conn.execute(
        "SELECT COALESCE(MAX(version_number), 0) FROM question_versions WHERE bank_question_id = ?",
        (bank_question_id,),
    ).fetchone()
    current = int(row[0] or 0)
    return current + 1


def write_question_refs(conn: sqlite3.Connection, bank_question_id: str, subsection_refs: str) -> None:
    conn.execute("DELETE FROM question_refs WHERE bank_question_id = ?", (bank_question_id,))
    refs = [token.strip() for token in subsection_refs.split("|") if token.strip()]
    for index, ref in enumerate(refs, start=1):
        conn.execute(
            "INSERT OR IGNORE INTO question_refs (bank_question_id, ref, ref_order) VALUES (?, ?, ?)",
            (bank_question_id, ref, index),
        )


def maybe_update_options_scope(
    conn: sqlite3.Connection,
    bank_question_id: str,
    scope: str,
    payload_json: str,
) -> bool:
    payload_json = (payload_json or "").strip()
    if not payload_json:
        return False
    try:
        parsed = json.loads(payload_json)
    except json.JSONDecodeError:
        return False

    if isinstance(parsed, dict):
        entries: list[dict[str, object]] = []
        for group_key, group_value in parsed.items():
            if not isinstance(group_value, list):
                continue
            for index, item in enumerate(group_value, start=1):
                if isinstance(item, dict):
                    label = str(item.get("label", "")).strip() or str(item.get("option_label", "")).strip()
                    text = str(item.get("text", "")).strip() or str(item.get("option_text", "")).strip()
                else:
                    label = ""
                    text = str(item).strip()
                if not text:
                    continue
                entries.append(
                    {
                        "option_group": str(group_key),
                        "option_label": label or str(index),
                        "option_text": text,
                        "position": index,
                    }
                )
    elif isinstance(parsed, list):
        entries = []
        for index, item in enumerate(parsed, start=1):
            if isinstance(item, dict):
                label = str(item.get("label", "")).strip() or str(item.get("option_label", "")).strip()
                text = str(item.get("text", "")).strip() or str(item.get("option_text", "")).strip()
            else:
                label = ""
                text = str(item).strip()
            if not text:
                continue
            entries.append(
                {
                    "option_group": None,
                    "option_label": label or str(index),
                    "option_text": text,
                    "position": index,
                }
            )
    else:
        return False

    conn.execute(
        "DELETE FROM question_options WHERE bank_question_id = ? AND option_scope = ?",
        (bank_question_id, scope),
    )
    for entry in entries:
        conn.execute(
            """
            INSERT INTO question_options (
              bank_question_id, option_scope, option_group, option_label, option_text, position
            ) VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                bank_question_id,
                scope,
                entry["option_group"],
                entry["option_label"],
                entry["option_text"],
                entry["position"],
            ),
        )
    return True


def main() -> int:
    parser = argparse.ArgumentParser(description="Apply DB-native rewrite worklist updates")
    parser.add_argument("--workspace-root", default=".")
    parser.add_argument("--bank-db", default="backend/question_bank.db")
    parser.add_argument("--in-csv", default="backend/reports/db_rewrite_worklist.csv")
    parser.add_argument("--worklist-id", default="", help="Normalized rewrite worklist ID; defaults to latest when using normalized input")
    parser.add_argument(
        "--input-source",
        choices=["auto", "normalized", "csv"],
        default="auto",
        help="Input source preference: normalized (table), csv (file/DB store), or auto (normalized then csv).",
    )
    parser.add_argument("--author", default="iteration2-db-native")
    parser.add_argument("--change-reason", default="iteration2_db_native_rewrite")
    parser.add_argument("--apply", action="store_true", help="Apply changes (default is dry-run)")
    args = parser.parse_args()

    root = Path(args.workspace_root).resolve()
    bank_db = root / args.bank_db
    in_csv = root / args.in_csv

    if not bank_db.exists():
        print(f"ERROR missing bank db: {bank_db.as_posix()}")
        return 2

    updated = 0
    unchanged = 0
    missing = 0
    options_scope_updates = 0

    with connect_db(bank_db) as conn:
        rows: list[dict[str, str]] = []
        loaded_source = ""
        normalized_worklist_id = ""

        if args.input_source in {"auto", "normalized"}:
            rows, selected_id = read_normalized_worklist_rows(conn, args.worklist_id)
            if rows:
                normalized_worklist_id = selected_id or ""
                loaded_source = "normalized"
                print(
                    f"DB_LOAD_DB_REWRITE_WORKLIST_TABLE worklist_id={normalized_worklist_id} rows={len(rows)}"
                )
            elif args.input_source == "normalized":
                requested = (args.worklist_id or "").strip() or "latest"
                print(f"ERROR missing normalized worklist rows: {requested}")
                return 2

        if not rows and args.input_source in {"auto", "csv"}:
            rows = read_csv(in_csv) if in_csv.exists() else read_csv_from_report_store(conn, root, in_csv)
            if rows:
                loaded_source = "csv"
                print(f"DB_LOAD_DB_REWRITE_WORKLIST_CSV {in_csv.as_posix()} rows={len(rows)}")

        if not rows:
            print(f"ERROR missing input csv in file and DB store: {in_csv.as_posix()}")
            return 2

        for row in rows:
            bank_question_id = (row.get("bank_question_id") or "").strip()
            if not bank_question_id:
                continue

            current = get_current_payload(conn, bank_question_id)
            if current is None:
                missing += 1
                continue

            next_payload = {
                "stem_text": (row.get("stem_text") or "").strip(),
                "selection_instruction": (row.get("selection_instruction") or "").strip(),
                "correct_answers": (row.get("correct_answers") or "").strip(),
                "correct_count": parse_int(row.get("correct_count")),
                "question_type": (row.get("question_type") or "").strip(),
                "subsection_refs": (row.get("subsection_refs") or "").strip(),
                "rationale_text": (row.get("rationale_text") or "").strip(),
                "rationale_links": (row.get("rationale_links") or "").strip(),
            }

            if not next_payload["question_type"]:
                next_payload["question_type"] = str(current.get("question_type") or "")

            changed = any((next_payload.get(k) or "") != (current.get(k) or "") for k in next_payload.keys())

            if not changed:
                has_scope_payload = any(
                    (row.get(column_name) or "").strip()
                    for column_name in [
                        "main_options_json",
                        "matching_items_json",
                        "matching_targets_json",
                        "hotspot_placeholders_json",
                    ]
                )
                if not has_scope_payload:
                    unchanged += 1
                    continue

            if not args.apply:
                updated += 1
                continue

            conn.execute(
                """
                UPDATE questions
                SET
                  stem_text = ?,
                  selection_instruction = ?,
                  correct_answers = ?,
                  correct_count = ?,
                  question_type = ?,
                  subsection_refs = ?,
                  rationale_text = ?,
                  rationale_links = ?,
                  main_options_json = COALESCE(NULLIF(?, ''), main_options_json),
                  matching_items_json = COALESCE(NULLIF(?, ''), matching_items_json),
                  matching_targets_json = COALESCE(NULLIF(?, ''), matching_targets_json),
                  hotspot_placeholders_json = COALESCE(NULLIF(?, ''), hotspot_placeholders_json)
                WHERE bank_question_id = ?
                """,
                (
                    next_payload["stem_text"],
                    next_payload["selection_instruction"],
                    next_payload["correct_answers"],
                    next_payload["correct_count"],
                    next_payload["question_type"],
                    next_payload["subsection_refs"],
                    next_payload["rationale_text"],
                    next_payload["rationale_links"],
                    (row.get("main_options_json") or "").strip(),
                    (row.get("matching_items_json") or "").strip(),
                    (row.get("matching_targets_json") or "").strip(),
                    (row.get("hotspot_placeholders_json") or "").strip(),
                    bank_question_id,
                ),
            )

            write_question_refs(conn, bank_question_id, next_payload["subsection_refs"])

            scope_changed = False
            scope_changed = maybe_update_options_scope(
                conn,
                bank_question_id,
                "main",
                (row.get("main_options_json") or "").strip(),
            ) or scope_changed
            scope_changed = maybe_update_options_scope(
                conn,
                bank_question_id,
                "matching_item",
                (row.get("matching_items_json") or "").strip(),
            ) or scope_changed
            scope_changed = maybe_update_options_scope(
                conn,
                bank_question_id,
                "matching_target",
                (row.get("matching_targets_json") or "").strip(),
            ) or scope_changed
            scope_changed = maybe_update_options_scope(
                conn,
                bank_question_id,
                "hotspot",
                (row.get("hotspot_placeholders_json") or "").strip(),
            ) or scope_changed
            if scope_changed:
                options_scope_updates += 1

            conn.execute(
                "UPDATE question_versions SET is_current = 0 WHERE bank_question_id = ?",
                (bank_question_id,),
            )
            next_version = get_next_version_number(conn, bank_question_id)
            version_id = f"{bank_question_id}::v{next_version}"
            conn.execute(
                """
                INSERT INTO question_versions (
                  version_id,
                  bank_question_id,
                  version_number,
                  is_current,
                  change_reason,
                  author,
                  stem_text,
                  selection_instruction,
                  correct_answers,
                  correct_count,
                  question_type,
                  subsection_refs,
                  rationale_text,
                  rationale_links
                ) VALUES (?, ?, ?, 1, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    version_id,
                    bank_question_id,
                    next_version,
                    args.change_reason,
                    args.author,
                    next_payload["stem_text"],
                    next_payload["selection_instruction"],
                    next_payload["correct_answers"],
                    next_payload["correct_count"],
                    next_payload["question_type"],
                    next_payload["subsection_refs"],
                    next_payload["rationale_text"],
                    next_payload["rationale_links"],
                ),
            )

            lineage_id = f"db-native::{bank_question_id}::{datetime.now(timezone.utc).strftime('%Y%m%d%H%M%S')}"
            conn.execute(
                """
                INSERT OR IGNORE INTO question_lineage (
                  lineage_id,
                  bank_question_id,
                  origin_type,
                  origin_batch_id,
                  origin_question_id,
                  origin_question_file,
                  origin_answer_key_file,
                  is_retired_origin
                ) VALUES (?, ?, ?, ?, ?, ?, ?, 0)
                """,
                (
                    lineage_id,
                    bank_question_id,
                    "db_native_rewrite",
                    "",
                    "",
                    "",
                    "",
                ),
            )

            updated += 1

        if args.apply:
            conn.commit()

    mode = "apply" if args.apply else "dry-run"
    print(f"DB_REWRITE_MODE {mode}")
    print(f"DB_REWRITE_INPUT_SOURCE {loaded_source or args.input_source}")
    if normalized_worklist_id:
        print(f"DB_REWRITE_INPUT_WORKLIST_ID {normalized_worklist_id}")
    print(f"DB_REWRITE_ROWS_TOTAL {len(rows)}")
    print(f"DB_REWRITE_UPDATED {updated}")
    print(f"DB_REWRITE_UNCHANGED {unchanged}")
    print(f"DB_REWRITE_MISSING {missing}")
    if args.apply:
        print(f"DB_REWRITE_OPTION_SCOPE_UPDATES {options_scope_updates}")
        print(f"DB_REWRITE_COMMIT_UTC {utc_iso()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
