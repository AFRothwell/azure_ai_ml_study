#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import difflib
import os
import re
import sqlite3
import sys
from collections import defaultdict
from pathlib import Path

SCRIPT_ROOT = Path(__file__).resolve().parents[1]
if str(SCRIPT_ROOT) not in sys.path:
    sys.path.append(str(SCRIPT_ROOT))

from pipeline.runtime_contract import SECRET_ENV_VAR, load_policy, require_acceptance_context


def _normalize(text: str, *, lowercase: bool, strip_punctuation: bool, collapse_whitespace: bool) -> str:
    value = text or ""
    if lowercase:
        value = value.lower()
    if strip_punctuation:
        value = re.sub(r"[^a-z0-9\s]", " ", value)
    if collapse_whitespace:
        value = re.sub(r"\s+", " ", value).strip()
    return value


def _token_jaccard(left: str, right: str) -> float:
    left_tokens = set(left.split())
    right_tokens = set(right.split())
    if not left_tokens and not right_tokens:
        return 1.0
    if not left_tokens or not right_tokens:
        return 0.0
    return len(left_tokens & right_tokens) / len(left_tokens | right_tokens)


def _read_rows(db_path: Path) -> list[dict[str, str]]:
    with sqlite3.connect(db_path) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute(
            """
            SELECT
              bank_question_id,
              section_number,
              question_type,
              primary_subsection_ref,
              stem_text,
              stem_normalized
            FROM questions
            WHERE COALESCE(is_archived, 0) = 0
            ORDER BY bank_question_id
            """
        ).fetchall()
    return [{key: ("" if row[key] is None else str(row[key])) for key in row.keys()} for row in rows]


def _group_key(row: dict[str, str], same_section: bool, same_qtype: bool, same_subsection: bool) -> tuple[str, ...]:
    parts: list[str] = ["global"]
    if same_section:
        parts.append((row.get("section_number") or "").strip())
    if same_qtype:
        parts.append((row.get("question_type") or "").strip())
    if same_subsection:
        parts.append((row.get("primary_subsection_ref") or "").strip())
    return tuple(parts)


