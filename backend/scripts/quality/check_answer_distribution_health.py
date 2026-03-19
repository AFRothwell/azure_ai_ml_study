#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import os
import re
import sqlite3
import sys
from collections import Counter
from pathlib import Path

SCRIPT_ROOT = Path(__file__).resolve().parents[1]
if str(SCRIPT_ROOT) not in sys.path:
    sys.path.append(str(SCRIPT_ROOT))

from pipeline.runtime_contract import SECRET_ENV_VAR, require_acceptance_context


LETTER_RE = re.compile(r"\b([A-Z])\b")


def read_bank_rows_from_db(path: Path) -> list[dict[str, str]]:
    with sqlite3.connect(path) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute(
            """
            SELECT question_type, correct_answers
            FROM questions
            ORDER BY
              CASE WHEN quality_rank IS NULL THEN 999999 ELSE quality_rank END,
              bank_question_id
            """
        ).fetchall()
    return [
        {
            key: ("" if row[key] is None else str(row[key]))
            for key in row.keys()
        }
        for row in rows
    ]


def pct(part: int, whole: int) -> float:
    if whole <= 0:
        return 0.0
    return (100.0 * part) / whole


def label_counts_with_defaults(counts: Counter[str], labels: list[str]) -> dict[str, int]:
    return {label: counts.get(label, 0) for label in labels}


def health_check_uniform_min(
    counts: dict[str, int],
    min_percent: float,
) -> tuple[bool, list[str]]:
    total = sum(counts.values())
    if total == 0:
        return True, []
    failures: list[str] = []
    for label, value in counts.items():
        p = pct(value, total)
        if p < min_percent:
            failures.append(f"{label}={p:.1f}% (<{min_percent:.1f}%)")
    return (len(failures) == 0), failures


def ordered_underrepresented(counts: dict[str, int]) -> list[str]:
    return [k for k, _ in sorted(counts.items(), key=lambda item: (item[1], item[0]))]


