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


TYPE_GUIDANCE: dict[str, list[str]] = {
    "SingleSelect": [
        "Use scenario with at least two independent constraints.",
        "Ensure all distractors are same-family and each is partially plausible.",
        "Ban all/none wording and avoid obvious eliminations.",
    ],
    "MultiSelect": [
        "Require explicit answer count in instruction.",
        "Map each correct option to a distinct stem constraint.",
        "Keep non-selected options plausible but missing one key condition.",
    ],
    "DragDropReorder": [
        "Use 5-7 steps with dependency realism.",
        "Avoid trivial chronological markers in every option.",
        "Make at least two adjacent swaps plausibly confusable.",
    ],
    "DragDropMatching": [
        "Use at least 5 items and 5 targets.",
        "Keep all targets from same semantic family.",
        "Make wrong mappings plausible enough to require careful reasoning.",
    ],
    "HotspotCodeCompletion": [
        "Use >=6 lines of practical code context.",
        "Ensure placeholder choices are semantically confusable.",
        "Test flow/API understanding, not token recall.",
    ],
    "YesNo": [
        "Use compound condition or trade-off statement.",
        "Avoid pure fact/definition checks.",
        "Require reasoning about when statement fails.",
    ],
}


FAIL_REASON_GUIDANCE: dict[str, str] = {
    "SCORE_BELOW_THRESHOLD": "Increase scenario complexity and multi-step reasoning depth.",
    "ALL_OR_NONE_OPTION": "Replace all/none choices with realistic same-family distractors.",
    "ONE_OPTION_COVERS_ALL": "Redistribute constraints so multiple options partially satisfy stem.",
    "MISSING_OPTIONS": "Ensure full option payload exists and is parseable for this type.",
    "SHORT_STEM": "Expand stem to include operational context and at least two constraints.",
    "THROWAWAY_DISTRACTOR": "Rewrite distractors to be plausible misconceptions, not throwaways.",
    "LOW_PARALLELISM": "Make option structure/length more parallel and comparable.",
}


def utc_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def read_csv(path: Path) -> list[dict[str, str]]:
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


def table_exists(conn: sqlite3.Connection, table_name: str) -> bool:
    row = conn.execute(
        "SELECT 1 FROM sqlite_master WHERE type='table' AND name=?",
        (table_name,),
    ).fetchone()
    return row is not None


def read_normalized_worklist_rows(
    conn: sqlite3.Connection,
    worklist_id: str | None,
) -> tuple[list[dict[str, str]], str | None]:
    if not table_exists(conn, "rewrite_worklist_items"):
        return [], None

    selected_worklist_id = (worklist_id or "").strip()
    if not selected_worklist_id:
        latest = conn.execute(
            "SELECT worklist_id FROM rewrite_worklists ORDER BY generated_utc DESC, worklist_id DESC LIMIT 1"
        ).fetchone()
        if latest is None or not latest[0]:
            return [], None
        selected_worklist_id = str(latest[0])

    fetched = conn.execute(
        """
        SELECT
          bank_question_id,
          COALESCE(question_type, '') AS question_type,
          COALESCE(stem_text, '') AS stem_text,
          COALESCE(difficulty_fail_reasons, '') AS difficulty_fail_reasons,
          COALESCE(CAST(difficulty_gap AS TEXT), '') AS difficulty_gap
        FROM rewrite_worklist_items
        WHERE worklist_id = ?
        ORDER BY item_order ASC, item_id ASC
        """,
        (selected_worklist_id,),
    ).fetchall()

    rows = [
        {
            "bank_question_id": str(row[0] or ""),
            "question_type": str(row[1] or ""),
            "stem_text": str(row[2] or ""),
            "difficulty_fail_reasons": str(row[3] or ""),
            "difficulty_gap": str(row[4] or ""),
        }
        for row in fetched
    ]
    return rows, selected_worklist_id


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


def extract_reason_codes(fail_reasons_raw: str) -> list[str]:
    codes: list[str] = []
    for token in (fail_reasons_raw or "").split("|"):
        part = token.strip()
        if not part:
            continue
        code = part.split(":", 1)[0].strip()
        if code:
            codes.append(code)
    return sorted(set(codes))


