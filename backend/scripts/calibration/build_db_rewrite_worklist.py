#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import hashlib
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
    with path.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def read_csv_content(content: str) -> list[dict[str, str]]:
    if not content.strip():
        return []
    return list(csv.DictReader(io.StringIO(content)))


def ensure_report_file_store_table(conn: sqlite3.Connection) -> None:
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS report_file_store (
          id INTEGER PRIMARY KEY AUTOINCREMENT,
          file_path TEXT NOT NULL UNIQUE,
          file_name TEXT NOT NULL,
          file_ext TEXT NOT NULL,
          content TEXT NOT NULL,
          sha256 TEXT NOT NULL,
          byte_size INTEGER NOT NULL,
          imported_utc TEXT NOT NULL
        )
        """
    )


def ensure_normalized_worklist_tables(conn: sqlite3.Connection) -> None:
    conn.executescript(
        """
        CREATE TABLE IF NOT EXISTS rewrite_worklists (
          worklist_id TEXT PRIMARY KEY,
          source_queue_path TEXT,
          generated_utc TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
          generator_script TEXT,
          notes TEXT
        );

        CREATE TABLE IF NOT EXISTS rewrite_worklist_items (
          item_id INTEGER PRIMARY KEY AUTOINCREMENT,
          worklist_id TEXT NOT NULL,
          item_order INTEGER NOT NULL,
          bank_question_id TEXT NOT NULL,
          rewrite_priority TEXT,
          difficulty_score INTEGER,
          difficulty_min_required_score INTEGER,
          difficulty_gap REAL,
          difficulty_fail_reasons TEXT,
          suggested_action TEXT,
          question_type TEXT,
          selection_instruction TEXT,
          correct_answers TEXT,
          correct_count INTEGER,
          subsection_refs TEXT,
          stem_text TEXT,
          rationale_text TEXT,
          rationale_links TEXT,
          main_options_json TEXT,
          matching_items_json TEXT,
          matching_targets_json TEXT,
          hotspot_placeholders_json TEXT,
          rewrite_notes TEXT,
          updated_utc TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
          FOREIGN KEY (worklist_id) REFERENCES rewrite_worklists(worklist_id) ON DELETE CASCADE,
          FOREIGN KEY (bank_question_id) REFERENCES questions(bank_question_id) ON DELETE CASCADE,
          UNIQUE (worklist_id, item_order),
          UNIQUE (worklist_id, bank_question_id)
        );
        """
    )


def parse_int(value: str | None) -> int | None:
    text = (value or "").strip()
    if not text:
        return None
    try:
        return int(float(text))
    except ValueError:
        return None


def parse_float(value: str | None) -> float | None:
    text = (value or "").strip()
    if not text:
        return None
    try:
        return float(text)
    except ValueError:
        return None


def upsert_normalized_worklist(
    conn: sqlite3.Connection,
    worklist_id: str,
    queue_source_path: str,
    rows: list[dict[str, str]],
) -> None:
    ensure_normalized_worklist_tables(conn)
    conn.execute(
        """
        INSERT INTO rewrite_worklists (worklist_id, source_queue_path, generated_utc, generator_script, notes)
        VALUES (?, ?, ?, ?, ?)
        ON CONFLICT(worklist_id) DO UPDATE SET
          source_queue_path=excluded.source_queue_path,
          generated_utc=excluded.generated_utc,
          generator_script=excluded.generator_script,
          notes=excluded.notes
        """,
        (
            worklist_id,
            queue_source_path,
            utc_iso(),
            "build_db_rewrite_worklist.py",
            "DB-native rewrite worklist build",
        ),
    )
    conn.execute("DELETE FROM rewrite_worklist_items WHERE worklist_id = ?", (worklist_id,))
    for index, row in enumerate(rows, start=1):
        conn.execute(
            """
            INSERT INTO rewrite_worklist_items (
              worklist_id, item_order, bank_question_id,
              rewrite_priority, difficulty_score, difficulty_min_required_score, difficulty_gap,
              difficulty_fail_reasons, suggested_action, question_type, selection_instruction,
              correct_answers, correct_count, subsection_refs, stem_text, rationale_text,
              rationale_links, main_options_json, matching_items_json, matching_targets_json,
              hotspot_placeholders_json, rewrite_notes, updated_utc
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                worklist_id,
                index,
                (row.get("bank_question_id") or "").strip(),
                (row.get("rewrite_priority") or "").strip(),
                parse_int(row.get("difficulty_score")),
                parse_int(row.get("difficulty_min_required_score")),
                parse_float(row.get("difficulty_gap")),
                (row.get("difficulty_fail_reasons") or "").strip(),
                (row.get("suggested_action") or "").strip(),
                (row.get("question_type") or "").strip(),
                (row.get("selection_instruction") or "").strip(),
                (row.get("correct_answers") or "").strip(),
                parse_int(row.get("correct_count")),
                (row.get("subsection_refs") or "").strip(),
                (row.get("stem_text") or "").strip(),
                (row.get("rationale_text") or "").strip(),
                (row.get("rationale_links") or "").strip(),
                (row.get("main_options_json") or "").strip(),
                (row.get("matching_items_json") or "").strip(),
                (row.get("matching_targets_json") or "").strip(),
                (row.get("hotspot_placeholders_json") or "").strip(),
                (row.get("rewrite_notes") or "").strip(),
                utc_iso(),
            ),
        )


