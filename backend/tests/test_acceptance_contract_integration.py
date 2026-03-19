from __future__ import annotations

import csv
import json
import os
import sqlite3
import subprocess
import sys
import tempfile
import textwrap
import unittest
from pathlib import Path

from backend.scripts import curate_question_bank
from backend.scripts.pipeline import runtime_contract


REPO_ROOT = Path(__file__).resolve().parents[2]
VALIDATE_BATCH = REPO_ROOT / "backend" / "scripts" / "quality" / "validate_batch.py"
EXPORT_CSV = REPO_ROOT / "backend" / "scripts" / "export" / "export_question_bank_csv_from_sqlite.py"
SNAPSHOT = REPO_ROOT / "backend" / "scripts" / "governance" / "build_decision_snapshot.py"


def _write_default_policy(root: Path, *, min_count: int = 10, min_type: int = 3, min_section: int = 3) -> Path:
    policy_path = root / "backend" / "config" / "pipeline_policy.yaml"
    policy_path.parent.mkdir(parents=True, exist_ok=True)
    policy_path.write_text(
        textwrap.dedent(
            f"""
            contract:
              contract_version: test.v1
              scope: backend_acceptance
              threshold_set: default
            orchestration:
              run_mode: orchestrated
              orchestrator_enforced: true
              required_stage_order:
                - workspace_prepared
                - shell_validated
                - shell_promoted
                - final_validated
                - gates_completed
                - curation_completed
                - exemplar_completed
                - export_completed
                - snapshot_completed
                - issue_register_completed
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
            replay_invariants:
              include_fields:
                - bank_question_id
                - stem_text
                - selection_instruction
                - question_type
                - correct_answers
                - subsection_refs
                - primary_subsection_ref
                - main_options_json
                - matching_items_json
                - matching_targets_json
                - hotspot_placeholders_json
                - rationale_correct_answer
                - rationale_why_correct
                - rationale_why_others_wrong
                - rationale_concept_anchor
            clean_cycle:
              accepted_min_count: {min_count}
              accepted_min_type_coverage: {min_type}
              accepted_min_section_coverage: {min_section}
              warning_heavy_cap_percent: 1.0
              warning_heavy_count_threshold: 2
              critical_warning_codes:
                - THIN_WHY_CORRECT
              clean_streak_target: 3
            """
        ).strip()
        + "\n",
        encoding="utf-8",
    )
    return policy_path


def _write_minimal_batch_files(root: Path) -> tuple[Path, Path]:
    q_path = root / "sample_questions.md"
    k_path = root / "sample_key.csv"
    q_path.write_text(
        "\n".join(
            [
                "## Q1",
                "",
                "A team must deploy a model with strict traceability controls.",
                "Select one answer.",
                "",
                "- A. Deploy ad-hoc from notebook output",
                "- B. Register model and deploy from versioned registry",
                "- C. Push local artifact directly to endpoint",
                "- D. Use mutable image tags only",
                "",
            ]
        ),
        encoding="utf-8",
    )
    with k_path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=[
                "question_id",
                "question_type",
                "selection_instruction",
                "correct_answers",
                "correct_count",
                "subsection_refs",
                "rationale_text",
                "rationale_links",
            ],
        )
        writer.writeheader()
        writer.writerow(
            {
                "question_id": "Q1",
                "question_type": "SingleSelect",
                "selection_instruction": "Select one answer.",
                "correct_answers": "B",
                "correct_count": "1",
                "subsection_refs": "1.1.1",
                "rationale_text": (
                    "Correct Answer: B\n"
                    "Why Correct: Registry versions preserve promotion lineage.\n"
                    "Why Others Are Wrong: Other options break reproducibility.\n"
                    "Concept Anchor: Versioned artifacts and traceability."
                ),
                "rationale_links": "[]",
            }
        )
    return q_path, k_path


