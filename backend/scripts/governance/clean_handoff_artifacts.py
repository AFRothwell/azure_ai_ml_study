#!/usr/bin/env python3
from __future__ import annotations

import argparse
import shutil
from pathlib import Path


DEFAULT_SUBDIRS = [
    "shell_inbox",
    "expansion_inbox",
    "evaluation_results",
    "final_candidates",
    "rewrite_queue/shell_fix",
    "rewrite_queue/instructional_fix",
    "rewrite_queue/advisory",
    "rewrite_queue/quarantine",
]


def ensure_layout(root: Path) -> None:
    root.mkdir(parents=True, exist_ok=True)
    for rel in DEFAULT_SUBDIRS:
        (root / rel).mkdir(parents=True, exist_ok=True)
    readme = root / "README.md"
    if not readme.exists():
        readme.write_text(
            "\n".join(
                [
                    "# Handoff Artifact Area",
                    "",
                    "Transfer-only area for shell batches, evaluation outputs, final candidates, and rewrite queues.",
                    "This is not an AI reasoning workspace.",
                    "",
                ]
            ),
            encoding="utf-8",
        )


def main() -> int:
    parser = argparse.ArgumentParser(description="Clean handoff artifact area while preserving layout")
    parser.add_argument("--workspace-root", default=".")
    parser.add_argument("--handoff-dir", default="backend/handoff_artifacts")
    parser.add_argument(
        "--purge",
        action="store_true",
        help="Delete the entire handoff directory and recreate empty layout",
    )
    args = parser.parse_args()

    root = Path(args.workspace_root).resolve()
    handoff = root / args.handoff_dir

    removed_files = 0
    removed_dirs = 0

    if args.purge and handoff.exists():
        shutil.rmtree(handoff)
        removed_dirs += 1
        ensure_layout(handoff)
        print(f"HANDOFF_PURGED {handoff.as_posix()}")
        print(f"REMOVED_DIRS {removed_dirs}")
        print("REMOVED_FILES 0")
        return 0

    ensure_layout(handoff)
    for child in handoff.iterdir():
        if child.name in {"README.md", ".gitkeep"}:
            continue
        if child.is_file():
            child.unlink()
            removed_files += 1
        elif child.is_dir():
            shutil.rmtree(child)
            removed_dirs += 1

    ensure_layout(handoff)
    print(f"HANDOFF_CLEANED {handoff.as_posix()}")
    print(f"REMOVED_FILES {removed_files}")
    print(f"REMOVED_DIRS {removed_dirs}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

