#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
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


def latest_difficulty_subquery() -> str:
    return """
    LEFT JOIN (
        SELECT q1.bank_question_id,
               q1.difficulty_score,
               q1.difficulty_level,
               q1.min_required_score,
               q1.passed,
               q1.fail_reasons,
               q1.scored_utc
        FROM question_difficulty_scores q1
        INNER JOIN (
            SELECT bank_question_id, MAX(scored_utc) AS max_scored_utc
            FROM question_difficulty_scores
            GROUP BY bank_question_id
        ) q2
          ON q1.bank_question_id = q2.bank_question_id
         AND q1.scored_utc = q2.max_scored_utc
    ) ds ON ds.bank_question_id = q.bank_question_id
    """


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


def build_query(args: argparse.Namespace) -> tuple[str, list]:
    where: list[str] = []
    params: list = []

    if args.section_number.strip():
        where.append("q.section_number = ?")
        params.append(args.section_number.strip())

    if args.question_type.strip():
        where.append("q.question_type = ?")
        params.append(args.question_type.strip())

    if args.primary_subsection_ref.strip():
        where.append("q.primary_subsection_ref = ?")
        params.append(args.primary_subsection_ref.strip())

    if args.subsection_ref_contains.strip():
        where.append("q.subsection_refs LIKE ?")
        params.append(f"%{args.subsection_ref_contains.strip()}%")

    if args.rank_lte > 0:
        where.append("COALESCE(q.quality_rank, 999999) <= ?")
        params.append(args.rank_lte)

    if args.min_difficulty_score >= 0:
        where.append("COALESCE(ds.difficulty_score, -1) >= ?")
        params.append(args.min_difficulty_score)

    if args.passed_only:
        where.append("COALESCE(ds.passed, 0) = 1")

    where_sql = ""
    if where:
        where_sql = "WHERE " + " AND ".join(where)

    sql = f"""
    SELECT
      q.bank_question_id,
      q.batch_id,
      q.question_id,
      q.section_number,
      q.primary_subsection_ref,
      q.subsection_refs,
      q.subsection_titles,
      q.question_type,
      q.selection_instruction,
      q.correct_answers,
      COALESCE(q.correct_count, '') AS correct_count,
      q.stem_text,
      COALESCE(q.quality_score, '') AS quality_score,
      COALESCE(q.quality_rank, '') AS quality_rank,
      COALESCE(q.rank_strategy, '') AS rank_strategy,
      COALESCE(ds.difficulty_score, '') AS difficulty_score,
      COALESCE(ds.difficulty_level, '') AS difficulty_level,
      COALESCE(ds.min_required_score, '') AS difficulty_min_required_score,
      COALESCE(ds.passed, '') AS difficulty_passed,
      COALESCE(ds.fail_reasons, '') AS difficulty_fail_reasons,
      COALESCE(ds.scored_utc, '') AS difficulty_scored_utc
    FROM questions q
    {latest_difficulty_subquery()}
    {where_sql}
    ORDER BY
      CASE WHEN q.quality_rank IS NULL THEN 999999 ELSE q.quality_rank END,
      q.bank_question_id
    """

    return sql, params


