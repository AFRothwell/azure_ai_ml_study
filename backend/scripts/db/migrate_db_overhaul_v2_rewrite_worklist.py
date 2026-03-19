#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import io
import sqlite3
from datetime import datetime, timezone
from pathlib import Path

MIGRATION_ID = "db_overhaul_v2_rewrite_worklist"
LEGACY_WORKLIST_PATH = "backend/reports/db_rewrite_worklist.csv"


def utc_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def table_exists(conn: sqlite3.Connection, table_name: str) -> bool:
    row = conn.execute(
        "SELECT 1 FROM sqlite_master WHERE type='table' AND name=?",
        (table_name,),
    ).fetchone()
    return row is not None


def ensure_schema_migrations(conn: sqlite3.Connection) -> None:
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS schema_migrations (
            migration_id TEXT PRIMARY KEY,
            applied_utc TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            notes TEXT
        )
        """
    )


def ensure_normalized_worklist_tables(conn: sqlite3.Connection) -> None:
    conn.executescript(
        """
        PRAGMA foreign_keys = ON;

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

        CREATE INDEX IF NOT EXISTS idx_rewrite_worklists_generated_utc
        ON rewrite_worklists(generated_utc);

        CREATE INDEX IF NOT EXISTS idx_rewrite_worklist_items_worklist
        ON rewrite_worklist_items(worklist_id);

        CREATE INDEX IF NOT EXISTS idx_rewrite_worklist_items_bank_question
        ON rewrite_worklist_items(bank_question_id);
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


def read_legacy_worklist_rows(conn: sqlite3.Connection) -> list[dict[str, str]]:
    if not table_exists(conn, "report_file_store"):
        return []
    row = conn.execute(
        "SELECT content FROM report_file_store WHERE file_path = ?",
        (LEGACY_WORKLIST_PATH,),
    ).fetchone()
    if row is None or not row[0]:
        return []
    return list(csv.DictReader(io.StringIO(str(row[0]))))


def backfill_legacy_worklist(conn: sqlite3.Connection) -> int:
    existing_count = conn.execute("SELECT COUNT(*) FROM rewrite_worklist_items").fetchone()
    if int(existing_count[0] or 0) > 0:
        return 0

    rows = read_legacy_worklist_rows(conn)
    if not rows:
        return 0

    worklist_id = f"rw-migrated-{datetime.now(timezone.utc).strftime('%Y%m%d%H%M%S')}"
    conn.execute(
        """
        INSERT INTO rewrite_worklists(worklist_id, source_queue_path, generated_utc, generator_script, notes)
        VALUES (?, ?, ?, ?, ?)
        """,
        (
            worklist_id,
            LEGACY_WORKLIST_PATH,
            utc_iso(),
            "migrate_db_overhaul_v2_rewrite_worklist.py",
            "Backfilled from report_file_store legacy CSV worklist",
        ),
    )

    for index, row in enumerate(rows, start=1):
        bank_question_id = (row.get("bank_question_id") or "").strip()
        if not bank_question_id:
            continue
        conn.execute(
            """
            INSERT OR IGNORE INTO rewrite_worklist_items (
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
                bank_question_id,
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
    row_count = conn.execute(
        "SELECT COUNT(*) FROM rewrite_worklist_items WHERE worklist_id = ?",
        (worklist_id,),
    ).fetchone()
    return int(row_count[0] or 0)


def main() -> int:
    parser = argparse.ArgumentParser(description="Apply normalized rewrite worklist schema migration")
    parser.add_argument("--workspace-root", default=".")
    parser.add_argument("--db", default="backend/question_bank.db")
    args = parser.parse_args()

    root = Path(args.workspace_root).resolve()
    db_path = root / args.db

    if not db_path.exists():
        print(f"ERROR missing database: {db_path.as_posix()}")
        return 2

    with sqlite3.connect(db_path) as conn:
        conn.execute("PRAGMA foreign_keys = ON")
        ensure_schema_migrations(conn)

        already_applied = conn.execute(
            "SELECT 1 FROM schema_migrations WHERE migration_id = ?",
            (MIGRATION_ID,),
        ).fetchone()
        if already_applied:
            print(f"MIGRATION_SKIPPED already_applied={MIGRATION_ID}")
            return 0

        ensure_normalized_worklist_tables(conn)
        imported_rows = backfill_legacy_worklist(conn)
        conn.execute(
            "INSERT INTO schema_migrations(migration_id, notes) VALUES (?, ?)",
            (
                MIGRATION_ID,
                "Normalized rewrite worklist tables with one-time legacy CSV backfill",
            ),
        )
        conn.commit()

        ready_tables = [
            "schema_migrations",
            "rewrite_worklists",
            "rewrite_worklist_items",
        ]
        existing = [name for name in ready_tables if table_exists(conn, name)]

    print(f"MIGRATION_APPLIED id={MIGRATION_ID} db={db_path.as_posix()}")
    print(f"TABLES_READY count={len(existing)} names={','.join(existing)}")
    print(f"LEGACY_BACKFILL_ROWS {imported_rows}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
