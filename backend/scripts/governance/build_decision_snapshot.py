#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import io
import os
import sqlite3
import sys
from datetime import datetime, timezone
from pathlib import Path

SCRIPT_ROOT = Path(__file__).resolve().parents[1]
if str(SCRIPT_ROOT) not in sys.path:
    sys.path.append(str(SCRIPT_ROOT))

from pipeline.runtime_contract import (
    SECRET_ENV_VAR,
    get_contract_metadata,
    load_policy,
    require_acceptance_context,
)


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


def split_codes(raw: str) -> list[str]:
    return [part.strip() for part in (raw or "").split("|") if part.strip()]


def parse_code_list(raw: str, fallback: list[str]) -> set[str]:
    if not raw.strip():
        return set(fallback)
    return {part.strip() for part in raw.split(",") if part.strip()}


def read_csv(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    with path.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def read_csv_from_report_store(db_path: Path, workspace_root: Path, file_path: Path) -> list[dict[str, str]]:
    if not db_path.exists():
        return []
    rel_path = file_path.relative_to(workspace_root).as_posix()
    with sqlite3.connect(db_path) as conn:
        try:
            row = conn.execute(
                "SELECT content FROM report_file_store WHERE file_path = ?",
                (rel_path,),
            ).fetchone()
        except sqlite3.OperationalError:
            return []
    if not row or not row[0]:
        return []
    return list(csv.DictReader(io.StringIO(str(row[0]))))


def write_csv_row(path: Path, fieldnames: list[str], row: dict[str, str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    exists = path.exists()
    with path.open("a", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        if not exists:
            writer.writeheader()
        writer.writerow(row)


def warning_heavy(codes: list[str], threshold: int, critical: set[str]) -> bool:
    if any(code in critical for code in codes):
        return True
    return len(codes) >= threshold


def parse_bool(value: str | None) -> bool:
    return (value or "").strip().lower() in {"1", "true", "yes", "y"}


def reconstruct_accepted_from_db(
    *,
    db_path: Path,
    gate_by_id: dict[str, dict[str, str]],
    warning_threshold: int,
    critical_codes: set[str],
) -> list[dict[str, str]]:
    if not db_path.exists():
        return []
    with sqlite3.connect(db_path) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute(
            """
            SELECT bank_question_id, section_number, question_type
            FROM questions
            WHERE COALESCE(is_archived, 0) = 0
            """
        ).fetchall()
    accepted: list[dict[str, str]] = []
    for row in rows:
        qid = (row["bank_question_id"] or "").strip()
        if not qid:
            continue
        gate = gate_by_id.get(qid, {})
        if not gate:
            continue
        hard = split_codes(gate.get("hard_fail_codes", ""))
        warn = split_codes(gate.get("warning_codes", ""))
        if not parse_bool(gate.get("passed")):
            continue
        if hard:
            continue
        if warning_heavy(warn, warning_threshold, critical_codes):
            continue
        accepted.append(
            {
                "bank_question_id": qid,
                "section_number": str(row["section_number"] or "").strip(),
                "question_type": str(row["question_type"] or "").strip(),
            }
        )
    return accepted


def resolve_accepted_rows(
    *,
    root: Path,
    accepted_csv_path: Path,
    db_path: Path,
    gate_by_id: dict[str, dict[str, str]],
    warning_threshold: int,
    critical_codes: set[str],
) -> tuple[str, list[dict[str, str]]]:
    file_rows = read_csv(accepted_csv_path)
    if file_rows:
        return "file", file_rows

    db_rows = read_csv_from_report_store(db_path, root, accepted_csv_path)
    if db_rows:
        return "db_report_store", db_rows

    reconstructed = reconstruct_accepted_from_db(
        db_path=db_path,
        gate_by_id=gate_by_id,
        warning_threshold=warning_threshold,
        critical_codes=critical_codes,
    )
    if reconstructed:
        return "db_reconstructed", reconstructed
    return "none", []


def main() -> int:
    parser = argparse.ArgumentParser(description="Build cycle decision snapshot and clean-cycle streak tracking")
    parser.add_argument("--workspace-root", default=".")
    parser.add_argument("--policy-yaml", default="backend/config/pipeline_policy.yaml")
    parser.add_argument("--bank-db", default="backend/question_bank.db")
    parser.add_argument("--question-gate-csv", default="backend/reports/question_answer_quality_gate.csv")
    parser.add_argument("--accepted-csv", default="backend/question_bank.csv")
    parser.add_argument("--out-md", default="backend/reports/decision_snapshot.md")
    parser.add_argument("--history-csv", default="backend/reports/decision_snapshot_history.csv")
    parser.add_argument("--blind-preflight-passed", action="store_true")
    parser.add_argument("--restricted-leakage-count", type=int, default=0)
    parser.add_argument("--content-eligibility-enforced", action="store_true")
    parser.add_argument("--manual-override", action="store_true")
    parser.add_argument("--acceptance-mode", action="store_true")
    parser.add_argument("--run-context", default="")
    args = parser.parse_args()

    root = Path(args.workspace_root).resolve()
    policy_path = root / args.policy_yaml
    db_path = root / args.bank_db
    question_gate_path = root / args.question_gate_csv
    accepted_path = root / args.accepted_csv
    out_md = root / args.out_md
    history_path = root / args.history_csv

    context, _ = require_acceptance_context(
        acceptance_mode=bool(args.acceptance_mode),
        run_context_path=(root / args.run_context) if args.run_context.strip() else None,
        script_name="build_decision_snapshot.py",
        secret=(None if not args.acceptance_mode else os.environ.get(SECRET_ENV_VAR)),
        required_completed_stages=["export_completed"] if args.acceptance_mode else None,
    )

    policy = load_policy(policy_path)
    clean_cfg = policy.get("clean_cycle", {})
    warning_threshold = int(clean_cfg.get("warning_heavy_count_threshold", 2))
    warning_cap_percent = float(clean_cfg.get("warning_heavy_cap_percent", 1.0))
    min_count = int(clean_cfg.get("accepted_min_count", 10))
    min_type_cov = int(clean_cfg.get("accepted_min_type_coverage", 3))
    min_section_cov = int(clean_cfg.get("accepted_min_section_coverage", 3))
    clean_streak_target = int(clean_cfg.get("clean_streak_target", 3))
    critical_codes = parse_code_list(
        ",".join(clean_cfg.get("critical_warning_codes", DEFAULT_CRITICAL_WARNING_CODES)),
        DEFAULT_CRITICAL_WARNING_CODES,
    )

    question_rows = read_csv(question_gate_path)
    if not question_rows:
        question_rows = read_csv_from_report_store(db_path, root, question_gate_path)
    gate_by_id = {
        (row.get("bank_question_id") or "").strip(): row
        for row in question_rows
        if (row.get("bank_question_id") or "").strip()
    }

    accepted_source_used, accepted_rows = resolve_accepted_rows(
        root=root,
        accepted_csv_path=accepted_path,
        db_path=db_path,
        gate_by_id=gate_by_id,
        warning_threshold=max(1, warning_threshold),
        critical_codes=critical_codes,
    )
    accepted_source_warning = accepted_source_used in {"db_report_store", "db_reconstructed"}

    accepted_ids = {
        (row.get("bank_question_id") or "").strip()
        for row in accepted_rows
        if (row.get("bank_question_id") or "").strip()
    }
    accepted_sections = {
        (row.get("section_number") or "").strip()
        for row in accepted_rows
        if (row.get("section_number") or "").strip()
    }
    accepted_types = {
        (row.get("question_type") or "").strip()
        for row in accepted_rows
        if (row.get("question_type") or "").strip()
    }

    accepted_hard_fail = 0
    accepted_warning_heavy = 0
    for qid in accepted_ids:
        gate = gate_by_id.get(qid, {})
        hard = split_codes(gate.get("hard_fail_codes", ""))
        warn = split_codes(gate.get("warning_codes", ""))
        if hard:
            accepted_hard_fail += 1
        if warning_heavy(warn, max(1, warning_threshold), critical_codes):
            accepted_warning_heavy += 1

    accepted_count = len(accepted_ids)
    type_coverage = len(accepted_types)
    section_coverage = len(accepted_sections)
    warning_heavy_rate = (100.0 * accepted_warning_heavy / accepted_count) if accepted_count else 0.0

    count_floor_met = accepted_count >= min_count
    coverage_floor_met = type_coverage >= min_type_cov and section_coverage >= min_section_cov

    contract_meta = get_contract_metadata(policy)
    run_id = str((context or {}).get("run_id") or f"manual-{utc_now_iso()}")
    run_mode = str((context or {}).get("run_mode") or contract_meta["run_mode"])
    orchestrator_enforced = bool(
        (context or {}).get("orchestrator_enforced", contract_meta["orchestrator_enforced"] == "true")
    )
    scope = str((context or {}).get("scope") or contract_meta["scope"])
    threshold_set = str((context or {}).get("threshold_set") or contract_meta["threshold_set"])
    contract_version = str((context or {}).get("contract_version") or contract_meta["contract_version"])

    source_missing = accepted_source_used == "none"
    orchestrated_ok = run_mode == "orchestrated" and orchestrator_enforced
    clean_cycle = (
        args.blind_preflight_passed
        and args.restricted_leakage_count == 0
        and args.content_eligibility_enforced
        and accepted_hard_fail == 0
        and warning_heavy_rate <= warning_cap_percent
        and not args.manual_override
        and not source_missing
        and count_floor_met
        and coverage_floor_met
        and orchestrated_ok
    )
    decision_status = "eligible" if clean_cycle else "blocked"

    history_rows = read_csv(history_path)
    streak = 0
    for old in reversed(history_rows):
        if parse_bool(old.get("clean_cycle")):
            streak += 1
        else:
            break
    streak = (streak + 1) if clean_cycle else 0

    run_utc = utc_now_iso()
    row = {
        "run_utc": run_utc,
        "run_id": run_id,
        "scope": scope,
        "threshold_set": threshold_set,
        "contract_version": contract_version,
        "run_mode": run_mode,
        "orchestrator_enforced": "true" if orchestrator_enforced else "false",
        "accepted_source_used": accepted_source_used,
        "accepted_source_warning": "true" if accepted_source_warning else "false",
        "decision_status": decision_status,
        "clean_cycle": "true" if clean_cycle else "false",
        "clean_cycle_streak": str(streak),
        "accepted_count": str(accepted_count),
        "accepted_type_coverage": str(type_coverage),
        "accepted_section_coverage": str(section_coverage),
        "accepted_min_count": str(min_count),
        "accepted_min_type_coverage": str(min_type_cov),
        "accepted_min_section_coverage": str(min_section_cov),
        "accepted_count_floor_met": "true" if count_floor_met else "false",
        "accepted_coverage_floor_met": "true" if coverage_floor_met else "false",
        "accepted_hard_fail_count": str(accepted_hard_fail),
        "accepted_warning_heavy_count": str(accepted_warning_heavy),
        "accepted_warning_heavy_rate_percent": f"{warning_heavy_rate:.3f}",
        "blind_preflight_passed": "true" if args.blind_preflight_passed else "false",
        "restricted_leakage_count": str(args.restricted_leakage_count),
        "content_eligibility_enforced": "true" if args.content_eligibility_enforced else "false",
        "manual_override": "true" if args.manual_override else "false",
        "warning_heavy_cap_percent": f"{warning_cap_percent:.3f}",
        "clean_streak_target": str(clean_streak_target),
    }
    fields = list(row.keys())
    write_csv_row(history_path, fields, row)

    lines = [
        "# Decision Snapshot",
        "",
        f"- generated_utc: {run_utc}",
        f"- run_id: {run_id}",
        f"- scope: {scope}",
        f"- threshold_set: {threshold_set}",
        f"- contract_version: {contract_version}",
        f"- run_mode: {run_mode}",
        f"- orchestrator_enforced: {'true' if orchestrator_enforced else 'false'}",
        f"- accepted_source_used: {accepted_source_used}",
        f"- accepted_source_warning: {'true' if accepted_source_warning else 'false'}",
        f"- decision_status: {decision_status}",
        f"- clean_cycle: {'true' if clean_cycle else 'false'}",
        f"- clean_cycle_streak: {streak}",
        f"- clean_streak_target: {clean_streak_target}",
        "",
        "## Gate checks",
        "",
        f"- blind_preflight_passed: {'true' if args.blind_preflight_passed else 'false'}",
        f"- restricted_leakage_count: {args.restricted_leakage_count}",
        f"- content_eligibility_enforced: {'true' if args.content_eligibility_enforced else 'false'}",
        f"- accepted_count: {accepted_count}",
        f"- accepted_type_coverage: {type_coverage}",
        f"- accepted_section_coverage: {section_coverage}",
        f"- accepted_hard_fail_count: {accepted_hard_fail}",
        f"- accepted_warning_heavy_count: {accepted_warning_heavy}",
        f"- accepted_warning_heavy_rate_percent: {warning_heavy_rate:.3f}",
        f"- warning_heavy_cap_percent: {warning_cap_percent:.3f}",
        f"- manual_override: {'true' if args.manual_override else 'false'}",
        "",
        "## Meaningful Pool Floors",
        "",
        f"- accepted_min_count: {min_count}",
        f"- accepted_min_type_coverage: {min_type_cov}",
        f"- accepted_min_section_coverage: {min_section_cov}",
        f"- accepted_count_floor_met: {'true' if count_floor_met else 'false'}",
        f"- accepted_coverage_floor_met: {'true' if coverage_floor_met else 'false'}",
        "",
    ]
    if source_missing:
        lines.extend(
            [
                "## Source Warning",
                "",
                "- accepted source provenance failed (file, db_report_store, db_reconstructed)",
                "- decision_status forced to blocked",
                "",
            ]
        )
    out_md.parent.mkdir(parents=True, exist_ok=True)
    out_md.write_text("\n".join(lines), encoding="utf-8")

    print(f"WROTE_DECISION_SNAPSHOT {out_md.as_posix()}")
    print(f"UPDATED_DECISION_HISTORY {history_path.as_posix()}")
    print(f"DECISION_STATUS {decision_status}")
    print(f"CLEAN_CYCLE_STREAK {streak}/{clean_streak_target}")
    print(f"ACCEPTED_SOURCE_USED {accepted_source_used}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