def write_csv(path: Path, rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if not rows:
        fieldnames = [
            "bank_question_id",
            "batch_id",
            "question_id",
            "section_number",
            "primary_subsection_ref",
            "subsection_refs",
            "subsection_titles",
            "question_type",
            "selection_instruction",
            "correct_answers",
            "correct_count",
            "stem_text",
            "quality_score",
            "quality_rank",
            "rank_strategy",
            "difficulty_score",
            "difficulty_level",
            "difficulty_min_required_score",
            "difficulty_passed",
            "difficulty_fail_reasons",
            "difficulty_scored_utc",
            "content_passed",
            "content_hard_fail_codes",
            "content_warning_codes",
            "content_warning_heavy",
            "content_eligible",
        ]
        with path.open("w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
        return

    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        for row in rows:
            writer.writerow(row)


def render_csv(rows: list[dict[str, str]]) -> str:
    buffer = io.StringIO()
    if not rows:
        fieldnames = [
            "bank_question_id",
            "batch_id",
            "question_id",
            "section_number",
            "primary_subsection_ref",
            "subsection_refs",
            "subsection_titles",
            "question_type",
            "selection_instruction",
            "correct_answers",
            "correct_count",
            "stem_text",
            "quality_score",
            "quality_rank",
            "rank_strategy",
            "difficulty_score",
            "difficulty_level",
            "difficulty_min_required_score",
            "difficulty_passed",
            "difficulty_fail_reasons",
            "difficulty_scored_utc",
            "content_passed",
            "content_hard_fail_codes",
            "content_warning_codes",
            "content_warning_heavy",
            "content_eligible",
        ]
        writer = csv.DictWriter(buffer, fieldnames=fieldnames)
        writer.writeheader()
        return buffer.getvalue()

    writer = csv.DictWriter(buffer, fieldnames=list(rows[0].keys()))
    writer.writeheader()
    for row in rows:
        writer.writerow(row)
    return buffer.getvalue()


def write_markdown(path: Path, rows: list[dict[str, str]], meta: dict[str, str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    lines: list[str] = []
    lines.append("# Question Bank Query Export")
    lines.append("")
    lines.append("- generated_utc: " + meta["generated_utc"])
    lines.append("- source_db: " + meta["source_db"])
    lines.append("- generator_script: " + meta["generator_script"])
    lines.append("- filters_applied: " + meta["filters_applied"])
    lines.append("- row_count: " + str(len(rows)))
    lines.append("")

    for row in rows:
        lines.append(f"## {row['bank_question_id']}")
        lines.append(f"- Section: {row['section_number']}")
        lines.append(f"- Refs: {row['subsection_refs']}")
        lines.append(f"- Type: {row['question_type']}")
        lines.append(f"- Rank: {row['quality_rank']} | Difficulty: {row['difficulty_score']}")
        lines.append("")
        lines.append((row["stem_text"] or "").strip() or "[No stem captured]")
        lines.append("")

    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def render_markdown(rows: list[dict[str, str]], meta: dict[str, str]) -> str:
    lines: list[str] = []
    lines.append("# Question Bank Query Export")
    lines.append("")
    lines.append("- generated_utc: " + meta["generated_utc"])
    lines.append("- source_db: " + meta["source_db"])
    lines.append("- generator_script: " + meta["generator_script"])
    lines.append("- filters_applied: " + meta["filters_applied"])
    lines.append("- row_count: " + str(len(rows)))
    lines.append("")

    for row in rows:
        lines.append(f"## {row['bank_question_id']}")
        lines.append(f"- Section: {row['section_number']}")
        lines.append(f"- Refs: {row['subsection_refs']}")
        lines.append(f"- Type: {row['question_type']}")
        lines.append(f"- Rank: {row['quality_rank']} | Difficulty: {row['difficulty_score']}")
        lines.append("")
        lines.append((row["stem_text"] or "").strip() or "[No stem captured]")
        lines.append("")

    return "\n".join(lines) + "\n"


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
    imported_utc = utc_now_iso()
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


def register_snapshot(
    conn: sqlite3.Connection,
    out_path: Path,
    report_type: str,
    db_path: Path,
    row_count: int,
    filters_applied: str,
) -> None:
    conn.execute(
        """
        INSERT INTO report_snapshots(
          snapshot_id, report_type, file_path, generated_utc,
          generator_script, source_db, row_count, filters_applied, notes
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            str(uuid.uuid4()),
            report_type,
            out_path.as_posix(),
            utc_now_iso(),
            "export_question_bank_query.py",
            db_path.as_posix(),
            row_count,
            filters_applied,
            "DB query export",
        ),
    )


def main() -> int:
    parser = argparse.ArgumentParser(description="Query-driven export from canonical SQLite question bank")
    parser.add_argument("--workspace-root", default=".")
    parser.add_argument("--in-db", default="backend/question_bank.db")
    parser.add_argument("--section-number", default="")
    parser.add_argument("--question-type", default="")
    parser.add_argument("--primary-subsection-ref", default="")
    parser.add_argument("--subsection-ref-contains", default="")
    parser.add_argument("--rank-lte", type=int, default=-1)
    parser.add_argument("--min-difficulty-score", type=int, default=-1)
    parser.add_argument("--passed-only", action="store_true")
    parser.add_argument("--count", type=int, default=0)
    parser.add_argument(
        "--format",
        choices=["csv", "md"],
        default="csv",
        help="Export format",
    )
    parser.add_argument(
        "--out",
        default="",
        help="Output path relative to workspace root (default writes timestamped file under backend/export/)",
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
        script_name="export_question_bank_query.py",
        secret=(None if not args.acceptance_mode else os.environ.get(SECRET_ENV_VAR)),
        required_completed_stages=["curation_completed"] if args.acceptance_mode else None,
    )
    db_path = root / args.in_db
    question_gate_path = root / args.question_gate_csv
    critical_warning_codes = parse_code_list(args.critical_warning_codes, DEFAULT_CRITICAL_WARNING_CODES)
    if not db_path.exists():
        print(f"ERROR missing database: {db_path.as_posix()}")
        return 2

    stamp = utc_stamp()
    default_ext = "csv" if args.format == "csv" else "md"
    default_name = f"{stamp}_question_bank_query_export.{default_ext}"
    out_path = root / args.out if args.out.strip() else root / "backend" / "export" / default_name

    sql, params = build_query(args)
    with sqlite3.connect(db_path) as conn:
        conn.row_factory = sqlite3.Row
        rows_raw = conn.execute(sql, params).fetchall()
        rows = [{key: ("" if row[key] is None else str(row[key])) for key in row.keys()} for row in rows_raw]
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
            if not content_eligible:
                continue
            row["content_passed"] = "true" if content_passed else "false"
            row["content_hard_fail_codes"] = "|".join(hard_codes)
            row["content_warning_codes"] = "|".join(warning_codes)
            row["content_warning_heavy"] = "true" if is_warning_heavy else "false"
            row["content_eligible"] = "true" if content_eligible else "false"
            filtered_rows.append(row)
        rows = filtered_rows[: args.count] if args.count > 0 else filtered_rows

        filters = {
            "section_number": args.section_number.strip(),
            "question_type": args.question_type.strip(),
            "primary_subsection_ref": args.primary_subsection_ref.strip(),
            "subsection_ref_contains": args.subsection_ref_contains.strip(),
            "rank_lte": args.rank_lte,
            "min_difficulty_score": args.min_difficulty_score,
            "passed_only": bool(args.passed_only),
            "count": args.count,
            "format": args.format,
            "require_content_eligibility": bool(args.require_content_eligibility),
            "allow_admin_override": bool(args.allow_admin_override),
        }
        filters_json = json.dumps(filters, sort_keys=True)

        if args.format == "csv":
            content = render_csv(rows)
            if args.persist_mode in {"file-only", "both"}:
                out_path.parent.mkdir(parents=True, exist_ok=True)
                out_path.write_text(content, encoding="utf-8")
                print(f"WROTE_QUERY_EXPORT {out_path.as_posix()} rows={len(rows)} format={args.format}")
            upsert_report_file_store(conn, root, out_path, content)
            register_snapshot(conn, out_path, "query_export_csv", db_path, len(rows), filters_json)
        else:
            meta = {
                "generated_utc": utc_now_iso(),
                "source_db": db_path.as_posix(),
                "generator_script": "export_question_bank_query.py",
                "filters_applied": filters_json,
            }
            content = render_markdown(rows, meta)
            if args.persist_mode in {"file-only", "both"}:
                out_path.parent.mkdir(parents=True, exist_ok=True)
                out_path.write_text(content, encoding="utf-8")
                print(f"WROTE_QUERY_EXPORT {out_path.as_posix()} rows={len(rows)} format={args.format}")
            upsert_report_file_store(conn, root, out_path, content)
            register_snapshot(conn, out_path, "query_export_md", db_path, len(rows), filters_json)

        conn.commit()

    print(f"DB_STORE_QUERY_EXPORT {out_path.as_posix()} rows={len(rows)} format={args.format}")
    print(f"QUESTION_GATE_USED {question_gate_path.as_posix()}")
    print(f"CONTENT_ELIGIBILITY_REQUIRED {'true' if args.require_content_eligibility else 'false'}")
    print(f"ADMIN_OVERRIDE {'true' if args.allow_admin_override else 'false'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
