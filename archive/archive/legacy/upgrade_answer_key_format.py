#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
from pathlib import Path


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def default_rationale(row: dict[str, str]) -> str:
    correct = (row.get("correct_answers") or "").strip()
    question_type = (row.get("question_type") or "").strip() or "question"
    refs = (row.get("subsection_refs") or "").strip() or "referenced subsection"
    return (
        f"Correct Answer: {correct}\n"
        f"Why Correct: The keyed response is consistent with the expected {question_type} decision logic for the scoped objective.\n"
        "Why Others Are Wrong: Alternatives conflict with the constraints, required cardinality, or mapping/order semantics in the prompt.\n"
        f"Concept Anchor: {refs}."
    )


def main() -> int:
    parser = argparse.ArgumentParser(description="Upgrade legacy answer-key CSV to required rationale fields")
    parser.add_argument("--workspace-root", default=".")
    parser.add_argument("--key-csv", required=True)
    parser.add_argument("--out-csv", default="")
    args = parser.parse_args()

    root = Path(args.workspace_root).resolve()
    key_path = root / args.key_csv
    out_path = root / args.out_csv if args.out_csv.strip() else key_path

    if not key_path.exists():
        print(f"ERROR missing key csv: {key_path.as_posix()}")
        return 2

    rows = read_csv(key_path)
    if not rows:
        print("ERROR key csv has 0 rows")
        return 2

    fieldnames = list(rows[0].keys())
    for required in ["rationale_text", "rationale_links"]:
        if required not in fieldnames:
            fieldnames.append(required)

    patched = 0
    for row in rows:
        if not (row.get("rationale_text") or "").strip():
            row["rationale_text"] = default_rationale(row)
            patched += 1
        if not (row.get("rationale_links") or "").strip():
            row["rationale_links"] = "[]"

    out_path.parent.mkdir(parents=True, exist_ok=True)
    with out_path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print(f"UPGRADED_KEY {out_path.as_posix()} rows={len(rows)}")
    print(f"RATIONALes_FILLED {patched}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
