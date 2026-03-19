#!/usr/bin/env python3
from __future__ import annotations

import hashlib
import hmac
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

try:
    import yaml  # type: ignore
except Exception:  # pragma: no cover
    yaml = None


SECRET_ENV_VAR = "PIPELINE_CONTEXT_SECRET"
ORCHESTRATOR_ENTRYPOINT = "backend/scripts/pipeline/run_orchestrated_cycle.py"


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def canonical_json(payload: dict[str, Any]) -> str:
    return json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def load_policy(policy_path: Path) -> dict[str, Any]:
    if yaml is None:
        raise SystemExit("ERROR PyYAML is required. Install with: pip install pyyaml")
    if not policy_path.exists():
        raise SystemExit(f"ERROR missing pipeline policy: {policy_path.as_posix()}")
    with policy_path.open("r", encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


def compute_file_sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        while True:
            chunk = f.read(1024 * 1024)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()


def get_contract_metadata(policy: dict[str, Any]) -> dict[str, str]:
    contract = policy.get("contract", {})
    orchestration = policy.get("orchestration", {})
    return {
        "contract_version": str(contract.get("contract_version", "unknown")).strip() or "unknown",
        "scope": str(contract.get("scope", "backend_acceptance")).strip() or "backend_acceptance",
        "threshold_set": str(contract.get("threshold_set", "default")).strip() or "default",
        "run_mode": str(orchestration.get("run_mode", "orchestrated")).strip() or "orchestrated",
        "orchestrator_enforced": "true"
        if bool(orchestration.get("orchestrator_enforced", True))
        else "false",
    }


def get_required_stage_order(policy: dict[str, Any]) -> list[str]:
    stages = policy.get("orchestration", {}).get("required_stage_order", [])
    if isinstance(stages, list):
        return [str(item).strip() for item in stages if str(item).strip()]
    return []


def _signature_payload(context: dict[str, Any]) -> dict[str, Any]:
    payload = dict(context)
    payload.pop("signature", None)
    return payload


def sign_context(context: dict[str, Any], secret: str) -> str:
    payload = _signature_payload(context)
    raw = canonical_json(payload).encode("utf-8")
    return hmac.new(secret.encode("utf-8"), raw, hashlib.sha256).hexdigest()


def build_signed_context(
    *,
    run_id: str,
    policy_path: Path,
    policy: dict[str, Any],
    state_path: Path,
    secret: str,
) -> dict[str, Any]:
    meta = get_contract_metadata(policy)
    context: dict[str, Any] = {
        "run_id": run_id,
        "issued_by": ORCHESTRATOR_ENTRYPOINT,
        "run_mode": meta["run_mode"],
        "orchestrator_enforced": meta["orchestrator_enforced"] == "true",
        "contract_version": meta["contract_version"],
        "scope": meta["scope"],
        "threshold_set": meta["threshold_set"],
        "policy_path": policy_path.as_posix(),
        "policy_sha256": compute_file_sha256(policy_path),
        "issued_utc": utc_now_iso(),
        "state_path": state_path.as_posix(),
    }
    context["signature"] = sign_context(context, secret)
    return context


def write_json(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2), encoding="utf-8")


def read_json(path: Path) -> dict[str, Any]:
    if not path.exists():
        raise SystemExit(f"ERROR missing JSON file: {path.as_posix()}")
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise SystemExit(f"ERROR invalid JSON file: {path.as_posix()} ({exc})")
    if not isinstance(data, dict):
        raise SystemExit(f"ERROR expected JSON object: {path.as_posix()}")
    return data


def initialize_state(state_path: Path, required_stage_order: list[str]) -> dict[str, Any]:
    state = {
        "updated_utc": utc_now_iso(),
        "required_stage_order": required_stage_order,
        "completed_stages": [],
        "stage_status": {},
    }
    write_json(state_path, state)
    return state


