from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List

from models import Question


@dataclass
class GradeResult:
    is_correct: bool
    expected: str


def _split_tokens(raw: str, separator: str) -> List[str]:
    return [token.strip() for token in raw.split(separator) if token.strip()]


def _parse_mapping(raw: str, pair_separator: str = ";", kv_separator: str = "=") -> Dict[str, str]:
    mapping: Dict[str, str] = {}
    for pair in _split_tokens(raw, pair_separator):
        if kv_separator in pair:
            left, right = pair.split(kv_separator, 1)
            mapping[left.strip()] = right.strip()
    return mapping


def _as_list(value: object) -> List[str]:
    if isinstance(value, list):
        return [str(item).strip() for item in value if str(item).strip()]
    return []


def _as_str_dict(value: object) -> Dict[str, str]:
    if isinstance(value, dict):
        return {str(k).strip(): str(v).strip() for k, v in value.items()}
    return {}


def grade_answer(question: Question, user_answer: object) -> GradeResult:
    question_type = question.question_type
    expected = question.correct_answers

    if question_type in {"SingleSelect", "YesNo"}:
        expected_value = question.correct_answers.strip()
        actual_value = str(user_answer or "").strip()
        return GradeResult(is_correct=(actual_value == expected_value), expected=expected)

    if question_type == "MultiSelect":
        expected_set = set(_split_tokens(question.correct_answers, ";"))
        actual_set = set(_as_list(user_answer))
        return GradeResult(is_correct=(actual_set == expected_set), expected=expected)

    if question_type == "DragDropReorder":
        expected_order = _split_tokens(question.correct_answers, ">")
        actual_order = _as_list(user_answer)
        return GradeResult(is_correct=(actual_order == expected_order), expected=expected)

    if question_type == "DragDropMatching":
        expected_map = _parse_mapping(question.correct_answers, pair_separator=";", kv_separator="-")
        actual_map = _as_str_dict(user_answer)
        return GradeResult(is_correct=(actual_map == expected_map), expected=expected)

    if question_type == "HotspotCodeCompletion":
        expected_map = _parse_mapping(question.correct_answers, pair_separator=";", kv_separator="=")
        actual_map = _as_str_dict(user_answer)
        return GradeResult(is_correct=(actual_map == expected_map), expected=expected)

    return GradeResult(is_correct=False, expected=expected)
