#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import sqlite3
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path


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


def to_int(value: str | None, default: int = 0) -> int:
    raw = (value or "").strip()
    if not raw:
        return default
    try:
        return int(raw)
    except ValueError:
        return default


def safe_pct(part: int, whole: int) -> float:
    if whole <= 0:
        return 0.0
    return 100.0 * part / whole


def read_json_object(path: Path) -> dict:
    if not path.exists():
        return {}
    with path.open("r", encoding="utf-8") as f:
        data = json.load(f)
    return data if isinstance(data, dict) else {}


def read_csv_content(content: str) -> list[dict[str, str]]:
    if not content.strip():
        return []
    return list(csv.DictReader(io.StringIO(content)))


def read_csv_from_report_store(db_path: Path, file_path: Path, workspace_root: Path) -> list[dict[str, str]]:
    rel_path = file_path.relative_to(workspace_root).as_posix()
    with connect_db(db_path) as conn:
        has_table = conn.execute(
            "SELECT 1 FROM sqlite_master WHERE type='table' AND name='report_file_store'"
        ).fetchone()
        if has_table is None:
            return []
        row = conn.execute(
            "SELECT content FROM report_file_store WHERE file_path = ?",
            (rel_path,),
        ).fetchone()
    if row is None or not row[0]:
        return []
    return read_csv_content(str(row[0]))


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


def upsert_report_file_store(db_path: Path, workspace_root: Path, file_path: Path, content: str) -> None:
    rel_path = file_path.relative_to(workspace_root).as_posix()
    sha256 = hashlib.sha256(content.encode("utf-8")).hexdigest()
    imported_utc = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    with connect_db(db_path) as conn:
        ensure_report_file_store_table(conn)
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
        conn.commit()


def recommended_action(question_type: str, anti_patterns: str) -> str:
    anti_upper = anti_patterns.upper()
    if "ALL_OR_NONE_OPTION" in anti_upper:
        return "Replace all/none options with same-family plausible distractors."
    if "ONE_OPTION_COVERS_ALL" in anti_upper:
        return "Redistribute constraints so no single option trivially satisfies all requirements."
    if "MISSING_OPTIONS" in anti_upper:
        return "Restore complete option set with valid cardinality and parallel structure."

    qtype = question_type.strip()
    if qtype == "SingleSelect":
        return "Increase stem constraint density and make distractors plausibly confusable."
    if qtype == "MultiSelect":
        return "Require distinct constraints per selected option; keep non-selected options plausible."
    if qtype in {"DragDropReorder", "DragDropMatching"}:
        return "Introduce dependency realism and tighten mapping/order ambiguity."
    if qtype == "HotspotCodeCompletion":
        return "Use semantically confusable code choices; enforce intent-level discrimination."
    if qtype == "YesNo":
        return "Add conditional caveat so yes/no requires reasoning under explicit constraints."
    return "Raise reasoning depth with multi-constraint scenario and clearer distractor plausibility."


def build_snippet_index(catalog: dict) -> dict[str, list[dict]]:
    snippets = catalog.get("snippets")
    if not isinstance(snippets, list):
        return {}

    by_ref: dict[str, list[dict]] = {}
    for item in snippets:
        if not isinstance(item, dict):
            continue
        refs = item.get("syllabus_refs")
        if not isinstance(refs, list):
            continue
        for ref in refs:
            ref_key = str(ref).strip()
            if not ref_key:
                continue
            by_ref.setdefault(ref_key, []).append(item)

    for ref in by_ref:
        by_ref[ref].sort(
            key=lambda snippet: (
                -to_int(str(snippet.get("mapping_overlap_score") or "0"), 0),
                str(snippet.get("snippet_id") or ""),
            )
        )
    return by_ref