def main() -> int:
    parser = argparse.ArgumentParser(description="Check answer-label distribution health for question bank generation")
    parser.add_argument(
        "--workspace-root",
        default=".",
        help="Workspace root path",
    )
    parser.add_argument(
        "--bank-db",
        default="backend/question_bank.db",
        help="Question bank SQLite path relative to workspace root",
    )
    parser.add_argument(
        "--single-labels",
        default="A,B,C,D",
        help="Expected labels for SingleSelect health checks",
    )
    parser.add_argument(
        "--multi-labels",
        default="A,B,C,D",
        help="Expected labels for MultiSelect token health checks",
    )
    parser.add_argument(
        "--hotspot-labels",
        default="A,B",
        help="Expected labels for HotspotCodeCompletion token health checks",
    )
    parser.add_argument(
        "--single-min-percent",
        type=float,
        default=15.0,
        help="Minimum percentage threshold for each SingleSelect label",
    )
    parser.add_argument(
        "--multi-min-percent",
        type=float,
        default=15.0,
        help="Minimum percentage threshold for each MultiSelect token label",
    )
    parser.add_argument(
        "--hotspot-min-percent",
        type=float,
        default=20.0,
        help="Minimum percentage threshold for each Hotspot token label",
    )
    parser.add_argument(
        "--overall-a-max-percent",
        type=float,
        default=45.0,
        help="Maximum allowed overall A-token percentage across option-based items",
    )
    parser.add_argument(
        "--single-a-max-percent",
        type=float,
        default=35.0,
        help="Maximum allowed A percentage for SingleSelect labels",
    )
    parser.add_argument(
        "--multi-a-max-percent",
        type=float,
        default=35.0,
        help="Maximum allowed A percentage for MultiSelect token labels",
    )
    parser.add_argument(
        "--hotspot-a-max-percent",
        type=float,
        default=55.0,
        help="Maximum allowed A percentage for Hotspot token labels",
    )
    parser.add_argument("--acceptance-mode", action="store_true")
    parser.add_argument("--run-context", default="")
    args = parser.parse_args()

    root = Path(args.workspace_root).resolve()
    require_acceptance_context(
        acceptance_mode=bool(args.acceptance_mode),
        run_context_path=(root / args.run_context) if args.run_context.strip() else None,
        script_name="check_answer_distribution_health.py",
        secret=(None if not args.acceptance_mode else os.environ.get(SECRET_ENV_VAR)),
        required_completed_stages=["final_validated"] if args.acceptance_mode else None,
    )
    bank_path = root / args.bank_db
    if not bank_path.exists():
        print(f"HEALTH_CHECK_FAILED missing_file={bank_path.as_posix()}")
        return 2

    rows = read_bank_rows_from_db(bank_path)

    single_counter: Counter[str] = Counter()
    multi_counter: Counter[str] = Counter()
    hotspot_counter: Counter[str] = Counter()
    yes_no_counter: Counter[str] = Counter()
    overall_counter: Counter[str] = Counter()

    for row in rows:
        qtype = (row.get("question_type") or "").strip()
        correct_answers = (row.get("correct_answers") or "").strip()
        letters = LETTER_RE.findall(correct_answers)

        if qtype == "SingleSelect" and letters:
            single_counter[letters[0]] += 1
            overall_counter[letters[0]] += 1
        elif qtype == "MultiSelect":
            for label in letters:
                multi_counter[label] += 1
                overall_counter[label] += 1
        elif qtype == "HotspotCodeCompletion":
            for label in letters:
                hotspot_counter[label] += 1
                overall_counter[label] += 1
        elif qtype == "YesNo":
            yes_no_counter[correct_answers] += 1

    single_labels = [p.strip() for p in args.single_labels.split(",") if p.strip()]
    multi_labels = [p.strip() for p in args.multi_labels.split(",") if p.strip()]
    hotspot_labels = [p.strip() for p in args.hotspot_labels.split(",") if p.strip()]

    single_counts = label_counts_with_defaults(single_counter, single_labels)
    multi_counts = label_counts_with_defaults(multi_counter, multi_labels)
    hotspot_counts = label_counts_with_defaults(hotspot_counter, hotspot_labels)

    single_ok, single_failures = health_check_uniform_min(single_counts, args.single_min_percent)
    multi_ok, multi_failures = health_check_uniform_min(multi_counts, args.multi_min_percent)
    hotspot_ok, hotspot_failures = health_check_uniform_min(hotspot_counts, args.hotspot_min_percent)

    single_total = sum(single_counts.values())
    multi_total = sum(multi_counts.values())
    hotspot_total = sum(hotspot_counts.values())

    single_a_percent = pct(single_counts.get("A", 0), single_total)
    multi_a_percent = pct(multi_counts.get("A", 0), multi_total)
    hotspot_a_percent = pct(hotspot_counts.get("A", 0), hotspot_total)

    single_a_ok = single_a_percent <= args.single_a_max_percent
    multi_a_ok = multi_a_percent <= args.multi_a_max_percent
    hotspot_a_ok = hotspot_a_percent <= args.hotspot_a_max_percent

    overall_total = sum(overall_counter.values())
    overall_a_percent = pct(overall_counter.get("A", 0), overall_total)
    overall_a_ok = overall_a_percent <= args.overall_a_max_percent

    overall_ok = single_ok and multi_ok and hotspot_ok and overall_a_ok and single_a_ok and multi_a_ok and hotspot_a_ok

    print(f"TOTAL_ROWS\t{len(rows)}")

    print("SINGLESELECT_COUNTS")
    for label in single_labels:
        value = single_counts[label]
        print(f"{label}\t{value}\t{pct(value, sum(single_counts.values())):.1f}%")

    print("MULTISELECT_TOKEN_COUNTS")
    for label in multi_labels:
        value = multi_counts[label]
        print(f"{label}\t{value}\t{pct(value, sum(multi_counts.values())):.1f}%")

    print("HOTSPOT_TOKEN_COUNTS")
    for label in hotspot_labels:
        value = hotspot_counts[label]
        print(f"{label}\t{value}\t{pct(value, sum(hotspot_counts.values())):.1f}%")

    print("YESNO_COUNTS")
    yes_count = yes_no_counter.get("Yes", 0)
    no_count = yes_no_counter.get("No", 0)
    yes_no_total = yes_count + no_count
    print(f"Yes\t{yes_count}\t{pct(yes_count, yes_no_total):.1f}%")
    print(f"No\t{no_count}\t{pct(no_count, yes_no_total):.1f}%")

    print("OVERALL_OPTION_TOKEN_COUNTS")
    for label in sorted(overall_counter):
        value = overall_counter[label]
        print(f"{label}\t{value}\t{pct(value, overall_total):.1f}%")

    print("UNDERREPRESENTED_PRIORITY")
    print(f"SingleSelect\t{' > '.join(ordered_underrepresented(single_counts))}")
    print(f"MultiSelect\t{' > '.join(ordered_underrepresented(multi_counts))}")
    print(f"Hotspot\t{' > '.join(ordered_underrepresented(hotspot_counts))}")

    if not single_ok:
        print(f"FAIL_SINGLE\t{'; '.join(single_failures)}")
    if not multi_ok:
        print(f"FAIL_MULTI\t{'; '.join(multi_failures)}")
    if not hotspot_ok:
        print(f"FAIL_HOTSPOT\t{'; '.join(hotspot_failures)}")
    if not overall_a_ok:
        print(f"FAIL_OVERALL_A\tA={overall_a_percent:.1f}% (>{args.overall_a_max_percent:.1f}%)")
    if not single_a_ok:
        print(f"FAIL_SINGLE_A\tA={single_a_percent:.1f}% (>{args.single_a_max_percent:.1f}%)")
    if not multi_a_ok:
        print(f"FAIL_MULTI_A\tA={multi_a_percent:.1f}% (>{args.multi_a_max_percent:.1f}%)")
    if not hotspot_a_ok:
        print(f"FAIL_HOTSPOT_A\tA={hotspot_a_percent:.1f}% (>{args.hotspot_a_max_percent:.1f}%)")

    status = "PASS" if overall_ok else "FAIL"
    print(f"ANSWER_DISTRIBUTION_HEALTH\t{status}")
    return 0 if overall_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
