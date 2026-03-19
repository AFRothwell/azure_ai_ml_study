from __future__ import annotations

import csv
import sqlite3
import subprocess
import sys
import tempfile
import textwrap
import unittest
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = REPO_ROOT / "backend" / "scripts" / "quality" / "detect_near_duplicates.py"


def _write_policy(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        textwrap.dedent(
            """
            contract:
              contract_version: test.v1
              scope: backend_acceptance
              threshold_set: default
            orchestration:
              run_mode: orchestrated
              orchestrator_enforced: true
              required_stage_order:
                - final_validated
            duplicates:
              window:
                same_section: true
                same_question_type: true
                same_subsection_optional: false
              normalization:
                lowercase: true
                strip_punctuation: true
                collapse_whitespace: true
              metrics:
                sequence_ratio_threshold: 0.90
                token_jaccard_threshold: 0.72
            """
        ).strip()
        + "\n",
        encoding="utf-8",
    )


def _seed_db(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(path) as conn:
        conn.execute(
            """
            CREATE TABLE questions (
              bank_question_id TEXT PRIMARY KEY,
              section_number TEXT,
              question_type TEXT,
              primary_subsection_ref TEXT,
              stem_text TEXT,
              stem_normalized TEXT,
              is_archived INTEGER DEFAULT 0
            )
            """
        )
        conn.execute(
            """
            INSERT INTO questions(bank_question_id, section_number, question_type, primary_subsection_ref, stem_text, stem_normalized, is_archived)
            VALUES
              ('BQ-1', '2', 'SingleSelect', '2.1.1', 'Choose the best endpoint deployment mode for stable online inference', '', 0),
              ('BQ-2', '2', 'SingleSelect', '2.1.2', 'Choose best endpoint deployment mode for stable online inference.', '', 0),
              ('BQ-3', '2', 'MultiSelect', '2.1.3', 'Choose best endpoint deployment mode for stable online inference.', '', 0)
            """
        )
        conn.commit()


class NearDuplicatePolicyTests(unittest.TestCase):
    def test_policy_windowing_and_thresholds_are_applied(self) -> None:
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
            root = Path(tmp)
            _write_policy(root / "backend" / "config" / "pipeline_policy.yaml")
            _seed_db(root / "backend" / "question_bank.db")
            out_csv = root / "backend" / "reports" / "question_bank_duplicates_smart.csv"

            result = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPT),
                    "--workspace-root",
                    str(root),
                ],
                cwd=str(REPO_ROOT),
                capture_output=True,
                text=True,
            )
            self.assertEqual(0, result.returncode, msg=result.stdout + "\n" + result.stderr)
            self.assertTrue(out_csv.exists())

            with out_csv.open("r", encoding="utf-8", newline="") as f:
                rows = list(csv.DictReader(f))

            # BQ-1 and BQ-2 should be flagged (same section, same type, high similarity).
            flagged_pairs = {(r["left_bank_question_id"], r["right_bank_question_id"]) for r in rows}
            self.assertIn(("BQ-1", "BQ-2"), flagged_pairs)

            # BQ-3 has same stem but different question type; same_question_type=true should suppress pair.
            self.assertNotIn(("BQ-1", "BQ-3"), flagged_pairs)
            self.assertNotIn(("BQ-2", "BQ-3"), flagged_pairs)


if __name__ == "__main__":
    unittest.main()
