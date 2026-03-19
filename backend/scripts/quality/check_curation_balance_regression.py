#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import math
import sqlite3
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path


def read_csv(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    with path.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def read_bank_rows_from_db(path: Path) -> list[dict[str, str]]:
    with sqlite3.connect(path) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute(
            """
            SELECT
              bank_question_id,
              section_number,
              question_type
            FROM questions
            ORDER BY
              CASE WHEN quality_rank IS NULL THEN 999999 ELSE quality_rank END,
              bank_question_id
            """
        ).fetchall()
    return [
        {
            key: ("" if row[key] is None else str(row[key]))
            for key in row.keys()
        }
        for row in rows
    ]


def write_csv(path: Path, fieldnames: list[str], rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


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


def safe_pct(part: int, whole: int) -> float:
    if whole <= 0:
        return 0.0
    return 100.0 * part / whole


def evaluate_distribution(
    values: list[str],
    bucket_name: str,
    top_window: int,
    slack: int,
) -> tuple[int, list[dict[str, str]], int]:
    normalized = [value.strip() for value in values if value.strip()]
    unique_values = sorted(set(normalized))
    divisor = max(1, len(unique_values))
    cap = math.ceil(top_window / divisor) + max(0, slack)

    counter = Counter(normalized)
    rows: list[dict[str, str]] = []
    failures = 0

    for value in unique_values:
        count = counter.get(value, 0)
        status = "PASS" if count <= cap else "FAIL"
        if status == "FAIL":
            failures += 1
        rows.append(
            {
                "bucket": bucket_name,
                "value": value,
                "count_in_top_window": str(count),
                "cap": str(cap),
                "delta_vs_cap": str(count - cap),
                "status": status,
            }
        )

    return cap, rows, failures


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate top-window section/type balance to detect ranking regressions")
    parser.add_argument("--workspace-root", default=".")
    parser.add_argument("--bank-db", default="backend/question_bank.db")
    parser.add_argument("--top-window", type=int, default=20)
    parser.add_argument("--section-cap-slack", type=int, default=0)
    parser.add_argument("--type-cap-slack", type=int, default=1)
    parser.add_argument(
        "--out-csv",
        default="backend/reports/question_balance_regression_check.csv",
    )
    parser.add_argument(
        "--out-md",
        default="backend/reports/question_balance_regression_check.md",
    )
    parser.add_argument(
        "--persist-mode",
        choices=["db-only", "file-only", "both"],
        default="db-only",
        help="Where to persist reports: db-only (default), file-only, or both.",
    )
    args = parser.parse_args()

    root = Path(args.workspace_root).resolve()
    bank_path = root / args.bank_db
    out_csv = root / args.out_csv
    out_md = root / args.out_md

    if not bank_path.exists():
        print(f"ERROR missing bank db: {bank_path.as_posix()}")
        return 2

    rows = read_bank_rows_from_db(bank_path)
    if not rows:
        print("ERROR bank db has 0 rows")
        return 2

    top_window = max(1, min(args.top_window, len(rows)))
    top_rows = rows[:top_window]

    section_values = [(row.get("section_number") or "").strip() for row in top_rows]
    type_values = [(row.get("question_type") or "").strip() for row in top_rows]

    section_cap, section_rows, section_failures = evaluate_distribution(
        section_values,
        bucket_name="section_number",
        top_window=top_window,
        slack=max(0, args.section_cap_slack),
    )
    type_cap, type_rows, type_failures = evaluate_distribution(
        type_values,
        bucket_name="question_type",
        top_window=top_window,
        slack=max(0, args.type_cap_slack),
    )

    all_rows = section_rows + type_rows
    csv_buffer = io.StringIO()
    writer = csv.DictWriter(
        csv_buffer,
        fieldnames=["bucket", "value", "count_in_top_window", "cap", "delta_vs_cap", "status"],
    )
    writer.writeheader()
    writer.writerows(all_rows)
    csv_content = csv_buffer.getvalue()

    status = "PASS" if (section_failures + type_failures) == 0 else "FAIL"

    lines = [
        "# Curation Balance Regression Check",
        "",
        f"- Status: {status}",
        f"- Bank rows: {len(rows)}",
        f"- Top window checked: {top_window}",
        f"- Section cap (with slack): {section_cap}",
        f"- Type cap (with slack): {type_cap}",
        f"- Section cap breaches: {section_failures}",
        f"- Type cap breaches: {type_failures}",
        "",
        "## Top-window section distribution",
        "",
        "| Section | Count | Share | Cap | Status |",
        "|---|---:|---:|---:|---|",
    ]

    section_counter = Counter([v for v in section_values if v])
    for section in sorted(section_counter.keys()):
        count = section_counter[section]
        sec_status = "PASS" if count <= section_cap else "FAIL"
        lines.append(f"| {section} | {count} | {safe_pct(count, top_window):.1f}% | {section_cap} | {sec_status} |")

    lines.extend([
        "",
        "## Top-window type distribution",
        "",
        "| Question type | Count | Share | Cap | Status |",
        "|---|---:|---:|---:|---|",
    ])

    type_counter = Counter([v for v in type_values if v])
    for qtype in sorted(type_counter.keys()):
        count = type_counter[qtype]
        typ_status = "PASS" if count <= type_cap else "FAIL"
        lines.append(f"| {qtype} | {count} | {safe_pct(count, top_window):.1f}% | {type_cap} | {typ_status} |")

    md_content = "\n".join(lines) + "\n"

    with sqlite3.connect(bank_path) as conn:
        upsert_report_file_store(conn, root, out_csv, csv_content)
        upsert_report_file_store(conn, root, out_md, md_content)
        conn.commit()

    if args.persist_mode in {"file-only", "both"}:
        out_csv.parent.mkdir(parents=True, exist_ok=True)
        out_csv.write_text(csv_content, encoding="utf-8")
        out_md.write_text(md_content, encoding="utf-8")
        print(f"WROTE_BALANCE_CHECK_CSV {out_csv.as_posix()}")
        print(f"WROTE_BALANCE_CHECK_MD {out_md.as_posix()}")

    print(f"DB_STORE_BALANCE_CHECK_CSV {out_csv.as_posix()}")
    print(f"DB_STORE_BALANCE_CHECK_MD {out_md.as_posix()}")
    print(f"BALANCE_REGRESSION_STATUS {status}")
    return 0 if status == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
