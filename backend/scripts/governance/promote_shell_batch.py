#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import os
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

SCRIPT_ROOT = Path(__file__).resolve().parents[1]
if str(SCRIPT_ROOT) not in sys.path:
    sys.path.append(str(SCRIPT_ROOT))

from pipeline.runtime_contract import SECRET_ENV_VAR, require_acceptance_context


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def utc_stamp() -> str:
    return datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")


def main() -> int:
    parser = argparse.ArgumentParser(description="Promote shell batch artifacts into handoff area")
    parser.add_argument("--workspace-root", default=".")
    parser.add_argument("--handoff-dir", default="backend/handoff_artifacts")
    parser.add_argument("--questions", required=True, help="Shell questions markdown file")
    parser.add_argument("--key", required=True, help="Shell answer-key csv file")
    parser.add_argument("--batch-id", default="", help="Batch identifier (default: utc timestamp)")
    parser.add_argument("--acceptance-mode", action="store_true")
    parser.add_argument("--run-context", default="")
    args = parser.parse_args()

    root = Path(args.workspace_root).resolve()
    require_acceptance_context(
        acceptance_mode=bool(args.acceptance_mode),
        run_context_path=(root / args.run_context) if args.run_context.strip() else None,
        script_name="promote_shell_batch.py",
        secret=(None if not args.acceptance_mode else os.environ.get(SECRET_ENV_VAR)),
        required_completed_stages=["shell_validated"] if args.acceptance_mode else None,
    )
    questions_path = root / args.questions
    key_path = root / args.key
    if not questions_path.exists():
        print(f"ERROR missing questions file: {questions_path.as_posix()}")
        return 2
    if not key_path.exists():
        print(f"ERROR missing key file: {key_path.as_posix()}")
        return 2

    batch_id = args.batch_id.strip() or f"shell_{utc_stamp()}"
    handoff_root = root / args.handoff_dir / "shell_inbox" / batch_id
    handoff_root.mkdir(parents=True, exist_ok=True)

    out_questions = handoff_root / questions_path.name
    out_key = handoff_root / key_path.name
    shutil.copy2(questions_path, out_questions)
    shutil.copy2(key_path, out_key)

    manifest = {
        "generated_utc": utc_now_iso(),
        "batch_id": batch_id,
        "stage": "shell",
        "source_questions": questions_path.relative_to(root).as_posix(),
        "source_key": key_path.relative_to(root).as_posix(),
        "handoff_questions": out_questions.relative_to(root).as_posix(),
        "handoff_key": out_key.relative_to(root).as_posix(),
    }
    manifest_path = handoff_root / "manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")

    print(f"SHELL_BATCH_PROMOTED {batch_id}")
    print(f"HANDOFF_DIR {handoff_root.as_posix()}")
    print(f"MANIFEST {manifest_path.as_posix()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
