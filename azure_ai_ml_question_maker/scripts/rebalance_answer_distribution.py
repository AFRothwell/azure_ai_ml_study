#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import re
from collections import Counter
from pathlib import Path


QUESTION_HEADER_RE = re.compile(r"^##\s+Q(\d+)\s*$")
OPTION_RE = re.compile(r"^(\s*)-\s+([A-Z])\.\s+(.*)$")
HOTSPOT_BLANK_RE = re.compile(r"^-\s+(___\d+___)\s*$")
LETTER_RE = re.compile(r"\b([A-Z])\b")
HOTSPOT_PAIR_RE = re.compile(r"(___\d+___)\s*=\s*([A-Z])")


def parse_qid(question_id: str) -> int:
    return int(question_id.strip().lstrip("Q"))


def split_blocks(lines: list[str]) -> tuple[list[str], dict[str, list[str]], list[str]]:
    preamble: list[str] = []
    blocks: dict[str, list[str]] = {}
    order: list[str] = []

    current_qid: str | None = None
    current_lines: list[str] = []

    for line in lines:
        m = QUESTION_HEADER_RE.match(line)
        if m:
            if current_qid is not None:
                blocks[current_qid] = current_lines
            else:
                preamble = current_lines
            current_qid = f"Q{int(m.group(1))}"
            order.append(current_qid)
            current_lines = [line]
            continue

        current_lines.append(line)

    if current_qid is not None:
        blocks[current_qid] = current_lines
    else:
        preamble = current_lines

    return preamble, blocks, order


def choose_least_used(available: list[str], counts: Counter[str]) -> str:
    return min(sorted(available), key=lambda label: (counts[label], label))


def choose_least_used_subset(available: list[str], size: int, counts: Counter[str]) -> list[str]:
    ordered = sorted(available, key=lambda label: (counts[label], label))
    return sorted(ordered[:size])


def apply_mapping_to_option_lines(
    block_lines: list[str],
    option_line_indexes: list[int],
    old_to_new: dict[str, str],
) -> None:
    label_to_text: dict[str, tuple[str, str]] = {}
    for idx in option_line_indexes:
        m = OPTION_RE.match(block_lines[idx])
        if not m:
            continue
        indent, label, text = m.group(1), m.group(2), m.group(3)
        label_to_text[label] = (indent, text)

    new_label_to_text: dict[str, tuple[str, str]] = {}
    for old_label, new_label in old_to_new.items():
        if old_label in label_to_text:
            new_label_to_text[new_label] = label_to_text[old_label]

    for idx in option_line_indexes:
        m = OPTION_RE.match(block_lines[idx])
        if not m:
            continue
        indent, label, _ = m.group(1), m.group(2), m.group(3)
        if label in new_label_to_text:
            new_indent, new_text = new_label_to_text[label]
            use_indent = new_indent if new_indent is not None else indent
            block_lines[idx] = f"{use_indent}- {label}. {new_text}"


def build_old_to_new_mapping(old_labels: list[str], old_correct: list[str], new_correct: list[str]) -> dict[str, str]:
    old_correct_set = set(old_correct)
    new_correct_set = set(new_correct)

    old_only = sorted(old_correct_set - new_correct_set)
    new_only = sorted(new_correct_set - old_correct_set)
    unchanged = sorted(set(old_labels) & old_correct_set & new_correct_set)

    mapping: dict[str, str] = {}
    for label in unchanged:
        mapping[label] = label

    for left, right in zip(old_only, new_only):
        mapping[left] = right

    remaining_old = [label for label in old_labels if label not in mapping]
    remaining_new = [label for label in old_labels if label not in mapping.values()]
    for old_label, new_label in zip(remaining_old, remaining_new):
        mapping[old_label] = new_label

    return mapping


def update_correct_answer_segment(rationale_text: str, replacement: str) -> str:
    marker = "Correct Answer:"
    why_marker = " | Why Correct:"
    if marker not in rationale_text or why_marker not in rationale_text:
        return rationale_text
    start = rationale_text.index(marker) + len(marker)
    end = rationale_text.find(why_marker, start)
    if end == -1:
        return rationale_text
    return rationale_text[:start] + f" {replacement}" + rationale_text[end:]


def parse_single_or_multi_options(block_lines: list[str]) -> tuple[list[int], list[str]]:
    option_indexes: list[int] = []
    labels: list[str] = []
    for idx, line in enumerate(block_lines):
        m = OPTION_RE.match(line)
        if not m:
            continue
        indent, label, _ = m.group(1), m.group(2), m.group(3)
        if indent == "":
            option_indexes.append(idx)
            labels.append(label)
    return option_indexes, labels


def parse_hotspot_blank_options(block_lines: list[str]) -> dict[str, list[int]]:
    blank_to_indexes: dict[str, list[int]] = {}
    current_blank: str | None = None
    for idx, line in enumerate(block_lines):
        blank_match = HOTSPOT_BLANK_RE.match(line)
        if blank_match:
            current_blank = blank_match.group(1)
            blank_to_indexes.setdefault(current_blank, [])
            continue

        m = OPTION_RE.match(line)
        if current_blank and m:
            indent, _, _ = m.group(1), m.group(2), m.group(3)
            if indent.startswith("  "):
                blank_to_indexes[current_blank].append(idx)
            elif indent == "":
                current_blank = None
    return blank_to_indexes