def pick_snippet_hints(
    subsection_ref: str,
    question_type: str,
    snippets_by_ref: dict[str, list[dict]],
    max_hints: int,
) -> tuple[str, str]:
    candidates = snippets_by_ref.get(subsection_ref, [])
    if not candidates or max_hints <= 0:
        return "", ""

    preferred_type = "code" if question_type in {"HotspotCodeCompletion", "DragDropReorder", "DragDropMatching"} else "step"

    picked: list[dict] = []
    for snippet in candidates:
        if str(snippet.get("snippet_type") or "").strip().lower() == preferred_type:
            picked.append(snippet)
        if len(picked) >= max_hints:
            break

    if len(picked) < max_hints:
        seen = {str(item.get("snippet_id") or "").strip() for item in picked}
        for snippet in candidates:
            snippet_id = str(snippet.get("snippet_id") or "").strip()
            if snippet_id in seen:
                continue
            picked.append(snippet)
            if len(picked) >= max_hints:
                break

    ids = [str(item.get("snippet_id") or "").strip() for item in picked if str(item.get("snippet_id") or "").strip()]
    previews = [str(item.get("snippet_text") or "").strip().replace("\n", " ") for item in picked]

    preview_text = " || ".join(previews)
    if len(preview_text) > 280:
        preview_text = preview_text[:277].rstrip() + "..."

    return "|".join(ids), preview_text