def read_state(state_path: Path) -> dict[str, Any]:
    state = read_json(state_path)
    state.setdefault("required_stage_order", [])
    state.setdefault("completed_stages", [])
    state.setdefault("stage_status", {})
    return state


def mark_stage(state_path: Path, stage_name: str, status: str, details: str = "") -> dict[str, Any]:
    state = read_state(state_path)
    state_status = state.setdefault("stage_status", {})
    state_status[stage_name] = {
        "status": status,
        "updated_utc": utc_now_iso(),
        "details": details,
    }
    if status == "completed":
        completed = state.setdefault("completed_stages", [])
        if stage_name not in completed:
            completed.append(stage_name)
    state["updated_utc"] = utc_now_iso()
    write_json(state_path, state)
    return state


def validate_context(context: dict[str, Any], secret: str) -> None:
    required = [
        "run_id",
        "issued_by",
        "run_mode",
        "orchestrator_enforced",
        "contract_version",
        "scope",
        "threshold_set",
        "policy_path",
        "policy_sha256",
        "issued_utc",
        "state_path",
        "signature",
    ]
    missing = [field for field in required if field not in context]
    if missing:
        raise SystemExit("ERROR invalid run context: missing fields: " + ", ".join(sorted(missing)))

    if str(context.get("run_mode", "")).strip().lower() != "orchestrated":
        raise SystemExit("ERROR invalid run context: run_mode must be orchestrated")
    if not bool(context.get("orchestrator_enforced", False)):
        raise SystemExit("ERROR invalid run context: orchestrator_enforced must be true")
    if str(context.get("issued_by", "")).strip() != ORCHESTRATOR_ENTRYPOINT:
        raise SystemExit(
            "ERROR invalid run context: issued_by must be "
            f"{ORCHESTRATOR_ENTRYPOINT}"
        )

    expected = sign_context(context, secret)
    provided = str(context.get("signature", "")).strip()
    if not provided or not hmac.compare_digest(expected, provided):
        raise SystemExit("ERROR invalid run context signature")

    policy_path = Path(str(context.get("policy_path", "")).strip())
    if not policy_path.exists():
        raise SystemExit(
            f"ERROR invalid run context: policy file not found: {policy_path.as_posix()}"
        )
    actual_policy_sha = compute_file_sha256(policy_path)
    expected_policy_sha = str(context.get("policy_sha256", "")).strip()
    if actual_policy_sha != expected_policy_sha:
        raise SystemExit(
            "ERROR pipeline policy hash mismatch for this run context "
            f"(expected={expected_policy_sha}, actual={actual_policy_sha})"
        )


def require_acceptance_context(
    *,
    acceptance_mode: bool,
    run_context_path: Path | None,
    script_name: str,
    secret: str | None,
    required_completed_stages: list[str] | None = None,
) -> tuple[dict[str, Any], dict[str, Any]] | tuple[None, None]:
    if not acceptance_mode:
        return None, None
    if run_context_path is None:
        raise SystemExit(f"ERROR {script_name}: acceptance mode requires --run-context")
    if not run_context_path.exists():
        raise SystemExit(f"ERROR {script_name}: run context not found: {run_context_path.as_posix()}")
    if not secret:
        raise SystemExit(
            f"ERROR {script_name}: acceptance mode requires {SECRET_ENV_VAR} environment variable"
        )

    context = read_json(run_context_path)
    validate_context(context, secret=secret)

    state_path = Path(str(context.get("state_path", "")).strip())
    if not state_path.exists():
        raise SystemExit(f"ERROR {script_name}: run state file not found: {state_path.as_posix()}")
    state = read_state(state_path)
    completed = {str(item).strip() for item in state.get("completed_stages", []) if str(item).strip()}

    required = required_completed_stages or []
    missing = [stage for stage in required if stage not in completed]
    if missing:
        raise SystemExit(
            f"ERROR {script_name}: missing required prior stages: {', '.join(missing)}"
        )

    return context, state
