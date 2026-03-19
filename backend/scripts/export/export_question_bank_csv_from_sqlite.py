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

from pipeline.replay_hash import build_hash_rows, compare_hash_maps, index_hash_rows
from pipeline.runtime_contract import SECRET_ENV_VAR, load_policy, require_acceptance_context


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


def main() -> int:
    parser = argparse.ArgumentParser(description="Export canonical question bank CSV from SQLite questions table")
    parser.add_argument("--workspace-root", default=".")
    parser.add_argument("--in-db", default="backend/question_bank.db")
    parser.add_argument(
        "--out-csv",
        default="",
        help="Output CSV path relative to workspace root (default writes timestamped file under backend/export/)",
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
    parser.add_argument("--policy-yaml", default="backend/config/pipeline_policy.yaml")
    parser.add_argument("--acceptance-mode", action="store_true")
    parser.add_argument("--run-context", default="")
    parser.add_argument(
        "--baseline-replay-hash-csv",
        default="backend/reports/governance/replay_invariants/post_curation_replay_hashes.csv",
    )
    parser.add_argument(
        "--out-replay-hash-csv",
        default="backend/reports/governance/replay_invariants/post_export_replay_hashes.csv",
    )
    parser.add_argument(
        "--out-replay-mismatch-csv",
        default="backend/reports/governance/replay_invariants/replay_hash_mismatches.csv",
    )
    args = parser.parse_args()

    root = Path(args.workspace_root).resolve()
    in_db = root / args.in_db
    default_name = f"{utc_stamp()}_question_bank_export.csv"
    out_csv = root / args.out_csv if args.out_csv.strip() else root / "backend" / "export" / default_name
    question_gate_path = root / args.question_gate_csv
    policy_path = root / args.policy_yaml
    baseline_replay_hash_path = root / args.baseline_replay_hash_csv
    out_replay_hash_path = root / args.out_replay_hash_csv
    out_replay_mismatch_path = root / args.out_replay_mismatch_csv
    critical_warning_codes = parse_code_list(args.critical_warning_codes, DEFAULT_CRITICAL_WARNING_CODES)
    context, _ = require_acceptance_context(
        acceptance_mode=bool(args.acceptance_mode),
        run_context_path=(root / args.run_context) if args.run_context.strip() else None,
        script_name="export_question_bank_csv_from_sqlite.py",
        secret=(None if not args.acceptance_mode else os.environ.get(SECRET_ENV_VAR)),
        required_completed_stages=["curation_completed"] if args.acceptance_mode else None,
    )
    policy = load_policy(policy_path)
    replay_include_fields = [
        str(item).strip()
        for item in policy.get("replay_invariants", {}).get("include_fields", [])
        if str(item).strip()
    ]

    if not in_db.exists():
        print(f"ERROR missing database: {in_db.as_posix()}")
        return 2

    with sqlite3.connect(in_db) as conn:
        conn.row_factory = sqlite3.Row
        cursor = conn.execute(
            """
            SELECT
              bank_question_id,
              batch_id,
              question_id,
              rationale_text,
              rationale_links,
              question_type,
              selection_instruction,
              correct_answers,
              COALESCE(correct_count, '') AS correct_count,
              subsection_refs,
              primary_subsection_ref,
              section_number,
              subsection_titles,
              source_question_file,
              source_key_file,
              stem_text,
              stem_normalized,
              COALESCE(main_options_json, '') AS main_options_json,
              COALESCE(matching_items_json, '') AS matching_items_json,
              COALESCE(matching_targets_json, '') AS matching_targets_json,
              COALESCE(hotspot_placeholders_json, '') AS hotspot_placeholders_json,
              COALESCE(quality_score, '') AS quality_score,
              COALESCE(quality_rank, '') AS quality_rank,
              rank_strategy
            FROM questions
            ORDER BY
              CASE WHEN quality_rank IS NULL THEN 999999 ELSE quality_rank END,
              bank_question_id
            """
        )
        rows = [{key: ("" if row[key] is None else str(row[key])) for key in row.keys()} for row in cursor.fetchall()]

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
        rows = filtered_rows

        baseline_hash_rows = (
            read_csv(baseline_replay_hash_path)
            if baseline_replay_hash_path.exists()
            else read_csv_from_report_store(conn, root, baseline_replay_hash_path)
        )
        baseline_map = index_hash_rows(baseline_hash_rows)
        candidate_hash_rows = build_hash_rows(rows, include_fields=replay_include_fields)
        run_id = str((context or {}).get("run_id", "")).strip()
        contract_version = str((context or {}).get("contract_version", "")).strip()
        threshold_set = str((context or {}).get("threshold_set", "")).strip()
        if run_id or contract_version or threshold_set:
            for row in candidate_hash_rows:
                row["run_id"] = run_id
                row["contract_version"] = contract_version
                row["threshold_set"] = threshold_set
        candidate_map = index_hash_rows(candidate_hash_rows)
        mismatches = compare_hash_maps(baseline_map, candidate_map)
        mismatch_fields = ["bank_question_id", "baseline_hash", "candidate_hash", "reason"]
        replay_fields = [
            "bank_question_id",
            "replay_hash",
            "replay_projection_json",
            "run_id",
            "contract_version",
            "threshold_set",
        ]
        replay_hash_csv = io.StringIO()
        replay_writer = csv.DictWriter(replay_hash_csv, fieldnames=replay_fields)
        replay_writer.writeheader()
        replay_writer.writerows(candidate_hash_rows)
        replay_hash_content = replay_hash_csv.getvalue()

        mismatch_csv = io.StringIO()
        mismatch_writer = csv.DictWriter(mismatch_csv, fieldnames=mismatch_fields)
        mismatch_writer.writeheader()
        mismatch_writer.writerows(mismatches)
        mismatch_content = mismatch_csv.getvalue()

        upsert_report_file_store(conn, root, out_replay_hash_path, replay_hash_content)
        upsert_report_file_store(conn, root, out_replay_mismatch_path, mismatch_content)

        run_replay_hash_path: Path | None = None
        run_mismatch_path: Path | None = None
        if context:
            state_path = Path(str(context.get("state_path", "")).strip())
            run_replay_hash_path = state_path.parent / "post_export_replay_hashes.csv"
            run_mismatch_path = state_path.parent / "replay_hash_mismatches.csv"
            run_replay_hash_path.parent.mkdir(parents=True, exist_ok=True)
            run_replay_hash_path.write_text(replay_hash_content, encoding="utf-8")
            run_mismatch_path.write_text(mismatch_content, encoding="utf-8")

        if args.acceptance_mode and not baseline_hash_rows:
            print(
                "ERROR replay invariant baseline is missing in acceptance mode: "
                f"{baseline_replay_hash_path.as_posix()}"
            )
            return 1
        if mismatches:
            print(f"ERROR replay invariant mismatch count={len(mismatches)}")
            print(f"REPLAY_MISMATCH_REPORT {out_replay_mismatch_path.as_posix()}")
            if run_mismatch_path is not None:
                print(f"RUN_REPLAY_MISMATCH_REPORT {run_mismatch_path.as_posix()}")
            return 1

        conn.execute(
            """
            INSERT INTO report_snapshots(
                snapshot_id, report_type, file_path, generated_utc,
                generator_script, source_db, row_count, filters_applied, notes
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                str(uuid.uuid4()),
                "question_bank_csv_export",
                out_csv.as_posix(),
                utc_now_iso(),
                "export_question_bank_csv_from_sqlite.py",
                in_db.as_posix(),
                len(rows),
                "{}" if not args.require_content_eligibility else '{"content_eligibility":"required"}',
                "Full canonical questions export (content-eligible rows)",
            ),
        )
        conn.commit()

    fieldnames = [
        "bank_question_id",
        "batch_id",
        "question_id",
        "rationale_text",
        "rationale_links",
        "question_type",
        "selection_instruction",
        "correct_answers",
        "correct_count",
        "subsection_refs",
        "primary_subsection_ref",
        "section_number",
        "subsection_titles",
        "source_question_file",
        "source_key_file",
        "stem_text",
        "stem_normalized",
        "quality_score",
        "quality_rank",
        "rank_strategy",
        "content_passed",
        "content_hard_fail_codes",
        "content_warning_codes",
        "content_warning_heavy",
        "content_eligible",
        "main_options_json",
        "matching_items_json",
        "matching_targets_json",
        "hotspot_placeholders_json",
    ]

    csv_buffer = io.StringIO()
    writer = csv.DictWriter(csv_buffer, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)
    csv_content = csv_buffer.getvalue()

    with sqlite3.connect(in_db) as conn:
        upsert_report_file_store(conn, root, out_csv, csv_content)
        conn.commit()

    if args.persist_mode in {"file-only", "both"}:
        out_csv.parent.mkdir(parents=True, exist_ok=True)
        out_csv.write_text(csv_content, encoding="utf-8")
        print(f"WROTE_CSV {out_csv.as_posix()} rows={len(rows)}")

    print(f"DB_STORE_QUESTION_BANK_CSV {out_csv.as_posix()} rows={len(rows)}")
    print(f"DB_STORE_EXPORT_REPLAY_HASH {out_replay_hash_path.as_posix()}")
    print(f"DB_STORE_EXPORT_REPLAY_MISMATCH {out_replay_mismatch_path.as_posix()}")
    print(f"QUESTION_GATE_USED {question_gate_path.as_posix()}")
    print(f"CONTENT_ELIGIBILITY_REQUIRED {'true' if args.require_content_eligibility else 'false'}")
    print(f"ADMIN_OVERRIDE {'true' if args.allow_admin_override else 'false'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
