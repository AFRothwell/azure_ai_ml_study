#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import re
from pathlib import Path


QUESTION_ID_RE = re.compile(r"^##\s+Q(\d+)\s*$")
SUBSECTION_REF_RE = re.compile(r"^\d+\.\d+\.\d+$")
NUMBER_WORDS = {
    "one": 1,
    "two": 2,
    "three": 3,
    "four": 4,
    "five": 5,
    "six": 6,
    "seven": 7,
    "eight": 8,
    "nine": 9,
    "ten": 10,
}
INSTRUCTION_PREFIXES = (
    "select ",
    "drag and drop",
    "match each",
    "for each blank",
)


def _normalize_instruction(text: str) -> str:
    return re.sub(r"\s+", " ", text.strip().lower().rstrip("."))


def _validate_subsection_refs(qid: str, raw_refs: str) -> list[str]:
    errors: list[str] = []
    refs = [part.strip() for part in raw_refs.split("|") if part.strip()]
    if not refs:
        errors.append(f"{qid}: subsection_refs is empty")
        return errors

    invalid = [ref for ref in refs if not SUBSECTION_REF_RE.fullmatch(ref)]
    if invalid:
        errors.append(
            f"{qid}: subsection_refs must be pipe-separated x.x.x values (invalid: {', '.join(invalid)})"
        )

    if len(set(refs)) != len(refs):
        errors.append(f"{qid}: subsection_refs contains duplicates")

    return errors


def _parse_required_answer_count(instruction: str) -> int | None:
    digit_match = re.search(r"Select\s+(\d+)\s+answers?\.", instruction, re.IGNORECASE)
    if digit_match:
        return int(digit_match.group(1))

    word_match = re.search(r"Select\s+([A-Za-z]+)\s+answers?\.", instruction, re.IGNORECASE)
    if word_match:
        return NUMBER_WORDS.get(word_match.group(1).lower())

    return None


def parse_questions_file(path: Path) -> tuple[set[str], dict[str, list[str]]]:
    lines = path.read_text(encoding="utf-8").splitlines()
    question_ids: set[str] = set()
    instructions: dict[str, list[str]] = {}

    current_qid: str | None = None
    for line in lines:
        m = QUESTION_ID_RE.match(line.strip())
        if m:
            current_qid = f"Q{int(m.group(1))}"
            question_ids.add(current_qid)
            continue

        if current_qid:
            text = line.strip()
            lower = text.lower()
            if text.endswith(".") and any(lower.startswith(prefix) for prefix in INSTRUCTION_PREFIXES):
                instructions.setdefault(current_qid, []).append(text)

    return question_ids, instructions


def validate_key_row(row: dict[str, str], expected_instructions: list[str] | None) -> list[str]:
    errors: list[str] = []
    qid = row.get("question_id", "")
    qtype = row.get("question_type", "")
    instruction = row.get("selection_instruction", "")
    subsection_refs = row.get("subsection_refs", "")
    rationale_text = row.get("rationale_text", "")
    rationale_links = row.get("rationale_links", "")

    errors.extend(_validate_subsection_refs(qid, subsection_refs))

    try:
        correct_count = int(row.get("correct_count", ""))
    except ValueError:
        errors.append(f"{qid}: correct_count is not an integer")
        return errors

    if expected_instructions:
        matches_exact = instruction in expected_instructions
        matches_normalized = _normalize_instruction(instruction) in {
            _normalize_instruction(candidate) for candidate in expected_instructions
        }
        if not (matches_exact or matches_normalized):
            errors.append(f"{qid}: selection_instruction mismatch (key vs questions file)")

    if qtype in {"SingleSelect", "YesNo"} and correct_count != 1:
        errors.append(f"{qid}: {qtype} must have exactly 1 correct answer")

    if qtype == "MultiSelect":
        if "Select all that apply." in instruction:
            if correct_count < 2:
                errors.append(f"{qid}: MultiSelect with 'Select all that apply.' should have at least 2 correct answers")
        else:
            required = _parse_required_answer_count(instruction)
            if required is not None:
                if correct_count != required:
                    errors.append(f"{qid}: MultiSelect requires exactly {required} correct answers")
            else:
                errors.append(f"{qid}: MultiSelect must use 'Select all that apply.' or explicit count instruction")

    if qtype == "HotspotCodeCompletion":
        answers = row.get("correct_answers", "")
        parts = [p for p in answers.split(";") if p.strip()]
        if len(parts) != correct_count:
            errors.append(f"{qid}: hotspot answer pair count does not match correct_count")
        for part in parts:
            if "=" not in part:
                errors.append(f"{qid}: hotspot answer format must be ___n___=X")
                break

    if qtype == "DragDropMatching":
        answers = row.get("correct_answers", "")
        pairs = [p for p in answers.split(";") if p.strip()]
        if len(pairs) != correct_count:
            errors.append(f"{qid}: matching pair count does not match correct_count")

    if qtype == "DragDropReorder":
        answers = row.get("correct_answers", "")
        order = [p for p in answers.split(">") if p.strip()]
        if len(order) != correct_count:
            errors.append(f"{qid}: reorder sequence count does not match correct_count")

    if not rationale_text.strip():
        errors.append(f"{qid}: rationale_text is required")
    else:
        if "Correct Answer:" not in rationale_text:
            errors.append(f"{qid}: rationale_text missing 'Correct Answer:' section")
        if "Why Correct:" not in rationale_text:
            errors.append(f"{qid}: rationale_text missing 'Why Correct:' section")
        if qtype in {"SingleSelect", "MultiSelect", "YesNo", "DragDropMatching", "DragDropReorder", "HotspotCodeCompletion"}:
            if "Why Others Are Wrong:" not in rationale_text:
                errors.append(f"{qid}: rationale_text missing 'Why Others Are Wrong:' section")
        if "Concept Anchor:" not in rationale_text:
            errors.append(f"{qid}: rationale_text missing 'Concept Anchor:' section")

    if rationale_links is None or not rationale_links.strip():
        errors.append(f"{qid}: rationale_links is required (use [] when no links)")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate answer-key cardinality and format rules for a batch")
    parser.add_argument("--questions", required=True, help="Path to question markdown file")
    parser.add_argument("--key", required=True, help="Path to answer key CSV file")
    args = parser.parse_args()

    questions_path = Path(args.questions)
    key_path = Path(args.key)

    if not questions_path.exists() or not key_path.exists():
        print("ERROR: questions or key file does not exist")
        return 2

    question_qids, instruction_by_qid = parse_questions_file(questions_path)
    errors: list[str] = []

    with key_path.open("r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))

    if not rows:
        print("ERROR: answer key has no rows")
        return 2

    key_qids = {row.get("question_id", "") for row in rows}
    question_qids = set(question_qids)

    missing_in_key = sorted(question_qids - key_qids)
    extra_in_key = sorted(key_qids - question_qids)

    for qid in missing_in_key:
        errors.append(f"{qid}: missing in answer key")
    for qid in extra_in_key:
        errors.append(f"{qid}: present in answer key but missing in questions")

    for row in rows:
        qid = row.get("question_id", "")
        expected_instructions = instruction_by_qid.get(qid)
        errors.extend(validate_key_row(row, expected_instructions))

    if errors:
        print("VALIDATION FAILED")
        for err in errors:
            print(f"- {err}")
        return 1

    print("VALIDATION PASSED")
    print(f"Checked {len(rows)} answer-key rows against {len(question_qids)} questions")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