def write_csv(path: Path, rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = [
        "run_id",
        "contract_version",
        "threshold_set",
        "left_bank_question_id",
        "right_bank_question_id",
        "section_number",
        "question_type",
        "left_primary_subsection_ref",
        "right_primary_subsection_ref",
        "sequence_ratio",
        "token_jaccard",
        "flagged",
        "rule_trigger",
        "window_key",
    ]
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def write_summary(
    path: Path,
    *,
    total_rows: int,
    flagged_rows: int,
    ratio_threshold: float,
    jaccard_threshold: float,
    run_id: str,
    contract_version: str,
    threshold_set: str,
) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        "# Near Duplicate Detection Summary",
        "",
        f"- run_id: {run_id}",
        f"- contract_version: {contract_version}",
        f"- threshold_set: {threshold_set}",
        f"- total_pairs_evaluated: {total_rows}",
        f"- flagged_pairs: {flagged_rows}",
        f"- sequence_ratio_threshold: {ratio_threshold:.3f}",
        f"- token_jaccard_threshold: {jaccard_threshold:.3f}",
        "",
    ]
    path.write_text("\n".join(lines), encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Detect near-duplicate question pairs using pipeline policy thresholds")
    parser.add_argument("--workspace-root", default=".")
    parser.add_argument("--bank-db", default="backend/question_bank.db")
    parser.add_argument("--policy-yaml", default="backend/config/pipeline_policy.yaml")
    parser.add_argument("--out-csv", default="backend/reports/question_bank_duplicates_smart.csv")
    parser.add_argument("--out-summary-md", default="backend/reports/near_duplicate_summary.md")
    parser.add_argument("--acceptance-mode", action="store_true")
    parser.add_argument("--run-context", default="")
    args = parser.parse_args()

    root = Path(args.workspace_root).resolve()
    db_path = root / args.bank_db
    policy_path = root / args.policy_yaml
    out_csv = root / args.out_csv
    out_summary = root / args.out_summary_md

    if not db_path.exists():
        print(f"ERROR missing database: {db_path.as_posix()}")
        return 2

    context, _ = require_acceptance_context(
        acceptance_mode=bool(args.acceptance_mode),
        run_context_path=(root / args.run_context) if args.run_context.strip() else None,
        script_name="detect_near_duplicates.py",
        secret=(None if not args.acceptance_mode else os.environ.get(SECRET_ENV_VAR)),
        required_completed_stages=["final_validated"] if args.acceptance_mode else None,
    )
    run_id = str((context or {}).get("run_id", "")).strip() or "manual"
    contract_version = str((context or {}).get("contract_version", "")).strip() or "unknown"
    threshold_set = str((context or {}).get("threshold_set", "")).strip() or "default"

    policy = load_policy(policy_path)
    dup_cfg = policy.get("duplicates", {})
    window_cfg = dup_cfg.get("window", {})
    norm_cfg = dup_cfg.get("normalization", {})
    metric_cfg = dup_cfg.get("metrics", {})

    same_section = bool(window_cfg.get("same_section", True))
    same_qtype = bool(window_cfg.get("same_question_type", True))
    same_subsection = bool(window_cfg.get("same_subsection_optional", False))
    lowercase = bool(norm_cfg.get("lowercase", True))
    strip_punctuation = bool(norm_cfg.get("strip_punctuation", True))
    collapse_whitespace = bool(norm_cfg.get("collapse_whitespace", True))

    ratio_threshold = float(metric_cfg.get("sequence_ratio_threshold", 0.90))
    jaccard_threshold = float(metric_cfg.get("token_jaccard_threshold", 0.72))

    rows = _read_rows(db_path)
    groups: dict[tuple[str, ...], list[dict[str, str]]] = defaultdict(list)
    for row in rows:
        groups[_group_key(row, same_section, same_qtype, same_subsection)].append(row)

    flagged_rows: list[dict[str, str]] = []
    total_pairs = 0
    for key, items in groups.items():
        if len(items) < 2:
            continue
        for i in range(len(items)):
            left = items[i]
            left_stem = _normalize(
                left.get("stem_normalized") or left.get("stem_text", ""),
                lowercase=lowercase,
                strip_punctuation=strip_punctuation,
                collapse_whitespace=collapse_whitespace,
            )
            for j in range(i + 1, len(items)):
                right = items[j]
                right_stem = _normalize(
                    right.get("stem_normalized") or right.get("stem_text", ""),
                    lowercase=lowercase,
                    strip_punctuation=strip_punctuation,
                    collapse_whitespace=collapse_whitespace,
                )
                total_pairs += 1
                ratio = difflib.SequenceMatcher(None, left_stem, right_stem).ratio()
                jaccard = _token_jaccard(left_stem, right_stem)
                flagged = ratio >= ratio_threshold or jaccard >= jaccard_threshold
                if not flagged:
                    continue
                triggers: list[str] = []
                if ratio >= ratio_threshold:
                    triggers.append("sequence_ratio")
                if jaccard >= jaccard_threshold:
                    triggers.append("token_jaccard")
                flagged_rows.append(
                    {
                        "run_id": run_id,
                        "contract_version": contract_version,
                        "threshold_set": threshold_set,
                        "left_bank_question_id": (left.get("bank_question_id") or "").strip(),
                        "right_bank_question_id": (right.get("bank_question_id") or "").strip(),
                        "section_number": (left.get("section_number") or "").strip(),
                        "question_type": (left.get("question_type") or "").strip(),
                        "left_primary_subsection_ref": (left.get("primary_subsection_ref") or "").strip(),
                        "right_primary_subsection_ref": (right.get("primary_subsection_ref") or "").strip(),
                        "sequence_ratio": f"{ratio:.6f}",
                        "token_jaccard": f"{jaccard:.6f}",
                        "flagged": "true",
                        "rule_trigger": "|".join(triggers),
                        "window_key": "|".join(key),
                    }
                )

    flagged_rows.sort(
        key=lambda row: (
            -float(row["sequence_ratio"]),
            -float(row["token_jaccard"]),
            row["left_bank_question_id"],
            row["right_bank_question_id"],
        )
    )

    write_csv(out_csv, flagged_rows)
    write_summary(
        out_summary,
        total_rows=total_pairs,
        flagged_rows=len(flagged_rows),
        ratio_threshold=ratio_threshold,
        jaccard_threshold=jaccard_threshold,
        run_id=run_id,
        contract_version=contract_version,
        threshold_set=threshold_set,
    )

    if context:
        state_path = Path(str(context.get("state_path", "")).strip())
        run_csv = state_path.parent / "near_duplicate_decisions.csv"
        run_summary = state_path.parent / "near_duplicate_summary.md"
        write_csv(run_csv, flagged_rows)
        write_summary(
            run_summary,
            total_rows=total_pairs,
            flagged_rows=len(flagged_rows),
            ratio_threshold=ratio_threshold,
            jaccard_threshold=jaccard_threshold,
            run_id=run_id,
            contract_version=contract_version,
            threshold_set=threshold_set,
        )
        print(f"WROTE_RUN_NEAR_DUPLICATES {run_csv.as_posix()} rows={len(flagged_rows)}")
        print(f"WROTE_RUN_NEAR_DUPLICATE_SUMMARY {run_summary.as_posix()}")

    print(f"WROTE_NEAR_DUPLICATES {out_csv.as_posix()} rows={len(flagged_rows)}")
    print(f"WROTE_NEAR_DUPLICATE_SUMMARY {out_summary.as_posix()}")
    print(f"TOTAL_PAIRS_EVALUATED {total_pairs}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
