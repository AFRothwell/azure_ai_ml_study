#!/usr/bin/env python3
"""
Database migration: Add question_feedback table

Creates a normalized feedback table that maintains 3NF:
- Each feedback is atomic (one feedback entry per row)
- Foreign key to questions table
- Timestamps for when feedback was created
- Optional session tracking for analytics
"""
from __future__ import annotations

import argparse
import sqlite3
from pathlib import Path

MIGRATION_ID = "add_question_feedback"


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


def apply_migration(conn: sqlite3.Connection) -> None:
    """
    Create question_feedback table in 3NF:
    - feedback_id: Primary key (atomic identifier for each feedback)
    - bank_question_id: Foreign key to questions table
    - feedback_text: The actual feedback content
    - created_utc: Timestamp of when feedback was submitted
    - session_id: Optional session tracking (for analytics)
    - rating: Optional numeric rating (1-5 scale)
    """
    conn.executescript(
        """
        PRAGMA foreign_keys = ON;

        CREATE TABLE IF NOT EXISTS question_feedback (
            feedback_id TEXT PRIMARY KEY,
            bank_question_id TEXT NOT NULL,
            feedback_text TEXT NOT NULL,
            created_utc TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            session_id TEXT,
            rating INTEGER CHECK (rating IS NULL OR (rating >= 1 AND rating <= 5)),
            FOREIGN KEY (bank_question_id) REFERENCES questions(bank_question_id) ON DELETE CASCADE
        );

        CREATE INDEX IF NOT EXISTS idx_question_feedback_question
        ON question_feedback(bank_question_id);

        CREATE INDEX IF NOT EXISTS idx_question_feedback_created
        ON question_feedback(created_utc DESC);

        CREATE INDEX IF NOT EXISTS idx_question_feedback_session
        ON question_feedback(session_id);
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
        """
        INSERT INTO schema_migrations (migration_id, notes)
        VALUES (?, ?)
        """,
        (MIGRATION_ID, "Add question_feedback table for user feedback collection"),
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Add question_feedback table to database")
    parser.add_argument(
        "--db",
        default="question_bank.db",
        help="Path to database file (relative to question_maker root)",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Apply migration even if already recorded",
    )
    args = parser.parse_args()

    script_path = Path(__file__).resolve()
    question_maker_root = script_path.parent.parent.parent
    db_path = question_maker_root / args.db

    if not db_path.exists():
        print(f"ERROR: Database not found at {db_path}")
        return

    print(f"Migrating database: {db_path}")

    with sqlite3.connect(db_path) as conn:
        conn.execute("PRAGMA foreign_keys = ON")

        if migration_already_applied(conn) and not args.force:
            print(f"Migration '{MIGRATION_ID}' already applied. Use --force to reapply.")
            return

        # Check if questions table exists
        if not table_exists(conn, "questions"):
            print("ERROR: questions table does not exist. Cannot apply migration.")
            return

        print("Applying migration...")
        apply_migration(conn)

        if not migration_already_applied(conn):
            record_migration(conn)

        conn.commit()

    print(f"✓ Migration '{MIGRATION_ID}' applied successfully")
    print(f"  - Created question_feedback table")
    print(f"  - Created indexes on bank_question_id, created_utc, session_id")


if __name__ == "__main__":
    main()
