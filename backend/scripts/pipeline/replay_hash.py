#!/usr/bin/env python3
from __future__ import annotations

import csv
import hashlib
import json
import re
from pathlib import Path
from typing import Any

RATIONALE_MARKERS: list[tuple[str, str]] = [
    ("Correct Answer:", "rationale_correct_answer"),
    ("Why Correct:", "rationale_why_correct"),
    ("Why Others Are Wrong:", "rationale_why_others_wrong"),
    ("Concept Anchor:", "rationale_concept_anchor"),
]


def _normalize_text(value: str) -> str:
    return re.sub(r"\s+", " ", (value or "").strip())


def _normalize_json_payload(raw: str) -> str:
    text = (raw or "").strip()
    if not text:
        return ""
    try:
        payload = json.loads(text)
    except json.JSONDecodeError:
        return _normalize_text(text)
    return json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def _extract_rationale_sections(rationale_text: str) -> dict[str, str]:
    out: dict[str, str] = {
        "rationale_correct_answer": "",
        "rationale_why_correct": "",
        "rationale_why_others_wrong": "",
        "rationale_concept_anchor": "",
    }
    text = rationale_text or ""
    for index, (marker, key) in enumerate(RATIONALE_MARKERS):
        start = text.find(marker)
        if start < 0:
            continue
        s = start + len(marker)
        e = len(text)
        for next_marker, _ in RATIONALE_MARKERS[index + 1 :]:
            p = text.find(next_marker, s)
            if p >= 0 and p < e:
                e = p
        out[key] = _normalize_text(text[s:e])
    return out


def canonical_projection(row: dict[str, str], include_fields: list[str]) -> dict[str, Any]:
    rationale_sections = _extract_rationale_sections(row.get("rationale_text", ""))
    projection: dict[str, Any] = {}
    for field in include_fields:
        field_name = str(field).strip()
        if not field_name:
            continue
        if field_name in rationale_sections:
            projection[field_name] = rationale_sections[field_name]
            continue
        value = row.get(field_name, "")
        if field_name.endswith("_json"):
            projection[field_name] = _normalize_json_payload(value)
        else:
            projection[field_name] = _normalize_text(value)
    return projection


def row_hash(row: dict[str, str], include_fields: list[str]) -> tuple[str, str]:
    projection = canonical_projection(row, include_fields=include_fields)
    serialized = json.dumps(projection, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return hashlib.sha256(serialized.encode("utf-8")).hexdigest(), serialized


def build_hash_rows(rows: list[dict[str, str]], include_fields: list[str]) -> list[dict[str, str]]:
    out: list[dict[str, str]] = []
    for row in rows:
        bank_question_id = (row.get("bank_question_id") or "").strip()
        if not bank_question_id:
            continue
        digest, serialized = row_hash(row, include_fields=include_fields)
        out.append(
            {
                "bank_question_id": bank_question_id,
                "replay_hash": digest,
                "replay_projection_json": serialized,
            }
        )
    out.sort(key=lambda item: item["bank_question_id"])
    return out


def index_hash_rows(rows: list[dict[str, str]]) -> dict[str, str]:
    return {
        (row.get("bank_question_id") or "").strip(): (row.get("replay_hash") or "").strip()
        for row in rows
        if (row.get("bank_question_id") or "").strip()
    }


def compare_hash_maps(
    baseline: dict[str, str],
    candidate: dict[str, str],
) -> list[dict[str, str]]:
    mismatches: list[dict[str, str]] = []
    ids = sorted(set(baseline) | set(candidate))
    for qid in ids:
        left = baseline.get(qid, "")
        right = candidate.get(qid, "")
        if left and right and left == right:
            continue
        reason = "hash_mismatch"
        if left and not right:
            reason = "missing_candidate_hash"
        elif right and not left:
            reason = "missing_baseline_hash"
        mismatches.append(
            {
                "bank_question_id": qid,
                "baseline_hash": left,
                "candidate_hash": right,
                "reason": reason,
            }
        )
    return mismatches


def write_csv(path: Path, fieldnames: list[str], rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

