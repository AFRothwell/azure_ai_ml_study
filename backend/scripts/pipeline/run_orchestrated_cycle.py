#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import os
import secrets
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

from runtime_contract import (
    SECRET_ENV_VAR,
    build_signed_context,
    get_required_stage_order,
    initialize_state,
    load_policy,
    mark_stage,
    read_json,
    write_json,
)


def utc_stamp() -> str:
    return datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")


def run_cmd(cmd: list[str], *, env: dict[str, str], cwd: Path) -> None:
    result = subprocess.run(cmd, cwd=cwd, env=env, capture_output=True, text=True)
    if result.returncode != 0:
        if result.stdout.strip():
            print(result.stdout.strip())
        if result.stderr.strip():
            print(result.stderr.strip())
        raise RuntimeError(f"command failed ({result.returncode}): {' '.join(cmd)}")
    if result.stdout.strip():
        print(result.stdout.strip())


def main() -> int:
    parser = argparse.ArgumentParser(description="Run hard-contract orchestrated acceptance cycle")
    parser.add_argument("--workspace-root", default=".")
    parser.add_argument("--policy-yaml", default="backend/config/pipeline_policy.yaml")
    parser.add_argument("--questions", required=True)
    parser.add_argument("--key", required=True)
    parser.add_argument("--persist-mode", choices=["db-only", "file-only", "both"], default="both")
    parser.add_argument("--run-id", default="")
    parser.add_argument("--manual-override", action="store_true")
    args = parser.parse_args()

    root = Path(args.workspace_root).resolve()
    policy_path = root / args.policy_yaml
    policy = load_policy(policy_path)
    run_id = args.run_id.strip() or f"orchestrated_{utc_stamp()}"
    run_dir = root / "backend" / "reports" / "pipeline_runs" / run_id
    run_dir.mkdir(parents=True, exist_ok=True)
    state_path = run_dir / "run_state.json"
    context_path = run_dir / "run_context.json"
    manifest_path = run_dir / "run_manifest.json"
    preflight_json = run_dir / "preflight_visibility.json"

    required_stages = get_required_stage_order(policy)
    initialize_state(state_path, required_stages)
    secret = secrets.token_hex(32)
    context = build_signed_context(
        run_id=run_id,
        policy_path=policy_path,
        policy=policy,
        state_path=state_path,
        secret=secret,
    )
    write_json(context_path, context)

    py = sys.executable
    env = dict(**{k: v for k, v in os.environ.items()})
    env[SECRET_ENV_VAR] = secret
    env["PIPELINE_RUN_ID"] = run_id
    env["PIPELINE_CONTRACT_VERSION"] = str(context.get("contract_version", "unknown"))
    env["PIPELINE_THRESHOLD_SET"] = str(context.get("threshold_set", "default"))

    manifest = {
        "run_id": run_id,
        "generated_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "policy_yaml": policy_path.as_posix(),
        "run_context": context_path.as_posix(),
        "state_path": state_path.as_posix(),
        "steps": [],
    }
    write_json(manifest_path, manifest)

    def exec_stage(stage_name: str, commands: list[list[str]]) -> None:
        mark_stage(state_path, stage_name, "in_progress", details="starting")
        stage_record = {"stage": stage_name, "commands": commands, "status": "in_progress"}
        manifest_data = read_json(manifest_path)
        manifest_data.setdefault("steps", []).append(stage_record)
        write_json(manifest_path, manifest_data)
        try:
            for cmd in commands:
                run_cmd(cmd, env=env, cwd=root)
        except Exception as exc:
            mark_stage(state_path, stage_name, "failed", details=str(exc))
            manifest_data = read_json(manifest_path)
            for step in manifest_data.get("steps", []):
                if step.get("stage") == stage_name:
                    step["status"] = "failed"
                    step["error"] = str(exc)
            write_json(manifest_path, manifest_data)
            raise
        mark_stage(state_path, stage_name, "completed", details="ok")
        manifest_data = read_json(manifest_path)
        for step in manifest_data.get("steps", []):
            if step.get("stage") == stage_name:
                step["status"] = "completed"
        write_json(manifest_path, manifest_data)

    try:
        exec_stage(
            "workspace_prepared",
            [
                [py, "backend/scripts/governance/clean_handoff_artifacts.py", "--workspace-root", root.as_posix()],
                [py, "backend/scripts/build/build_generator_workspace.py", "--workspace-root", root.as_posix()],
                [py, "backend/scripts/build/build_evaluator_workspace.py", "--workspace-root", root.as_posix()],
                [
                    py,
                    "backend/scripts/governance/validate_generator_visibility.py",
                    "--workspace-root",
                    root.as_posix(),
                    "--out-json",
                    preflight_json.as_posix(),
                ],
            ],
        )
        exec_stage(
            "shell_validated",
            [
                [
                    py,
                    "backend/scripts/quality/validate_batch.py",
                    "--workspace-root",
                    root.as_posix(),
                    "--questions",
                    args.questions,
                    "--key",
                    args.key,
                    "--stage",
                    "shell",
                    "--acceptance-mode",
                    "--run-context",
                    context_path.as_posix(),
                ]
            ],
        )
        exec_stage(
            "shell_promoted",
            [
                [
                    py,
                    "backend/scripts/governance/promote_shell_batch.py",
                    "--workspace-root",
                    root.as_posix(),
                    "--questions",
                    args.questions,
                    "--key",
                    args.key,
                    "--batch-id",
                    run_id,
                    "--acceptance-mode",
                    "--run-context",
                    context_path.as_posix(),
                ]
            ],
        )
        exec_stage(
            "final_validated",
            [
                [
                    py,
                    "backend/scripts/quality/validate_batch.py",
                    "--workspace-root",
                    root.as_posix(),
                    "--questions",
                    args.questions,
                    "--key",
                    args.key,
                    "--stage",
                    "final",
                    "--acceptance-mode",
                    "--run-context",
                    context_path.as_posix(),
                ]
            ],
        )
        exec_stage(
            "gates_completed",
            [
                [
                    py,
                    "backend/scripts/quality/run_content_quality_gate.py",
                    "--workspace-root",
                    root.as_posix(),
                    "--persist-mode",
                    args.persist_mode,
                    "--acceptance-mode",
                    "--run-context",
                    context_path.as_posix(),
                ],
                [
                    py,
                    "backend/scripts/quality/assess_question_difficulty.py",
                    "--workspace-root",
                    root.as_posix(),
                    "--persist-mode",
                    args.persist_mode,
                    "--acceptance-mode",
                    "--run-context",
                    context_path.as_posix(),
                ],
                [
                    py,
                    "backend/scripts/quality/check_answer_distribution_health.py",
                    "--workspace-root",
                    root.as_posix(),
                    "--acceptance-mode",
                    "--run-context",
                    context_path.as_posix(),
                ],
                [
                    py,
                    "backend/scripts/quality/detect_near_duplicates.py",
                    "--workspace-root",
                    root.as_posix(),
                    "--acceptance-mode",
                    "--run-context",
                    context_path.as_posix(),
                ],
            ],
        )
        exec_stage(
            "curation_completed",
            [
                [
                    py,
                    "backend/scripts/curate_question_bank.py",
                    "--workspace-root",
                    root.as_posix(),
                    "--persist-mode",
                    args.persist_mode,
                    "--acceptance-mode",
                    "--run-context",
                    context_path.as_posix(),
                ]
            ],
        )
        exec_stage(
            "exemplar_completed",
            [
                [
                    py,
                    "backend/scripts/build/build_exemplar_pack.py",
                    "--workspace-root",
                    root.as_posix(),
                    "--acceptance-mode",
                    "--run-context",
                    context_path.as_posix(),
                ]
            ],
        )
        exec_stage(
            "export_completed",
            [
                [
                    py,
                    "backend/scripts/export/export_question_bank_csv_from_sqlite.py",
                    "--workspace-root",
                    root.as_posix(),
                    "--persist-mode",
                    args.persist_mode,
                    "--acceptance-mode",
                    "--run-context",
                    context_path.as_posix(),
                ],
                [
                    py,
                    "backend/scripts/governance/sync_final_candidates.py",
                    "--workspace-root",
                    root.as_posix(),
                    "--acceptance-mode",
                    "--run-context",
                    context_path.as_posix(),
                ],
            ],
        )
        snapshot_cmd = [
            py,
            "backend/scripts/governance/build_decision_snapshot.py",
            "--workspace-root",
            root.as_posix(),
            "--policy-yaml",
            policy_path.as_posix(),
            "--accepted-csv",
            "backend/question_bank.csv",
            "--blind-preflight-passed",
            "--content-eligibility-enforced",
            "--acceptance-mode",
            "--run-context",
            context_path.as_posix(),
        ]
        if args.manual_override:
            snapshot_cmd.append("--manual-override")
        exec_stage("snapshot_completed", [snapshot_cmd])
        exec_stage(
            "issue_register_completed",
            [
                [
                    py,
                    "backend/scripts/governance/build_issue_register.py",
                    "--workspace-root",
                    root.as_posix(),
                    "--policy-yaml",
                    policy_path.as_posix(),
                    "--run-context",
                    context_path.as_posix(),
                ]
            ],
        )
    except Exception as exc:
        print(f"ORCHESTRATION_FAILED run_id={run_id} error={exc}")
        return 1

    print(f"ORCHESTRATION_SUCCEEDED run_id={run_id}")
    print(f"RUN_CONTEXT {context_path.as_posix()}")
    print(f"RUN_STATE {state_path.as_posix()}")
    print(f"RUN_MANIFEST {manifest_path.as_posix()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
