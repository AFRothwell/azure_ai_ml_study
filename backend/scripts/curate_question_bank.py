#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import math
import os
import sqlite3
import sys
from datetime import datetime, timezone
from pathlib import Path

SCRIPT_ROOT = Path(__file__).resolve().parent
if str(SCRIPT_ROOT) not in sys.path:
    sys.path.append(str(SCRIPT_ROOT))

from pipeline.replay_hash import build_hash_rows
from pipeline.runtime_contract import SECRET_ENV_VAR, load_policy, require_acceptance_context


DEFAULT_CRITICAL_WARNING_CODES = [
    "THIN_WHY_CORRECT",
    "THIN_WHY_OTHERS_WRONG",
    "THIN_CONCEPT_ANCHOR",
    "GENERIC_EXPLANATION_PHRASES",
    "MISSING_EXAMPLE",
    "MISSING_FAILURE_MODE",
    "MISSING_LONGHAND_SECTION",
    "MISSING_SHORTHAND_SECTION",
    "THROWAWAY_DISTRACTOR",
]
SHELL_HARD_FAIL_CODES = {
    "KEY_CARDINALITY_MISMATCH",
    "NONEXISTENT_OPTION_LABEL_REFERENCED",
}


def connect_db(db_path: Path) -> sqlite3.Connection:
    conn = sqlite3.connect(db_path)
    conn.execute("PRAGMA foreign_keys = ON")
    conn.execute("PRAGMA busy_timeout = 5000")
    conn.execute("PRAGMA journal_mode = WAL")
    return conn