def _build_context(root: Path, policy_path: Path, completed_stages: list[str]) -> tuple[Path, str]:
    policy = runtime_contract.load_policy(policy_path)
    run_dir = root / "backend" / "reports" / "pipeline_runs" / "test_run"
    run_dir.mkdir(parents=True, exist_ok=True)
    state_path = run_dir / "run_state.json"
    context_path = run_dir / "run_context.json"
    required_stage_order = runtime_contract.get_required_stage_order(policy)
    runtime_contract.initialize_state(state_path, required_stage_order)
    for stage in completed_stages:
        runtime_contract.mark_stage(state_path, stage, "completed", details="test")
    secret = "integration-test-secret"
    context = runtime_contract.build_signed_context(
        run_id="test_run",
        policy_path=policy_path,
        policy=policy,
        state_path=state_path,
        secret=secret,
    )
    runtime_contract.write_json(context_path, context)
    return context_path, secret


class AcceptanceContractIntegrationTests(unittest.TestCase):
    def test_validate_batch_acceptance_mode_requires_run_context(self) -> None:
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
            root = Path(tmp)
            _write_default_policy(root)
            q_path, k_path = _write_minimal_batch_files(root)
            result = subprocess.run(
                [
                    sys.executable,
                    str(VALIDATE_BATCH),
                    "--workspace-root",
                    str(root),
                    "--questions",
                    str(q_path),
                    "--key",
                    str(k_path),
                    "--stage",
                    "final",
                    "--acceptance-mode",
                ],
                cwd=str(REPO_ROOT),
                capture_output=True,
                text=True,
            )
            self.assertNotEqual(0, result.returncode)
            self.assertIn("requires --run-context", result.stdout + result.stderr)

    def test_stage_bypass_attempt_fails(self) -> None:
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
            root = Path(tmp)
            policy_path = _write_default_policy(root)
            q_path, k_path = _write_minimal_batch_files(root)
            context_path, secret = _build_context(
                root,
                policy_path,
                completed_stages=["workspace_prepared", "shell_validated"],  # no shell_promoted
            )
            env = dict(os.environ)
            env[runtime_contract.SECRET_ENV_VAR] = secret
            result = subprocess.run(
                [
                    sys.executable,
                    str(VALIDATE_BATCH),
                    "--workspace-root",
                    str(root),
                    "--questions",
                    str(q_path),
                    "--key",
                    str(k_path),
                    "--stage",
                    "final",
                    "--acceptance-mode",
                    "--run-context",
                    str(context_path),
                ],
                cwd=str(REPO_ROOT),
                env=env,
                capture_output=True,
                text=True,
            )
            self.assertNotEqual(0, result.returncode)
            self.assertIn("missing required prior stages", result.stdout + result.stderr)
            self.assertIn("shell_promoted", result.stdout + result.stderr)

    def test_export_acceptance_mode_requires_run_context(self) -> None:
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
            root = Path(tmp)
            _write_default_policy(root)
            result = subprocess.run(
                [
                    sys.executable,
                    str(EXPORT_CSV),
                    "--workspace-root",
                    str(root),
                    "--acceptance-mode",
                ],
                cwd=str(REPO_ROOT),
                capture_output=True,
                text=True,
            )
            self.assertNotEqual(0, result.returncode)
            self.assertIn("requires --run-context", result.stdout + result.stderr)

    def test_replay_mismatch_blocks_export(self) -> None:
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
            root = Path(tmp)
            policy_path = _write_default_policy(root)
            context_path, secret = _build_context(root, policy_path, completed_stages=["curation_completed"])

            db_path = root / "backend" / "question_bank.db"
            db_path.parent.mkdir(parents=True, exist_ok=True)
            with sqlite3.connect(db_path) as conn:
                conn.execute(
                    """
                    CREATE TABLE questions (
                      bank_question_id TEXT PRIMARY KEY,
                      batch_id TEXT,
                      question_id TEXT,
                      rationale_text TEXT,
                      rationale_links TEXT,
                      question_type TEXT,
                      selection_instruction TEXT,
                      correct_answers TEXT,
                      correct_count INTEGER,
                      subsection_refs TEXT,
                      primary_subsection_ref TEXT,
                      section_number TEXT,
                      subsection_titles TEXT,
                      source_question_file TEXT,
                      source_key_file TEXT,
                      stem_text TEXT,
                      stem_normalized TEXT,
                      main_options_json TEXT,
                      matching_items_json TEXT,
                      matching_targets_json TEXT,
                      hotspot_placeholders_json TEXT,
                      quality_score INTEGER,
                      quality_rank INTEGER,
                      rank_strategy TEXT
                    )
                    """
                )
                conn.execute(
                    """
                    CREATE TABLE report_snapshots (
                      snapshot_id TEXT,
                      report_type TEXT,
                      file_path TEXT,
                      generated_utc TEXT,
                      generator_script TEXT,
                      source_db TEXT,
                      row_count INTEGER,
                      filters_applied TEXT,
                      notes TEXT
                    )
                    """
                )
                conn.execute(
                    """
                    INSERT INTO questions (
                      bank_question_id, batch_id, question_id, rationale_text, rationale_links, question_type,
                      selection_instruction, correct_answers, correct_count, subsection_refs, primary_subsection_ref,
                      section_number, subsection_titles, source_question_file, source_key_file, stem_text, stem_normalized,
                      main_options_json, matching_items_json, matching_targets_json, hotspot_placeholders_json,
                      quality_score, quality_rank, rank_strategy
                    ) VALUES (
                      'BQ-1', 'B1', 'Q1',
                      'Correct Answer: B\nWhy Correct: versioned registry\nWhy Others Are Wrong: weak lineage\nConcept Anchor: traceability',
                      '[]', 'SingleSelect', 'Select one answer.', 'B', 1, '1.1.1', '1.1.1', '1', 'traceability',
                      'q.md', 'k.csv', 'Select deploy mode with traceability', 'select deploy mode with traceability',
                      '{"A":"ad-hoc","B":"registry"}', '', '', '',
                      10, 1, 'composite'
                    )
                    """
                )
                conn.commit()

            gate_path = root / "backend" / "reports" / "question_answer_quality_gate.csv"
            gate_path.parent.mkdir(parents=True, exist_ok=True)
            with gate_path.open("w", encoding="utf-8", newline="") as f:
                writer = csv.DictWriter(f, fieldnames=["bank_question_id", "passed", "hard_fail_codes", "warning_codes"])
                writer.writeheader()
                writer.writerow(
                    {
                        "bank_question_id": "BQ-1",
                        "passed": "true",
                        "hard_fail_codes": "",
                        "warning_codes": "",
                    }
                )

            baseline = root / "backend" / "reports" / "governance" / "replay_invariants" / "post_curation_replay_hashes.csv"
            baseline.parent.mkdir(parents=True, exist_ok=True)
            with baseline.open("w", encoding="utf-8", newline="") as f:
                writer = csv.DictWriter(f, fieldnames=["bank_question_id", "replay_hash", "replay_projection_json"])
                writer.writeheader()
                writer.writerow(
                    {
                        "bank_question_id": "BQ-1",
                        "replay_hash": "deadbeef",
                        "replay_projection_json": "{}",
                    }
                )

            env = dict(os.environ)
            env[runtime_contract.SECRET_ENV_VAR] = secret
            result = subprocess.run(
                [
                    sys.executable,
                    str(EXPORT_CSV),
                    "--workspace-root",
                    str(root),
                    "--in-db",
                    "backend/question_bank.db",
                    "--persist-mode",
                    "file-only",
                    "--acceptance-mode",
                    "--run-context",
                    str(context_path),
                ],
                cwd=str(REPO_ROOT),
                env=env,
                capture_output=True,
                text=True,
            )
            self.assertNotEqual(0, result.returncode)
            self.assertIn("replay invariant mismatch", (result.stdout + result.stderr).lower())

    def test_manual_override_disqualifies_clean_cycle_and_resets_streak(self) -> None:
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
            root = Path(tmp)
            policy_path = _write_default_policy(root, min_count=1, min_type=1, min_section=1)
            context_path, secret = _build_context(root, policy_path, completed_stages=["export_completed"])

            gate_path = root / "backend" / "reports" / "question_answer_quality_gate.csv"
            gate_path.parent.mkdir(parents=True, exist_ok=True)
            with gate_path.open("w", encoding="utf-8", newline="") as f:
                writer = csv.DictWriter(f, fieldnames=["bank_question_id", "passed", "hard_fail_codes", "warning_codes"])
                writer.writeheader()
                writer.writerow(
                    {
                        "bank_question_id": "BQ-1",
                        "passed": "true",
                        "hard_fail_codes": "",
                        "warning_codes": "",
                    }
                )

            accepted_path = root / "backend" / "question_bank.csv"
            accepted_path.parent.mkdir(parents=True, exist_ok=True)
            with accepted_path.open("w", encoding="utf-8", newline="") as f:
                writer = csv.DictWriter(f, fieldnames=["bank_question_id", "section_number", "question_type"])
                writer.writeheader()
                writer.writerow(
                    {
                        "bank_question_id": "BQ-1",
                        "section_number": "1",
                        "question_type": "SingleSelect",
                    }
                )

            history_path = root / "backend" / "reports" / "decision_snapshot_history.csv"
            history_path.parent.mkdir(parents=True, exist_ok=True)
            with history_path.open("w", encoding="utf-8", newline="") as f:
                writer = csv.DictWriter(
                    f,
                    fieldnames=[
                        "run_utc",
                        "run_id",
                        "scope",
                        "threshold_set",
                        "contract_version",
                        "run_mode",
                        "orchestrator_enforced",
                        "accepted_source_used",
                        "accepted_source_warning",
                        "decision_status",
                        "clean_cycle",
                        "clean_cycle_streak",
                        "accepted_count",
                        "accepted_type_coverage",
                        "accepted_section_coverage",
                        "accepted_min_count",
                        "accepted_min_type_coverage",
                        "accepted_min_section_coverage",
                        "accepted_count_floor_met",
                        "accepted_coverage_floor_met",
                        "accepted_hard_fail_count",
                        "accepted_warning_heavy_count",
                        "accepted_warning_heavy_rate_percent",
                        "blind_preflight_passed",
                        "restricted_leakage_count",
                        "content_eligibility_enforced",
                        "manual_override",
                        "warning_heavy_cap_percent",
                        "clean_streak_target",
                    ],
                )
                writer.writeheader()
                writer.writerow(
                    {
                        "run_utc": "2026-03-17T10:00:00Z",
                        "run_id": "old1",
                        "scope": "backend_acceptance",
                        "threshold_set": "default",
                        "contract_version": "test.v1",
                        "run_mode": "orchestrated",
                        "orchestrator_enforced": "true",
                        "accepted_source_used": "file",
                        "accepted_source_warning": "false",
                        "decision_status": "eligible",
                        "clean_cycle": "true",
                        "clean_cycle_streak": "1",
                        "accepted_count": "10",
                        "accepted_type_coverage": "3",
                        "accepted_section_coverage": "3",
                        "accepted_min_count": "1",
                        "accepted_min_type_coverage": "1",
                        "accepted_min_section_coverage": "1",
                        "accepted_count_floor_met": "true",
                        "accepted_coverage_floor_met": "true",
                        "accepted_hard_fail_count": "0",
                        "accepted_warning_heavy_count": "0",
                        "accepted_warning_heavy_rate_percent": "0.0",
                        "blind_preflight_passed": "true",
                        "restricted_leakage_count": "0",
                        "content_eligibility_enforced": "true",
                        "manual_override": "false",
                        "warning_heavy_cap_percent": "1.0",
                        "clean_streak_target": "3",
                    }
                )
                writer.writerow(
                    {
                        "run_utc": "2026-03-17T10:10:00Z",
                        "run_id": "old2",
                        "scope": "backend_acceptance",
                        "threshold_set": "default",
                        "contract_version": "test.v1",
                        "run_mode": "orchestrated",
                        "orchestrator_enforced": "true",
                        "accepted_source_used": "file",
                        "accepted_source_warning": "false",
                        "decision_status": "eligible",
                        "clean_cycle": "true",
                        "clean_cycle_streak": "2",
                        "accepted_count": "10",
                        "accepted_type_coverage": "3",
                        "accepted_section_coverage": "3",
                        "accepted_min_count": "1",
                        "accepted_min_type_coverage": "1",
                        "accepted_min_section_coverage": "1",
                        "accepted_count_floor_met": "true",
                        "accepted_coverage_floor_met": "true",
                        "accepted_hard_fail_count": "0",
                        "accepted_warning_heavy_count": "0",
                        "accepted_warning_heavy_rate_percent": "0.0",
                        "blind_preflight_passed": "true",
                        "restricted_leakage_count": "0",
                        "content_eligibility_enforced": "true",
                        "manual_override": "false",
                        "warning_heavy_cap_percent": "1.0",
                        "clean_streak_target": "3",
                    }
                )

            env = dict(os.environ)
            env[runtime_contract.SECRET_ENV_VAR] = secret
            result = subprocess.run(
                [
                    sys.executable,
                    str(SNAPSHOT),
                    "--workspace-root",
                    str(root),
                    "--policy-yaml",
                    "backend/config/pipeline_policy.yaml",
                    "--blind-preflight-passed",
                    "--content-eligibility-enforced",
                    "--manual-override",
                    "--acceptance-mode",
                    "--run-context",
                    str(context_path),
                ],
                cwd=str(REPO_ROOT),
                env=env,
                capture_output=True,
                text=True,
            )
            self.assertEqual(0, result.returncode, msg=result.stdout + "\n" + result.stderr)
            with history_path.open("r", encoding="utf-8", newline="") as f:
                rows = list(csv.DictReader(f))
            latest = rows[-1]
            self.assertEqual("false", latest["clean_cycle"])
            self.assertEqual("0", latest["clean_cycle_streak"])
            self.assertEqual("blocked", latest["decision_status"])
            self.assertEqual("true", latest["manual_override"])

    def test_missing_accepted_source_forces_blocked(self) -> None:
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
            root = Path(tmp)
            policy_path = _write_default_policy(root, min_count=1, min_type=1, min_section=1)
            context_path, secret = _build_context(root, policy_path, completed_stages=["export_completed"])
            env = dict(os.environ)
            env[runtime_contract.SECRET_ENV_VAR] = secret
            result = subprocess.run(
                [
                    sys.executable,
                    str(SNAPSHOT),
                    "--workspace-root",
                    str(root),
                    "--policy-yaml",
                    "backend/config/pipeline_policy.yaml",
                    "--blind-preflight-passed",
                    "--content-eligibility-enforced",
                    "--acceptance-mode",
                    "--run-context",
                    str(context_path),
                ],
                cwd=str(REPO_ROOT),
                env=env,
                capture_output=True,
                text=True,
            )
            self.assertEqual(0, result.returncode, msg=result.stdout + "\n" + result.stderr)
            history_path = root / "backend" / "reports" / "decision_snapshot_history.csv"
            with history_path.open("r", encoding="utf-8", newline="") as f:
                rows = list(csv.DictReader(f))
            latest = rows[-1]
            self.assertEqual("none", latest["accepted_source_used"])
            self.assertEqual("blocked", latest["decision_status"])

    def test_content_fail_stays_ineligible_even_when_difficulty_pass(self) -> None:
        curated_rows = [
            {
                "bank_question_id": "BQ-1",
                "stem_text": "A reproducibility scenario",
                "stem_normalized": "a reproducibility scenario",
                "question_type": "SingleSelect",
                "subsection_refs": "1.1.1",
                "section_number": "1",
            }
        ]
        difficulty_by_id = {
            "BQ-1": {
                "difficulty_score": "24",
                "difficulty_level": "L4",
                "min_required_score": "22",
                "passed": "true",
                "fail_reasons": "",
                "anti_patterns": "",
                "warnings": "",
            }
        }
        content_by_id = {
            "BQ-1": {
                "passed": "false",
                "hard_fail_codes": "",
                "warning_codes": "",
            }
        }
        kept, rewrite_rows, blocked = curate_question_bank.enrich_and_sort_curated_rows(
            curated_rows=curated_rows,
            difficulty_by_id=difficulty_by_id,
            content_by_id=content_by_id,
            difficulty_weight=2,
            hard_fail_penalty=60,
            require_content_eligibility=True,
            allow_admin_override=False,
            warning_heavy_count_threshold=2,
            critical_warning_codes={"THIN_WHY_CORRECT"},
        )
        self.assertEqual([], kept)
        self.assertEqual(1, len(blocked))
        self.assertEqual("false", blocked[0]["content_passed"])
        self.assertEqual("instructional_fix", blocked[0]["routing_target"])
        self.assertEqual(1, len(rewrite_rows))


if __name__ == "__main__":
    unittest.main()
