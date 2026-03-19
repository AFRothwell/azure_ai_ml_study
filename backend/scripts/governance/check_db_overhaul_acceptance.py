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


def utc_stamp() -> str:
    return datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")


def utc_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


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


def read_latest_reconciliation(conn: sqlite3.Connection, reports_dir: Path) -> dict[str, str]:
    text = ""
    candidates = sorted(reports_dir.glob("*_legacy_batch_reconciliation_summary.md"))
    if candidates:
        text = candidates[-1].read_text(encoding="utf-8")
    else:
        ensure_report_file_store_table(conn)
        row = conn.execute(
            """
            SELECT content
            FROM report_file_store
            WHERE file_name LIKE ?
            ORDER BY imported_utc DESC, id DESC
            LIMIT 1
            """,
            ("%legacy_batch_reconciliation_summary.md",),
        ).fetchone()
        if row and row[0]:
            text = str(row[0])
    if not text:
        return {}

    out: dict[str, str] = {}
    for line in text.splitlines():
        if ":" not in line:
            continue
        if line.startswith("- "):
            key, value = line[2:].split(":", 1)
            out[key.strip()] = value.strip()
    return out


def table_exists(conn: sqlite3.Connection, table: str) -> bool:
    row = conn.execute(
        "SELECT 1 FROM sqlite_master WHERE type='table' AND name=?",
        (table,),
    ).fetchone()
    return row is not None


