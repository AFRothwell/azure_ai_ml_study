#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import os
import re
import shutil
import sqlite3
import sys
from datetime import datetime, timezone
from dataclasses import dataclass
from pathlib import Path
from typing import Any

SCRIPT_ROOT = Path(__file__).resolve().parents[1]
if str(SCRIPT_ROOT) not in sys.path:
    sys.path.append(str(SCRIPT_ROOT))

from pipeline.runtime_contract import SECRET_ENV_VAR, require_acceptance_context

try:
    import yaml  # type: ignore
except Exception:  # pragma: no cover
    yaml = None

QUESTION_HEADER_RE = re.compile(r"^##\s+Q(\d+)\s*$", re.MULTILINE)
TOP_OPTION_RE = re.compile(r"^-\s+([A-Z])\.\s+(.+)$")
YES_NO_RE = re.compile(r"^-\s+(Yes|No)\s*$", re.IGNORECASE)
LABEL_RE = re.compile(r"\b([A-Z])\b")


def connect_db(db_path: Path) -> sqlite3.Connection:
    conn = sqlite3.connect(db_path)
    conn.execute("PRAGMA foreign_keys = ON")
    conn.execute("PRAGMA busy_timeout = 5000")
    conn.execute("PRAGMA journal_mode = WAL")
    return conn


@dataclass
class DifficultyResult:
    bank_question_id: str
    question_type: str
    difficulty_score: int
    difficulty_level: str
    min_required_score: int
    passed: bool
    fail_reasons: list[str]
    anti_patterns: list[str]
    warnings: list[str]
    constraint_density: int
    distractor_plausibility: int
    option_parallelism: int
    dependency_reasoning: int
    realistic_context: int
    ambiguity_control: int