def main() -> int:
    parser = argparse.ArgumentParser(description="Run one calibration round from rewrite-priority diagnostics")
    parser.add_argument("--workspace-root", default=".")
    parser.add_argument(
        "--rewrite-priority-csv",
        default="backend/reports/question_bank_rewrite_priority.csv",
    )
    parser.add_argument(
        "--lab-snippet-catalog-json",
        default="backend/config/lab_snippet_catalog.json",
    )
    parser.add_argument(
        "--trends-csv",
        default="backend/reports/question_difficulty_trends.csv",
    )
    parser.add_argument("--queue-size", type=int, default=40)
    parser.add_argument("--snippet-hints-per-item", type=int, default=2)
    parser.add_argument("--round-label", default="")
    parser.add_argument(
        "--out-queue-csv",
        default="backend/reports/question_calibration_queue.csv",
    )
    parser.add_argument(
        "--out-summary-md",
        default="backend/reports/question_calibration_round.md",
    )
    parser.add_argument(
        "--persist-mode",
        choices=["db-only", "file-only", "both"],
        default="db-only",
        help="Where to persist reports: db-only (default), file-only, or both.",
    )
    args = parser.parse_args()

    root = Path(args.workspace_root).resolve()
    rewrite_path = root / args.rewrite_priority_csv
    bank_db_path = root / "backend/question_bank.db"
    catalog_path = root / args.lab_snippet_catalog_json
    trends_path = root / args.trends_csv
    out_queue_path = root / args.out_queue_csv
    out_summary_path = root / args.out_summary_md

    rewrite_rows = read_csv(rewrite_path)
    if not rewrite_rows:
        rewrite_rows = read_csv_from_report_store(bank_db_path, rewrite_path, root)
        if rewrite_rows:
            print(f"DB_LOAD_REWRITE_PRIORITY {rewrite_path.as_posix()} rows={len(rewrite_rows)}")
    if not rewrite_rows:
        print(f"ERROR missing rewrite priority data: {rewrite_path.as_posix()} (file or DB store)")
        return 2

    if not rewrite_rows:
        print("ERROR rewrite priority csv has 0 rows")
        return 2

    catalog = read_json_object(catalog_path)
    snippets_by_ref = build_snippet_index(catalog)

    priority_rank = {"high": 0, "medium": 1, "low": 2, "none": 3}

    for row in rewrite_rows:
        score = to_int(row.get("difficulty_score"), 0)
        min_required = to_int(row.get("difficulty_min_required_score"), 0)
        row["difficulty_gap"] = str(max(0, min_required - score))

    rewrite_rows.sort(
        key=lambda row: (
            priority_rank.get((row.get("rewrite_priority") or "").strip().lower(), 9),
            -to_int(row.get("difficulty_gap"), 0),
            row.get("section_number", ""),
            row.get("bank_question_id", ""),
        )
    )

    selected = rewrite_rows[: max(1, args.queue_size)]
    round_label = args.round_label.strip() or datetime.now(timezone.utc).strftime("round-%Y%m%dT%H%M%SZ")

    queue_rows: list[dict[str, str]] = []
    for index, row in enumerate(selected, start=1):
        subsection_ref = (row.get("primary_subsection_ref") or "").strip()
        question_type = (row.get("question_type") or "").strip()
        anti_patterns = (row.get("difficulty_anti_patterns") or "").strip()
        snippet_ids, snippet_preview = pick_snippet_hints(
            subsection_ref=subsection_ref,
            question_type=question_type,
            snippets_by_ref=snippets_by_ref,
            max_hints=max(0, args.snippet_hints_per_item),
        )

        queue_rows.append(
            {
                "round_label": round_label,
                "priority_rank": str(index),
                "rewrite_priority": (row.get("rewrite_priority") or "").strip(),
                "bank_question_id": (row.get("bank_question_id") or "").strip(),
                "section_number": (row.get("section_number") or "").strip(),
                "primary_subsection_ref": subsection_ref,
                "question_type": question_type,
                "difficulty_score": str(to_int(row.get("difficulty_score"), 0)),
                "difficulty_min_required_score": str(to_int(row.get("difficulty_min_required_score"), 0)),
                "difficulty_gap": str(to_int(row.get("difficulty_gap"), 0)),
                "difficulty_anti_patterns": anti_patterns,
                "difficulty_fail_reasons": (row.get("difficulty_fail_reasons") or "").strip(),
                "suggested_action": recommended_action(question_type, anti_patterns),
                "suggested_snippet_ids": snippet_ids,
                "suggested_snippet_preview": snippet_preview,
            }
        )

    queue_fields = [
        "round_label",
        "priority_rank",
        "rewrite_priority",
        "bank_question_id",
        "section_number",
        "primary_subsection_ref",
        "question_type",
        "difficulty_score",
        "difficulty_min_required_score",
        "difficulty_gap",
        "difficulty_anti_patterns",
        "difficulty_fail_reasons",
        "suggested_action",
        "suggested_snippet_ids",
        "suggested_snippet_preview",
    ]
    queue_buffer = io.StringIO()
    queue_writer = csv.DictWriter(queue_buffer, fieldnames=queue_fields)
    queue_writer.writeheader()
    queue_writer.writerows(queue_rows)
    queue_content = queue_buffer.getvalue()

    priorities = Counter((row.get("rewrite_priority") or "").strip().lower() for row in queue_rows)
    qtypes = Counter((row.get("question_type") or "").strip() for row in queue_rows)
    refs = Counter((row.get("primary_subsection_ref") or "").strip() for row in queue_rows)
    avg_gap = sum(to_int(row.get("difficulty_gap"), 0) for row in queue_rows) / max(1, len(queue_rows))

    trends_rows = read_csv(trends_path)
    if not trends_rows:
        trends_rows = read_csv_from_report_store(bank_db_path, trends_path, root)
        if trends_rows:
            print(f"DB_LOAD_TRENDS {trends_path.as_posix()} rows={len(trends_rows)}")
    latest = trends_rows[-1] if trends_rows else {}
    previous = trends_rows[-2] if len(trends_rows) >= 2 else {}

    latest_pass = float((latest.get("hardness_pass_rate_percent") or "0").strip() or 0)
    previous_pass = float((previous.get("hardness_pass_rate_percent") or "0").strip() or 0)
    pass_delta = latest_pass - previous_pass if previous else 0.0
    latest_integrity_pass = float((latest.get("integrity_adjusted_pass_rate_percent") or "0").strip() or 0)
    previous_integrity_pass = float((previous.get("integrity_adjusted_pass_rate_percent") or "0").strip() or 0)
    integrity_pass_delta = latest_integrity_pass - previous_integrity_pass if previous else 0.0

    lines = [
        "# Calibration Round Summary",
        "",
        f"- Round label: {round_label}",
        f"- Generated at (UTC): {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%SZ')}",
        f"- Queue size: {len(queue_rows)}",
        f"- Mean difficulty gap in queue: {avg_gap:.2f}",
        "",
        "## Priority mix",
        "",
        f"- High: {priorities.get('high', 0)} ({safe_pct(priorities.get('high', 0), len(queue_rows)):.1f}%)",
        f"- Medium: {priorities.get('medium', 0)} ({safe_pct(priorities.get('medium', 0), len(queue_rows)):.1f}%)",
        f"- Low: {priorities.get('low', 0)} ({safe_pct(priorities.get('low', 0), len(queue_rows)):.1f}%)",
        "",
        "## Top question types in queue",
        "",
        "| Question type | Count |",
        "|---|---:|",
    ]

    for qtype, count in qtypes.most_common(8):
        lines.append(f"| {qtype or '(unknown)'} | {count} |")

    lines.extend([
        "",
        "## Top subsection refs in queue",
        "",
        "| Subsection ref | Count |",
        "|---|---:|",
    ])

    for ref, count in refs.most_common(10):
        lines.append(f"| {ref or '(unknown)'} | {count} |")

    lines.extend([
        "",
        "## Latest telemetry snapshot",
        "",
        f"- Latest pass rate: {latest_pass:.3f}%",
        f"- Pass-rate delta vs previous trend row: {pass_delta:+.3f}%",
        f"- Latest integrity-adjusted pass rate: {latest_integrity_pass:.3f}%",
        f"- Integrity pass-rate delta vs previous trend row: {integrity_pass_delta:+.3f}%",
        f"- Latest mean difficulty score: {latest.get('mean_difficulty_score', 'n/a')}",
        f"- Latest short-stem rate: {latest.get('short_stem_rate_percent', 'n/a')}%",
        f"- Latest near-duplicate rate: {latest.get('near_duplicate_rate_percent', 'n/a')}%",
        "",
        "## Output artifacts",
        "",
        f"- Rewrite queue CSV: {args.out_queue_csv}",
        f"- Round summary: {args.out_summary_md}",
    ])

    summary_content = "\n".join(lines) + "\n"

    if args.persist_mode in {"file-only", "both"}:
        out_queue_path.parent.mkdir(parents=True, exist_ok=True)
        out_summary_path.parent.mkdir(parents=True, exist_ok=True)
        out_queue_path.write_text(queue_content, encoding="utf-8")
        out_summary_path.write_text(summary_content, encoding="utf-8")
        print(f"WROTE_CALIBRATION_QUEUE {out_queue_path.as_posix()} rows={len(queue_rows)}")
        print(f"WROTE_CALIBRATION_SUMMARY {out_summary_path.as_posix()}")

    upsert_report_file_store(bank_db_path, root, out_queue_path, queue_content)
    upsert_report_file_store(bank_db_path, root, out_summary_path, summary_content)
    print(f"DB_STORE_CALIBRATION_QUEUE {out_queue_path.as_posix()} rows={len(queue_rows)}")
    print(f"DB_STORE_CALIBRATION_SUMMARY {out_summary_path.as_posix()}")
    print(f"CALIBRATION_LATEST_PASS_RATE {latest_pass:.3f}%")
    print(f"CALIBRATION_PASS_RATE_DELTA {pass_delta:+.3f}%")
    print(f"CALIBRATION_LATEST_INTEGRITY_PASS_RATE {latest_integrity_pass:.3f}%")
    print(f"CALIBRATION_INTEGRITY_PASS_RATE_DELTA {integrity_pass_delta:+.3f}%")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
