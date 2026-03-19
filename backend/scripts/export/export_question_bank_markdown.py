#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import os
import sqlite3
import sys
import uuid
from datetime import datetime, timezone
from pathlib import Path

SCRIPT_ROOT = Path(__file__).resolve().parents[1]
if str(SCRIPT_ROOT) not in sys.path:
    sys.path.append(str(SCRIPT_ROOT))

from pipeline.runtime_contract import SECRET_ENV_VAR, require_acceptance_context


DEFAULT_CRITICAL_WARNING_CODES = [
    "THIN_WHY_CORRECT",
    "THIN_WHY_OTHERS_WRONG",
    "THIN_CONCEPT_ANCHOR",
    "GENERIC_EXPLANATION_PHRASES",
    "MISSING_EXAMPLE",
    "MISSING_FAILURE_MODE",
    "MISSING_LONGHAND_SECTION",
    "MISSING_SHORTHAND_SECTION",
    "THROWAWAY_DISTRACTOR",
]


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def utc_stamp() -> str:
    return datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")


def read_rows_from_db(path: Path) -> list[dict[str, str]]:
    with sqlite3.connect(path) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute(
            """
            SELECT
              bank_question_id,
              subsection_refs,
              subsection_titles,
              question_type,
              stem_text,
              selection_instruction,
              correct_answers,
              COALESCE(correct_count, '') AS correct_count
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


def parse_bool(value: str | None) -> bool:
    return (value or "").strip().lower() in {"1", "true", "yes", "y"}


def split_codes(value: str | None) -> list[str]:
    return [part.strip() for part in (value or "").split("|") if part.strip()]


def parse_code_list(raw: str, fallback: list[str]) -> set[str]:
    if not raw.strip():
        return set(fallback)
    return {part.strip() for part in raw.split(",") if part.strip()}


def warning_heavy(codes: list[str], threshold: int, critical_codes: set[str]) -> bool:
    if any(code in critical_codes for code in codes):
        return True
    return len(codes) >= threshold


def read_csv(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    with path.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def read_csv_from_report_store(conn: sqlite3.Connection, workspace_root: Path, file_path: Path) -> list[dict[str, str]]:
    rel_path = file_path.relative_to(workspace_root).as_posix()
    try:
        row = conn.execute("SELECT content FROM report_file_store WHERE file_path = ?", (rel_path,)).fetchone()
    except sqlite3.OperationalError:
        return []
    if not row or not row[0]:
        return []
    return list(csv.DictReader(io.StringIO(str(row[0]))))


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
                        utc_now_iso(),
                ),
        )


def main() -> int:
    parser = argparse.ArgumentParser(description="Export canonical question bank DB to markdown retrieval format")
    parser.add_argument("--workspace-root", default=".", help="Workspace root path")
    parser.add_argument(
        "--in-db",
        default="backend/question_bank.db",
        help="Input question bank SQLite path relative to workspace root",
    )
    parser.add_argument(
        "--out-md",
        default="",
        help="Output markdown path relative to workspace root (default writes timestamped file under backend/export/)",
    )
    parser.add_argument(
        "--persist-mode",
        choices=["db-only", "file-only", "both"],
        default="db-only",
        help="Where to persist exports: db-only (default), file-only, or both.",
    )
    parser.add_argument("--question-gate-csv", default="backend/reports/question_answer_quality_gate.csv")
    parser.add_argument(
        "--require-content-eligibility",
        action="store_true",
        default=True,
        help="Require content-pass and warning-light status before export (default: enabled)",
    )
    parser.add_argument(
        "--no-require-content-eligibility",
        dest="require_content_eligibility",
        action="store_false",
        help="Disable content eligibility filtering (not recommended)",
    )
    parser.add_argument(
        "--allow-admin-override",
        action="store_true",
        help="Bypass content eligibility filtering for this run",
    )
    parser.add_argument("--warning-heavy-count-threshold", type=int, default=2)
    parser.add_argument(
        "--critical-warning-codes",
        default=",".join(DEFAULT_CRITICAL_WARNING_CODES),
        help="Comma-separated warning codes treated as warning-heavy",
    )
    parser.add_argument("--acceptance-mode", action="store_true")
    parser.add_argument("--run-context", default="")
    args = parser.parse_args()

    root = Path(args.workspace_root).resolve()
    require_acceptance_context(
        acceptance_mode=bool(args.acceptance_mode),
        run_context_path=(root / args.run_context) if args.run_context.strip() else None,
        script_name="export_question_bank_markdown.py",
        secret=(None if not args.acceptance_mode else os.environ.get(SECRET_ENV_VAR)),
        required_completed_stages=["curation_completed"] if args.acceptance_mode else None,
    )
    in_path = root / args.in_db
    default_name = f"{utc_stamp()}_question_bank_retrieval.md"
    out_path = root / args.out_md if args.out_md.strip() else root / "backend" / "export" / default_name
    question_gate_path = root / args.question_gate_csv
    critical_warning_codes = parse_code_list(args.critical_warning_codes, DEFAULT_CRITICAL_WARNING_CODES)

    if not in_path.exists():
        print(f"ERROR missing input: {in_path.as_posix()}")
        return 2

    rows = read_rows_from_db(in_path)
    with sqlite3.connect(in_path) as conn:
        gate_rows = (
            read_csv(question_gate_path)
            if question_gate_path.exists()
            else read_csv_from_report_store(conn, root, question_gate_path)
        )
    gate_by_id = {
        (row.get("bank_question_id") or "").strip(): row
        for row in gate_rows
        if (row.get("bank_question_id") or "").strip()
    }
    if args.require_content_eligibility and not args.allow_admin_override and not gate_rows:
        print(
            "ERROR content eligibility is required but no question gate rows were found. "
            "Run run_content_quality_gate.py first, or use --allow-admin-override."
        )
        return 2

    filtered_rows: list[dict[str, str]] = []
    for row in rows:
        qid = (row.get("bank_question_id") or "").strip()
        gate = gate_by_id.get(qid, {})
        content_passed = parse_bool(gate.get("passed"))
        hard_codes = split_codes(gate.get("hard_fail_codes"))
        warning_codes = split_codes(gate.get("warning_codes"))
        is_warning_heavy = warning_heavy(
            warning_codes,
            threshold=max(1, args.warning_heavy_count_threshold),
            critical_codes=critical_warning_codes,
        )
        content_eligible = (
            True
            if (not args.require_content_eligibility or args.allow_admin_override)
            else (bool(gate) and content_passed and not hard_codes and not is_warning_heavy)
        )
        if content_eligible:
            filtered_rows.append(row)
    rows = filtered_rows

    lines: list[str] = []
    lines.append("# Question Bank (ChatGPT Retrieval Format)")
    lines.append("")
    lines.append(f"- generated_utc: {utc_now_iso()}")
    lines.append(f"- source_db: {in_path.as_posix()}")
    lines.append("- generator_script: export_question_bank_markdown.py")
    lines.append(
        f"- filters_applied: {{\"content_eligibility_required\": {str(bool(args.require_content_eligibility)).lower()}, "
        f"\"admin_override\": {str(bool(args.allow_admin_override)).lower()}}}"
    )
    lines.append("")
    lines.append(f"Total questions: {len(rows)}")
    lines.append("")

    for row in rows:
        qid = (row.get("bank_question_id") or "").strip()
        refs = (row.get("subsection_refs") or "").strip()
        title = (row.get("subsection_titles") or "").strip()
        qtype = (row.get("question_type") or "").strip()
        stem = (row.get("stem_text") or "").strip()
        selection = (row.get("selection_instruction") or "").strip()
        answers = (row.get("correct_answers") or "").strip()
        count = (row.get("correct_count") or "").strip()

        lines.append(f"## {qid}")
        if refs:
            lines.append(f"Sub-subsection refs: {refs}")
        if title:
            lines.append(f"Topic title: {title}")
        if qtype:
            lines.append(f"Type: {qtype}")
        lines.append("")
        lines.append(stem if stem else "[No stem captured]")
        lines.append(selection if selection else "Select one answer.")
        lines.append("")
        lines.append(f"Answer key (internal): {answers} | count={count}")
        lines.append("")

    content = "\n".join(lines)

    with sqlite3.connect(in_path) as conn:
        upsert_report_file_store(conn, root, out_path, content)
        conn.execute(
            """
            INSERT INTO report_snapshots(
              snapshot_id, report_type, file_path, generated_utc,
              generator_script, source_db, row_count, filters_applied, notes
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                str(uuid.uuid4()),
                "question_bank_markdown_export",
                out_path.as_posix(),
                utc_now_iso(),
                "export_question_bank_markdown.py",
                in_path.as_posix(),
                len(rows),
                "{}" if not args.require_content_eligibility else '{"content_eligibility":"required"}',
                "Full canonical markdown retrieval export (content-eligible rows)",
            ),
        )
        conn.commit()

    if args.persist_mode in {"file-only", "both"}:
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(content, encoding="utf-8")
        print(f"WROTE {out_path.as_posix()} (rows={len(rows)})")

    print(f"DB_STORE_QUESTION_BANK_MARKDOWN {out_path.as_posix()} rows={len(rows)}")
    print(f"QUESTION_GATE_USED {question_gate_path.as_posix()}")
    print(f"CONTENT_ELIGIBILITY_REQUIRED {'true' if args.require_content_eligibility else 'false'}")
    print(f"ADMIN_OVERRIDE {'true' if args.allow_admin_override else 'false'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
