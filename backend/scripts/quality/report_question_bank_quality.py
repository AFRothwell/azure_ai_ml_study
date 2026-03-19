#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import shutil
import sqlite3
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from statistics import median


def connect_db(db_path: Path) -> sqlite3.Connection:
    conn = sqlite3.connect(db_path)
    conn.execute("PRAGMA foreign_keys = ON")
    conn.execute("PRAGMA busy_timeout = 5000")
    conn.execute("PRAGMA journal_mode = WAL")
    return conn


def read_csv(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    with path.open("r", encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def to_int(value: str | None, default: int = 0) -> int:
    raw = (value or "").strip()
    if not raw:
        return default
    try:
        return int(raw)
    except ValueError:
        return default


def to_bool(value: str | None) -> bool:
    return (value or "").strip().lower() in {"1", "true", "yes", "y"}


def safe_pct(part: int, whole: int) -> float:
    if whole <= 0:
        return 0.0
    return 100.0 * part / whole


def mean(values: list[int]) -> float:
    if not values:
        return 0.0
    return sum(values) / len(values)


def split_pipe_values(value: str | None) -> list[str]:
    return [item.strip() for item in (value or "").split("|") if item.strip()]


def read_bank_rows_from_db(path: Path) -> list[dict[str, str]]:
    with connect_db(path) as conn:
        conn.row_factory = sqlite3.Row
        has_difficulty_table = conn.execute(
            "SELECT 1 FROM sqlite_master WHERE type='table' AND name='question_difficulty_scores'"
        ).fetchone() is not None

        if has_difficulty_table:
            query = """
            WITH latest_scores AS (
                SELECT
                  qds.bank_question_id,
                  qds.difficulty_score,
                  qds.passed,
                  qds.anti_patterns,
                  qds.warnings,
                  ROW_NUMBER() OVER (
                    PARTITION BY qds.bank_question_id
                    ORDER BY qds.scored_utc DESC, qds.score_id DESC
                  ) AS rn
                FROM question_difficulty_scores qds
            )
            SELECT
              q.bank_question_id,
              q.question_type,
              q.section_number,
              COALESCE(ls.difficulty_score, '') AS difficulty_score,
              CASE COALESCE(ls.passed, -1)
                WHEN 1 THEN 'true'
                WHEN 0 THEN 'false'
                ELSE ''
              END AS difficulty_pass,
              COALESCE(ls.anti_patterns, '') AS difficulty_anti_patterns,
              COALESCE(ls.warnings, '') AS difficulty_warnings
            FROM questions q
            LEFT JOIN latest_scores ls
              ON ls.bank_question_id = q.bank_question_id AND ls.rn = 1
            ORDER BY
              CASE WHEN q.quality_rank IS NULL THEN 999999 ELSE q.quality_rank END,
              q.bank_question_id
            """
        else:
            query = """
            SELECT
              bank_question_id,
              question_type,
              section_number,
              '' AS difficulty_score,
              '' AS difficulty_pass,
              '' AS difficulty_anti_patterns,
              '' AS difficulty_warnings
            FROM questions
            ORDER BY
              CASE WHEN quality_rank IS NULL THEN 999999 ELSE quality_rank END,
              bank_question_id
            """

        rows = conn.execute(query).fetchall()

    return [{key: ("" if row[key] is None else str(row[key])) for key in row.keys()} for row in rows]


def write_trend_row(path: Path, fieldnames: list[str], row: dict[str, str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    exists = path.exists()
    with path.open("a", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        if not exists:
            writer.writeheader()
        writer.writerow(row)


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


def load_csv_rows_from_report_store(db_path: Path, file_path: Path, workspace_root: Path) -> list[dict[str, str]]:
    rel_path = file_path.relative_to(workspace_root).as_posix()
    with connect_db(db_path) as conn:
        row = conn.execute(
            "SELECT content FROM report_file_store WHERE file_path = ?",
            (rel_path,),
        ).fetchone()
    if row is None or not row[0]:
        return []
    return list(csv.DictReader(io.StringIO(str(row[0]))))


def upsert_report_file_store(
    db_path: Path,
    workspace_root: Path,
    file_path: Path,
    content: str,
) -> None:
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


def register_report_snapshot(
    db_path: Path,
    report_type: str,
    file_path: Path,
    source_db_arg: str,
    row_count: int,
) -> None:
    with connect_db(db_path) as conn:
        has_table = conn.execute(
            "SELECT 1 FROM sqlite_master WHERE type='table' AND name='report_snapshots'"
        ).fetchone() is not None
        if not has_table:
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
                "report_question_bank_quality.py",
                source_db_arg,
                row_count,
                "",
                "auto-registered",
            ),
        )
        conn.commit()


def write_timestamped_snapshot(path: Path) -> Path:
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    snapshot_path = path.with_name(f"{stamp}_{path.name}")
    shutil.copy2(path, snapshot_path)
    return snapshot_path


def main() -> int:
    parser = argparse.ArgumentParser(description="Report question bank quality dashboard and trends")
    parser.add_argument("--workspace-root", default=".")
    parser.add_argument("--bank-db", default="backend/question_bank.db")
    parser.add_argument(
        "--difficulty-audit-csv",
        default="backend/reports/question_difficulty_audit.csv",
    )
    parser.add_argument(
        "--duplicates-exact-csv",
        default="backend/reports/question_bank_duplicates_exact.csv",
    )
    parser.add_argument(
        "--duplicates-smart-csv",
        default="backend/reports/question_bank_duplicates_smart.csv",
    )
    parser.add_argument(
        "--out-dashboard-md",
        default="backend/reports/question_quality_dashboard.md",
    )
    parser.add_argument(
        "--out-trends-csv",
        default="backend/reports/question_difficulty_trends.csv",
    )
    parser.add_argument(
        "--persist-mode",
        choices=["db-only", "file-only", "both"],
        default="db-only",
        help="Where to persist reports: db-only (default), file-only, or both.",
    )
    args = parser.parse_args()

    root = Path(args.workspace_root).resolve()
    bank_path = root / args.bank_db
    difficulty_path = root / args.difficulty_audit_csv
    exact_dupes_path = root / args.duplicates_exact_csv
    smart_dupes_path = root / args.duplicates_smart_csv
    dashboard_path = root / args.out_dashboard_md
    trends_path = root / args.out_trends_csv

    if not bank_path.exists():
        print(f"ERROR missing bank db: {bank_path.as_posix()}")
        return 2

    bank_rows = read_bank_rows_from_db(bank_path)
    difficulty_rows = read_csv(difficulty_path)
    exact_dupes = read_csv(exact_dupes_path)
    smart_dupes = read_csv(smart_dupes_path)

    total = len(bank_rows)
    if total == 0:
        print("ERROR bank db has 0 rows")
        return 2

    bank_by_id = {
        (row.get("bank_question_id") or "").strip(): row
        for row in bank_rows
        if (row.get("bank_question_id") or "").strip()
    }

    if difficulty_rows:
        audit_source = "difficulty_audit"
        rows_for_difficulty = difficulty_rows
    else:
        audit_source = "bank_fallback"
        rows_for_difficulty = bank_rows

    scores: list[int] = []
    pass_flags: list[bool] = []
    integrity_pass_flags: list[bool] = []
    warnings_counter: Counter[str] = Counter()
    anti_patterns_counter: Counter[str] = Counter()

    by_section_scores: dict[str, list[int]] = defaultdict(list)
    by_type_scores: dict[str, list[int]] = defaultdict(list)

    for row in rows_for_difficulty:
        qid = (row.get("bank_question_id") or "").strip()
        bank_row = bank_by_id.get(qid, row)

        score = to_int(row.get("difficulty_score") or bank_row.get("difficulty_score"), 0)
        scores.append(score)

        passed = to_bool(row.get("passed") or bank_row.get("difficulty_pass"))
        pass_flags.append(passed)

        for code in split_pipe_values(row.get("anti_patterns") or bank_row.get("difficulty_anti_patterns")):
            anti_patterns_counter[code] += 1

        for code in split_pipe_values(row.get("warnings") or bank_row.get("difficulty_warnings")):
            warnings_counter[code] += 1

        warning_codes = set(split_pipe_values(row.get("warnings") or bank_row.get("difficulty_warnings")))
        integrity_pass_flags.append(passed and ("THROWAWAY_DISTRACTOR" not in warning_codes))

        section = (bank_row.get("section_number") or "unknown").strip() or "unknown"
        question_type = (bank_row.get("question_type") or "unknown").strip() or "unknown"
        by_section_scores[section].append(score)
        by_type_scores[question_type].append(score)

    passed_count = sum(1 for flag in pass_flags if flag)
    pass_rate = safe_pct(passed_count, len(pass_flags))
    integrity_passed_count = sum(1 for flag in integrity_pass_flags if flag)
    integrity_pass_rate = safe_pct(integrity_passed_count, len(integrity_pass_flags))
    mean_score = mean(scores)
    median_score = float(median(scores)) if scores else 0.0

    short_stem_count = warnings_counter.get("SHORT_STEM", 0)
    short_stem_rate = safe_pct(short_stem_count, len(rows_for_difficulty))

    exact_dup_rate = safe_pct(len(exact_dupes), total)
    smart_dup_rate = safe_pct(len(smart_dupes), total)

    top_anti = anti_patterns_counter.most_common(12)
    top_warn = warnings_counter.most_common(12)

    dashboard_lines = [
        "# Question Quality Dashboard",
        "",
        f"- Generated at (UTC): {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%SZ')}",
        f"- Bank rows: {total}",
        f"- Difficulty source: {audit_source}",
        "",
        "## Core metrics",
        "",
        f"- Hardness pass rate: {pass_rate:.1f}% ({passed_count}/{len(pass_flags)})",
        f"- Integrity-adjusted hardness pass rate (excludes THROWAWAY_DISTRACTOR passes): {integrity_pass_rate:.1f}% ({integrity_passed_count}/{len(integrity_pass_flags)})",
        f"- Mean difficulty score: {mean_score:.2f}",
        f"- Median difficulty score: {median_score:.2f}",
        f"- Short-stem rate: {short_stem_rate:.1f}% ({short_stem_count}/{len(rows_for_difficulty)})",
        f"- Exact duplicate rate: {exact_dup_rate:.1f}% ({len(exact_dupes)}/{total})",
        f"- Near-duplicate rate: {smart_dup_rate:.1f}% ({len(smart_dupes)}/{total})",
        "",
        "## Difficulty by section",
        "",
        "| Section | Count | Mean score | Median score |",
        "|---|---:|---:|---:|",
    ]

    for section in sorted(by_section_scores.keys(), key=lambda value: (value == "unknown", value)):
        section_scores = by_section_scores[section]
        dashboard_lines.append(
            f"| {section} | {len(section_scores)} | {mean(section_scores):.2f} | {float(median(section_scores)):.2f} |"
        )

    dashboard_lines.extend([
        "",
        "## Difficulty by type",
        "",
        "| Question type | Count | Mean score | Median score |",
        "|---|---:|---:|---:|",
    ])

    for question_type in sorted(by_type_scores.keys()):
        type_scores = by_type_scores[question_type]
        dashboard_lines.append(
            f"| {question_type} | {len(type_scores)} | {mean(type_scores):.2f} | {float(median(type_scores)):.2f} |"
        )

    dashboard_lines.extend([
        "",
        "## Anti-pattern counts",
        "",
        "| Code | Count |",
        "|---|---:|",
    ])

    if top_anti:
        for code, count in top_anti:
            dashboard_lines.append(f"| {code} | {count} |")
    else:
        dashboard_lines.append("| (none) | 0 |")

    dashboard_lines.extend([
        "",
        "## Warning counts",
        "",
        "| Code | Count |",
        "|---|---:|",
    ])

    if top_warn:
        for code, count in top_warn:
            dashboard_lines.append(f"| {code} | {count} |")
    else:
        dashboard_lines.append("| (none) | 0 |")

    dashboard_content = "\n".join(dashboard_lines) + "\n"

    trend_fields = [
        "run_timestamp_utc",
        "bank_rows",
        "difficulty_source",
        "hardness_pass_rate_percent",
        "integrity_adjusted_pass_rate_percent",
        "integrity_adjusted_pass_count",
        "mean_difficulty_score",
        "median_difficulty_score",
        "short_stem_rate_percent",
        "short_stem_count",
        "anti_pattern_total",
        "exact_duplicate_rate_percent",
        "exact_duplicate_count",
        "near_duplicate_rate_percent",
        "near_duplicate_count",
    ]

    trend_row = {
        "run_timestamp_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "bank_rows": str(total),
        "difficulty_source": audit_source,
        "hardness_pass_rate_percent": f"{pass_rate:.3f}",
        "integrity_adjusted_pass_rate_percent": f"{integrity_pass_rate:.3f}",
        "integrity_adjusted_pass_count": str(integrity_passed_count),
        "mean_difficulty_score": f"{mean_score:.3f}",
        "median_difficulty_score": f"{median_score:.3f}",
        "short_stem_rate_percent": f"{short_stem_rate:.3f}",
        "short_stem_count": str(short_stem_count),
        "anti_pattern_total": str(sum(anti_patterns_counter.values())),
        "exact_duplicate_rate_percent": f"{exact_dup_rate:.3f}",
        "exact_duplicate_count": str(len(exact_dupes)),
        "near_duplicate_rate_percent": f"{smart_dup_rate:.3f}",
        "near_duplicate_count": str(len(smart_dupes)),
    }

    existing_trend_rows = read_csv(trends_path)
    if not existing_trend_rows:
        existing_trend_rows = load_csv_rows_from_report_store(bank_path, trends_path, root)
    all_trend_rows = existing_trend_rows + [trend_row]
    trend_buffer = io.StringIO()
    trend_writer = csv.DictWriter(trend_buffer, fieldnames=trend_fields)
    trend_writer.writeheader()
    trend_writer.writerows(all_trend_rows)
    trends_content = trend_buffer.getvalue()

    if args.persist_mode in {"file-only", "both"}:
        dashboard_path.parent.mkdir(parents=True, exist_ok=True)
        dashboard_path.write_text(dashboard_content, encoding="utf-8")
        trends_path.write_text(trends_content, encoding="utf-8")
        print(f"WROTE_QUALITY_DASHBOARD {dashboard_path.as_posix()}")
        print(f"WROTE_QUALITY_TRENDS {trends_path.as_posix()}")

    upsert_report_file_store(bank_path, root, dashboard_path, dashboard_content)
    upsert_report_file_store(bank_path, root, trends_path, trends_content)

    register_report_snapshot(
        db_path=bank_path,
        report_type="question_quality_dashboard_md",
        file_path=dashboard_path,
        source_db_arg=args.bank_db,
        row_count=total,
    )
    register_report_snapshot(
        db_path=bank_path,
        report_type="question_difficulty_trends_csv",
        file_path=trends_path,
        source_db_arg=args.bank_db,
        row_count=len(all_trend_rows),
    )
    print(f"DB_STORE_QUALITY_DASHBOARD {dashboard_path.as_posix()}")
    print(f"DB_STORE_QUALITY_TRENDS {trends_path.as_posix()} rows={len(all_trend_rows)}")
    print(
        "QUALITY_METRICS "
        f"pass_rate={pass_rate:.1f}% "
        f"integrity_pass_rate={integrity_pass_rate:.1f}% "
        f"mean={mean_score:.2f} "
        f"median={median_score:.2f}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
