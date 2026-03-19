#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import re
import sys
from dataclasses import dataclass
from difflib import SequenceMatcher
from pathlib import Path
from typing import Iterable


QUESTION_HEADER_RE = re.compile(r"^##\s+Q(\d+)\s*$", re.MULTILINE)
SUBSECTION_LINE_RE = re.compile(r"^Sub-subsection\s+(\d+\.\d+\.\d+):\s+(.+)$", re.IGNORECASE)
INSTRUCTION_PREFIXES = ("select ", "drag and drop", "match each", "for each blank")
OPTION_LINE_RE = re.compile(r"^-\s+([A-Z])\.\s+(.+)$")
YES_NO_LINE_RE = re.compile(r"^-\s+(Yes|No)\s*$", re.IGNORECASE)


@dataclass
class QuestionRecord:
    batch_id: str
    source_question_file: str
    source_key_file: str
    rationale_text: str
    rationale_links: str
    question_id: str
    bank_question_id: str
    question_type: str
    selection_instruction: str
    correct_answers: str
    correct_count: str
    subsection_refs: str
    primary_subsection_ref: str
    section_number: str
    subsection_titles: str
    stem_text: str
    stem_normalized: str


def normalize_text(text: str) -> str:
    lowered = text.lower()
    lowered = re.sub(r"`+", " ", lowered)
    lowered = re.sub(r"[^a-z0-9\s]", " ", lowered)
    lowered = re.sub(r"\s+", " ", lowered).strip()
    return lowered


def extract_question_blocks(markdown: str) -> list[tuple[str, str]]:
    matches = list(QUESTION_HEADER_RE.finditer(markdown))
    blocks: list[tuple[str, str]] = []
    for idx, m in enumerate(matches):
        qnum = m.group(1)
        start = m.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(markdown)
        body = markdown[start:end].strip()
        blocks.append((f"Q{int(qnum)}", body))
    return blocks


def find_selection_instruction(lines: list[str]) -> str:
    for line in lines:
        text = line.strip()
        if not text or not text.endswith("."):
            continue
        if text.lower().startswith(INSTRUCTION_PREFIXES):
            return text
    return ""


def extract_subsections(lines: list[str]) -> tuple[list[str], list[str]]:
    refs: list[str] = []
    titles: list[str] = []
    for line in lines:
        match = SUBSECTION_LINE_RE.match(line.strip())
        if match:
            refs.append(match.group(1))
            titles.append(match.group(2).strip())
    return refs, titles


def extract_stem(lines: list[str], selection_instruction: str) -> str:
    stem_lines: list[str] = []
    for line in lines:
        stripped = line.strip()
        if SUBSECTION_LINE_RE.match(stripped):
            continue
        if selection_instruction and stripped == selection_instruction:
            break
        if stripped.startswith("- "):
            continue
        stem_lines.append(line)

    stem = "\n".join(stem_lines).strip()
    stem = re.sub(r"\n{3,}", "\n\n", stem)
    return stem


def fallback_prompt_line(lines: list[str]) -> str:
    for line in lines:
        stripped = line.strip()
        if not stripped:
            continue
        if SUBSECTION_LINE_RE.match(stripped):
            continue
        if stripped.startswith("- "):
            continue
        if stripped.startswith("```"):
            continue
        if stripped.lower().startswith("items:") or stripped.lower().startswith("targets:"):
            continue
        return stripped
    return ""


def extract_options(lines: list[str]) -> list[dict[str, str]]:
    options: list[dict[str, str]] = []
    for line in lines:
        stripped = line.strip()
        match = OPTION_LINE_RE.match(stripped)
        if match:
            options.append({"label": match.group(1), "text": match.group(2).strip()})
            continue

        yn_match = YES_NO_LINE_RE.match(stripped)
        if yn_match:
            text = yn_match.group(1).strip().capitalize()
            options.append({"label": text, "text": text})

    return options


