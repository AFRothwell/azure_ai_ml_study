#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import shutil
from datetime import datetime, timezone
from pathlib import Path


DEFAULT_ALLOWLIST = [
    "data/syllabus.md",
    "data/question_type_style_guide.md",
    "backend/docs/question_blueprint.yaml",
    "backend/docs/validation_checklist.md",
    "backend/docs/prompts/generation_prompt_template.md",
    "backend/docs/prompts/hardening_examples.md",
    "backend/reports/exemplars/exemplar_pack.csv",
    "backend/reports/exemplars/exemplar_pack.md",
]


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def copy_if_exists(root: Path, rel_path: str, out_dir: Path) -> tuple[bool, str]:
    src = root / rel_path
    if not src.exists() or not src.is_file():
        return False, rel_path
    dst = out_dir / rel_path
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dst)
    return True, rel_path


def main() -> int:
    parser = argparse.ArgumentParser(description="Build fresh generator workspace with filtered visibility")
    parser.add_argument("--workspace-root", default=".")
    parser.add_argument("--out-dir", default="backend/generator_workspace")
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
    missing: list[str] = []
    for rel in DEFAULT_ALLOWLIST:
        ok, path = copy_if_exists(root, rel, out_dir)
        if ok:
            copied.append(path)
        else:
            missing.append(path)

    handoff_dir = out_dir / "backend" / "handoff_artifacts"
    handoff_dir.mkdir(parents=True, exist_ok=True)
    readme_path = handoff_dir / "README.md"
    readme_path.write_text(
        "\n".join(
            [
                "# Handoff Artifact Area",
                "",
                "This is a transfer layer only.",
                "Use canonical `backend/handoff_artifacts` for actual handoff operations.",
                "Do not place scoring or diagnostic artifacts in generator workspace.",
                "",
            ]
        ),
        encoding="utf-8",
    )

    manifest = {
        "generated_utc": utc_now_iso(),
        "workspace_type": "generator",
        "source_rule": "fresh-copy-per-run",
        "copied_files": sorted(copied),
        "missing_optional_files": sorted(missing),
    }
    manifest_path = out_dir / "workspace_manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")

    print(f"GENERATOR_WORKSPACE_READY {out_dir.as_posix()}")
    print(f"COPIED_FILES {len(copied)}")
    print(f"MISSING_OPTIONAL_FILES {len(missing)}")
    print(f"MANIFEST {manifest_path.as_posix()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

