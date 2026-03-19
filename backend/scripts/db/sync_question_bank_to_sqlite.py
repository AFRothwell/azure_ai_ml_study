#!/usr/bin/env python3
from __future__ import annotations

import argparse
import subprocess
from pathlib import Path


def run_step(command: list[str], cwd: Path) -> None:
    result = subprocess.run(command, cwd=str(cwd), check=False)
    if result.returncode != 0:
        raise SystemExit(result.returncode)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Run DB-first synchronization flow (with optional legacy batch import compatibility)"
    )
    parser.add_argument("--workspace-root", default=".")
    parser.add_argument(
        "--legacy-import-from-batches",
        action="store_true",
        help="Import legacy batch content into DB lineage/version tables before reconciliation",
    )
    parser.add_argument(
        "--skip-markdown-sync",
        action="store_true",
        help="Skip exporting data/question_bank.md from canonical SQLite",
    )
    parser.add_argument(
        "--skip-reconciliation",
        action="store_true",
        help="Skip legacy batch reconciliation snapshot generation",
    )
    args = parser.parse_args()

    root = Path(args.workspace_root).resolve()
    batches_dir = root / "backend" / "batches"

    migrate_cmd = [
        "python",
        "backend/scripts/db/migrate_db_overhaul_v1.py",
        "--workspace-root",
        ".",
    ]

    print("STEP 1/5: applying DB migration baseline")
    run_step(migrate_cmd, root)

    migrate_v2_cmd = [
        "python",
        "backend/scripts/db/migrate_db_overhaul_v2_rewrite_worklist.py",
        "--workspace-root",
        ".",
    ]
    print("STEP 2/5: applying normalized rewrite worklist migration")
    run_step(migrate_v2_cmd, root)

    if args.legacy_import_from_batches:
        import_cmd = [
            "python",
            "backend/scripts/reconciliation/import_legacy_batches_to_db.py",
            "--workspace-root",
            ".",
            "--mode",
            "upsert",
        ]
        print("STEP 3/5: importing legacy batch content into DB")
        run_step(import_cmd, root)
    else:
        print("STEP 3/5: legacy import skipped (DB-first mode)")

    if not args.skip_reconciliation and batches_dir.exists():
        reconcile_cmd = [
            "python",
            "backend/scripts/reconciliation/reconcile_db_vs_legacy_batches.py",
            "--workspace-root",
            ".",
        ]
        print("STEP 4/5: generating legacy reconciliation snapshot")
        run_step(reconcile_cmd, root)
    elif not args.skip_reconciliation and not batches_dir.exists():
        print("STEP 4/5: reconciliation auto-skipped (legacy batches folder not found)")
    else:
        print("STEP 4/5: reconciliation skipped")

    if not args.skip_markdown_sync:
        markdown_cmd = [
            "python",
            "backend/scripts/export/export_question_bank_markdown.py",
            "--workspace-root",
            ".",
            "--in-db",
            "backend/question_bank.db",
            "--out-md",
            "data/question_bank.md",
        ]
        print("STEP 5/5: syncing retrieval markdown")
        run_step(markdown_cmd, root)
    else:
        print("STEP 5/5: markdown sync skipped")

    print("SYNC_COMPLETE db=backend/question_bank.db")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
