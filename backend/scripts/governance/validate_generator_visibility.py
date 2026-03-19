#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path


DEFAULT_RESTRICTED_FILE_TOKENS = [
    "difficulty_rubric",
    "question_answer_rubric",
    "glossary_rubric",
    "issues_log",
    "content_quality_gate",
    "question_quality_dashboard",
    "question_difficulty",
    "calibration_history",
    "rewrite_readiness",
]


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def is_restricted(rel_path: str) -> bool:
    normalized = rel_path.replace("\\", "/").lower()
    if normalized.startswith("backend/config/"):
        return True
    if normalized.startswith("backend/scripts/"):
        return True
    if normalized.startswith("backend/reports/") and not normalized.startswith("backend/reports/exemplars/"):
        return True
    for token in DEFAULT_RESTRICTED_FILE_TOKENS:
        if token in normalized:
            return True
    return False


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate generator workspace has no restricted rubric/diagnostic artifacts")
    parser.add_argument("--workspace-root", default=".")
    parser.add_argument("--generator-workspace", default="backend/generator_workspace")
    parser.add_argument("--out-json", default="")
    args = parser.parse_args()

    root = Path(args.workspace_root).resolve()
    generator_root = root / args.generator_workspace

    if not generator_root.exists():
        print(f"ERROR missing generator workspace: {generator_root.as_posix()}")
        return 2

    files = [p for p in generator_root.rglob("*") if p.is_file()]
    violations: list[str] = []
    for file_path in files:
        rel = file_path.relative_to(generator_root).as_posix()
        if is_restricted(rel):
            violations.append(rel)

    result = {
        "generated_utc": utc_now_iso(),
        "generator_workspace": generator_root.as_posix(),
        "file_count_scanned": len(files),
        "violation_count": len(violations),
        "violations": sorted(violations),
        "passed": len(violations) == 0,
    }

    if args.out_json.strip():
        out_json = root / args.out_json
        out_json.parent.mkdir(parents=True, exist_ok=True)
        out_json.write_text(json.dumps(result, indent=2), encoding="utf-8")
        print(f"WROTE_PREFLIGHT_JSON {out_json.as_posix()}")

    if violations:
        print("GENERATOR_VISIBILITY FAILED")
        for item in sorted(violations):
            print(f"- {item}")
        print(f"VIOLATION_COUNT {len(violations)}")
        return 1

    print("GENERATOR_VISIBILITY PASSED")
    print("VIOLATION_COUNT 0")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

