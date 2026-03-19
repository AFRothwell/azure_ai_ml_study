#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import difflib
import os
import re
import sys
from pathlib import Path

SCRIPT_ROOT = Path(__file__).resolve().parents[1]
if str(SCRIPT_ROOT) not in sys.path:
    sys.path.append(str(SCRIPT_ROOT))

from pipeline.runtime_contract import (
    SECRET_ENV_VAR,
    load_policy,
    require_acceptance_context,
)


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
OPTION_RE = re.compile(r"^-\s+([A-Z])\.\s+(.+)$")
YES_NO_OPTION_RE = re.compile(r"^-\s+(Yes|No)\s*$", re.IGNORECASE)
SELF_LABELING_TOKENS = (
    "partially addresses",
    "misses one required constraint",
    "does not best satisfy the constraints",
    "does not satisfy constraints",
    "is not correct",
    "not applicable",
    "conflicts with requirements",
)
STEM_BLOAT_TOKENS = (
    "shared azure ml workspace",
    "strict reliability",
    "compliance and cost constraints",
    "preserves reproducibility and lineage",
    "hidden operational trade-offs",
)
DEFAULT_NEAR_DUP_SEQUENCE_THRESHOLD = 0.90
DEFAULT_NEAR_DUP_JACCARD_THRESHOLD = 0.72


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


def _tokenize(text: str) -> set[str]:
    lowered = re.sub(r"[^a-z0-9\s]", " ", (text or "").lower())
    return {token for token in lowered.split() if token}


def _normalize_for_duplicate(text: str) -> str:
    lowered = (text or "").lower()
    stripped = re.sub(r"[^a-z0-9\s]", " ", lowered)
    return re.sub(r"\s+", " ", stripped).strip()


def _parse_correct_labels(question_type: str, correct_answers: str) -> set[str]:
    if question_type in {"SingleSelect", "MultiSelect", "HotspotCodeCompletion"}:
        return {part.strip() for part in (correct_answers or "").split(";") if part.strip()}
    if question_type == "YesNo":
        normalized = (correct_answers or "").strip().capitalize()
        return {normalized} if normalized in {"Yes", "No"} else set()
    return set()


def _detect_self_labeling(options: list[tuple[str, str]]) -> bool:
    for _, text in options:
        lowered = text.lower()
        if any(token in lowered for token in SELF_LABELING_TOKENS):
            return True
    return False


def _detect_stem_bloat(stem_text: str) -> bool:
    lowered = stem_text.lower()
    return sum(1 for token in STEM_BLOAT_TOKENS if token in lowered) >= 2


def _detect_option_length_signal(options: list[tuple[str, str]], correct_labels: set[str]) -> bool:
    if len(options) < 3 or not correct_labels:
        return False
    correct_lengths = [len((text or "").strip()) for label, text in options if label in correct_labels and (text or "").strip()]
    wrong_lengths = [len((text or "").strip()) for label, text in options if label not in correct_labels and (text or "").strip()]
    if not correct_lengths or not wrong_lengths:
        return False
    max_correct = max(correct_lengths)
    max_wrong = max(wrong_lengths)
    return max_correct >= int(max_wrong * 1.6) and (max_correct - max_wrong) >= 25


def _detect_keyword_leak(stem_text: str, options: list[tuple[str, str]]) -> bool:
    if len(options) < 3:
        return False
    stem_tokens = _tokenize(stem_text)
    if not stem_tokens:
        return False
    overlaps = []
    for _, text in options:
        overlap = len(stem_tokens & _tokenize(text))
        overlaps.append(overlap)
    positives = sum(1 for value in overlaps if value > 0)
    zeros = sum(1 for value in overlaps if value == 0)
    return positives == 1 and zeros >= 2


def _parse_block_context(lines: list[str]) -> tuple[str, list[tuple[str, str]]]:
    stem_lines: list[str] = []
    options: list[tuple[str, str]] = []
    for line in lines:
        stripped = line.strip()
        if not stripped:
            continue
        option_match = OPTION_RE.match(stripped)
        if option_match:
            options.append((option_match.group(1).strip(), option_match.group(2).strip()))
            continue
        yes_no_match = YES_NO_OPTION_RE.match(stripped)
        if yes_no_match:
            label = yes_no_match.group(1).capitalize()
            options.append((label, label))
            continue
        if stripped.endswith(".") and any(stripped.lower().startswith(prefix) for prefix in INSTRUCTION_PREFIXES):
            continue
        if not stripped.startswith("### ") and not stripped.startswith("#### "):
            stem_lines.append(stripped)
    return " ".join(stem_lines).strip(), options


def parse_questions_file(path: Path) -> tuple[set[str], dict[str, list[str]], dict[str, dict[str, object]]]:
    lines = path.read_text(encoding="utf-8").splitlines()
    question_ids: set[str] = set()
    instructions: dict[str, list[str]] = {}
    contexts: dict[str, dict[str, object]] = {}

    current_qid: str | None = None
    block_lines: list[str] = []

    def flush_context() -> None:
        if not current_qid:
            return
        stem_text, options = _parse_block_context(block_lines)
        contexts[current_qid] = {
            "stem_text": stem_text,
            "options": options,
        }

    for line in lines:
        m = QUESTION_ID_RE.match(line.strip())
        if m:
            flush_context()
            current_qid = f"Q{int(m.group(1))}"
            question_ids.add(current_qid)
            block_lines = []
            continue

        if current_qid:
            block_lines.append(line)
            text = line.strip()
            lower = text.lower()
            if text.endswith(".") and any(lower.startswith(prefix) for prefix in INSTRUCTION_PREFIXES):
                instructions.setdefault(current_qid, []).append(text)

    flush_context()
    return question_ids, instructions, contexts


