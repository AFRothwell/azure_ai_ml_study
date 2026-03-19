#!/usr/bin/env python3
from __future__ import annotations

import argparse
import sqlite3
from pathlib import Path

MIGRATION_ID = "feedback_definition_terms_v1"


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


def migration_already_applied(conn: sqlite3.Connection) -> bool:
    ensure_schema_migrations(conn)
    row = conn.execute(
        "SELECT 1 FROM schema_migrations WHERE migration_id = ?",
        (MIGRATION_ID,),
    ).fetchone()
    return row is not None


def record_migration(conn: sqlite3.Connection) -> None:
    conn.execute(
        "INSERT INTO schema_migrations (migration_id, notes) VALUES (?, ?)",
        (MIGRATION_ID, "Add table for words flagged as needing definitions"),
    )


def apply_migration(conn: sqlite3.Connection) -> None:
    conn.execute("PRAGMA foreign_keys = ON")
    conn.executescript(
        """
        CREATE TABLE IF NOT EXISTS feedback_definition_terms (
            feedback_id TEXT NOT NULL,
            term TEXT NOT NULL,
            created_utc TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            PRIMARY KEY (feedback_id, term),
            FOREIGN KEY (feedback_id) REFERENCES question_feedback(feedback_id) ON DELETE CASCADE
        );

        CREATE INDEX IF NOT EXISTS idx_feedback_definition_terms_term
        ON feedback_definition_terms(term);

        CREATE INDEX IF NOT EXISTS idx_feedback_definition_terms_created
        ON feedback_definition_terms(created_utc DESC);
        """
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Add definition-term feedback table")
    parser.add_argument(
        "--db",
        default="question_bank.db",
        help="Path to DB file relative to backend/",
    )
    args = parser.parse_args()

    script_path = Path(__file__).resolve()
    question_maker_root = script_path.parent.parent.parent
    db_path = question_maker_root / args.db

    if not db_path.exists():
        raise SystemExit(f"ERROR: database not found at {db_path}")

    with sqlite3.connect(db_path) as conn:
        if migration_already_applied(conn):
            print(f"Migration '{MIGRATION_ID}' already applied.")
            return

        apply_migration(conn)
        record_migration(conn)
        conn.commit()

    print(f"OK: migration '{MIGRATION_ID}' applied")


if __name__ == "__main__":
    main()
