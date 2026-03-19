#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import re
import sqlite3
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

QUESTION_HEADER_RE = re.compile(r"^##\s+Q(\d+)\s*$", re.MULTILINE)


def utc_stamp() -> str:
    return datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")


def table_exists(conn: sqlite3.Connection, table_name: str) -> bool:
    row = conn.execute(
        "SELECT 1 FROM sqlite_master WHERE type='table' AND name=?",
        (table_name,),
    ).fetchone()
    return row is not None


def read_expected_legacy_keys(batches_dir: Path) -> list[dict[str, str]]:
    records: list[dict[str, str]] = []

    for question_file in sorted(batches_dir.glob("*_questions.md"), key=lambda path: path.name):
        batch_id = question_file.name.replace("_questions.md", "")
        text = question_file.read_text(encoding="utf-8")

        for match in QUESTION_HEADER_RE.finditer(text):
            question_id = f"Q{int(match.group(1))}"
            bank_question_id = f"{batch_id}::{question_id}"
            records.append(
                {
                    "bank_question_id": bank_question_id,
                    "batch_id": batch_id,
                    "question_id": question_id,
                    "source_question_file": question_file.as_posix(),
                }
            )

    return records


def load_db_sets(conn: sqlite3.Connection) -> tuple[set[str], set[str], set[str], dict[str, str], set[str]]:
    current_ids = {
        row[0]
        for row in conn.execute("SELECT bank_question_id FROM questions WHERE bank_question_id IS NOT NULL")
        if row[0]
    }

    version_ids: set[str] = set()
    if table_exists(conn, "question_versions"):
        version_ids = {
            row[0]
            for row in conn.execute(
                "SELECT DISTINCT bank_question_id FROM question_versions WHERE bank_question_id IS NOT NULL"
            )
            if row[0]
        }

    retired_ids: set[str] = set()
    retired_batch_ids: set[str] = set()
    lineage_origin_map: dict[str, str] = {}
    if table_exists(conn, "question_lineage"):
        retired_ids = {
            row[0]
            for row in conn.execute(
                """
                SELECT DISTINCT bank_question_id
                FROM question_lineage
                WHERE bank_question_id IS NOT NULL AND COALESCE(is_retired_origin, 0) = 1
                """
            )
            if row[0]
        }

        for row in conn.execute(
            """
            SELECT bank_question_id, origin_type
            FROM question_lineage
            WHERE bank_question_id IS NOT NULL
            """
        ):
            bank_question_id, origin_type = row
            if bank_question_id and bank_question_id not in lineage_origin_map:
                lineage_origin_map[bank_question_id] = origin_type or ""

    if table_exists(conn, "bank_runs"):
        for run_id, status in conn.execute("SELECT run_id, status FROM bank_runs"):
            if (status or "").strip().lower() == "retired" and run_id:
                retired_batch_ids.add(str(run_id).replace("-", "_"))

    return current_ids, version_ids, retired_ids, lineage_origin_map, retired_batch_ids


def classify(
    bank_question_id: str,
    batch_id: str,
    current_ids: set[str],
    version_ids: set[str],
    retired_ids: set[str],
    retired_batch_ids: set[str],
) -> str:
    if bank_question_id in current_ids:
        return "present_current"
    if bank_question_id in version_ids:
        return "present_noncurrent_version"
    if batch_id in retired_batch_ids:
        return "retired_origin"
    if bank_question_id in retired_ids:
        return "retired_origin"
    return "missing"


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


def upsert_report_file_store(conn: sqlite3.Connection, workspace_root: Path, file_path: Path, content: str) -> None:
    ensure_report_file_store_table(conn)
    rel_path = file_path.relative_to(workspace_root).as_posix()
    sha256 = hashlib.sha256(content.encode("utf-8")).hexdigest()
    imported_utc = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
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


def render_csv_content(rows: list[dict[str, str]]) -> str:
    fieldnames = [
        "bank_question_id",
        "batch_id",
        "question_id",
        "classification",
        "lineage_origin_type",
        "source_question_file",
    ]
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)
    return buffer.getvalue()


