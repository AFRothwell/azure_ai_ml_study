#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import math
from pathlib import Path


def read_csv(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    with path.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def build_parent(ids: list[str]) -> dict[str, str]:
    return {item_id: item_id for item_id in ids}


def find(parent: dict[str, str], node: str) -> str:
    while parent[node] != node:
        parent[node] = parent[parent[node]]
        node = parent[node]
    return node


def union(parent: dict[str, str], left: str, right: str) -> None:
    left_root = find(parent, left)
    right_root = find(parent, right)
    if left_root != right_root:
        parent[right_root] = left_root


def keeper_rank(row: dict[str, str]) -> tuple[int, int, str]:
    stem = (row.get("stem_text") or "").strip()
    normalized = (row.get("stem_normalized") or "").strip()
    has_code = 1 if "```" in stem else 0
    richness = len(stem) + len(normalized)
    # Keep deterministic ordering by stable id when scores tie.
    return (has_code, richness, row.get("bank_question_id", ""))


def quality_score(row: dict[str, str]) -> int:
    question_type = (row.get("question_type") or "").strip()
    stem = (row.get("stem_text") or "").strip()
    normalized = (row.get("stem_normalized") or "").strip()
    subsection_refs = (row.get("subsection_refs") or "").strip()

    type_weight = {
        "HotspotCodeCompletion": 20,
        "DragDropReorder": 16,
        "DragDropMatching": 14,
        "MultiSelect": 12,
        "SingleSelect": 10,
        "YesNo": 8,
    }.get(question_type, 8)

    length_score = min(len(normalized), 260) // 10
    code_bonus = 12 if "```" in stem else 0
    multi_subsection_bonus = 6 if "|" in subsection_refs else 0

    return type_weight + length_score + code_bonus + multi_subsection_bonus


def enrich_and_sort_curated_rows(curated_rows: list[dict[str, str]]) -> list[dict[str, str]]:
    rows_with_score: list[tuple[int, dict[str, str]]] = []
    for row in curated_rows:
        score = quality_score(row)
        enriched = dict(row)
        enriched["quality_score"] = str(score)
        rows_with_score.append((score, enriched))

    rows_with_score.sort(
        key=lambda item: (
            -item[0],
            item[1].get("section_number", ""),
            item[1].get("primary_subsection_ref", ""),
            item[1].get("bank_question_id", ""),
        )
    )

    sorted_rows: list[dict[str, str]] = []
    for rank, (_, row) in enumerate(rows_with_score, start=1):
        row["quality_rank"] = str(rank)
        sorted_rows.append(row)

    return sorted_rows


def apply_balanced_top_window(
    rows: list[dict[str, str]],
    balance_window: int,
    section_cap_slack: int,
    type_cap_slack: int,
) -> list[dict[str, str]]:
    if not rows:
        return rows

    top_window = max(0, min(balance_window, len(rows)))
    if top_window == 0:
        return rows

    sections = sorted({(row.get("section_number") or "").strip() for row in rows if (row.get("section_number") or "").strip()})
    types = sorted({(row.get("question_type") or "").strip() for row in rows if (row.get("question_type") or "").strip()})

    section_divisor = max(1, len(sections))
    type_divisor = max(1, len(types))
    section_cap = math.ceil(top_window / section_divisor) + max(0, section_cap_slack)
    type_cap = math.ceil(top_window / type_divisor) + max(0, type_cap_slack)

    selected_top: list[dict[str, str]] = []
    deferred: list[dict[str, str]] = []
    section_counts: dict[str, int] = {}
    type_counts: dict[str, int] = {}

    for row in rows:
        if len(selected_top) >= top_window:
            deferred.append(row)
            continue

        section = (row.get("section_number") or "").strip()
        qtype = (row.get("question_type") or "").strip()
        sec_count = section_counts.get(section, 0)
        typ_count = type_counts.get(qtype, 0)
        if sec_count < section_cap and typ_count < type_cap:
            selected_top.append(row)
            section_counts[section] = sec_count + 1
            type_counts[qtype] = typ_count + 1
        else:
            deferred.append(row)

    if len(selected_top) < top_window:
        still_needed = top_window - len(selected_top)
        selected_top.extend(deferred[:still_needed])
        deferred = deferred[still_needed:]

    selected_ids = {row.get("bank_question_id", "") for row in selected_top}
    remaining_in_original_order = [row for row in rows if row.get("bank_question_id", "") not in selected_ids]
    return selected_top + remaining_in_original_order


def curate_bank(
    bank_rows: list[dict[str, str]],
    smart_pairs: list[dict[str, str]],
) -> tuple[list[dict[str, str]], list[dict[str, str]]]:
    by_id = {row["bank_question_id"]: row for row in bank_rows if row.get("bank_question_id")}
    ids = list(by_id.keys())
    parent = build_parent(ids)

    for pair in smart_pairs:
        left = pair.get("left_bank_question_id", "")
        right = pair.get("right_bank_question_id", "")
        if left in by_id and right in by_id:
            union(parent, left, right)

    components: dict[str, list[str]] = {}
    for item_id in ids:
        root = find(parent, item_id)
        components.setdefault(root, []).append(item_id)

    keep_ids: set[str] = set()
    removal_log: list[dict[str, str]] = []

    # First pass: choose one keeper per smart-duplicate component.
    for component_ids in components.values():
        if len(component_ids) == 1:
            keep_ids.add(component_ids[0])
            continue

        rows = [by_id[item_id] for item_id in component_ids]
        keeper = max(rows, key=keeper_rank)
        keeper_id = keeper["bank_question_id"]
        keep_ids.add(keeper_id)

        for row in rows:
            item_id = row["bank_question_id"]
            if item_id == keeper_id:
                continue
            removal_log.append(
                {
                    "removed_bank_question_id": item_id,
                    "kept_bank_question_id": keeper_id,
                    "reason": "smart_duplicate_component",
                    "removed_subsection_refs": row.get("subsection_refs", ""),
                    "kept_subsection_refs": keeper.get("subsection_refs", ""),
                    "removed_stem_preview": (row.get("stem_text", "") or "").replace("\n", " ")[:180],
                    "kept_stem_preview": (keeper.get("stem_text", "") or "").replace("\n", " ")[:180],
                }
            )

    curated_rows = [row for row in bank_rows if row.get("bank_question_id") in keep_ids]
    return curated_rows, removal_log


def write_csv(path: Path, fieldnames: list[str], rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def main() -> int:
    parser = argparse.ArgumentParser(description="Create curated question bank by removing smart duplicates")
    parser.add_argument("--workspace-root", default=".", help="Workspace root path")
    parser.add_argument(
        "--bank-csv",
        default="azure_ai_ml_question_maker/manifests/reports/question_bank_raw.csv",
        help="Path to consolidated question bank CSV (relative to workspace root)",
    )
    parser.add_argument(
        "--smart-duplicates-csv",
        default="azure_ai_ml_question_maker/manifests/reports/question_bank_duplicates_smart.csv",
        help="Path to smart duplicate CSV (relative to workspace root)",
    )
    parser.add_argument(
        "--out-csv",
        default="azure_ai_ml_question_maker/manifests/question_bank.csv",
        help="Output curated bank CSV path (relative to workspace root)",
    )
    parser.add_argument(
        "--removal-log-csv",
        default="azure_ai_ml_question_maker/manifests/reports/question_bank_curated_removals.csv",
        help="Output removal log CSV path (relative to workspace root)",
    )
    parser.add_argument(
        "--balanced-ranking",
        action="store_true",
        default=True,
        help="Apply section/type balancing within top-ranked window (default: enabled)",
    )
    parser.add_argument(
        "--no-balanced-ranking",
        dest="balanced_ranking",
        action="store_false",
        help="Disable section/type balancing and use pure quality ordering",
    )
    parser.add_argument(
        "--balance-window",
        type=int,
        default=20,
        help="Top-N window where section/type balancing is applied",
    )
    parser.add_argument(
        "--section-cap-slack",
        type=int,
        default=0,
        help="Extra allowance added to per-section cap in balanced window",
    )
    parser.add_argument(
        "--type-cap-slack",
        type=int,
        default=1,
        help="Extra allowance added to per-type cap in balanced window",
    )
    args = parser.parse_args()

    root = Path(args.workspace_root).resolve()
    bank_path = root / args.bank_csv
    smart_path = root / args.smart_duplicates_csv
    out_path = root / args.out_csv
    log_path = root / args.removal_log_csv

    bank_rows = read_csv(bank_path)
    smart_rows = read_csv(smart_path)

    if not bank_rows:
        print("No bank rows found; nothing to curate.")
        return 0

    curated_rows, removal_log = curate_bank(bank_rows, smart_rows)
    curated_rows = enrich_and_sort_curated_rows(curated_rows)
    if args.balanced_ranking:
        curated_rows = apply_balanced_top_window(
            curated_rows,
            balance_window=args.balance_window,
            section_cap_slack=args.section_cap_slack,
            type_cap_slack=args.type_cap_slack,
        )

    for rank, row in enumerate(curated_rows, start=1):
        row["quality_rank"] = str(rank)
        row["rank_strategy"] = "balanced_top_window" if args.balanced_ranking else "quality_only"

    bank_fields = list(bank_rows[0].keys()) + ["quality_score", "quality_rank", "rank_strategy"]
    write_csv(out_path, bank_fields, curated_rows)

    log_fields = [
        "removed_bank_question_id",
        "kept_bank_question_id",
        "reason",
        "removed_subsection_refs",
        "kept_subsection_refs",
        "removed_stem_preview",
        "kept_stem_preview",
    ]
    write_csv(log_path, log_fields, removal_log)

    print(f"WROTE {out_path.as_posix()} (rows={len(curated_rows)})")
    print(f"WROTE {log_path.as_posix()} (removals={len(removal_log)})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
