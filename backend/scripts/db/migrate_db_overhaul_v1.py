#!/usr/bin/env python3
from __future__ import annotations

import argparse
import sqlite3
from pathlib import Path

MIGRATION_ID = "db_overhaul_v1"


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


def ensure_db_overhaul_tables(conn: sqlite3.Connection) -> None:
    conn.executescript(
        """
        PRAGMA foreign_keys = ON;

        CREATE TABLE IF NOT EXISTS question_versions (
            version_id TEXT PRIMARY KEY,
            bank_question_id TEXT NOT NULL,
            version_number INTEGER NOT NULL,
            is_current INTEGER NOT NULL DEFAULT 1,
            change_reason TEXT,
            created_utc TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            author TEXT,
            stem_text TEXT,
            selection_instruction TEXT,
            correct_answers TEXT,
            correct_count INTEGER,
            question_type TEXT,
            subsection_refs TEXT,
            rationale_text TEXT,
            rationale_links TEXT,
            FOREIGN KEY (bank_question_id) REFERENCES questions(bank_question_id) ON DELETE CASCADE,
            UNIQUE (bank_question_id, version_number)
        );

        CREATE TABLE IF NOT EXISTS question_lineage (
            lineage_id TEXT PRIMARY KEY,
            bank_question_id TEXT NOT NULL,
            origin_type TEXT NOT NULL,
            origin_batch_id TEXT,
            origin_question_id TEXT,
            origin_question_file TEXT,
            origin_answer_key_file TEXT,
            ingested_utc TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            is_retired_origin INTEGER NOT NULL DEFAULT 0,
            FOREIGN KEY (bank_question_id) REFERENCES questions(bank_question_id) ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS bank_runs (
            run_id TEXT PRIMARY KEY,
            created_utc TEXT NOT NULL,
            source_syllabus_path TEXT,
            status TEXT NOT NULL,
            notes TEXT,
            question_count INTEGER,
            section1_ratio REAL,
            section2_ratio REAL,
            section3_ratio REAL,
            section4_ratio REAL,
            easy_ratio REAL,
            medium_ratio REAL,
            hard_ratio REAL,
            source_question_file TEXT,
            source_answer_key_file TEXT,
            origin_manifest_path TEXT,
            inserted_utc TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS rubric_versions (
            rubric_version_id TEXT PRIMARY KEY,
            rubric_path TEXT NOT NULL,
            rubric_hash TEXT,
            created_utc TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            notes TEXT
        );

        CREATE TABLE IF NOT EXISTS question_difficulty_scores (
            score_id TEXT PRIMARY KEY,
            bank_question_id TEXT NOT NULL,
            rubric_version_id TEXT,
            difficulty_score INTEGER,
            difficulty_level TEXT,
            min_required_score INTEGER,
            passed INTEGER,
            fail_reasons TEXT,
            anti_patterns TEXT,
            warnings TEXT,
            scored_utc TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (bank_question_id) REFERENCES questions(bank_question_id) ON DELETE CASCADE,
            FOREIGN KEY (rubric_version_id) REFERENCES rubric_versions(rubric_version_id) ON DELETE SET NULL
        );

        CREATE TABLE IF NOT EXISTS report_snapshots (
            snapshot_id TEXT PRIMARY KEY,
            report_type TEXT NOT NULL,
            file_path TEXT NOT NULL,
            generated_utc TEXT NOT NULL,
            generator_script TEXT,
            source_db TEXT,
            row_count INTEGER,
            filters_applied TEXT,
            notes TEXT
        );

        CREATE INDEX IF NOT EXISTS idx_question_versions_bank_question_id
        ON question_versions(bank_question_id);

        CREATE INDEX IF NOT EXISTS idx_question_versions_is_current
        ON question_versions(is_current);

        CREATE INDEX IF NOT EXISTS idx_question_lineage_bank_question_id
        ON question_lineage(bank_question_id);

        CREATE INDEX IF NOT EXISTS idx_question_lineage_origin
        ON question_lineage(origin_batch_id, origin_question_id);

        CREATE INDEX IF NOT EXISTS idx_bank_runs_created_utc
        ON bank_runs(created_utc);

        CREATE INDEX IF NOT EXISTS idx_question_difficulty_scores_question
        ON question_difficulty_scores(bank_question_id);

        CREATE INDEX IF NOT EXISTS idx_question_difficulty_scores_rubric
        ON question_difficulty_scores(rubric_version_id);

        CREATE INDEX IF NOT EXISTS idx_report_snapshots_type_time
        ON report_snapshots(report_type, generated_utc);
        """
    )


def main() -> int:
    parser = argparse.ArgumentParser(description="Apply DB overhaul v1 schema migration")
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

        ensure_db_overhaul_tables(conn)
        conn.execute(
            "INSERT INTO schema_migrations(migration_id, notes) VALUES (?, ?)",
            (
                MIGRATION_ID,
                "DB overhaul v1: lineage, versions, governance, rubric history, report registry",
            ),
        )
        conn.commit()

        created_tables = [
            "schema_migrations",
            "question_versions",
            "question_lineage",
            "bank_runs",
            "rubric_versions",
            "question_difficulty_scores",
            "report_snapshots",
        ]
        existing = [name for name in created_tables if table_exists(conn, name)]

    print(f"MIGRATION_APPLIED id={MIGRATION_ID} db={db_path.as_posix()}")
    print(f"TABLES_READY count={len(existing)} names={','.join(existing)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
