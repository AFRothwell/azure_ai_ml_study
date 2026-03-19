#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

SCRIPT_ROOT = Path(__file__).resolve().parents[1]
if str(SCRIPT_ROOT) not in sys.path:
    sys.path.append(str(SCRIPT_ROOT))

from pipeline.runtime_contract import SECRET_ENV_VAR, load_policy, require_acceptance_context


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def split_codes(raw: str) -> list[str]:
    return [part.strip() for part in (raw or "").split("|") if part.strip()]


def read_csv(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    with path.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def read_json(path: Path) -> dict:
    if not path.exists():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return {}
    return data if isinstance(data, dict) else {}


def write_csv(path: Path, rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = [
        "generated_utc",
        "run_id",
        "scope",
        "threshold_set",
        "contract_version",
        "decision_status",
        "source",
        "entity_id",
        "issue_code",
        "severity",
        "message",
    ]
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def write_md(path: Path, rows: list[dict[str, str]], run_id: str, decision_status: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        "# Canonical Issue Register",
        "",
        f"- generated_utc: {utc_now_iso()}",
        f"- run_id: {run_id}",
        f"- decision_status: {decision_status}",
        f"- issue_count: {len(rows)}",
        "",
        "| Source | Entity | Code | Severity | Message |",
        "|---|---|---|---|---|",
    ]
    for row in rows:
        lines.append(
            f"| {row['source']} | {row['entity_id'] or '(n/a)'} | {row['issue_code']} | {row['severity']} | {row['message']} |"
        )
    lines.append("")
    path.write_text("\n".join(lines), encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Build canonical issue register from latest run outputs")
    parser.add_argument("--workspace-root", default=".")
    parser.add_argument("--policy-yaml", default="backend/config/pipeline_policy.yaml")
    parser.add_argument("--run-context", required=True)
    parser.add_argument("--question-gate-csv", default="backend/reports/question_answer_quality_gate.csv")
    parser.add_argument("--glossary-gate-csv", default="backend/reports/glossary_quality_gate.csv")
    parser.add_argument("--difficulty-audit-csv", default="backend/reports/question_difficulty_audit.csv")
    parser.add_argument("--content-blocked-csv", default="backend/reports/question_bank_content_blocked.csv")
    parser.add_argument("--rewrite-priority-csv", default="backend/reports/question_bank_rewrite_priority.csv")
    parser.add_argument("--decision-history-csv", default="backend/reports/decision_snapshot_history.csv")
    parser.add_argument("--visibility-preflight-json", default="")
    parser.add_argument("--out-latest-csv", default="backend/reports/governance/issues/latest_issue_register.csv")
    parser.add_argument("--out-latest-md", default="backend/reports/governance/issues/latest_issue_register.md")
    parser.add_argument("--out-runs-dir", default="backend/reports/governance/issues/runs")
    parser.add_argument("--out-latest-pointer", default="backend/reports/governance/issues/LATEST.txt")
    args = parser.parse_args()

    root = Path(args.workspace_root).resolve()
    context, _ = require_acceptance_context(
        acceptance_mode=True,
        run_context_path=root / args.run_context,
        script_name="build_issue_register.py",
        secret=os.environ.get(SECRET_ENV_VAR),
        required_completed_stages=["snapshot_completed"],
    )
    policy = load_policy(root / args.policy_yaml)
    run_id = str(context.get("run_id", "")).strip()
    scope = str(context.get("scope", policy.get("contract", {}).get("scope", "backend_acceptance"))).strip()
    threshold_set = str(
        context.get("threshold_set", policy.get("contract", {}).get("threshold_set", "default"))
    ).strip()
    contract_version = str(
        context.get("contract_version", policy.get("contract", {}).get("contract_version", "unknown"))
    ).strip()

    question_gate_rows = read_csv(root / args.question_gate_csv)
    glossary_gate_rows = read_csv(root / args.glossary_gate_csv)
    difficulty_rows = read_csv(root / args.difficulty_audit_csv)
    blocked_rows = read_csv(root / args.content_blocked_csv)
    rewrite_rows = read_csv(root / args.rewrite_priority_csv)
    history_rows = read_csv(root / args.decision_history_csv)
    state_path = Path(str(context.get("state_path", "")).strip())
    visibility_path = (
        root / args.visibility_preflight_json
        if args.visibility_preflight_json.strip()
        else state_path.parent / "preflight_visibility.json"
    )
    visibility = read_json(visibility_path)

    decision_status = "blocked"
    for row in reversed(history_rows):
        if (row.get("run_id") or "").strip() == run_id:
            decision_status = (row.get("decision_status") or "blocked").strip() or "blocked"
            break

    generated_utc = utc_now_iso()
    issues: list[dict[str, str]] = []

    def append_issue(source: str, entity_id: str, code: str, severity: str, message: str) -> None:
        issues.append(
            {
                "generated_utc": generated_utc,
                "run_id": run_id,
                "scope": scope,
                "threshold_set": threshold_set,
                "contract_version": contract_version,
                "decision_status": decision_status,
                "source": source,
                "entity_id": entity_id,
                "issue_code": code,
                "severity": severity,
                "message": message,
            }
        )

    for row in question_gate_rows:
        qid = (row.get("bank_question_id") or "").strip()
        for code in split_codes(row.get("hard_fail_codes", "")):
            append_issue("question_gate", qid, code, "error", "Question hard-fail code")
        for code in split_codes(row.get("warning_codes", "")):
            append_issue("question_gate", qid, code, "warn", "Question warning code")

    for row in glossary_gate_rows:
        term = (row.get("term") or "").strip()
        for code in split_codes(row.get("hard_fail_codes", "")):
            append_issue("glossary_gate", term, code, "error", "Glossary hard-fail code")
        for code in split_codes(row.get("warning_codes", "")):
            append_issue("glossary_gate", term, code, "warn", "Glossary warning code")

    for row in difficulty_rows:
        qid = (row.get("bank_question_id") or "").strip()
        if (row.get("passed") or "").strip().lower() == "true":
            continue
        anti = split_codes(row.get("anti_patterns", ""))
        fail_reasons = split_codes(row.get("fail_reasons", ""))
        if anti:
            for code in anti:
                append_issue("difficulty_audit", qid, code, "error", "Difficulty anti-pattern fail")
        elif fail_reasons:
            for code in fail_reasons:
                append_issue("difficulty_audit", qid, code, "warn", "Difficulty threshold fail reason")
        else:
            append_issue("difficulty_audit", qid, "DIFFICULTY_FAIL", "warn", "Difficulty marked as failed")

    for row in blocked_rows:
        qid = (row.get("bank_question_id") or "").strip()
        routing = (row.get("routing_target") or "").strip().lower()
        severity = "error" if routing == "quarantine" else "warn"
        append_issue(
            "content_blocked",
            qid,
            "CONTENT_ELIGIBILITY_BLOCKED",
            severity,
            f"Blocked from promotion; routing_target={routing or 'unknown'}",
        )

    for row in rewrite_rows:
        qid = (row.get("bank_question_id") or "").strip()
        priority = (row.get("rewrite_priority") or "").strip().lower()
        if priority == "high":
            append_issue("rewrite_priority", qid, "REWRITE_PRIORITY_HIGH", "warn", "High rewrite priority row")

    violations = visibility.get("violations", [])
    if isinstance(violations, list):
        for item in violations:
            append_issue(
                "visibility_preflight",
                "",
                "RESTRICTED_ARTIFACT_LEAK",
                "error",
                f"Restricted artifact leaked: {str(item)}",
            )

    issues.sort(key=lambda row: (row["severity"] != "error", row["source"], row["entity_id"], row["issue_code"]))

    latest_csv = root / args.out_latest_csv
    latest_md = root / args.out_latest_md
    runs_dir = root / args.out_runs_dir
    pointer_path = root / args.out_latest_pointer
    run_csv = runs_dir / f"{run_id}_issue_register.csv"
    run_md = runs_dir / f"{run_id}_issue_register.md"

    write_csv(latest_csv, issues)
    write_md(latest_md, issues, run_id=run_id, decision_status=decision_status)
    write_csv(run_csv, issues)
    write_md(run_md, issues, run_id=run_id, decision_status=decision_status)
    pointer_path.parent.mkdir(parents=True, exist_ok=True)
    pointer_path.write_text(
        "\n".join(
            [
                f"run_id={run_id}",
                f"latest_csv={latest_csv.as_posix()}",
                f"latest_md={latest_md.as_posix()}",
                f"run_csv={run_csv.as_posix()}",
                f"run_md={run_md.as_posix()}",
            ]
        ),
        encoding="utf-8",
    )

    print(f"WROTE_ISSUE_REGISTER_LATEST_CSV {latest_csv.as_posix()} rows={len(issues)}")
    print(f"WROTE_ISSUE_REGISTER_LATEST_MD {latest_md.as_posix()}")
    print(f"WROTE_ISSUE_REGISTER_RUN_CSV {run_csv.as_posix()}")
    print(f"WROTE_ISSUE_REGISTER_RUN_MD {run_md.as_posix()}")
    print(f"WROTE_ISSUE_REGISTER_POINTER {pointer_path.as_posix()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