def read_csv_from_report_store(conn: sqlite3.Connection, workspace_root: Path, file_path: Path) -> list[dict[str, str]]:
    ensure_report_file_store_table(conn)
    rel_path = file_path.relative_to(workspace_root).as_posix()
    row = conn.execute(
        "SELECT content FROM report_file_store WHERE file_path = ?",
        (rel_path,),
    ).fetchone()
    if row is None or not row[0]:
        return []
    return read_csv_content(str(row[0]))


def upsert_report_file_store(conn: sqlite3.Connection, workspace_root: Path, file_path: Path, content: str) -> None:
    ensure_report_file_store_table(conn)
    rel_path = file_path.relative_to(workspace_root).as_posix()
    sha256 = hashlib.sha256(content.encode("utf-8")).hexdigest()
    imported_utc = utc_iso()
    conn.execute(
        """
        INSERT INTO report_file_store (
          file_path, file_name, file_ext, content, sha256, byte_size, imported_utc
        ) VALUES (?, ?, ?, ?, ?, ?, ?)
        ON CONFLICT(file_path) DO UPDATE SET
          file_name=excluded.file_name,
          file_ext=excluded.file_ext,
          content=excluded.content,
          sha256=excluded.sha256,
          byte_size=excluded.byte_size,
          imported_utc=excluded.imported_utc
        """,
        (
            rel_path,
            file_path.name,
            file_path.suffix.lower(),
            content,
            sha256,
            len(content.encode("utf-8")),
            imported_utc,
        ),
    )


def load_question_payload(conn: sqlite3.Connection, bank_question_id: str) -> dict[str, str] | None:
    conn.row_factory = sqlite3.Row
    row = conn.execute(
        """
        SELECT
          bank_question_id,
          question_type,
          selection_instruction,
          correct_answers,
          COALESCE(correct_count, '') AS correct_count,
          subsection_refs,
          stem_text,
          rationale_text,
          rationale_links,
          COALESCE(main_options_json, '[]') AS main_options_json,
          COALESCE(matching_items_json, '[]') AS matching_items_json,
          COALESCE(matching_targets_json, '[]') AS matching_targets_json,
          COALESCE(hotspot_placeholders_json, '{}') AS hotspot_placeholders_json
        FROM questions
        WHERE bank_question_id = ?
        """,
        (bank_question_id,),
    ).fetchone()
    if row is None:
        return None
    return {key: ("" if row[key] is None else str(row[key])) for key in row.keys()}


