from __future__ import annotations

import csv
import subprocess
import sys
import tempfile
import textwrap
import unittest
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = REPO_ROOT / "backend" / "scripts" / "pipeline" / "check_acceptance_streak.py"


def _write_policy(path: Path, clean_target: int = 3) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        textwrap.dedent(
            f"""
            contract:
              contract_version: test.v1
              scope: backend_acceptance
              threshold_set: default
            clean_cycle:
              clean_streak_target: {clean_target}
            """
        ).strip()
        + "\n",
        encoding="utf-8",
    )


class AcceptanceStreakTests(unittest.TestCase):
    def test_acceptance_streak_passes_when_window_is_clean(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _write_policy(root / "backend" / "config" / "pipeline_policy.yaml", clean_target=3)
            history = root / "backend" / "reports" / "decision_snapshot_history.csv"
            history.parent.mkdir(parents=True, exist_ok=True)
            with history.open("w", encoding="utf-8", newline="") as f:
                writer = csv.DictWriter(
                    f,
                    fieldnames=[
                        "run_id",
                        "decision_status",
                        "clean_cycle",
                        "run_mode",
                        "orchestrator_enforced",
                        "accepted_count_floor_met",
                        "accepted_coverage_floor_met",
                    ],
                )
                writer.writeheader()
                for idx in range(1, 4):
                    writer.writerow(
                        {
                            "run_id": f"run-{idx}",
                            "decision_status": "eligible",
                            "clean_cycle": "true",
                            "run_mode": "orchestrated",
                            "orchestrator_enforced": "true",
                            "accepted_count_floor_met": "true",
                            "accepted_coverage_floor_met": "true",
                        }
                    )

            result = subprocess.run(
                [sys.executable, str(SCRIPT), "--workspace-root", str(root)],
                cwd=str(REPO_ROOT),
                capture_output=True,
                text=True,
            )
            self.assertEqual(0, result.returncode, msg=result.stdout + "\n" + result.stderr)
            self.assertIn("ACCEPTANCE_STREAK_PASS", result.stdout)

    def test_acceptance_streak_fails_when_one_row_is_not_orchestrated(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _write_policy(root / "backend" / "config" / "pipeline_policy.yaml", clean_target=3)
            history = root / "backend" / "reports" / "decision_snapshot_history.csv"
            history.parent.mkdir(parents=True, exist_ok=True)
            with history.open("w", encoding="utf-8", newline="") as f:
                writer = csv.DictWriter(
                    f,
                    fieldnames=[
                        "run_id",
                        "decision_status",
                        "clean_cycle",
                        "run_mode",
                        "orchestrator_enforced",
                        "accepted_count_floor_met",
                        "accepted_coverage_floor_met",
                    ],
                )
                writer.writeheader()
                writer.writerow(
                    {
                        "run_id": "run-1",
                        "decision_status": "eligible",
                        "clean_cycle": "true",
                        "run_mode": "orchestrated",
                        "orchestrator_enforced": "true",
                        "accepted_count_floor_met": "true",
                        "accepted_coverage_floor_met": "true",
                    }
                )
                writer.writerow(
                    {
                        "run_id": "run-2",
                        "decision_status": "eligible",
                        "clean_cycle": "true",
                        "run_mode": "manual",
                        "orchestrator_enforced": "true",
                        "accepted_count_floor_met": "true",
                        "accepted_coverage_floor_met": "true",
                    }
                )
                writer.writerow(
                    {
                        "run_id": "run-3",
                        "decision_status": "eligible",
                        "clean_cycle": "true",
                        "run_mode": "orchestrated",
                        "orchestrator_enforced": "true",
                        "accepted_count_floor_met": "true",
                        "accepted_coverage_floor_met": "true",
                    }
                )

            result = subprocess.run(
                [sys.executable, str(SCRIPT), "--workspace-root", str(root)],
                cwd=str(REPO_ROOT),
                capture_output=True,
                text=True,
            )
            self.assertNotEqual(0, result.returncode)
            self.assertIn("ACCEPTANCE_STREAK_FAIL", result.stdout)
            self.assertIn("run_mode", result.stdout)


if __name__ == "__main__":
    unittest.main()

