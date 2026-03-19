#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import io
import os
import sqlite3
import sys
from collections import defaultdict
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


def read_csv(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    with path.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def connect_db(db_path: Path) -> sqlite3.Connection:
    conn = sqlite3.connect(db_path)
    conn.execute("PRAGMA foreign_keys = ON")
    conn.execute("PRAGMA busy_timeout = 5000")
    conn.execute("PRAGMA journal_mode = WAL")
    return conn


def read_csv_from_report_store(conn: sqlite3.Connection, workspace_root: Path, file_path: Path) -> list[dict[str, str]]:
    rel_path = file_path.relative_to(workspace_root).as_posix()
    try:
        row = conn.execute("SELECT content FROM report_file_store WHERE file_path = ?", (rel_path,)).fetchone()
    except sqlite3.OperationalError:
        return []
    if not row or not row[0]:
        return []
    return list(csv.DictReader(io.StringIO(str(row[0]))))


def write_csv(path: Path, fieldnames: list[str], rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def split_codes(raw: str) -> list[str]:
    return [part.strip() for part in (raw or "").split("|") if part.strip()]


def warning_heavy(codes: list[str], threshold: int, critical: set[str]) -> bool:
    if any(code in critical for code in codes):
        return True
    return len(codes) >= threshold


def parse_code_list(raw: str, fallback: list[str]) -> set[str]:
    if not raw.strip():
        return set(fallback)
    return {part.strip() for part in raw.split(",") if part.strip()}


def main() -> int:
    parser = argparse.ArgumentParser(description="Build curated exemplar pack from warning-light, content-pass rows")
    parser.add_argument("--workspace-root", default=".")
    parser.add_argument("--bank-csv", default="backend/question_bank.csv")
    parser.add_argument("--question-gate-csv", default="backend/reports/question_answer_quality_gate.csv")
    parser.add_argument("--bank-db", default="backend/question_bank.db")
    parser.add_argument("--out-csv", default="backend/reports/exemplars/exemplar_pack.csv")
    parser.add_argument("--out-md", default="backend/reports/exemplars/exemplar_pack.md")
    parser.add_argument("--warning-heavy-count-threshold", type=int, default=2)
    parser.add_argument(
        "--critical-warning-codes",
        default=",".join(DEFAULT_CRITICAL_WARNING_CODES),
        help="Comma-separated warning codes treated as warning-heavy",
    )
    parser.add_argument("--max-noncritical-warnings", type=int, default=1)
    parser.add_argument("--max-per-type", type=int, default=25)
    parser.add_argument("--max-per-section", type=int, default=25)
    parser.add_argument("--acceptance-mode", action="store_true")
    parser.add_argument("--run-context", default="")
    args = parser.parse_args()

    root = Path(args.workspace_root).resolve()
    require_acceptance_context(
        acceptance_mode=bool(args.acceptance_mode),
        run_context_path=(root / args.run_context) if args.run_context.strip() else None,
        script_name="build_exemplar_pack.py",
        secret=(None if not args.acceptance_mode else os.environ.get(SECRET_ENV_VAR)),
        required_completed_stages=["curation_completed"] if args.acceptance_mode else None,
    )
    bank_path = root / args.bank_csv
    gate_path = root / args.question_gate_csv
    bank_db = root / args.bank_db
    bank_rows = read_csv(bank_path)
    gate_rows = read_csv(gate_path)
    if (not bank_rows or not gate_rows) and bank_db.exists():
        with connect_db(bank_db) as conn:
            if not bank_rows:
                bank_rows = read_csv_from_report_store(conn, root, bank_path)
            if not gate_rows:
                gate_rows = read_csv_from_report_store(conn, root, gate_path)
    if not bank_rows:
        print(f"ERROR no bank rows found in {bank_path.as_posix()} (file or DB report store)")
        return 2
    if not gate_rows:
        print(f"ERROR no question gate rows found in {gate_path.as_posix()} (file or DB report store)")
        return 2

    critical_codes = parse_code_list(args.critical_warning_codes, DEFAULT_CRITICAL_WARNING_CODES)
    gate_by_id = {
        (row.get("bank_question_id") or "").strip(): row
        for row in gate_rows
        if (row.get("bank_question_id") or "").strip()
    }

    eligible: list[dict[str, str]] = []
    seen_stems: set[str] = set()
    section_counts: defaultdict[str, int] = defaultdict(int)
    type_counts: defaultdict[str, int] = defaultdict(int)

    sorted_bank = sorted(
        bank_rows,
        key=lambda row: (
            int((row.get("quality_rank") or "999999").strip() or "999999"),
            -(int((row.get("difficulty_score") or "0").strip() or "0")),
            (row.get("bank_question_id") or ""),
        ),
    )

    for row in sorted_bank:
        qid = (row.get("bank_question_id") or "").strip()
        if not qid:
            continue
        gate = gate_by_id.get(qid, {})
        if (gate.get("passed") or "").strip().lower() != "true":
            continue
        hard_fail = split_codes(gate.get("hard_fail_codes", ""))
        if hard_fail:
            continue
        warnings = split_codes(gate.get("warning_codes", ""))
        if warning_heavy(warnings, args.warning_heavy_count_threshold, critical_codes):
            continue
        noncritical_count = len([code for code in warnings if code not in critical_codes])
        if noncritical_count > args.max_noncritical_warnings:
            continue

        stem_norm = (row.get("stem_normalized") or "").strip().lower()
        if stem_norm and stem_norm in seen_stems:
            continue

        section = (row.get("section_number") or "").strip() or "unknown"
        qtype = (row.get("question_type") or "").strip() or "unknown"
        if section_counts[section] >= max(0, args.max_per_section):
            continue
        if type_counts[qtype] >= max(0, args.max_per_type):
            continue

        enriched = dict(row)
        enriched["content_warning_codes"] = "|".join(warnings)
        enriched["content_hard_fail_codes"] = ""
        enriched["content_passed"] = "true"
        eligible.append(enriched)
        if stem_norm:
            seen_stems.add(stem_norm)
        section_counts[section] += 1
        type_counts[qtype] += 1

    out_csv = root / args.out_csv
    out_md = root / args.out_md
    fieldnames = list(eligible[0].keys()) if eligible else list(bank_rows[0].keys()) + [
        "content_warning_codes",
        "content_hard_fail_codes",
        "content_passed",
    ]
    write_csv(out_csv, fieldnames, eligible)

    lines = [
        "# Exemplar Pack",
        "",
        f"- generated_utc: {utc_now_iso()}",
        f"- source_bank_rows: {len(bank_rows)}",
        f"- source_gate_rows: {len(gate_rows)}",
        f"- exemplar_rows: {len(eligible)}",
        "",
        "Admission policy:",
        "- content-pass only",
        "- no hard-fail codes",
        "- warning-light only",
        "- non-duplicate by normalized stem",
        "- type-balanced and section-balanced via caps",
        "",
        "## Section counts",
        "",
    ]
    for section in sorted(section_counts):
        lines.append(f"- Section {section}: {section_counts[section]}")

    lines.extend(["", "## Type counts", ""])
    for qtype in sorted(type_counts):
        lines.append(f"- {qtype}: {type_counts[qtype]}")
    lines.append("")

    out_md.parent.mkdir(parents=True, exist_ok=True)
    out_md.write_text("\n".join(lines), encoding="utf-8")

    print(f"WROTE_EXEMPLAR_PACK_CSV {out_csv.as_posix()} rows={len(eligible)}")
    print(f"WROTE_EXEMPLAR_PACK_MD {out_md.as_posix()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