def render_summary_content(
    csv_path: Path,
    counts: Counter[str],
    total: int,
) -> str:
    generated_utc = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    lines = [
        "# Legacy Batch Reconciliation Summary",
        "",
        f"generated_utc: {generated_utc}",
        f"detail_csv: {csv_path.as_posix()}",
        f"total_legacy_ids: {total}",
        "",
        "## Classification counts",
        f"- present_current: {counts.get('present_current', 0)}",
        f"- present_noncurrent_version: {counts.get('present_noncurrent_version', 0)}",
        f"- retired_origin: {counts.get('retired_origin', 0)}",
        f"- missing: {counts.get('missing', 0)}",
        "",
    ]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Reconcile legacy batch question IDs against SQLite DB coverage")
    parser.add_argument("--workspace-root", default=".")
    parser.add_argument("--db", default="backend/question_bank.db")
    parser.add_argument("--batches-dir", default="backend/batches")
    parser.add_argument("--out-csv", default="")
    parser.add_argument("--out-summary-md", default="")
    parser.add_argument(
        "--persist-mode",
        choices=["db-only", "file-only", "both"],
        default="db-only",
        help="Where to persist reconciliation reports: db-only (default), file-only, or both.",
    )
    args = parser.parse_args()

    root = Path(args.workspace_root).resolve()
    db_path = root / args.db
    batches_dir = root / args.batches_dir

    if not db_path.exists():
        print(f"ERROR missing database: {db_path.as_posix()}")
        return 2
    if not batches_dir.exists():
        print(f"ERROR missing batches dir: {batches_dir.as_posix()}")
        return 2

    stamp = utc_stamp()
    out_csv = (
        root / args.out_csv
        if args.out_csv
        else root / f"backend/reports/{stamp}_legacy_batch_reconciliation.csv"
    )
    out_summary = (
        root / args.out_summary_md
        if args.out_summary_md
        else root / f"backend/reports/{stamp}_legacy_batch_reconciliation_summary.md"
    )

    expected = read_expected_legacy_keys(batches_dir)

    with sqlite3.connect(db_path) as conn:
        conn.execute("PRAGMA foreign_keys = ON")
        current_ids, version_ids, retired_ids, lineage_origin_map, retired_batch_ids = load_db_sets(conn)

    rows: list[dict[str, str]] = []
    counts: Counter[str] = Counter()
    for record in expected:
        classification = classify(
            record["bank_question_id"],
            batch_id=record["batch_id"],
            current_ids=current_ids,
            version_ids=version_ids,
            retired_ids=retired_ids,
            retired_batch_ids=retired_batch_ids,
        )
        counts[classification] += 1

        rows.append(
            {
                "bank_question_id": record["bank_question_id"],
                "batch_id": record["batch_id"],
                "question_id": record["question_id"],
                "classification": classification,
                "lineage_origin_type": lineage_origin_map.get(record["bank_question_id"], ""),
                "source_question_file": record["source_question_file"],
            }
        )

    csv_content = render_csv_content(rows)
    summary_content = render_summary_content(out_csv, counts, total=len(expected)) + "\n"

    with sqlite3.connect(db_path) as conn:
        upsert_report_file_store(conn, root, out_csv, csv_content)
        upsert_report_file_store(conn, root, out_summary, summary_content)
        conn.commit()

    if args.persist_mode in {"file-only", "both"}:
        out_csv.parent.mkdir(parents=True, exist_ok=True)
        out_summary.parent.mkdir(parents=True, exist_ok=True)
        out_csv.write_text(csv_content, encoding="utf-8")
        out_summary.write_text(summary_content, encoding="utf-8")
        print(f"RECONCILIATION_WRITTEN csv={out_csv.as_posix()} summary={out_summary.as_posix()}")

    print(f"DB_STORE_RECONCILIATION_CSV {out_csv.as_posix()}")
    print(f"DB_STORE_RECONCILIATION_MD {out_summary.as_posix()}")
    print(
        "COUNTS "
        f"total={len(expected)} "
        f"present_current={counts.get('present_current', 0)} "
        f"present_noncurrent_version={counts.get('present_noncurrent_version', 0)} "
        f"retired_origin={counts.get('retired_origin', 0)} "
        f"missing={counts.get('missing', 0)}"
    )

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