def load_yaml(path: Path) -> dict[str, Any]:
    if yaml is None:
        raise SystemExit("ERROR PyYAML is required. Install with: pip install pyyaml")
    with path.open("r", encoding="utf-8") as f:
        data = yaml.safe_load(f)
    return data or {}


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def read_bank_rows_from_db(path: Path) -> list[dict[str, str]]:
    with connect_db(path) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute(
            """
            SELECT
              bank_question_id,
              question_id,
              question_type,
              selection_instruction,
              correct_answers,
              COALESCE(correct_count, '') AS correct_count,
              subsection_refs,
              primary_subsection_ref,
              section_number,
              subsection_titles,
              stem_text,
                            source_question_file,
                            COALESCE(main_options_json, '[]') AS main_options_json,
                            COALESCE(matching_items_json, '[]') AS matching_items_json,
                            COALESCE(matching_targets_json, '[]') AS matching_targets_json,
                            COALESCE(hotspot_placeholders_json, '{}') AS hotspot_placeholders_json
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


def read_option_scopes_map_from_db(path: Path) -> dict[str, dict[str, list[tuple[str, str]]]]:
    with connect_db(path) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute(
            """
            SELECT
              bank_question_id,
                            option_scope,
              option_label,
              option_text,
              position
            FROM question_options
                        ORDER BY bank_question_id, option_scope, position, option_label
            """
        ).fetchall()

    out: dict[str, dict[str, list[tuple[str, str]]]] = {}
    for row in rows:
        bank_question_id = "" if row["bank_question_id"] is None else str(row["bank_question_id"])
        option_scope = "" if row["option_scope"] is None else str(row["option_scope"])
        option_label = "" if row["option_label"] is None else str(row["option_label"])
        option_text = "" if row["option_text"] is None else str(row["option_text"])
        if not bank_question_id or not option_scope or not option_label or not option_text:
            continue
        scope_map = out.setdefault(bank_question_id, {})
        scope_map.setdefault(option_scope.strip(), []).append((option_label.strip(), option_text.strip()))
    return out


def split_question_blocks(markdown_text: str) -> dict[str, str]:
    blocks: dict[str, str] = {}
    matches = list(QUESTION_HEADER_RE.finditer(markdown_text))
    for index, match in enumerate(matches):
        qid = f"Q{match.group(1)}"
        start = match.end()
        end = matches[index + 1].start() if index + 1 < len(matches) else len(markdown_text)
        blocks[qid] = markdown_text[start:end].strip("\n")
    return blocks


def parse_top_options(block_text: str) -> list[tuple[str, str]]:
    options: list[tuple[str, str]] = []
    for line in block_text.splitlines():
        stripped = line.strip()
        top = TOP_OPTION_RE.match(stripped)
        if top:
            options.append((top.group(1), top.group(2).strip()))
            continue
        yn = YES_NO_RE.match(stripped)
        if yn:
            label = yn.group(1).capitalize()
            options.append((label, label))
    return options


def parse_json_option_tuples(raw_json: str) -> list[tuple[str, str]]:
    text = (raw_json or "").strip()
    if not text:
        return []
    try:
        payload = json.loads(text)
    except json.JSONDecodeError:
        return []

    result: list[tuple[str, str]] = []
    if isinstance(payload, list):
        for index, item in enumerate(payload, start=1):
            if isinstance(item, dict):
                label = str(item.get("label", "")).strip() or str(item.get("option_label", "")).strip() or str(index)
                option_text = str(item.get("text", "")).strip() or str(item.get("option_text", "")).strip()
            else:
                label = str(index)
                option_text = str(item).strip()
            if option_text:
                result.append((label, option_text))
        return result

    if isinstance(payload, dict):
        for _, group_options in payload.items():
            if not isinstance(group_options, list):
                continue
            for index, item in enumerate(group_options, start=1):
                if isinstance(item, dict):
                    label = str(item.get("label", "")).strip() or str(item.get("option_label", "")).strip() or str(index)
                    option_text = str(item.get("text", "")).strip() or str(item.get("option_text", "")).strip()
                else:
                    label = str(index)
                    option_text = str(item).strip()
                if option_text:
                    result.append((label, option_text))
        return result

    return []


def tokenize(text: str) -> set[str]:
    lowered = text.lower()
    lowered = re.sub(r"[^a-z0-9\s]", " ", lowered)
    return {token for token in lowered.split() if token}


def parse_requirements(stem_text: str, connector_tokens: list[str]) -> list[str]:
    text = f" {stem_text.lower()} "
    parts = [text]
    for token in connector_tokens:
        next_parts: list[str] = []
        for part in parts:
            next_parts.extend([p.strip() for p in part.split(token) if p.strip()])
        parts = next_parts
    cleaned = [re.sub(r"\s+", " ", p).strip() for p in parts]
    cleaned = [p for p in cleaned if len(p.split()) >= 3]
    return cleaned[:6]


def score_constraint_density(stem_text: str, connector_tokens: list[str]) -> tuple[int, list[str]]:
    requirements = parse_requirements(stem_text, connector_tokens)
    count = len(requirements)
    if count <= 1:
        return 1, requirements
    if count == 2:
        return 3, requirements
    if count == 3:
        return 4, requirements
    return 5, requirements


def score_distractor_plausibility(
    options: list[tuple[str, str]],
    correct_labels: set[str],
    throwaway_tokens: list[str],
    question_type: str,
    structural_types: set[str],
) -> tuple[int, list[str], list[str]]:
    warnings: list[str] = []
    anti_patterns: list[str] = []
    if len(options) < 2:
        anti_patterns.append("MISSING_OPTIONS")
        return 0, warnings, anti_patterns

    norm_throwaway = tuple(t.lower() for t in throwaway_tokens)
    for _, text in options:
        if any(t in text.lower() for t in norm_throwaway):
            anti_patterns.append("ALL_OR_NONE_OPTION")

    if question_type in structural_types:
        # Structural formats (YesNo/DragDrop/Hotspot) do not map cleanly to
        # classic correct-vs-wrong lexical distractor similarity. Use a stable
        # structural plausibility score and preserve hard-fail checks above.
        if len(options) <= 2:
            return 3, warnings, anti_patterns
        return 5, warnings, anti_patterns

    correct_texts = [text for label, text in options if label in correct_labels]
    wrong_texts = [text for label, text in options if label not in correct_labels]
    if not correct_texts or not wrong_texts:
        warnings.append("THROWAWAY_DISTRACTOR")
        return 1, warnings, anti_patterns

    c_tokens = tokenize(" ".join(correct_texts))
    sim_scores: list[float] = []
    for text in wrong_texts:
        t = tokenize(text)
        union = c_tokens | t
        if not union:
            sim_scores.append(0.0)
            continue
        sim_scores.append(len(c_tokens & t) / len(union))

    avg_sim = sum(sim_scores) / max(1, len(sim_scores))
    if avg_sim < 0.03:
        warnings.append("THROWAWAY_DISTRACTOR")
        return 1, warnings, anti_patterns
    if avg_sim < 0.08:
        return 3, warnings, anti_patterns
    return 5, warnings, anti_patterns


def score_option_parallelism(options: list[tuple[str, str]]) -> tuple[int, list[str]]:
    warnings: list[str] = []
    if len(options) < 2:
        return 0, warnings
    lengths = [len(text.strip()) for _, text in options if text.strip()]
    if not lengths:
        return 0, warnings
    ratio = min(lengths) / max(lengths)
    if ratio < 0.25:
        warnings.append("LOW_PARALLELISM")
        return 1, warnings
    if ratio < 0.45:
        warnings.append("LOW_PARALLELISM")
        return 3, warnings
    return 5, warnings


def score_dependency_reasoning(question_type: str, requirement_count: int) -> int:
    type_bonus = {
        "SingleSelect": 0,
        "MultiSelect": 1,
        "DragDropReorder": 1,
        "DragDropMatching": 1,
        "HotspotCodeCompletion": 2,
        "YesNo": 0,
    }.get(question_type, 0)
    base = min(3, requirement_count)
    return min(5, base + type_bonus)


def score_realistic_context(stem_text: str, scenario_tokens: list[str]) -> int:
    lowered = stem_text.lower()
    hits = sum(1 for token in scenario_tokens if token in lowered)
    if "```" in stem_text:
        hits += 2
    if hits <= 0:
        return 1
    if hits == 1:
        return 3
    return 5


def score_ambiguity_control(stem_text: str) -> int:
    lowered = stem_text.lower()
    score = 5
    if " always " in f" {lowered} " or " never " in f" {lowered} ":
        score -= 2
    if lowered.count("?") > 1:
        score -= 1
    if len(stem_text.strip()) < 80:
        score -= 1
    return max(1, score)


def detect_one_option_covers_all(requirements: list[str], options: list[tuple[str, str]]) -> bool:
    if len(requirements) < 2 or len(options) < 3:
        return False
    req_tokens = [tokenize(req) for req in requirements]
    cover_counts: list[int] = []
    for _, option_text in options:
        opt_tokens = tokenize(option_text)
        covered = 0
        for rt in req_tokens:
            if rt and len(opt_tokens & rt) >= max(1, min(2, len(rt))):
                covered += 1
        cover_counts.append(covered)

    max_cover = max(cover_counts) if cover_counts else 0
    if max_cover < len(requirements):
        return False
    leaders = sum(1 for value in cover_counts if value == max_cover)
    if leaders != 1:
        return False
    others = [value for value in cover_counts if value != max_cover]
    return bool(others) and all(value <= 1 for value in others)


def map_level(score: int, levels: list[dict[str, Any]]) -> str:
    for level in levels:
        lo = int(level.get("score_min", 0))
        hi = int(level.get("score_max", 999))
        if lo <= score <= hi:
            return str(level.get("id") or level.get("label") or "L?")
    return "L?"


def assess_row(
    row: dict[str, str],
    block_text: str,
    rubric: dict[str, Any],
    fallback_option_scopes: dict[str, list[tuple[str, str]]] | None = None,
) -> DifficultyResult:
    heuristics = rubric.get("heuristics", {})
    connector_tokens = list(heuristics.get("connector_tokens", []))
    scenario_tokens = list(heuristics.get("scenario_tokens", []))
    throwaway_tokens = list(heuristics.get("throwaway_tokens", []))
    structural_types = {
        str(value).strip()
        for value in heuristics.get(
            "structural_distractor_types",
            ["YesNo", "DragDropReorder", "DragDropMatching", "HotspotCodeCompletion"],
        )
        if str(value).strip()
    }

    stem_text = (row.get("stem_text") or "").strip()
    question_type = (row.get("question_type") or "").strip()
    correct_answers = (row.get("correct_answers") or "").strip()
    correct_labels = set(LABEL_RE.findall(correct_answers))
    if question_type == "YesNo":
        normalized = correct_answers.capitalize()
        correct_labels = {normalized} if normalized in {"Yes", "No"} else set()

    parsed_options = parse_top_options(block_text)
    option_scopes = fallback_option_scopes or {}
    options: list[tuple[str, str]] = list(parsed_options)

    if not options:
        options = list(option_scopes.get("main", []))

    if not options and question_type == "YesNo":
        options = [("Yes", "Yes"), ("No", "No")]

    if not options and question_type == "HotspotCodeCompletion":
        options = list(option_scopes.get("hotspot", []))

    if not options and question_type == "DragDropMatching":
        options = list(option_scopes.get("matching_item", []))

    if len(options) < 2:
        if question_type in {"SingleSelect", "MultiSelect", "DragDropReorder"}:
            options = options or parse_json_option_tuples((row.get("main_options_json") or "").strip())
        elif question_type == "DragDropMatching":
            options = options or parse_json_option_tuples((row.get("matching_items_json") or "").strip())
        elif question_type == "HotspotCodeCompletion":
            options = options or parse_json_option_tuples((row.get("hotspot_placeholders_json") or "").strip())

    constraint_density, requirements = score_constraint_density(stem_text, connector_tokens)
    distractor_plausibility, warnings_a, anti_patterns = score_distractor_plausibility(
        options,
        correct_labels,
        throwaway_tokens,
        question_type,
        structural_types,
    )
    option_parallelism, warnings_b = score_option_parallelism(options)
    dependency_reasoning = score_dependency_reasoning(question_type, len(requirements))
    realistic_context = score_realistic_context(stem_text, scenario_tokens)
    ambiguity_control = score_ambiguity_control(stem_text)

    warnings = warnings_a + warnings_b
    if len(stem_text) < int(heuristics.get("stem_min_length_warn", 120)):
        warnings.append("SHORT_STEM")

    if question_type in {"SingleSelect", "MultiSelect"} and detect_one_option_covers_all(requirements, options):
        anti_patterns.append("ONE_OPTION_COVERS_ALL")

    score = (
        constraint_density
        + distractor_plausibility
        + option_parallelism
        + dependency_reasoning
        + realistic_context
        + ambiguity_control
    )

    scoring = rubric.get("scoring", {})
    pass_threshold = int(scoring.get("pass_threshold", 21))
    per_type_min_score = dict(scoring.get("per_type_min_score", {}))
    type_min = int(per_type_min_score.get(question_type, pass_threshold))
    required_score = max(pass_threshold, type_min)

    hard_fail_codes = set(rubric.get("anti_patterns", {}).get("hard_fail_codes", []))
    hard_failed = any(code in hard_fail_codes for code in anti_patterns)

    reason_map = dict(rubric.get("anti_patterns", {}).get("reason_text", {}))
    fail_reasons: list[str] = []
    if score < required_score:
        fail_reasons.append(
            f"SCORE_BELOW_THRESHOLD: required={required_score}, actual={score}, type={question_type}"
        )
    for code in sorted(set(anti_patterns)):
        text = reason_map.get(code)
        fail_reasons.append(f"{code}: {text}" if text else code)

    passed = (score >= required_score) and not hard_failed

    level = map_level(score, list(rubric.get("difficulty_levels", [])))
    return DifficultyResult(
        bank_question_id=(row.get("bank_question_id") or "").strip(),
        question_type=question_type,
        difficulty_score=score,
        difficulty_level=level,
        min_required_score=required_score,
        passed=passed,
        fail_reasons=fail_reasons,
        anti_patterns=sorted(set(anti_patterns)),
        warnings=sorted(set(warnings)),
        constraint_density=constraint_density,
        distractor_plausibility=distractor_plausibility,
        option_parallelism=option_parallelism,
        dependency_reasoning=dependency_reasoning,
        realistic_context=realistic_context,
        ambiguity_control=ambiguity_control,
    )


def ensure_db_overhaul_tables(conn: sqlite3.Connection) -> None:
    required_tables = {"rubric_versions", "question_difficulty_scores"}
    existing = {
        str(row[0])
        for row in conn.execute("SELECT name FROM sqlite_master WHERE type='table'")
        if row and row[0]
    }
    missing = sorted(required_tables - existing)
    if missing:
        missing_text = ", ".join(missing)
        raise SystemExit(
            f"ERROR missing required DB tables: {missing_text}. Run migrate_db_overhaul_v1.py first."
        )


def upsert_rubric_version(conn: sqlite3.Connection, rubric_path_arg: str, rubric_path_abs: Path) -> str:
    rubric_content = rubric_path_abs.read_text(encoding="utf-8")
    rubric_hash = hashlib.sha256(rubric_content.encode("utf-8")).hexdigest()
    rubric_version_id = f"rubric::{rubric_hash[:16]}"

    conn.execute(
        """
        INSERT INTO rubric_versions (rubric_version_id, rubric_path, rubric_hash, notes)
        VALUES (?, ?, ?, ?)
        ON CONFLICT(rubric_version_id) DO UPDATE SET
            rubric_path=excluded.rubric_path,
            rubric_hash=excluded.rubric_hash
        """,
        (
            rubric_version_id,
            rubric_path_arg,
            rubric_hash,
            "auto-registered by assess_question_difficulty.py",
        ),
    )
    return rubric_version_id


def write_timestamped_snapshot(path: Path) -> Path:
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    snapshot_path = path.with_name(f"{stamp}_{path.name}")
    shutil.copy2(path, snapshot_path)
    return snapshot_path


def upsert_difficulty_scores(
    conn: sqlite3.Connection,
    rubric_version_id: str,
    results: list[DifficultyResult],
) -> int:
    written = 0
    for result in results:
        score_id = f"{result.bank_question_id}::{rubric_version_id}"
        before = conn.total_changes
        conn.execute(
            """
            INSERT INTO question_difficulty_scores (
                score_id,
                bank_question_id,
                rubric_version_id,
                difficulty_score,
                difficulty_level,
                min_required_score,
                passed,
                fail_reasons,
                anti_patterns,
                warnings,
                scored_utc
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(score_id) DO UPDATE SET
                bank_question_id=excluded.bank_question_id,
                rubric_version_id=excluded.rubric_version_id,
                difficulty_score=excluded.difficulty_score,
                difficulty_level=excluded.difficulty_level,
                min_required_score=excluded.min_required_score,
                passed=excluded.passed,
                fail_reasons=excluded.fail_reasons,
                anti_patterns=excluded.anti_patterns,
                warnings=excluded.warnings,
                scored_utc=excluded.scored_utc
            """,
            (
                score_id,
                result.bank_question_id,
                rubric_version_id,
                result.difficulty_score,
                result.difficulty_level,
                result.min_required_score,
                1 if result.passed else 0,
                "|".join(result.fail_reasons),
                "|".join(result.anti_patterns),
                "|".join(result.warnings),
                datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            ),
        )
        if conn.total_changes > before:
            written += 1
    return written


def register_report_snapshot(
    conn: sqlite3.Connection,
    report_type: str,
    file_path: Path,
    generator_script: str,
    source_db_arg: str,
    row_count: int,
) -> None:
    if conn.execute(
        "SELECT 1 FROM sqlite_master WHERE type='table' AND name='report_snapshots'"
    ).fetchone() is None:
        return

    generated_utc = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    snapshot_id = f"{report_type}::{generated_utc}::{file_path.name}"
    conn.execute(
        """
        INSERT OR REPLACE INTO report_snapshots (
            snapshot_id,
            report_type,
            file_path,
            generated_utc,
            generator_script,
            source_db,
            row_count,
            filters_applied,
            notes
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            snapshot_id,
            report_type,
            file_path.as_posix(),
            generated_utc,
            generator_script,
            source_db_arg,
            row_count,
            "",
            "auto-registered",
        ),
    )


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


def upsert_report_file_store(
    conn: sqlite3.Connection,
    workspace_root: Path,
    file_path: Path,
    content: str,
) -> None:
    rel_path = file_path.relative_to(workspace_root).as_posix()
    sha256 = hashlib.sha256(content.encode("utf-8")).hexdigest()
    imported_utc = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    conn.execute(
        """
        INSERT INTO report_file_store (
            file_path,
            file_name,
            file_ext,
            content,
            sha256,
            byte_size,
            imported_utc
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


def main() -> int:
    parser = argparse.ArgumentParser(description="Assess canonical question difficulty and emit audit report")
    parser.add_argument("--workspace-root", default=".")
    parser.add_argument("--bank-db", default="backend/question_bank.db")
    parser.add_argument("--rubric-yaml", default="backend/config/difficulty_rubric.yaml")
    parser.add_argument("--out-csv", default="backend/reports/question_difficulty_audit.csv")
    parser.add_argument("--out-summary-md", default="backend/reports/question_difficulty_summary.md")
    parser.add_argument(
        "--persist-mode",
        choices=["db-only", "file-only", "both"],
        default="db-only",
        help="Where to persist reports: db-only (default), file-only, or both.",
    )
    parser.add_argument("--acceptance-mode", action="store_true")
    parser.add_argument("--run-context", default="")
    args = parser.parse_args()

    root = Path(args.workspace_root).resolve()
    require_acceptance_context(
        acceptance_mode=bool(args.acceptance_mode),
        run_context_path=(root / args.run_context) if args.run_context.strip() else None,
        script_name="assess_question_difficulty.py",
        secret=(None if not args.acceptance_mode else os.environ.get(SECRET_ENV_VAR)),
        required_completed_stages=["final_validated"] if args.acceptance_mode else None,
    )
    bank_db_path = root / args.bank_db
    rubric_path = root / args.rubric_yaml
    out_csv = root / args.out_csv
    out_summary = root / args.out_summary_md

    if not bank_db_path.exists():
        print(f"ERROR missing bank db: {bank_db_path.as_posix()}")
        return 2
    if not rubric_path.exists():
        print(f"ERROR missing rubric yaml: {rubric_path.as_posix()}")
        return 2

    rubric = load_yaml(rubric_path)
    rows = read_bank_rows_from_db(bank_db_path)
    option_scopes_map = read_option_scopes_map_from_db(bank_db_path)

    blocks_cache: dict[Path, dict[str, str]] = {}
    results: list[DifficultyResult] = []

    for row in rows:
        qid = (row.get("question_id") or "").strip()
        source_question_file_raw = (row.get("source_question_file") or "").strip()

        block_text = ""
        if qid and source_question_file_raw:
            source_path = Path(source_question_file_raw)
            if not source_path.is_absolute():
                source_path = (root / source_question_file_raw).resolve()
            if source_path.exists():
                if source_path not in blocks_cache:
                    blocks_cache[source_path] = split_question_blocks(source_path.read_text(encoding="utf-8"))
                block_text = blocks_cache[source_path].get(qid, "")

        results.append(
            assess_row(
                row,
                block_text,
                rubric,
                fallback_option_scopes=option_scopes_map.get((row.get("bank_question_id") or "").strip(), {}),
            )
        )

    with connect_db(bank_db_path) as conn:
        ensure_db_overhaul_tables(conn)
        ensure_report_file_store_table(conn)
        rubric_version_id = upsert_rubric_version(conn, args.rubric_yaml, rubric_path)
        written = upsert_difficulty_scores(conn, rubric_version_id, results)
        csv_buffer = io.StringIO()
        csv_writer = csv.DictWriter(
            csv_buffer,
            fieldnames=[
                "bank_question_id",
                "question_type",
                "difficulty_score",
                "difficulty_level",
                "min_required_score",
                "passed",
                "fail_reasons",
                "anti_patterns",
                "warnings",
                "constraint_density",
                "distractor_plausibility",
                "option_parallelism",
                "dependency_reasoning",
                "realistic_context",
                "ambiguity_control",
            ],
        )
        csv_writer.writeheader()
        for item in results:
            csv_writer.writerow(
                {
                    "bank_question_id": item.bank_question_id,
                    "question_type": item.question_type,
                    "difficulty_score": item.difficulty_score,
                    "difficulty_level": item.difficulty_level,
                    "min_required_score": item.min_required_score,
                    "passed": "true" if item.passed else "false",
                    "fail_reasons": "|".join(item.fail_reasons),
                    "anti_patterns": "|".join(item.anti_patterns),
                    "warnings": "|".join(item.warnings),
                    "constraint_density": item.constraint_density,
                    "distractor_plausibility": item.distractor_plausibility,
                    "option_parallelism": item.option_parallelism,
                    "dependency_reasoning": item.dependency_reasoning,
                    "realistic_context": item.realistic_context,
                    "ambiguity_control": item.ambiguity_control,
                }
            )
        csv_content = csv_buffer.getvalue()

        register_report_snapshot(
            conn,
            report_type="question_difficulty_audit_csv",
            file_path=out_csv,
            generator_script="assess_question_difficulty.py",
            source_db_arg=args.bank_db,
            row_count=len(results),
        )
    total = len(results)
    passed_count = sum(1 for result in results if result.passed)
    pass_rate = (100.0 * passed_count / total) if total else 0.0
    hard_fail_count = sum(1 for result in results if result.anti_patterns)
    threshold_fail_count = sum(1 for result in results if result.difficulty_score < result.min_required_score)

    by_type: dict[str, list[DifficultyResult]] = {}
    for result in results:
        by_type.setdefault(result.question_type, []).append(result)

    lines = [
        "# Question Difficulty Summary",
        "",
        f"- Total questions: {total}",
        f"- Passed threshold: {passed_count} ({pass_rate:.1f}%)",
        f"- Rows with anti-pattern flags: {hard_fail_count}",
        f"- Rows below required score threshold: {threshold_fail_count}",
        "",
        "## By question type",
        "",
        "| Type | Count | Required min | Mean score | Pass rate |",
        "|---|---:|---:|---:|---:|",
    ]

    for qtype, items in sorted(by_type.items(), key=lambda pair: pair[0]):
        count = len(items)
        mean_score = sum(item.difficulty_score for item in items) / max(1, count)
        type_pass = sum(1 for item in items if item.passed)
        type_rate = 100.0 * type_pass / max(1, count)
        required_min = max(item.min_required_score for item in items)
        lines.append(f"| {qtype} | {count} | {required_min} | {mean_score:.1f} | {type_rate:.1f}% |")

    summary_content = "\n".join(lines) + "\n"

    with connect_db(bank_db_path) as conn:
        ensure_report_file_store_table(conn)
        upsert_report_file_store(conn, root, out_csv, csv_content)
        upsert_report_file_store(conn, root, out_summary, summary_content)
        register_report_snapshot(
            conn,
            report_type="question_difficulty_summary_md",
            file_path=out_summary,
            generator_script="assess_question_difficulty.py",
            source_db_arg=args.bank_db,
            row_count=len(results),
        )
        conn.commit()

    if args.persist_mode in {"file-only", "both"}:
        out_csv.parent.mkdir(parents=True, exist_ok=True)
        out_csv.write_text(csv_content, encoding="utf-8")
        out_summary.write_text(summary_content, encoding="utf-8")
        print(f"WROTE_DIFFICULTY_AUDIT {out_csv.as_posix()} rows={total}")
        print(f"WROTE_DIFFICULTY_SUMMARY {out_summary.as_posix()}")

    print(f"DB_STORE_DIFFICULTY_AUDIT {out_csv.as_posix()} rows={total}")
    print(f"DB_STORE_DIFFICULTY_SUMMARY {out_summary.as_posix()}")
    print(f"DIFFICULTY_PASS_RATE {pass_rate:.1f}%")
    print(f"RUBRIC_VERSION_ID {rubric_version_id}")
    print(f"DB_DIFFICULTY_ROWS_WRITTEN {written}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