def parse_correct_tokens(question_type: str, correct_answers: str) -> set[str]:
    if question_type in {"SingleSelect", "MultiSelect"}:
        return {token.strip() for token in correct_answers.split(";") if token.strip()}
    if question_type == "YesNo":
        value = correct_answers.strip().capitalize()
        return {value} if value else set()
    return set()


def read_answer_key(path: Path) -> dict[str, dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    return {row["question_id"]: row for row in rows}


def default_rationale_text(
    question_type: str,
    correct_answers: str,
    subsection_titles: list[str],
    selection_instruction: str,
    stem_text: str,
    options: list[dict[str, str]],
) -> str:
    topic = " | ".join(subsection_titles).strip() or "the referenced syllabus topic"
    correct = correct_answers.strip() or "the recorded key"
    qtype = question_type or "question"
    instruction = selection_instruction.strip() or "the selection instruction"

    parts: list[str] = []
    parts.append(f"Correct Answer: {correct}")
    parts.append(
        "Why Correct: "
        f"This answer is consistent with {qtype} requirements ('{instruction}') and aligns with the Azure AI/ML concept in {topic}."
    )

    if question_type in {"SingleSelect", "MultiSelect", "YesNo"} and options:
        correct_tokens = parse_correct_tokens(question_type, correct_answers)
        wrong_options = [opt for opt in options if opt.get("label", "") not in correct_tokens]
        if wrong_options:
            wrong_lines: list[str] = []
            for option in wrong_options:
                label = option.get("label", "").strip()
                text = option.get("text", "").strip()
                wrong_lines.append(
                    f"- {label}: '{text}' does not best satisfy the constraints in the stem for {topic}."
                )
            parts.append("Why Others Are Wrong:\n" + "\n".join(wrong_lines))
        else:
            parts.append("Why Others Are Wrong: Not applicable for this keyed response.")
    else:
        parts.append(
            "Why Others Are Wrong: "
            f"Alternative mappings/orders/placeholders conflict with the keyed structure for this {qtype.lower()} item."
        )

    stem_preview = re.sub(r"\s+", " ", stem_text.strip())[:180]
    concept_anchor = (
        f"Concept Anchor: For {topic}, choose the option pattern that satisfies the operational constraints in the prompt"
    )
    if stem_preview:
        concept_anchor += f" (prompt focus: {stem_preview})."
    else:
        concept_anchor += "."
    parts.append(concept_anchor)

    return "\n\n".join(parts)


def build_records(batches_dir: Path) -> list[QuestionRecord]:
    records: list[QuestionRecord] = []
    question_files = sorted(batches_dir.glob("*_questions.md"), key=lambda p: p.name)

    for q_file in question_files:
        key_file = q_file.with_name(q_file.name.replace("_questions.md", "_answer_key.csv"))
        if not key_file.exists():
            continue

        batch_id = q_file.name.replace("_questions.md", "")
        markdown = q_file.read_text(encoding="utf-8")
        blocks = extract_question_blocks(markdown)
        answer_map = read_answer_key(key_file)

        for qid, body in blocks:
            if qid not in answer_map:
                continue

            lines = body.splitlines()
            subsections, subsection_titles = extract_subsections(lines)
            options = extract_options(lines)
            selection_instruction = find_selection_instruction(lines)
            stem_text = extract_stem(lines, selection_instruction)
            if not stem_text:
                stem_text = fallback_prompt_line(lines)
            normalized_stem = normalize_text(stem_text)

            key_row = answer_map[qid]
            subsection_refs = key_row.get("subsection_refs", "")
            primary_ref = subsection_refs.split("|")[0].strip() if subsection_refs.strip() else ""
            section_number = primary_ref.split(".")[0] if primary_ref else ""
            question_type = key_row.get("question_type", "")
            selection_instruction = key_row.get("selection_instruction", "")
            correct_answers = key_row.get("correct_answers", "")

            rationale_text = (key_row.get("rationale_text", "") or "").strip()
            if not rationale_text:
                rationale_text = default_rationale_text(
                    question_type=question_type,
                    correct_answers=correct_answers,
                    subsection_titles=subsection_titles,
                    selection_instruction=selection_instruction,
                    stem_text=stem_text,
                    options=options,
                )

            rationale_links = (key_row.get("rationale_links", "") or "").strip()
            if not rationale_links:
                rationale_links = "[]"

            records.append(
                QuestionRecord(
                    batch_id=batch_id,
                    source_question_file=q_file.as_posix(),
                    source_key_file=key_file.as_posix(),
                    rationale_text=rationale_text,
                    rationale_links=rationale_links,
                    question_id=qid,
                    bank_question_id=f"{batch_id}::{qid}",
                    question_type=question_type,
                    selection_instruction=selection_instruction,
                    correct_answers=correct_answers,
                    correct_count=key_row.get("correct_count", ""),
                    subsection_refs=subsection_refs,
                    primary_subsection_ref=primary_ref,
                    section_number=section_number,
                    subsection_titles=" | ".join(subsection_titles),
                    stem_text=stem_text,
                    stem_normalized=normalized_stem,
                )
            )

    return records


def write_question_bank(records: list[QuestionRecord], out_path: Path) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = [
        "bank_question_id",
        "batch_id",
        "question_id",
        "rationale_text",
        "rationale_links",
        "question_type",
        "selection_instruction",
        "correct_answers",
        "correct_count",
        "subsection_refs",
        "primary_subsection_ref",
        "section_number",
        "subsection_titles",
        "source_question_file",
        "source_key_file",
        "stem_text",
        "stem_normalized",
    ]

    with out_path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for record in records:
            writer.writerow({
                "bank_question_id": record.bank_question_id,
                "batch_id": record.batch_id,
                "question_id": record.question_id,
                "rationale_text": record.rationale_text,
                "rationale_links": record.rationale_links,
                "question_type": record.question_type,
                "selection_instruction": record.selection_instruction,
                "correct_answers": record.correct_answers,
                "correct_count": record.correct_count,
                "subsection_refs": record.subsection_refs,
                "primary_subsection_ref": record.primary_subsection_ref,
                "section_number": record.section_number,
                "subsection_titles": record.subsection_titles,
                "source_question_file": record.source_question_file,
                "source_key_file": record.source_key_file,
                "stem_text": record.stem_text,
                "stem_normalized": record.stem_normalized,
            })


def write_exact_duplicates(records: list[QuestionRecord], out_path: Path) -> int:
    grouped: dict[str, list[QuestionRecord]] = {}
    for record in records:
        key = record.stem_normalized
        if not key:
            continue
        grouped.setdefault(key, []).append(record)

    duplicate_groups = [items for items in grouped.values() if len(items) > 1]

    with out_path.open("w", encoding="utf-8", newline="") as f:
        fieldnames = ["dup_group_id", "bank_question_id", "batch_id", "question_id", "question_type", "subsection_refs", "stem_normalized"]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for idx, group in enumerate(duplicate_groups, start=1):
            gid = f"EXACT-{idx:03d}"
            for record in group:
                writer.writerow({
                    "dup_group_id": gid,
                    "bank_question_id": record.bank_question_id,
                    "batch_id": record.batch_id,
                    "question_id": record.question_id,
                    "question_type": record.question_type,
                    "subsection_refs": record.subsection_refs,
                    "stem_normalized": record.stem_normalized,
                })

    return len(duplicate_groups)


def token_set(text: str) -> set[str]:
    return {t for t in text.split() if t}


def smart_duplicate_pairs(records: list[QuestionRecord], ratio_threshold: float, jaccard_threshold: float) -> list[dict[str, str]]:
    pairs: list[dict[str, str]] = []

    for i in range(len(records)):
        left = records[i]
        if not left.stem_normalized:
            continue
        left_tokens = token_set(left.stem_normalized)
        for j in range(i + 1, len(records)):
            right = records[j]
            if not right.stem_normalized:
                continue
            if left.bank_question_id == right.bank_question_id:
                continue
            if left.question_type != right.question_type:
                continue

            ratio = SequenceMatcher(None, left.stem_normalized, right.stem_normalized).ratio()
            if ratio < ratio_threshold:
                continue

            right_tokens = token_set(right.stem_normalized)
            union = left_tokens | right_tokens
            if not union:
                continue
            jaccard = len(left_tokens & right_tokens) / len(union)
            if jaccard < jaccard_threshold:
                continue

            pairs.append(
                {
                    "left_bank_question_id": left.bank_question_id,
                    "right_bank_question_id": right.bank_question_id,
                    "left_subsection_refs": left.subsection_refs,
                    "right_subsection_refs": right.subsection_refs,
                    "left_question_type": left.question_type,
                    "right_question_type": right.question_type,
                    "similarity_ratio": f"{ratio:.4f}",
                    "jaccard_tokens": f"{jaccard:.4f}",
                    "left_stem_preview": left.stem_text.replace("\n", " ")[:180],
                    "right_stem_preview": right.stem_text.replace("\n", " ")[:180],
                }
            )

    return pairs


def write_smart_duplicates(rows: Iterable[dict[str, str]], out_path: Path) -> int:
    rows = list(rows)
    fieldnames = [
        "left_bank_question_id",
        "right_bank_question_id",
        "left_subsection_refs",
        "right_subsection_refs",
        "left_question_type",
        "right_question_type",
        "similarity_ratio",
        "jaccard_tokens",
        "left_stem_preview",
        "right_stem_preview",
    ]

    with out_path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    return len(rows)


def resolve_batches_dir(root: Path) -> Path:
    candidates = [
        root / "backend" / "batches",
        # Legacy layout fallback
        root / "azure_ai_ml_question_maker" / "batches",
    ]
    for path in candidates:
        if path.exists():
            return path
    return candidates[0]


def main() -> int:
    parser = argparse.ArgumentParser(description="[LEGACY] Build question_bank_raw.csv and duplicate reports from batch files")
    parser.add_argument("--workspace-root", default=".", help="Workspace root path")
    parser.add_argument("--ratio-threshold", type=float, default=0.90, help="SequenceMatcher ratio threshold for smart duplicates")
    parser.add_argument("--jaccard-threshold", type=float, default=0.72, help="Token Jaccard threshold for smart duplicates")
    parser.add_argument(
        "--reports-dir",
        default="backend/reports",
        help="Output reports directory relative to workspace root",
    )
    parser.add_argument(
        "--suppress-legacy-warning",
        action="store_true",
        help="Suppress legacy deprecation warning",
    )
    args = parser.parse_args()

    if not args.suppress_legacy_warning:
        print(
            "LEGACY_WARNING build_question_bank.py is batch-first compatibility tooling; canonical workflow is DB-first via sync_question_bank_to_sqlite.py",
            file=sys.stderr,
        )
    root = Path(args.workspace_root).resolve()
    batches_dir = resolve_batches_dir(root)

    records = build_records(batches_dir)
    if not records:
        print("No question records found; nothing to write.")
        return 0

    reports_dir = root / args.reports_dir
    bank_csv = reports_dir / "question_bank_raw.csv"
    exact_csv = reports_dir / "question_bank_duplicates_exact.csv"
    smart_csv = reports_dir / "question_bank_duplicates_smart.csv"

    write_question_bank(records, bank_csv)
    exact_group_count = write_exact_duplicates(records, exact_csv)
    smart_rows = smart_duplicate_pairs(records, args.ratio_threshold, args.jaccard_threshold)
    smart_pair_count = write_smart_duplicates(smart_rows, smart_csv)

    print(f"WROTE {bank_csv.as_posix()} ({len(records)} rows)")
    print(f"WROTE {exact_csv.as_posix()} (duplicate groups={exact_group_count})")
    print(f"WROTE {smart_csv.as_posix()} (smart pairs={smart_pair_count})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