def rebalance_batch(question_path: Path, key_path: Path) -> tuple[int, int, int]:
    with key_path.open("r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
        fieldnames = list(rows[0].keys()) if rows else []

    lines = question_path.read_text(encoding="utf-8").splitlines()
    preamble, blocks, order = split_blocks(lines)

    row_by_qid = {row.get("question_id", ""): row for row in rows}
    has_rationale_text = "rationale_text" in fieldnames

    single_counts: Counter[str] = Counter()
    multi_counts: Counter[str] = Counter()
    hotspot_counts: Counter[str] = Counter()

    single_changes = 0
    multi_changes = 0
    hotspot_changes = 0

    for qid in order:
        row = row_by_qid.get(qid)
        block = blocks.get(qid)
        if not row or not block:
            continue

        qtype = (row.get("question_type") or "").strip()
        correct_answers = (row.get("correct_answers") or "").strip()

        if qtype == "SingleSelect":
            option_indexes, labels = parse_single_or_multi_options(block)
            if len(labels) < 2:
                continue

            letters = LETTER_RE.findall(correct_answers)
            if not letters:
                continue
            old_correct = letters[0]
            if old_correct not in labels:
                continue

            new_correct = choose_least_used(labels, single_counts)
            for label in labels:
                single_counts[label] += 0
            single_counts[new_correct] += 1

            if new_correct == old_correct:
                continue

            mapping = {label: label for label in labels}
            mapping[old_correct], mapping[new_correct] = new_correct, old_correct
            apply_mapping_to_option_lines(block, option_indexes, mapping)
            row["correct_answers"] = new_correct
            if has_rationale_text:
                row["rationale_text"] = update_correct_answer_segment(row.get("rationale_text", ""), new_correct)
            single_changes += 1

        elif qtype == "MultiSelect":
            option_indexes, labels = parse_single_or_multi_options(block)
            if len(labels) < 2:
                continue

            old_correct = sorted([letter for letter in LETTER_RE.findall(correct_answers) if letter in labels])
            if not old_correct:
                continue

            target_correct = choose_least_used_subset(labels, len(old_correct), multi_counts)
            for label in labels:
                multi_counts[label] += 0
            for label in target_correct:
                multi_counts[label] += 1

            if old_correct == target_correct:
                continue

            mapping = build_old_to_new_mapping(labels, old_correct, target_correct)
            apply_mapping_to_option_lines(block, option_indexes, mapping)

            row["correct_answers"] = ";".join(target_correct)
            if has_rationale_text:
                row["rationale_text"] = update_correct_answer_segment(
                    row.get("rationale_text", ""),
                    " ".join(target_correct),
                )
            multi_changes += 1

        elif qtype == "HotspotCodeCompletion":
            blank_to_indexes = parse_hotspot_blank_options(block)
            pairs = HOTSPOT_PAIR_RE.findall(correct_answers)
            if not pairs:
                continue

            pair_map = {blank: answer for blank, answer in pairs}
            changed = False

            for blank, option_indexes in blank_to_indexes.items():
                labels: list[str] = []
                for idx in option_indexes:
                    m = OPTION_RE.match(block[idx])
                    if m:
                        labels.append(m.group(2))
                if len(labels) < 2:
                    continue

                old_correct = pair_map.get(blank)
                if not old_correct or old_correct not in labels:
                    continue

                new_correct = choose_least_used(labels, hotspot_counts)
                for label in labels:
                    hotspot_counts[label] += 0
                hotspot_counts[new_correct] += 1

                if new_correct == old_correct:
                    continue

                mapping = {label: label for label in labels}
                mapping[old_correct], mapping[new_correct] = new_correct, old_correct
                apply_mapping_to_option_lines(block, option_indexes, mapping)
                pair_map[blank] = new_correct
                changed = True

            if changed:
                ordered_blanks = sorted(pair_map.keys(), key=lambda b: int(re.sub(r"\D", "", b) or 0))
                new_pairs = [f"{blank}={pair_map[blank]}" for blank in ordered_blanks]
                row["correct_answers"] = ";".join(new_pairs)
                if has_rationale_text:
                    row["rationale_text"] = update_correct_answer_segment(
                        row.get("rationale_text", ""),
                        " ".join(new_pairs),
                    )
                hotspot_changes += 1

    rebuilt_lines: list[str] = []
    rebuilt_lines.extend(preamble)
    for qid in order:
        rebuilt_lines.extend(blocks[qid])

    question_path.write_text("\n".join(rebuilt_lines) + "\n", encoding="utf-8")

    with key_path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    return single_changes, multi_changes, hotspot_changes


def main() -> int:
    parser = argparse.ArgumentParser(description="Rebalance answer-label distribution in batch files")
    parser.add_argument("--workspace-root", default=".", help="Workspace root path")
    parser.add_argument(
        "--batches-dir",
        default="azure_ai_ml_question_maker/batches",
        help="Batches directory relative to workspace root",
    )
    args = parser.parse_args()

    root = Path(args.workspace_root).resolve()
    batches_dir = root / args.batches_dir

    question_files = sorted(batches_dir.glob("*_questions.md"))
    if not question_files:
        print("No batch question files found.")
        return 0

    total_single = 0
    total_multi = 0
    total_hotspot = 0

    for question_path in question_files:
        key_path = question_path.with_name(question_path.name.replace("_questions.md", "_answer_key.csv"))
        if not key_path.exists():
            continue

        single_changes, multi_changes, hotspot_changes = rebalance_batch(question_path, key_path)
        total_single += single_changes
        total_multi += multi_changes
        total_hotspot += hotspot_changes

    print(
        "REBALANCED "
        f"SingleSelect={total_single} MultiSelect={total_multi} HotspotCodeCompletion={total_hotspot}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