def read_csv(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    with path.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def ensure_report_file_store_table(conn: sqlite3.Connection) -> None:
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS report_file_store (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            file_path TEXT NOT NULL UNIQUE,
            file_name TEXT NOT NULL,
            file_ext TEXT NOT NULL,
            content TEXT NOT NULL,
            sha256 TEXT NOT NULL,
            byte_size INTEGER NOT NULL,
            imported_utc TEXT NOT NULL
        )
        """
    )


def upsert_report_file_store(conn: sqlite3.Connection, workspace_root: Path, file_path: Path, content: str) -> None:
    ensure_report_file_store_table(conn)
    rel_path = file_path.relative_to(workspace_root).as_posix()
    sha256 = hashlib.sha256(content.encode("utf-8")).hexdigest()
    imported_utc = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    conn.execute(
        """
        INSERT INTO report_file_store (
            file_path, file_name, file_ext, content, sha256, byte_size, imported_utc
        ) VALUES (?, ?, ?, ?, ?, ?, ?)
        ON CONFLICT(file_path) DO UPDATE SET
            file_name=excluded.file_name,
            file_ext=excluded.file_ext,
            content=excluded.content,
            sha256=excluded.sha256,
            byte_size=excluded.byte_size,
            imported_utc=excluded.imported_utc
        """,
        (
            rel_path,
            file_path.name,
            file_path.suffix.lower(),
            content,
            sha256,
            len(content.encode("utf-8")),
            imported_utc,
        ),
    )


def read_csv_from_report_store(conn: sqlite3.Connection, workspace_root: Path, file_path: Path) -> list[dict[str, str]]:
    rel_path = file_path.relative_to(workspace_root).as_posix()
    try:
        row = conn.execute(
            "SELECT content FROM report_file_store WHERE file_path = ?",
            (rel_path,),
        ).fetchone()
    except sqlite3.OperationalError:
        return []
    if not row or not row[0]:
        return []
    return list(csv.DictReader(io.StringIO(row[0])))


def read_bank_rows_from_db(conn: sqlite3.Connection) -> list[dict[str, str]]:
    conn.row_factory = sqlite3.Row
    rows = conn.execute(
        """
        SELECT
            bank_question_id,
            batch_id,
            question_id,
            rationale_text,
            rationale_links,
            question_type,
            selection_instruction,
            correct_answers,
            COALESCE(correct_count, '') AS correct_count,
            subsection_refs,
            primary_subsection_ref,
            section_number,
            subsection_titles,
            source_question_file,
            source_key_file,
            stem_text,
            stem_normalized,
            COALESCE(main_options_json, '') AS main_options_json,
            COALESCE(matching_items_json, '') AS matching_items_json,
            COALESCE(matching_targets_json, '') AS matching_targets_json,
            COALESCE(hotspot_placeholders_json, '') AS hotspot_placeholders_json,
            COALESCE(quality_score, '') AS quality_score,
            COALESCE(quality_rank, '') AS quality_rank,
            COALESCE(rank_strategy, '') AS rank_strategy
        FROM questions
        ORDER BY
            CASE WHEN quality_rank IS NULL THEN 999999 ELSE quality_rank END,
            bank_question_id
        """
    ).fetchall()
    return [{key: ("" if row[key] is None else str(row[key])) for key in row.keys()} for row in rows]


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


def parse_int(value: str | None, default: int = 0) -> int:
    raw = (value or "").strip()
    if not raw:
        return default
    try:
        return int(raw)
    except ValueError:
        return default


def parse_bool(value: str | None) -> bool:
    normalized = (value or "").strip().lower()
    return normalized in {"1", "true", "yes", "y"}


def split_codes(value: str | None) -> list[str]:
    return [part.strip() for part in (value or "").split("|") if part.strip()]


def parse_code_list(raw: str, fallback: list[str]) -> set[str]:
    if not raw.strip():
        return set(fallback)
    return {part.strip() for part in raw.split(",") if part.strip()}


def warning_heavy(codes: list[str], threshold: int, critical_codes: set[str]) -> bool:
    if any(code in critical_codes for code in codes):
        return True
    return len(codes) >= threshold


def compute_routing_target(
    difficulty_pass: bool,
    anti_patterns: str,
    content_passed: bool,
    content_hard_codes: list[str],
    content_warning_codes: list[str],
    content_warning_heavy: bool,
    critical_codes: set[str],
) -> str:
    if content_warning_heavy:
        if any(code in critical_codes for code in content_warning_codes):
            return "quarantine"
        return "advisory"
    if content_hard_codes:
        if anti_patterns or any(code in SHELL_HARD_FAIL_CODES for code in content_hard_codes):
            return "shell_fix"
        return "instructional_fix"
    if not content_passed:
        return "instructional_fix"
    if not difficulty_pass:
        if anti_patterns:
            return "shell_fix"
        return "instructional_fix"
    return "none"


def compute_rewrite_priority_from_route(
    routing_target: str,
    difficulty_pass: bool,
    fail_reasons: str,
    anti_patterns: str,
) -> str:
    if routing_target == "quarantine":
        return "high"
    if routing_target == "shell_fix":
        return "high"
    if routing_target == "instructional_fix":
        return "medium"
    if routing_target == "advisory":
        return "low"
    return compute_rewrite_priority(difficulty_pass, fail_reasons, anti_patterns)


def enrich_difficulty(
    row: dict[str, str],
    difficulty_by_id: dict[str, dict[str, str]],
) -> tuple[int, str, int, bool, str, str, str]:
    bank_question_id = (row.get("bank_question_id") or "").strip()
    difficulty_row = difficulty_by_id.get(bank_question_id, {})
    difficulty_value = parse_int(difficulty_row.get("difficulty_score"), default=0)
    difficulty_level = (difficulty_row.get("difficulty_level") or "").strip()
    min_required_score = parse_int(difficulty_row.get("min_required_score"), default=0)
    difficulty_pass = parse_bool(difficulty_row.get("passed"))
    fail_reasons = (difficulty_row.get("fail_reasons") or "").strip()
    anti_patterns = (difficulty_row.get("anti_patterns") or "").strip()
    warnings = (difficulty_row.get("warnings") or "").strip()
    return (
        difficulty_value,
        difficulty_level,
        min_required_score,
        difficulty_pass,
        fail_reasons,
        anti_patterns,
        warnings,
    )


def compute_rewrite_priority(
    difficulty_pass: bool,
    fail_reasons: str,
    anti_patterns: str,
) -> str:
    if difficulty_pass:
        return "none"
    if anti_patterns:
        return "high"
    if "SCORE_BELOW_THRESHOLD" in fail_reasons:
        return "medium"
    return "low"


def enrich_and_sort_curated_rows(
    curated_rows: list[dict[str, str]],
    difficulty_by_id: dict[str, dict[str, str]],
    content_by_id: dict[str, dict[str, str]],
    difficulty_weight: int,
    hard_fail_penalty: int,
    require_content_eligibility: bool,
    allow_admin_override: bool,
    warning_heavy_count_threshold: int,
    critical_warning_codes: set[str],
) -> tuple[list[dict[str, str]], list[dict[str, str]], list[dict[str, str]]]:
    rows_with_score: list[tuple[int, int, dict[str, str]]] = []
    rewrite_priority_rows: list[dict[str, str]] = []
    blocked_rows: list[dict[str, str]] = []
    for row in curated_rows:
        bank_question_id = (row.get("bank_question_id") or "").strip()
        q_score = quality_score(row)
        d_score, d_level, d_min, d_pass, fail_reasons, anti_patterns, warnings = enrich_difficulty(row, difficulty_by_id)
        composite = q_score + (difficulty_weight * d_score)
        if anti_patterns:
            composite -= hard_fail_penalty
        if d_pass:
            composite += 5

        content_row = content_by_id.get(bank_question_id, {})
        content_present = bool(content_row)
        content_passed = parse_bool(content_row.get("passed"))
        content_hard_codes = split_codes(content_row.get("hard_fail_codes"))
        content_warning_codes = split_codes(content_row.get("warning_codes"))
        content_warning_heavy = warning_heavy(
            content_warning_codes,
            threshold=max(1, warning_heavy_count_threshold),
            critical_codes=critical_warning_codes,
        )
        content_eligible = (
            True
            if (not require_content_eligibility or allow_admin_override)
            else (content_present and content_passed and not content_hard_codes and not content_warning_heavy)
        )
        routing_target = compute_routing_target(
            difficulty_pass=d_pass,
            anti_patterns=anti_patterns,
            content_passed=content_passed,
            content_hard_codes=content_hard_codes,
            content_warning_codes=content_warning_codes,
            content_warning_heavy=content_warning_heavy,
            critical_codes=critical_warning_codes,
        )
        rewrite_priority = compute_rewrite_priority_from_route(
            routing_target=routing_target,
            difficulty_pass=d_pass,
            fail_reasons=fail_reasons,
            anti_patterns=anti_patterns,
        )
        if require_content_eligibility and not allow_admin_override and not content_present:
            routing_target = "quarantine"
            rewrite_priority = "high"

        enriched = dict(row)
        enriched["quality_score"] = str(q_score)
        enriched["difficulty_score"] = str(d_score)
        enriched["difficulty_level"] = d_level
        enriched["difficulty_min_required_score"] = str(d_min)
        enriched["difficulty_pass"] = "true" if d_pass else "false"
        enriched["difficulty_fail_reasons"] = fail_reasons
        enriched["difficulty_anti_patterns"] = anti_patterns
        enriched["difficulty_warnings"] = warnings
        enriched["content_gate_present"] = "true" if content_present else "false"
        enriched["content_passed"] = "true" if content_passed else "false"
        enriched["content_hard_fail_codes"] = "|".join(content_hard_codes)
        enriched["content_warning_codes"] = "|".join(content_warning_codes)
        enriched["content_warning_heavy"] = "true" if content_warning_heavy else "false"
        enriched["content_eligible"] = "true" if content_eligible else "false"
        enriched["routing_target"] = routing_target
        enriched["rewrite_priority"] = rewrite_priority
        enriched["composite_score"] = str(composite)
        if content_eligible:
            rows_with_score.append((composite, q_score, enriched))
        else:
            blocked_rows.append(
                {
                    "bank_question_id": bank_question_id,
                    "section_number": (row.get("section_number") or "").strip(),
                    "primary_subsection_ref": (row.get("primary_subsection_ref") or "").strip(),
                    "question_type": (row.get("question_type") or "").strip(),
                    "content_gate_present": "true" if content_present else "false",
                    "content_passed": "true" if content_passed else "false",
                    "content_hard_fail_codes": "|".join(content_hard_codes),
                    "content_warning_codes": "|".join(content_warning_codes),
                    "content_warning_heavy": "true" if content_warning_heavy else "false",
                    "routing_target": routing_target,
                    "rewrite_priority": rewrite_priority,
                    "reason": "content_eligibility_blocked",
                }
            )

        if (not d_pass) or (not content_eligible):
            rewrite_priority_rows.append(
                {
                    "bank_question_id": bank_question_id,
                    "section_number": (row.get("section_number") or "").strip(),
                    "primary_subsection_ref": (row.get("primary_subsection_ref") or "").strip(),
                    "question_type": (row.get("question_type") or "").strip(),
                    "difficulty_score": str(d_score),
                    "difficulty_min_required_score": str(d_min),
                    "difficulty_level": d_level,
                    "difficulty_anti_patterns": anti_patterns,
                    "difficulty_fail_reasons": fail_reasons,
                    "content_gate_present": "true" if content_present else "false",
                    "content_passed": "true" if content_passed else "false",
                    "content_hard_fail_codes": "|".join(content_hard_codes),
                    "content_warning_codes": "|".join(content_warning_codes),
                    "content_warning_heavy": "true" if content_warning_heavy else "false",
                    "routing_target": routing_target,
                    "rewrite_priority": rewrite_priority,
                }
            )

    rows_with_score.sort(
        key=lambda item: (
            -item[0],
            -item[1],
            item[2].get("section_number", ""),
            item[2].get("primary_subsection_ref", ""),
            item[2].get("bank_question_id", ""),
        )
    )

    sorted_rows: list[dict[str, str]] = []
    for rank, (_, __, row) in enumerate(rows_with_score, start=1):
        row["quality_rank"] = str(rank)
        sorted_rows.append(row)

    priority_order = {"high": 0, "medium": 1, "low": 2, "none": 3}
    rewrite_priority_rows.sort(
        key=lambda row: (
            priority_order.get((row.get("rewrite_priority") or "").strip().lower(), 9),
            parse_int(row.get("difficulty_score"), 0) - parse_int(row.get("difficulty_min_required_score"), 0),
            row.get("bank_question_id", ""),
        )
    )
    return sorted_rows, rewrite_priority_rows, blocked_rows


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


def render_csv_content(fieldnames: list[str], rows: list[dict[str, str]]) -> str:
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)
    return buffer.getvalue()


def main() -> int:
    parser = argparse.ArgumentParser(description="Create curated question bank by removing smart duplicates")
    parser.add_argument("--workspace-root", default=".", help="Workspace root path")
    parser.add_argument(
        "--bank-db",
        default="backend/question_bank.db",
        help="Canonical SQLite DB path used for DB report storage",
    )
    parser.add_argument(
        "--bank-csv",
        default="backend/reports/question_bank_raw.csv",
        help="Path to consolidated question bank CSV (relative to workspace root)",
    )
    parser.add_argument(
        "--smart-duplicates-csv",
        default="backend/reports/question_bank_duplicates_smart.csv",
        help="Path to smart duplicate CSV (relative to workspace root)",
    )
    parser.add_argument(
        "--out-csv",
        default="backend/question_bank.csv",
        help="Output curated bank CSV path (relative to workspace root)",
    )
    parser.add_argument(
        "--removal-log-csv",
        default="backend/reports/question_bank_curated_removals.csv",
        help="Output removal log CSV path (relative to workspace root)",
    )
    parser.add_argument(
        "--rewrite-priority-csv",
        default="backend/reports/question_bank_rewrite_priority.csv",
        help="Output rewrite-priority CSV for failed difficulty rows (relative to workspace root)",
    )
    parser.add_argument(
        "--difficulty-audit-csv",
        default="backend/reports/question_difficulty_audit.csv",
        help="Difficulty audit CSV path (relative to workspace root)",
    )
    parser.add_argument(
        "--question-gate-csv",
        default="backend/reports/question_answer_quality_gate.csv",
        help="Question content quality gate CSV path (relative to workspace root)",
    )
    parser.add_argument(
        "--content-blocked-csv",
        default="backend/reports/question_bank_content_blocked.csv",
        help="Output CSV for rows blocked by content eligibility (relative to workspace root)",
    )
    parser.add_argument(
        "--require-content-eligibility",
        action="store_true",
        default=True,
        help="Require content-pass and warning-light status before curation/export eligibility (default: enabled)",
    )
    parser.add_argument(
        "--no-require-content-eligibility",
        dest="require_content_eligibility",
        action="store_false",
        help="Disable content eligibility filtering (not recommended)",
    )
    parser.add_argument(
        "--allow-admin-override",
        action="store_true",
        help="Bypass content eligibility gating for this run",
    )
    parser.add_argument(
        "--warning-heavy-count-threshold",
        type=int,
        default=2,
        help="Warning-code count threshold used for warning-heavy routing",
    )
    parser.add_argument(
        "--critical-warning-codes",
        default=",".join(DEFAULT_CRITICAL_WARNING_CODES),
        help="Comma-separated warning codes treated as warning-heavy",
    )
    parser.add_argument("--policy-yaml", default="backend/config/pipeline_policy.yaml")
    parser.add_argument("--acceptance-mode", action="store_true")
    parser.add_argument("--run-context", default="")
    parser.add_argument(
        "--out-replay-hash-csv",
        default="backend/reports/governance/replay_invariants/post_curation_replay_hashes.csv",
        help="Output replay-hash baseline CSV from post-curation rows",
    )
    parser.add_argument(
        "--difficulty-weight",
        type=int,
        default=2,
        help="Multiplier for difficulty_score in composite ranking",
    )
    parser.add_argument(
        "--hard-fail-penalty",
        type=int,
        default=60,
        help="Penalty applied to composite ranking when anti-pattern flags exist",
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
    parser.add_argument(
        "--persist-mode",
        choices=["db-only", "file-only", "both"],
        default="db-only",
        help="Where to persist outputs: db-only (default), file-only, or both.",
    )
    args = parser.parse_args()

    root = Path(args.workspace_root).resolve()
    bank_db_path = root / args.bank_db
    bank_path = root / args.bank_csv
    smart_path = root / args.smart_duplicates_csv
    out_path = root / args.out_csv
    log_path = root / args.removal_log_csv
    rewrite_priority_path = root / args.rewrite_priority_csv
    difficulty_path = root / args.difficulty_audit_csv
    question_gate_path = root / args.question_gate_csv
    content_blocked_path = root / args.content_blocked_csv
    policy_path = root / args.policy_yaml
    replay_hash_path = root / args.out_replay_hash_csv

    context, _ = require_acceptance_context(
        acceptance_mode=bool(args.acceptance_mode),
        run_context_path=(root / args.run_context) if args.run_context.strip() else None,
        script_name="curate_question_bank.py",
        secret=(None if not args.acceptance_mode else os.environ.get(SECRET_ENV_VAR)),
        required_completed_stages=["gates_completed"] if args.acceptance_mode else None,
    )
    policy = load_policy(policy_path)
    replay_include_fields = [
        str(item).strip()
        for item in policy.get("replay_invariants", {}).get("include_fields", [])
        if str(item).strip()
    ]
    if not replay_include_fields:
        replay_include_fields = [
            "bank_question_id",
            "stem_text",
            "selection_instruction",
            "question_type",
            "correct_answers",
            "subsection_refs",
            "primary_subsection_ref",
            "rationale_correct_answer",
            "rationale_why_correct",
            "rationale_why_others_wrong",
            "rationale_concept_anchor",
        ]

    if not bank_db_path.exists():
        print(f"ERROR missing bank db: {bank_db_path.as_posix()}")
        return 2

    with connect_db(bank_db_path) as conn:
        bank_rows = read_csv(bank_path) if bank_path.exists() else read_csv_from_report_store(conn, root, bank_path)
        if not bank_rows:
            bank_rows = read_bank_rows_from_db(conn)
        smart_rows = read_csv(smart_path) if smart_path.exists() else read_csv_from_report_store(conn, root, smart_path)
        difficulty_rows = (
            read_csv(difficulty_path)
            if difficulty_path.exists()
            else read_csv_from_report_store(conn, root, difficulty_path)
        )
        question_gate_rows = (
            read_csv(question_gate_path)
            if question_gate_path.exists()
            else read_csv_from_report_store(conn, root, question_gate_path)
        )

    difficulty_by_id = {
        (row.get("bank_question_id") or "").strip(): row
        for row in difficulty_rows
        if (row.get("bank_question_id") or "").strip()
    }
    question_gate_by_id = {
        (row.get("bank_question_id") or "").strip(): row
        for row in question_gate_rows
        if (row.get("bank_question_id") or "").strip()
    }
    critical_warning_codes = parse_code_list(args.critical_warning_codes, DEFAULT_CRITICAL_WARNING_CODES)

    if not bank_rows:
        print("No bank rows found; nothing to curate.")
        return 0
    if args.require_content_eligibility and not args.allow_admin_override and not question_gate_rows:
        print(
            "ERROR content eligibility is required but no question gate rows were found. "
            "Run run_content_quality_gate.py first, or use --allow-admin-override."
        )
        return 2

    curated_rows, removal_log = curate_bank(bank_rows, smart_rows)
    curated_rows, rewrite_priority_rows, blocked_rows = enrich_and_sort_curated_rows(
        curated_rows,
        difficulty_by_id=difficulty_by_id,
        content_by_id=question_gate_by_id,
        difficulty_weight=max(0, args.difficulty_weight),
        hard_fail_penalty=max(0, args.hard_fail_penalty),
        require_content_eligibility=bool(args.require_content_eligibility),
        allow_admin_override=bool(args.allow_admin_override),
        warning_heavy_count_threshold=max(1, args.warning_heavy_count_threshold),
        critical_warning_codes=critical_warning_codes,
    )
    if args.balanced_ranking:
        curated_rows = apply_balanced_top_window(
            curated_rows,
            balance_window=args.balance_window,
            section_cap_slack=args.section_cap_slack,
            type_cap_slack=args.type_cap_slack,
        )

    for rank, row in enumerate(curated_rows, start=1):
        row["quality_rank"] = str(rank)
        row["rank_strategy"] = "balanced_top_window_composite" if args.balanced_ranking else "composite_only"

    bank_fields = list(bank_rows[0].keys())
    for extra in [
        "quality_score",
        "difficulty_score",
        "difficulty_level",
        "difficulty_min_required_score",
        "difficulty_pass",
        "difficulty_fail_reasons",
        "difficulty_anti_patterns",
        "difficulty_warnings",
        "content_gate_present",
        "content_passed",
        "content_hard_fail_codes",
        "content_warning_codes",
        "content_warning_heavy",
        "content_eligible",
        "routing_target",
        "rewrite_priority",
        "composite_score",
        "quality_rank",
        "rank_strategy",
    ]:
        if extra not in bank_fields:
            bank_fields.append(extra)
    curated_csv_content = render_csv_content(bank_fields, curated_rows)

    log_fields = [
        "removed_bank_question_id",
        "kept_bank_question_id",
        "reason",
        "removed_subsection_refs",
        "kept_subsection_refs",
        "removed_stem_preview",
        "kept_stem_preview",
    ]
    removal_log_csv_content = render_csv_content(log_fields, removal_log)

    rewrite_priority_fields = [
        "bank_question_id",
        "section_number",
        "primary_subsection_ref",
        "question_type",
        "difficulty_score",
        "difficulty_min_required_score",
        "difficulty_level",
        "difficulty_anti_patterns",
        "difficulty_fail_reasons",
        "content_gate_present",
        "content_passed",
        "content_hard_fail_codes",
        "content_warning_codes",
        "content_warning_heavy",
        "routing_target",
        "rewrite_priority",
    ]
    rewrite_priority_csv_content = render_csv_content(rewrite_priority_fields, rewrite_priority_rows)
    blocked_fields = [
        "bank_question_id",
        "section_number",
        "primary_subsection_ref",
        "question_type",
        "content_gate_present",
        "content_passed",
        "content_hard_fail_codes",
        "content_warning_codes",
        "content_warning_heavy",
        "routing_target",
        "rewrite_priority",
        "reason",
    ]
    blocked_csv_content = render_csv_content(blocked_fields, blocked_rows)

    replay_hash_rows = build_hash_rows(curated_rows, include_fields=replay_include_fields)
    run_id = str((context or {}).get("run_id", "")).strip()
    contract_version = str((context or {}).get("contract_version", "")).strip()
    threshold_set = str((context or {}).get("threshold_set", "")).strip()
    if run_id or contract_version or threshold_set:
        for row in replay_hash_rows:
            row["run_id"] = run_id
            row["contract_version"] = contract_version
            row["threshold_set"] = threshold_set
    replay_hash_fields = [
        "bank_question_id",
        "replay_hash",
        "replay_projection_json",
        "run_id",
        "contract_version",
        "threshold_set",
    ]
    replay_hash_csv_content = render_csv_content(replay_hash_fields, replay_hash_rows)
    run_replay_hash_path: Path | None = None
    if context:
        state_path = Path(str(context.get("state_path", "")).strip())
        run_replay_hash_path = state_path.parent / "post_curation_replay_hashes.csv"

    with connect_db(bank_db_path) as conn:
        upsert_report_file_store(conn, root, out_path, curated_csv_content)
        upsert_report_file_store(conn, root, log_path, removal_log_csv_content)
        upsert_report_file_store(conn, root, rewrite_priority_path, rewrite_priority_csv_content)
        upsert_report_file_store(conn, root, content_blocked_path, blocked_csv_content)
        upsert_report_file_store(conn, root, replay_hash_path, replay_hash_csv_content)
        conn.commit()

    if args.persist_mode in {"file-only", "both"}:
        write_csv(out_path, bank_fields, curated_rows)
        write_csv(log_path, log_fields, removal_log)
        write_csv(rewrite_priority_path, rewrite_priority_fields, rewrite_priority_rows)
        write_csv(content_blocked_path, blocked_fields, blocked_rows)
        write_csv(replay_hash_path, replay_hash_fields, replay_hash_rows)
        print(f"WROTE {out_path.as_posix()} (rows={len(curated_rows)})")
        print(f"WROTE {log_path.as_posix()} (removals={len(removal_log)})")
        print(f"WROTE {rewrite_priority_path.as_posix()} (rows={len(rewrite_priority_rows)})")
        print(f"WROTE {content_blocked_path.as_posix()} (rows={len(blocked_rows)})")
        print(f"WROTE {replay_hash_path.as_posix()} (rows={len(replay_hash_rows)})")

    if run_replay_hash_path is not None:
        write_csv(run_replay_hash_path, replay_hash_fields, replay_hash_rows)
        print(f"WROTE_RUN_REPLAY_HASH {run_replay_hash_path.as_posix()} rows={len(replay_hash_rows)}")

    print(f"DB_STORE_CURATED_BANK_CSV {out_path.as_posix()} rows={len(curated_rows)}")
    print(f"DB_STORE_CURATED_REMOVALS_CSV {log_path.as_posix()} rows={len(removal_log)}")
    print(f"DB_STORE_REWRITE_PRIORITY_CSV {rewrite_priority_path.as_posix()} rows={len(rewrite_priority_rows)}")
    print(f"DB_STORE_CONTENT_BLOCKED_CSV {content_blocked_path.as_posix()} rows={len(blocked_rows)}")
    print(f"DB_STORE_REPLAY_HASH_CSV {replay_hash_path.as_posix()} rows={len(replay_hash_rows)}")
    print(f"DIFFICULTY_AUDIT_USED {difficulty_path.as_posix()} rows={len(difficulty_rows)}")
    print(f"QUESTION_GATE_USED {question_gate_path.as_posix()} rows={len(question_gate_rows)}")
    print(f"CONTENT_ELIGIBILITY_REQUIRED {'true' if args.require_content_eligibility else 'false'}")
    print(f"ADMIN_OVERRIDE {'true' if args.allow_admin_override else 'false'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
