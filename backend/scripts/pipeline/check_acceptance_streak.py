#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
from pathlib import Path

from runtime_contract import load_policy


def parse_bool(value: str | None) -> bool:
    return (value or "").strip().lower() in {"1", "true", "yes", "y"}


def read_csv(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    with path.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def main() -> int:
    parser = argparse.ArgumentParser(description="Check 3-cycle orchestrated clean streak acceptance criteria")
    parser.add_argument("--workspace-root", default=".")
    parser.add_argument("--policy-yaml", default="backend/config/pipeline_policy.yaml")
    parser.add_argument("--history-csv", default="backend/reports/decision_snapshot_history.csv")
    args = parser.parse_args()

    root = Path(args.workspace_root).resolve()
    policy = load_policy(root / args.policy_yaml)
    target = int(policy.get("clean_cycle", {}).get("clean_streak_target", 3))
    history_rows = read_csv(root / args.history_csv)
    if len(history_rows) < target:
        print(f"ACCEPTANCE_STREAK_FAIL reason=insufficient_rows have={len(history_rows)} need={target}")
        return 1

    window = history_rows[-target:]
    for index, row in enumerate(window, start=1):
        checks = [
            (row.get("decision_status", "").strip().lower() == "eligible", "decision_status"),
            (parse_bool(row.get("clean_cycle")), "clean_cycle"),
            (row.get("run_mode", "").strip().lower() == "orchestrated", "run_mode"),
            (parse_bool(row.get("orchestrator_enforced")), "orchestrator_enforced"),
            (parse_bool(row.get("accepted_count_floor_met")), "accepted_count_floor_met"),
            (parse_bool(row.get("accepted_coverage_floor_met")), "accepted_coverage_floor_met"),
        ]
        failed = [name for ok, name in checks if not ok]
        if failed:
            print(
                "ACCEPTANCE_STREAK_FAIL "
                f"row_offset={index} run_id={row.get('run_id','')} failed_checks={','.join(failed)}"
            )
            return 1

    print(f"ACCEPTANCE_STREAK_PASS target={target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

