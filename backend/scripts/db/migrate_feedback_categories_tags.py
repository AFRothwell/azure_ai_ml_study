#!/usr/bin/env python3
from __future__ import annotations

import argparse
import sqlite3
from pathlib import Path

MIGRATION_ID = "feedback_categories_tags_v1"

STARTER_CATEGORIES = [
    ("missing_definition", "Missing Definition"),
    ("incorrect_definition", "Incorrect Definition"),
    ("unclear_question", "Unclear Question"),
]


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
        (MIGRATION_ID, "Add feedback categories and tags schema"),
    )


def column_exists(conn: sqlite3.Connection, table_name: str, column_name: str) -> bool:
    rows = conn.execute(f"PRAGMA table_info({table_name})").fetchall()
    return any(row[1] == column_name for row in rows)


def apply_migration(conn: sqlite3.Connection) -> None:
    conn.execute("PRAGMA foreign_keys = ON")

    conn.executescript(
        """
        CREATE TABLE IF NOT EXISTS feedback_categories (
            category_key TEXT PRIMARY KEY,
            display_name TEXT NOT NULL UNIQUE,
            is_active INTEGER NOT NULL DEFAULT 1,
            created_utc TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS feedback_tags (
            tag_id TEXT PRIMARY KEY,
            tag_name TEXT NOT NULL UNIQUE COLLATE NOCASE,
            created_utc TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS question_feedback_tags (
            feedback_id TEXT NOT NULL,
            tag_id TEXT NOT NULL,
            PRIMARY KEY (feedback_id, tag_id),
            FOREIGN KEY (feedback_id) REFERENCES question_feedback(feedback_id) ON DELETE CASCADE,
            FOREIGN KEY (tag_id) REFERENCES feedback_tags(tag_id) ON DELETE CASCADE
        );

        CREATE INDEX IF NOT EXISTS idx_feedback_tags_name ON feedback_tags(tag_name);
        CREATE INDEX IF NOT EXISTS idx_question_feedback_tags_feedback ON question_feedback_tags(feedback_id);
        CREATE INDEX IF NOT EXISTS idx_question_feedback_tags_tag ON question_feedback_tags(tag_id);
        """
    )

    if not column_exists(conn, "question_feedback", "category_key"):
        conn.execute("ALTER TABLE question_feedback ADD COLUMN category_key TEXT")

    for category_key, display_name in STARTER_CATEGORIES:
        conn.execute(
            """
            INSERT INTO feedback_categories (category_key, display_name, is_active)
            VALUES (?, ?, 1)
            ON CONFLICT(category_key) DO UPDATE SET
                display_name = excluded.display_name,
                is_active = 1
            """,
            (category_key, display_name),
        )

    conn.execute(
        """
        UPDATE question_feedback
        SET category_key = ?
        WHERE category_key IS NULL OR TRIM(category_key) = ''
        """,
        ("unclear_question",),
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Add feedback category/tag schema")
    parser.add_argument(
        "--db",
        default="question_bank.db",
        help="Path to DB file relative to backend/",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Reapply migration even if recorded",
    )
    args = parser.parse_args()

    script_path = Path(__file__).resolve()
    question_maker_root = script_path.parent.parent.parent
    db_path = question_maker_root / args.db

    if not db_path.exists():
        raise SystemExit(f"ERROR: database not found at {db_path}")

    with sqlite3.connect(db_path) as conn:
        if migration_already_applied(conn) and not args.force:
            print(f"Migration '{MIGRATION_ID}' already applied.")
            return

        apply_migration(conn)

        if not migration_already_applied(conn):
            record_migration(conn)

        conn.commit()

    print(f"OK: migration '{MIGRATION_ID}' applied")


if __name__ == "__main__":
    main()
