#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import shutil
from datetime import datetime, timezone
from pathlib import Path


DEFAULT_PATTERNS = [
    "data/syllabus.md",
    "data/question_type_style_guide.md",
    "backend/docs/question_blueprint.yaml",
    "backend/docs/validation_checklist.md",
    "backend/docs/question_generation_rewrite_playbook.md",
    "backend/docs/prompts/*.md",
    "backend/config/*.yaml",
    "backend/config/*.json",
    "backend/config/*.csv",
    "backend/reports/*consolidated_question_quality_issues_log.md",
    "backend/reports/*content_quality_gate_summary.md",
]


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def iter_matches(root: Path, pattern: str) -> list[Path]:
    return [p for p in root.glob(pattern) if p.is_file()]


def main() -> int:
    parser = argparse.ArgumentParser(description="Build fresh evaluator workspace with rubric and diagnostics visibility")
    parser.add_argument("--workspace-root", default=".")
    parser.add_argument("--out-dir", default="backend/evaluator_workspace")
    parser.add_argument(
        "--clean",
        action="store_true",
        default=True,
        help="Remove output directory before rebuilding (default: true)",
    )
    parser.add_argument(
        "--no-clean",
        dest="clean",
        action="store_false",
        help="Do not remove output directory before rebuilding",
    )
    args = parser.parse_args()

    root = Path(args.workspace_root).resolve()
    out_dir = root / args.out_dir

    if args.clean and out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    copied: list[str] = []
    missing_patterns: list[str] = []

    for pattern in DEFAULT_PATTERNS:
        matches = iter_matches(root, pattern)
        if not matches:
            missing_patterns.append(pattern)
            continue
        for src in matches:
            rel = src.relative_to(root)
            dst = out_dir / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
            copied.append(rel.as_posix())

    handoff_dir = out_dir / "backend" / "handoff_artifacts"
    handoff_dir.mkdir(parents=True, exist_ok=True)
    (handoff_dir / "README.md").write_text(
        "\n".join(
            [
                "# Handoff Artifact Area",
                "",
                "Transfer layer only. Use canonical `backend/handoff_artifacts` for active handoffs.",
                "",
            ]
        ),
        encoding="utf-8",
    )

    manifest = {
        "generated_utc": utc_now_iso(),
        "workspace_type": "evaluator",
        "source_rule": "fresh-copy-per-run",
        "copied_files": sorted(set(copied)),
        "patterns_with_no_matches": sorted(missing_patterns),
    }
    manifest_path = out_dir / "workspace_manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")

    print(f"EVALUATOR_WORKSPACE_READY {out_dir.as_posix()}")
    print(f"COPIED_FILES {len(set(copied))}")
    print(f"EMPTY_PATTERNS {len(missing_patterns)}")
    print(f"MANIFEST {manifest_path.as_posix()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