def validate_key_row(
    row: dict[str, str],
    expected_instructions: list[str] | None,
    stage: str,
    context: dict[str, object] | None,
) -> list[str]:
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

    stem_text = str((context or {}).get("stem_text") or "")
    options = list((context or {}).get("options") or [])
    lowered_options = [text.lower() for _, text in options]
    if any("all of the above" in text or "none of the above" in text for text in lowered_options):
        errors.append(f"{qid}: banned option wording detected (all/none of the above)")
    if _detect_self_labeling(options):
        errors.append(f"{qid}: self-labeling distractor phrasing detected")
    if _detect_stem_bloat(stem_text):
        errors.append(f"{qid}: stem-bloat boilerplate detected")
    correct_labels = _parse_correct_labels(qtype, row.get("correct_answers", ""))
    if qtype in {"SingleSelect", "MultiSelect"} and _detect_option_length_signal(options, correct_labels):
        errors.append(f"{qid}: option-length answer signaling detected")
    if qtype in {"SingleSelect", "MultiSelect"} and _detect_keyword_leak(stem_text, options):
        errors.append(f"{qid}: stem keyword-leak pattern detected")

    if stage == "final":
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
    parser.add_argument("--workspace-root", default=".", help="Workspace root used for policy/context resolution")
    parser.add_argument("--questions", required=True, help="Path to question markdown file")
    parser.add_argument("--key", required=True, help="Path to answer key CSV file")
    parser.add_argument("--policy-yaml", default="backend/config/pipeline_policy.yaml")
    parser.add_argument(
        "--stage",
        choices=["shell", "final"],
        default="final",
        help="Validation stage: shell checks structural and anti-pattern rules; final also enforces rationale sections",
    )
    parser.add_argument("--acceptance-mode", action="store_true")
    parser.add_argument("--run-context", default="")
    args = parser.parse_args()

    root = Path(args.workspace_root).resolve()
    questions_path = Path(args.questions)
    key_path = Path(args.key)
    policy_path = root / args.policy_yaml

    required_stages = ["workspace_prepared"]
    if args.stage == "final":
        required_stages = ["shell_validated", "shell_promoted"]
    require_acceptance_context(
        acceptance_mode=bool(args.acceptance_mode),
        run_context_path=(root / args.run_context) if args.run_context.strip() else None,
        script_name="validate_batch.py",
        secret=(None if not args.acceptance_mode else os.environ.get(SECRET_ENV_VAR)),
        required_completed_stages=required_stages if args.acceptance_mode else None,
    )

    if not questions_path.exists() or not key_path.exists():
        print("ERROR: questions or key file does not exist")
        return 2

    question_qids, instruction_by_qid, context_by_qid = parse_questions_file(questions_path)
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
        context = context_by_qid.get(qid)
        errors.extend(validate_key_row(row, expected_instructions, args.stage, context))

    policy = load_policy(policy_path)
    dup_cfg = policy.get("duplicates", {})
    window_cfg = dup_cfg.get("window", {})
    metric_cfg = dup_cfg.get("metrics", {})
    same_section = bool(window_cfg.get("same_section", True))
    same_qtype = bool(window_cfg.get("same_question_type", True))
    ratio_threshold = float(metric_cfg.get("sequence_ratio_threshold", DEFAULT_NEAR_DUP_SEQUENCE_THRESHOLD))
    jaccard_threshold = float(metric_cfg.get("token_jaccard_threshold", DEFAULT_NEAR_DUP_JACCARD_THRESHOLD))

    stem_rows: list[tuple[str, str, str, str]] = []
    for row in rows:
        qid = (row.get("question_id") or "").strip()
        qtype = (row.get("question_type") or "").strip()
        refs = [part.strip() for part in (row.get("subsection_refs") or "").split("|") if part.strip()]
        section = refs[0].split(".")[0] if refs else ""
        stem_text = str((context_by_qid.get(qid) or {}).get("stem_text") or "")
        stem_rows.append((qid, qtype, section, _normalize_for_duplicate(stem_text)))

    for i in range(len(stem_rows)):
        qid_left, qtype_left, section_left, stem_left = stem_rows[i]
        if not stem_left:
            continue
        for j in range(i + 1, len(stem_rows)):
            qid_right, qtype_right, section_right, stem_right = stem_rows[j]
            if not stem_right:
                continue
            if same_qtype and qtype_left != qtype_right:
                continue
            if same_section and section_left != section_right:
                continue
            ratio = difflib.SequenceMatcher(None, stem_left, stem_right).ratio()
            left_tokens = set(stem_left.split())
            right_tokens = set(stem_right.split())
            jaccard = (
                (len(left_tokens & right_tokens) / len(left_tokens | right_tokens))
                if (left_tokens or right_tokens)
                else 1.0
            )
            if ratio >= ratio_threshold or jaccard >= jaccard_threshold:
                errors.append(
                    f"{qid_left}/{qid_right}: near-duplicate stem/intent detected "
                    f"(sequence_ratio={ratio:.3f}, token_jaccard={jaccard:.3f})"
                )

    if errors:
        print("VALIDATION FAILED")
        for err in errors:
            print(f"- {err}")
        return 1

    print("VALIDATION PASSED")
    print(f"Stage: {args.stage}")
    print(f"Checked {len(rows)} answer-key rows against {len(question_qids)} questions")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
