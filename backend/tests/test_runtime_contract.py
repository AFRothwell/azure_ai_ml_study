from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from backend.scripts.pipeline import runtime_contract


class RuntimeContractTests(unittest.TestCase):
    def test_stage_prerequisite_enforced(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            state_path = root / "state.json"
            policy = {
                "contract": {
                    "contract_version": "v1",
                    "scope": "backend_acceptance",
                    "threshold_set": "default",
                },
                "orchestration": {
                    "run_mode": "orchestrated",
                    "orchestrator_enforced": True,
                    "required_stage_order": ["workspace_prepared", "shell_validated"],
                },
            }
            policy_path = root / "policy.yaml"
            policy_path.write_text(
                "contract:\n  contract_version: v1\n  scope: backend_acceptance\n  threshold_set: default\n"
                "orchestration:\n  run_mode: orchestrated\n  orchestrator_enforced: true\n"
                "  required_stage_order:\n    - workspace_prepared\n    - shell_validated\n",
                encoding="utf-8",
            )
            runtime_contract.initialize_state(state_path, ["workspace_prepared", "shell_validated"])
            secret = "abc123"
            context = runtime_contract.build_signed_context(
                run_id="run-1",
                policy_path=policy_path,
                policy=policy,
                state_path=state_path,
                secret=secret,
            )
            context_path = root / "context.json"
            context_path.write_text(json.dumps(context), encoding="utf-8")

            with self.assertRaises(SystemExit):
                runtime_contract.require_acceptance_context(
                    acceptance_mode=True,
                    run_context_path=context_path,
                    script_name="test",
                    secret=secret,
                    required_completed_stages=["workspace_prepared"],
                )

            runtime_contract.mark_stage(state_path, "workspace_prepared", "completed", details="ok")
            ctx, _ = runtime_contract.require_acceptance_context(
                acceptance_mode=True,
                run_context_path=context_path,
                script_name="test",
                secret=secret,
                required_completed_stages=["workspace_prepared"],
            )
            self.assertIsNotNone(ctx)

    def test_signature_tamper_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            policy_path = root / "policy.yaml"
            policy_path.write_text(
                "contract:\n  contract_version: v1\n  scope: backend_acceptance\n  threshold_set: default\n"
                "orchestration:\n  run_mode: orchestrated\n  orchestrator_enforced: true\n"
                "  required_stage_order:\n    - workspace_prepared\n",
                encoding="utf-8",
            )
            policy = runtime_contract.load_policy(policy_path)
            state_path = root / "state.json"
            runtime_contract.initialize_state(state_path, ["workspace_prepared"])
            secret = "secret"
            context = runtime_contract.build_signed_context(
                run_id="run-2",
                policy_path=policy_path,
                policy=policy,
                state_path=state_path,
                secret=secret,
            )
            context["run_mode"] = "manual"
            context_path = root / "context.json"
            context_path.write_text(json.dumps(context), encoding="utf-8")

            with self.assertRaises(SystemExit):
                runtime_contract.require_acceptance_context(
                    acceptance_mode=True,
                    run_context_path=context_path,
                    script_name="test",
                    secret=secret,
                    required_completed_stages=[],
                )


if __name__ == "__main__":
    unittest.main()

