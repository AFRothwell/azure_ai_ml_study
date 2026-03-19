#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import json
import os
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

SCRIPT_ROOT = Path(__file__).resolve().parents[1]
if str(SCRIPT_ROOT) not in sys.path:
    sys.path.append(str(SCRIPT_ROOT))

from pipeline.replay_hash import compare_hash_maps, index_hash_rows
from pipeline.runtime_contract import SECRET_ENV_VAR, require_acceptance_context


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def utc_stamp() -> str:
    return datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")


def sync_one(root: Path, src_dir: Path, target_root: Path) -> Path:
    dst_dir = target_root / f"{utc_stamp()}_{src_dir.name}"
    shutil.copytree(src_dir, dst_dir, dirs_exist_ok=False)
    return dst_dir


def main() -> int:
    parser = argparse.ArgumentParser(description="Sync final candidate artifacts from handoff area into canonical reports")
    parser.add_argument("--workspace-root", default=".")
    parser.add_argument("--handoff-dir", default="backend/handoff_artifacts")
    parser.add_argument("--target-dir", default="backend/reports/final_candidates")
    parser.add_argument("--batch-id", default="", help="Optional batch id to sync (default: sync all)")
    parser.add_argument("--acceptance-mode", action="store_true")
    parser.add_argument("--run-context", default="")
    parser.add_argument(
        "--baseline-replay-hash-csv",
        default="backend/reports/governance/replay_invariants/post_curation_replay_hashes.csv",
    )
    parser.add_argument(
        "--export-replay-hash-csv",
        default="backend/reports/governance/replay_invariants/post_export_replay_hashes.csv",
    )
    parser.add_argument(
        "--out-replay-mismatch-csv",
        default="backend/reports/governance/replay_invariants/sync_replay_hash_mismatches.csv",
    )
    args = parser.parse_args()

    root = Path(args.workspace_root).resolve()
    context, _ = require_acceptance_context(
        acceptance_mode=bool(args.acceptance_mode),
        run_context_path=(root / args.run_context) if args.run_context.strip() else None,
        script_name="sync_final_candidates.py",
        secret=(None if not args.acceptance_mode else os.environ.get(SECRET_ENV_VAR)),
        required_completed_stages=["export_completed"] if args.acceptance_mode else None,
    )
    final_src_root = root / args.handoff_dir / "final_candidates"
    target_root = root / args.target_dir
    baseline_hash_path = root / args.baseline_replay_hash_csv
    export_hash_path = root / args.export_replay_hash_csv
    mismatch_path = root / args.out_replay_mismatch_csv
    target_root.mkdir(parents=True, exist_ok=True)

    if not final_src_root.exists():
        print(f"ERROR missing source final_candidates directory: {final_src_root.as_posix()}")
        return 2

    if args.acceptance_mode:
        if not baseline_hash_path.exists():
            print(f"ERROR missing baseline replay hash csv: {baseline_hash_path.as_posix()}")
            return 1
        if not export_hash_path.exists():
            print(f"ERROR missing export replay hash csv: {export_hash_path.as_posix()}")
            return 1
        with baseline_hash_path.open("r", encoding="utf-8", newline="") as f:
            baseline_rows = list(csv.DictReader(f))
        with export_hash_path.open("r", encoding="utf-8", newline="") as f:
            export_rows = list(csv.DictReader(f))
        mismatches = compare_hash_maps(index_hash_rows(baseline_rows), index_hash_rows(export_rows))
        mismatch_path.parent.mkdir(parents=True, exist_ok=True)
        with mismatch_path.open("w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=["bank_question_id", "baseline_hash", "candidate_hash", "reason"])
            writer.writeheader()
            writer.writerows(mismatches)
        if context:
            state_path = Path(str(context.get("state_path", "")).strip())
            run_mismatch_path = state_path.parent / "sync_replay_hash_mismatches.csv"
            run_mismatch_path.write_text(mismatch_path.read_text(encoding="utf-8"), encoding="utf-8")
        if mismatches:
            print(f"ERROR replay invariant mismatch count={len(mismatches)}")
            print(f"REPLAY_MISMATCH_REPORT {mismatch_path.as_posix()}")
            return 1

    if args.batch_id.strip():
        src_dirs = [final_src_root / args.batch_id.strip()]
    else:
        src_dirs = [p for p in final_src_root.iterdir() if p.is_dir()]

    src_dirs = [p for p in src_dirs if p.exists() and p.is_dir()]
    if not src_dirs:
        print("NO_FINAL_CANDIDATES_FOUND")
        return 0

    synced: list[str] = []
    for src in sorted(src_dirs):
        dst = sync_one(root, src, target_root)
        synced.append(dst.relative_to(root).as_posix())

    manifest = {
        "generated_utc": utc_now_iso(),
        "source_root": final_src_root.relative_to(root).as_posix(),
        "target_root": target_root.relative_to(root).as_posix(),
        "synced_directories": synced,
    }
    manifest_path = target_root / f"{utc_stamp()}_sync_manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")

    print(f"SYNCED_FINAL_CANDIDATES {len(synced)}")
    print(f"MANIFEST {manifest_path.as_posix()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