def main() -> int:
    parser = argparse.ArgumentParser(description="Build DB-native rewrite worklist from calibration queue")
    parser.add_argument("--workspace-root", default=".")
    parser.add_argument("--queue-csv", default="backend/reports/question_calibration_queue.csv")
    parser.add_argument("--bank-db", default="backend/question_bank.db")
    parser.add_argument("--top-n", type=int, default=10)
    parser.add_argument("--out-csv", default="backend/reports/db_rewrite_worklist.csv")
    parser.add_argument("--out-md", default="backend/reports/db_rewrite_worklist.md")
    parser.add_argument(
        "--persist-mode",
        choices=["db-only", "file-only", "both"],
        default="db-only",
        help="Where to persist reports: db-only (default), file-only, or both.",
    )
    args = parser.parse_args()

    root = Path(args.workspace_root).resolve()
    queue_csv = root / args.queue_csv
    bank_db = root / args.bank_db
    out_csv = root / args.out_csv
    out_md = root / args.out_md

    if not bank_db.exists():
        print(f"ERROR missing bank db: {bank_db.as_posix()}")
        return 2

    with connect_db(bank_db) as conn:
        queue_rows = read_csv(queue_csv) if queue_csv.exists() else []
        if not queue_rows:
            queue_rows = read_csv_from_report_store(conn, root, queue_csv)
            if queue_rows:
                print(f"DB_LOAD_CALIBRATION_QUEUE {queue_csv.as_posix()} rows={len(queue_rows)}")
        if not queue_rows:
            print(f"ERROR missing queue data: {queue_csv.as_posix()} (file or DB store)")
            return 2

        selected = queue_rows[: max(0, args.top_n)]

        output_rows: list[dict[str, str]] = []
        missing_ids: list[str] = []
        for row in selected:
            bank_question_id = (row.get("bank_question_id") or "").strip()
            if not bank_question_id:
                continue
            payload = load_question_payload(conn, bank_question_id)
            if payload is None:
                missing_ids.append(bank_question_id)
                continue
            output_rows.append(
                {
                    "bank_question_id": bank_question_id,
                    "rewrite_priority": (row.get("rewrite_priority") or "").strip(),
                    "difficulty_score": (row.get("difficulty_score") or "").strip(),
                    "difficulty_min_required_score": (row.get("difficulty_min_required_score") or "").strip(),
                    "difficulty_gap": (row.get("difficulty_gap") or "").strip(),
                    "difficulty_fail_reasons": (row.get("difficulty_fail_reasons") or "").strip(),
                    "suggested_action": (row.get("suggested_action") or "").strip(),
                    "question_type": payload.get("question_type", ""),
                    "selection_instruction": payload.get("selection_instruction", ""),
                    "correct_answers": payload.get("correct_answers", ""),
                    "correct_count": payload.get("correct_count", ""),
                    "subsection_refs": payload.get("subsection_refs", ""),
                    "stem_text": payload.get("stem_text", ""),
                    "rationale_text": payload.get("rationale_text", ""),
                    "rationale_links": payload.get("rationale_links", ""),
                    "main_options_json": payload.get("main_options_json", "[]"),
                    "matching_items_json": payload.get("matching_items_json", "[]"),
                    "matching_targets_json": payload.get("matching_targets_json", "[]"),
                    "hotspot_placeholders_json": payload.get("hotspot_placeholders_json", "{}"),
                    "rewrite_notes": "",
                }
            )

    fieldnames = [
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
    csv_buffer = io.StringIO()
    writer = csv.DictWriter(csv_buffer, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(output_rows)
    csv_content = csv_buffer.getvalue()

    worklist_id = f"rw-{datetime.now(timezone.utc).strftime('%Y%m%d%H%M%S')}"

    lines = [
        "# DB Rewrite Worklist",
        "",
        f"- generated_utc: {utc_iso()}",
        f"- queue_source: {queue_csv.as_posix()}",
        f"- bank_db: {bank_db.as_posix()}",
        f"- selected_rows: {len(selected)}",
        f"- exported_rows: {len(output_rows)}",
        f"- missing_bank_question_ids: {len(missing_ids)}",
        "",
        "## How to use",
        "",
        f"1. Canonical worklist ID: `{worklist_id}` in `rewrite_worklists` / `rewrite_worklist_items`.",
        "2. Edit fields (`stem_text`, options JSON, answers, rationale) in normalized rows or CSV compatibility output.",
        "3. Apply updates with `apply_db_rewrite_worklist.py`.",
        "4. Re-run difficulty + quality + calibration scripts.",
        "",
        "## Missing IDs",
        "",
    ]
    if missing_ids:
        lines.extend([f"- {bank_question_id}" for bank_question_id in missing_ids])
    else:
        lines.append("- none")

    md_content = "\n".join(lines) + "\n"

    with connect_db(bank_db) as conn:
        upsert_report_file_store(conn, root, out_csv, csv_content)
        upsert_report_file_store(conn, root, out_md, md_content)
        upsert_normalized_worklist(conn, worklist_id, queue_csv.as_posix(), output_rows)
        conn.commit()

    if args.persist_mode in {"file-only", "both"}:
        out_csv.parent.mkdir(parents=True, exist_ok=True)
        out_csv.write_text(csv_content, encoding="utf-8")
        out_md.write_text(md_content, encoding="utf-8")
        print(f"WROTE_DB_REWRITE_WORKLIST_CSV {out_csv.as_posix()} rows={len(output_rows)}")
        print(f"WROTE_DB_REWRITE_WORKLIST_MD {out_md.as_posix()}")

    print(f"DB_STORE_DB_REWRITE_WORKLIST_CSV {out_csv.as_posix()} rows={len(output_rows)}")
    print(f"DB_STORE_DB_REWRITE_WORKLIST_MD {out_md.as_posix()}")
    print(f"DB_STORE_DB_REWRITE_WORKLIST_TABLE worklist_id={worklist_id} rows={len(output_rows)}")
    if missing_ids:
        print(f"DB_REWRITE_MISSING_IDS {len(missing_ids)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