def main() -> int:
    parser = argparse.ArgumentParser(description="Check DB overhaul acceptance criteria status")
    parser.add_argument("--workspace-root", default=".")
    parser.add_argument("--bank-db", default="backend/question_bank.db")
    parser.add_argument("--reports-dir", default="backend/reports")
    parser.add_argument(
        "--out-csv",
        default="",
        help="Output CSV path relative to workspace root (default timestamped file under reports)",
    )
    parser.add_argument(
        "--out-md",
        default="",
        help="Output markdown path relative to workspace root (default timestamped file under reports)",
    )
    parser.add_argument(
        "--persist-mode",
        choices=["db-only", "file-only", "both"],
        default="db-only",
        help="Where to persist reports: db-only (default), file-only, or both.",
    )
    args = parser.parse_args()

    root = Path(args.workspace_root).resolve()
    db_path = root / args.bank_db
    reports_dir = root / args.reports_dir

    if not db_path.exists():
        print(f"ERROR missing database: {db_path.as_posix()}")
        return 2

    stamp = utc_stamp()
    out_csv = root / args.out_csv if args.out_csv.strip() else reports_dir / f"{stamp}_db_overhaul_acceptance_check.csv"
    out_md = root / args.out_md if args.out_md.strip() else reports_dir / f"{stamp}_db_overhaul_acceptance_check.md"

    checklist: list[dict[str, str]] = []

    with sqlite3.connect(db_path) as conn:
        ensure_report_file_store_table(conn)
        tables_needed = [
            "question_versions",
            "question_lineage",
            "bank_runs",
            "rubric_versions",
            "question_difficulty_scores",
            "report_snapshots",
        ]
        all_tables_ready = all(table_exists(conn, table) for table in tables_needed)

        checklist.append(
            {
                "criterion_id": "C1",
                "criterion": "Active DB-first workflow ready (schema present)",
                "status": "PASS" if all_tables_ready else "FAIL",
                "details": "required tables present" if all_tables_ready else "missing one or more required tables",
            }
        )

        bank_runs_count = conn.execute("SELECT COUNT(*) FROM bank_runs").fetchone()[0] if table_exists(conn, "bank_runs") else 0
        checklist.append(
            {
                "criterion_id": "C3",
                "criterion": "bank_runs migrated from archive manifest",
                "status": "PASS" if bank_runs_count > 0 else "FAIL",
                "details": f"bank_runs rows={bank_runs_count}",
            }
        )

        rubric_count = conn.execute("SELECT COUNT(*) FROM rubric_versions").fetchone()[0] if table_exists(conn, "rubric_versions") else 0
        score_count = conn.execute("SELECT COUNT(*) FROM question_difficulty_scores").fetchone()[0] if table_exists(conn, "question_difficulty_scores") else 0
        score_ok = rubric_count > 0 and score_count > 0
        checklist.append(
            {
                "criterion_id": "C4",
                "criterion": "Difficulty scores persisted with rubric linkage",
                "status": "PASS" if score_ok else "FAIL",
                "details": f"rubric_versions={rubric_count}, question_difficulty_scores={score_count}",
            }
        )

        snapshot_count = conn.execute("SELECT COUNT(*) FROM report_snapshots").fetchone()[0] if table_exists(conn, "report_snapshots") else 0
        snapshot_ok = snapshot_count > 0
        checklist.append(
            {
                "criterion_id": "C5",
                "criterion": "Reports registered in report_snapshots",
                "status": "PASS" if snapshot_ok else "FAIL",
                "details": f"report_snapshots rows={snapshot_count}",
            }
        )

    export_dir = root / "backend" / "export"
    export_files = sorted(export_dir.glob("*")) if export_dir.exists() else []
    checklist.append(
        {
            "criterion_id": "C6",
            "criterion": "DB exports can be generated under export/",
            "status": "PASS" if len(export_files) > 0 else "FAIL",
            "details": f"export files={len(export_files)}",
        }
    )

    with sqlite3.connect(db_path) as conn:
        recon = read_latest_reconciliation(conn, reports_dir)
    missing_raw = recon.get("Missing", "")
    missing_count = 0
    if missing_raw:
        try:
            missing_count = int(missing_raw)
        except ValueError:
            missing_count = -1
    recon_ok = bool(recon) and missing_count == 0
    checklist.append(
        {
            "criterion_id": "C2",
            "criterion": "Legacy reconciliation has zero unresolved missing",
            "status": "PASS" if recon_ok else "FAIL",
            "details": json.dumps(recon, sort_keys=True) if recon else "no reconciliation summary found",
        }
    )

    readme_path = root / "backend" / "README.md"
    checklist_path = root / "backend" / "config" / "overhaul_plan_acceptance_checklist.md"
    archived_checklist_path = root / "backend" / "overhauls" / "archive" / "overhaul_plan_acceptance_checklist.md"
    docs_ok = readme_path.exists()
    if docs_ok:
        readme_text = readme_path.read_text(encoding="utf-8").lower()
        checklist_text = ""
        if checklist_path.exists():
            checklist_text = checklist_path.read_text(encoding="utf-8").lower()
        elif archived_checklist_path.exists():
            checklist_text = archived_checklist_path.read_text(encoding="utf-8").lower()
        docs_ok = ("config/prompts" in readme_text) and ("reports/" in readme_text) and ("manifests/" not in checklist_text)
    checklist.append(
        {
            "criterion_id": "C7",
            "criterion": "README/checklist reflect current paths and process",
            "status": "PASS" if docs_ok else "FAIL",
            "details": "docs path checks passed" if docs_ok else "docs still contain stale process/path references",
        }
    )

    csv_buffer = io.StringIO()
    writer = csv.DictWriter(csv_buffer, fieldnames=["criterion_id", "criterion", "status", "details"])
    writer.writeheader()
    writer.writerows(checklist)
    csv_content = csv_buffer.getvalue()

    pass_count = sum(1 for row in checklist if row["status"] == "PASS")
    total = len(checklist)
    overall = "PASS" if pass_count == total else "PARTIAL"

    lines = [
        "# DB Overhaul Acceptance Check",
        "",
        f"- generated_utc: {utc_iso()}",
        f"- source_db: {db_path.as_posix()}",
        "- generator_script: check_db_overhaul_acceptance.py",
        f"- overall_status: {overall}",
        f"- passed: {pass_count}/{total}",
        "",
        "| Criterion | Status | Details |",
        "|---|---|---|",
    ]
    for row in checklist:
        lines.append(f"| {row['criterion_id']} - {row['criterion']} | {row['status']} | {row['details']} |")

    md_content = "\n".join(lines) + "\n"

    with sqlite3.connect(db_path) as conn:
        upsert_report_file_store(conn, root, out_csv, csv_content)
        upsert_report_file_store(conn, root, out_md, md_content)
        conn.commit()

    if args.persist_mode in {"file-only", "both"}:
        out_csv.parent.mkdir(parents=True, exist_ok=True)
        out_csv.write_text(csv_content, encoding="utf-8")
        out_md.write_text(md_content, encoding="utf-8")
        print(f"WROTE_ACCEPTANCE_CSV {out_csv.as_posix()}")
        print(f"WROTE_ACCEPTANCE_MD {out_md.as_posix()}")

    print(f"DB_STORE_ACCEPTANCE_CSV {out_csv.as_posix()}")
    print(f"DB_STORE_ACCEPTANCE_MD {out_md.as_posix()}")
    print(f"ACCEPTANCE_STATUS {overall} passed={pass_count}/{total}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