def main() -> int:
    parser = argparse.ArgumentParser(description="Build targeted DB rewrite prompts aligned to Deep Research Report 2")
    parser.add_argument("--workspace-root", default=".")
    parser.add_argument("--worklist-csv", default="backend/reports/db_rewrite_worklist.csv")
    parser.add_argument("--worklist-id", default="", help="Normalized worklist ID; defaults to latest when using normalized input")
    parser.add_argument(
        "--input-source",
        choices=["auto", "normalized", "csv"],
        default="auto",
        help="Input source preference: normalized (table), csv (file/DB store), or auto (normalized then csv).",
    )
    parser.add_argument("--out-md", default="backend/reports/db_rewrite_prompts.md")
    parser.add_argument("--bank-db", default="backend/question_bank.db")
    parser.add_argument(
        "--persist-mode",
        choices=["db-only", "file-only", "both"],
        default="db-only",
        help="Where to persist reports: db-only (default), file-only, or both.",
    )
    args = parser.parse_args()

    root = Path(args.workspace_root).resolve()
    worklist_csv = root / args.worklist_csv
    out_md = root / args.out_md
    bank_db = root / args.bank_db

    if not bank_db.exists():
        print(f"ERROR missing bank db: {bank_db.as_posix()}")
        return 2

    source_descriptor = worklist_csv.as_posix()
    selected_worklist_id = ""
    with connect_db(bank_db) as conn:
        rows: list[dict[str, str]] = []
        if args.input_source in {"auto", "normalized"}:
            rows, selected_worklist_id = read_normalized_worklist_rows(conn, args.worklist_id)
            if rows:
                source_descriptor = f"table:{selected_worklist_id}"
                print(f"DB_LOAD_DB_REWRITE_WORKLIST_TABLE worklist_id={selected_worklist_id} rows={len(rows)}")
            elif args.input_source == "normalized":
                requested = (args.worklist_id or "").strip() or "latest"
                print(f"ERROR missing normalized worklist rows: {requested}")
                return 2

        if not rows and args.input_source in {"auto", "csv"}:
            rows = read_csv(worklist_csv) if worklist_csv.exists() else []
            if not rows:
                rows = read_csv_from_report_store(conn, root, worklist_csv)
            if rows:
                source_descriptor = worklist_csv.as_posix()
                print(f"DB_LOAD_DB_REWRITE_WORKLIST_CSV {worklist_csv.as_posix()} rows={len(rows)}")

    if not rows:
        print(f"ERROR missing worklist data: {worklist_csv.as_posix()} (file or DB store)")
        return 2

    lines: list[str] = [
        "# DB Rewrite Prompts (Deep Research Report 2 Aligned)",
        "",
        f"- generated_utc: {utc_iso()}",
        f"- source_worklist: {source_descriptor}",
        f"- rows: {len(rows)}",
        "",
        "Use these prompts to edit rewrite-worklist rows in normalized table form (or CSV compatibility mode).",
        "",
    ]

    for index, row in enumerate(rows, start=1):
        bank_question_id = (row.get("bank_question_id") or "").strip()
        question_type = (row.get("question_type") or "").strip()
        stem = (row.get("stem_text") or "").strip()
        fail_reasons = (row.get("difficulty_fail_reasons") or "").strip()
        gap = (row.get("difficulty_gap") or "").strip()
        reason_codes = extract_reason_codes(fail_reasons)

        lines.append(f"## Item {index}: {bank_question_id}")
        lines.append("")
        lines.append(f"- type: {question_type}")
        lines.append(f"- difficulty_gap: {gap}")
        lines.append(f"- fail_reason_codes: {', '.join(reason_codes) if reason_codes else 'none'}")
        lines.append("")
        lines.append("### Rewrite intent")
        lines.append("- Make this item harder via reasoning depth, not wording tricks.")
        lines.append("- Keep strict syllabus scope and unambiguous answerability.")
        lines.append("")
        lines.append("### Type-specific instructions")
        for bullet in TYPE_GUIDANCE.get(question_type, ["Use multi-step scenario and plausible distractors."]):
            lines.append(f"- {bullet}")
        lines.append("")
        lines.append("### Fail-reason remediation")
        if reason_codes:
            for code in reason_codes:
                lines.append(f"- {code}: {FAIL_REASON_GUIDANCE.get(code, 'Address this code directly during rewrite.')}")
        else:
            lines.append("- No explicit fail codes present; focus on deeper scenario and distractor quality.")
        lines.append("")
        lines.append("### Current stem preview")
        lines.append(f"- {stem[:400] if stem else '(empty stem)'}")
        lines.append("")
        lines.append("### Edit targets in db_rewrite_worklist.csv")
        lines.append("- `stem_text`")
        lines.append("- `main_options_json` or matching/hotspot JSON fields as applicable")
        lines.append("- `selection_instruction`, `correct_answers`, `correct_count`")
        lines.append("- `rationale_text`, `rationale_links`")
        lines.append("")

    md_content = "\n".join(lines) + "\n"
    with connect_db(bank_db) as conn:
        upsert_report_file_store(conn, root, out_md, md_content)
        conn.commit()

    if args.persist_mode in {"file-only", "both"}:
        out_md.parent.mkdir(parents=True, exist_ok=True)
        out_md.write_text(md_content, encoding="utf-8")
        print(f"WROTE_DB_REWRITE_PROMPTS {out_md.as_posix()} rows={len(rows)}")

    print(f"DB_STORE_DB_REWRITE_PROMPTS {out_md.as_posix()} rows={len(rows)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
