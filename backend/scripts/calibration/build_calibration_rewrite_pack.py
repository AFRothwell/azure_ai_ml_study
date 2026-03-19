#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import sqlite3
from datetime import datetime, timezone
from pathlib import Path


def connect_db(db_path: Path) -> sqlite3.Connection:
    conn = sqlite3.connect(db_path)
    conn.execute("PRAGMA foreign_keys = ON")
    conn.execute("PRAGMA busy_timeout = 5000")
    conn.execute("PRAGMA journal_mode = WAL")
    return conn


def read_csv(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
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


def read_bank_rows_from_db(path: Path) -> list[dict[str, str]]:
    with connect_db(path) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute(
            """
            SELECT bank_question_id, stem_text
            FROM questions
            ORDER BY bank_question_id
            """
        ).fetchall()
    return [
        {
            key: ("" if row[key] is None else str(row[key]))
            for key in row.keys()
        }
        for row in rows
    ]


def parse_int(value: str | None, default: int = 0) -> int:
    raw = (value or "").strip()
    if not raw:
        return default
    try:
        return int(raw)
    except ValueError:
        return default


def trim_text(value: str, limit: int = 320) -> str:
    text = (value or "").strip().replace("\n", " ")
    if len(text) <= limit:
        return text
    return text[: limit - 3].rstrip() + "..."


def main() -> int:
    parser = argparse.ArgumentParser(description="Build rewrite pack markdown from calibration queue")
    parser.add_argument("--workspace-root", default=".")
    parser.add_argument(
        "--queue-csv",
        default="backend/reports/question_calibration_queue.csv",
    )
    parser.add_argument(
        "--bank-db",
        default="backend/question_bank.db",
    )
    parser.add_argument("--top-n", type=int, default=10)
    parser.add_argument(
        "--out-md",
        default="backend/reports/question_calibration_rewrite_pack.md",
    )
    parser.add_argument(
        "--persist-mode",
        choices=["db-only", "file-only", "both"],
        default="db-only",
        help="Where to persist reports: db-only (default), file-only, or both.",
    )
    args = parser.parse_args()

    root = Path(args.workspace_root).resolve()
    queue_path = root / args.queue_csv
    bank_path = root / args.bank_db
    out_path = root / args.out_md

    if not bank_path.exists():
        print(f"ERROR missing bank db: {bank_path.as_posix()}")
        return 2

    with connect_db(bank_path) as conn:
        queue_rows = read_csv(queue_path) if queue_path.exists() else []
        if not queue_rows:
            queue_rows = read_csv_from_report_store(conn, root, queue_path)
            if queue_rows:
                print(f"DB_LOAD_CALIBRATION_QUEUE {queue_path.as_posix()} rows={len(queue_rows)}")

    bank_rows = read_bank_rows_from_db(bank_path)
    if not queue_rows:
        print(f"ERROR missing queue data: {queue_path.as_posix()} (file or DB store)")
        return 2

    bank_by_id = {
        (row.get("bank_question_id") or "").strip(): row
        for row in bank_rows
        if (row.get("bank_question_id") or "").strip()
    }

    selected = sorted(
        queue_rows,
        key=lambda row: parse_int(row.get("priority_rank"), 999999),
    )[: max(1, args.top_n)]

    round_label = (selected[0].get("round_label") or "").strip() if selected else ""

    lines = [
        "# Calibration Rewrite Pack",
        "",
        f"- Round label: {round_label or 'n/a'}",
        f"- Source queue: {args.queue_csv}",
        f"- Selected items: {len(selected)}",
        "",
        "Use this pack to execute a focused rewrite mini-round. For each item, preserve syllabus scope and keep rationale structure compliant.",
        "",
    ]

    for row in selected:
        qid = (row.get("bank_question_id") or "").strip()
        bank_row = bank_by_id.get(qid, {})

        section = (row.get("section_number") or "").strip()
        subsection = (row.get("primary_subsection_ref") or "").strip()
        qtype = (row.get("question_type") or "").strip()
        priority = (row.get("rewrite_priority") or "").strip()
        gap = parse_int(row.get("difficulty_gap"), 0)

        stem_text = trim_text((bank_row.get("stem_text") or "").strip(), 420)
        fail_reasons = trim_text((row.get("difficulty_fail_reasons") or "").strip(), 420)
        anti_patterns = (row.get("difficulty_anti_patterns") or "").strip() or "(none)"
        action = (row.get("suggested_action") or "").strip() or "Refine according to fail reasons."
        snippet_ids = (row.get("suggested_snippet_ids") or "").strip() or "(none)"
        snippet_preview = trim_text((row.get("suggested_snippet_preview") or "").strip(), 360)

        lines.extend(
            [
                f"## {qid}",
                "",
                f"- Priority: {priority}",
                f"- Section/Subsection: {section} / {subsection}",
                f"- Question type: {qtype}",
                f"- Difficulty gap: {gap}",
                f"- Anti-patterns: {anti_patterns}",
                f"- Fail reasons: {fail_reasons}",
                f"- Suggested action: {action}",
                f"- Snippet hints: {snippet_ids}",
                f"- Snippet preview: {snippet_preview if snippet_preview else '(none)'}",
                "",
                "### Stem preview",
                "",
                stem_text if stem_text else "(missing stem_text in canonical bank)",
                "",
            ]
        )

    md_content = "\n".join(lines) + "\n"

    with connect_db(bank_path) as conn:
        upsert_report_file_store(conn, root, out_path, md_content)
        conn.commit()

    if args.persist_mode in {"file-only", "both"}:
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(md_content, encoding="utf-8")
        print(f"WROTE_REWRITE_PACK {out_path.as_posix()} items={len(selected)}")

    print(f"DB_STORE_REWRITE_PACK {out_path.as_posix()} items={len(selected)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
