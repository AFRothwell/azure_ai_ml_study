#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import sqlite3
from pathlib import Path


def parse_float(value: str | None) -> float | None:
    raw = (value or "").strip()
    if not raw:
        return None
    try:
        return float(raw)
    except ValueError:
        return None


def parse_int(value: str | None) -> int | None:
    raw = (value or "").strip()
    if not raw:
        return None
    try:
        return int(raw)
    except ValueError:
        return None


def normalize_status(value: str | None) -> str:
    normalized = (value or "").strip().lower()
    allowed = {"draft", "validated", "retired", "archived"}
    if normalized in allowed:
        return normalized
    if not normalized:
        return "draft"
    return "archived"


def ensure_required_tables(conn: sqlite3.Connection) -> None:
    row = conn.execute(
        "SELECT 1 FROM sqlite_master WHERE type='table' AND name='bank_runs'"
    ).fetchone()
    if row is None:
        raise RuntimeError("Missing required table 'bank_runs'. Run migrate_db_overhaul_v1.py first.")


def read_manifest(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def insert_or_update_bank_runs(
    conn: sqlite3.Connection,
    rows: list[dict[str, str]],
    manifest_rel_path: str,
    dry_run: bool,
) -> tuple[int, int]:
    inserted = 0
    updated = 0

    for row in rows:
        bank_id = (row.get("bank_id") or "").strip()
        if not bank_id:
            continue

        payload = {
            "run_id": bank_id,
            "created_utc": (row.get("created_utc") or "").strip() or "1970-01-01T00:00:00Z",
            "source_syllabus_path": (row.get("source_syllabus") or "").strip(),
            "status": normalize_status(row.get("status")),
            "notes": (row.get("notes") or "").strip(),
            "question_count": parse_int(row.get("question_count")),
            "section1_ratio": parse_float(row.get("section1_ratio")),
            "section2_ratio": parse_float(row.get("section2_ratio")),
            "section3_ratio": parse_float(row.get("section3_ratio")),
            "section4_ratio": parse_float(row.get("section4_ratio")),
            "easy_ratio": parse_float(row.get("easy_ratio")),
            "medium_ratio": parse_float(row.get("medium_ratio")),
            "hard_ratio": parse_float(row.get("hard_ratio")),
            "source_question_file": (row.get("question_file") or "").strip(),
            "source_answer_key_file": (row.get("answer_key_file") or "").strip(),
            "origin_manifest_path": manifest_rel_path,
        }

        exists = conn.execute(
            "SELECT 1 FROM bank_runs WHERE run_id = ?",
            (payload["run_id"],),
        ).fetchone()

        if exists:
            updated += 1
            if not dry_run:
                conn.execute(
                    """
                    UPDATE bank_runs
                    SET
                        created_utc = :created_utc,
                        source_syllabus_path = :source_syllabus_path,
                        status = :status,
                        notes = :notes,
                        question_count = :question_count,
                        section1_ratio = :section1_ratio,
                        section2_ratio = :section2_ratio,
                        section3_ratio = :section3_ratio,
                        section4_ratio = :section4_ratio,
                        easy_ratio = :easy_ratio,
                        medium_ratio = :medium_ratio,
                        hard_ratio = :hard_ratio,
                        source_question_file = :source_question_file,
                        source_answer_key_file = :source_answer_key_file,
                        origin_manifest_path = :origin_manifest_path
                    WHERE run_id = :run_id
                    """,
                    payload,
                )
        else:
            inserted += 1
            if not dry_run:
                conn.execute(
                    """
                    INSERT INTO bank_runs (
                        run_id,
                        created_utc,
                        source_syllabus_path,
                        status,
                        notes,
                        question_count,
                        section1_ratio,
                        section2_ratio,
                        section3_ratio,
                        section4_ratio,
                        easy_ratio,
                        medium_ratio,
                        hard_ratio,
                        source_question_file,
                        source_answer_key_file,
                        origin_manifest_path
                    ) VALUES (
                        :run_id,
                        :created_utc,
                        :source_syllabus_path,
                        :status,
                        :notes,
                        :question_count,
                        :section1_ratio,
                        :section2_ratio,
                        :section3_ratio,
                        :section4_ratio,
                        :easy_ratio,
                        :medium_ratio,
                        :hard_ratio,
                        :source_question_file,
                        :source_answer_key_file,
                        :origin_manifest_path
                    )
                    """,
                    payload,
                )

    return inserted, updated


def main() -> int:
    parser = argparse.ArgumentParser(description="Backfill bank_runs table from archived bank manifest CSV")
    parser.add_argument("--workspace-root", default=".")
    parser.add_argument("--db", default="backend/question_bank.db")
    parser.add_argument("--manifest-csv", default="archive/bank_manifest.csv")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    root = Path(args.workspace_root).resolve()
    db_path = root / args.db
    manifest_path = root / args.manifest_csv

    if not db_path.exists():
        print(f"ERROR missing database: {db_path.as_posix()}")
        return 2
    if not manifest_path.exists():
        print(f"ERROR missing manifest csv: {manifest_path.as_posix()}")
        return 2

    rows = read_manifest(manifest_path)

    with sqlite3.connect(db_path) as conn:
        conn.execute("PRAGMA foreign_keys = ON")
        try:
            ensure_required_tables(conn)
        except RuntimeError as error:
            print(f"ERROR {error}")
            return 2

        inserted, updated = insert_or_update_bank_runs(
            conn=conn,
            rows=rows,
            manifest_rel_path=args.manifest_csv,
            dry_run=args.dry_run,
        )

        if not args.dry_run:
            conn.commit()

    mode = "DRY_RUN" if args.dry_run else "APPLIED"
    print(f"BANK_RUNS_BACKFILL_{mode} db={db_path.as_posix()} manifest={manifest_path.as_posix()}")
    print(f"ROWS_READ={len(rows)} INSERTED={inserted} UPDATED={updated}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
