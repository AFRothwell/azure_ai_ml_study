#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import hashlib
import io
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


def parse_int(value: str | None, default: int = 0) -> int:
    raw = (value or "").strip()
    if not raw:
        return default
    try:
        return int(raw)
    except ValueError:
        return default


def parse_float(value: str | None, default: float = 0.0) -> float:
    raw = (value or "").strip()
    if not raw:
        return default
    try:
        return float(raw)
    except ValueError:
        return default


def append_row(path: Path, fieldnames: list[str], row: dict[str, str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    exists = path.exists()
    with path.open("a", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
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
    row = conn.execute(
        "SELECT content FROM report_file_store WHERE file_path = ?",
        (rel_path,),
    ).fetchone()
    if not row or not row[0]:
        return []
    return list(csv.DictReader(io.StringIO(row[0])))


def main() -> int:
    parser = argparse.ArgumentParser(description="Append calibration round metrics to calibration history")
    parser.add_argument("--workspace-root", default=".")
    parser.add_argument(
        "--queue-csv",
        default="backend/reports/question_calibration_queue.csv",
    )
    parser.add_argument(
        "--trends-csv",
        default="backend/reports/question_difficulty_trends.csv",
    )
    parser.add_argument(
        "--history-csv",
        default="backend/reports/question_calibration_history.csv",
    )
    parser.add_argument("--round-notes", default="")
    parser.add_argument(
        "--persist-mode",
        choices=["db-only", "file-only", "both"],
        default="db-only",
        help="Where to persist calibration history: db-only (default), file-only, or both.",
    )
    args = parser.parse_args()

    root = Path(args.workspace_root).resolve()
    queue_path = root / args.queue_csv
    trends_path = root / args.trends_csv
    history_path = root / args.history_csv
    bank_db_path = root / "backend/question_bank.db"

    if not bank_db_path.exists():
        print(f"ERROR missing bank db: {bank_db_path.as_posix()}")
        return 2

    with connect_db(bank_db_path) as conn:
        queue_rows = read_csv(queue_path) if queue_path.exists() else read_csv_from_report_store(conn, root, queue_path)
        trends_rows = read_csv(trends_path) if trends_path.exists() else read_csv_from_report_store(conn, root, trends_path)

    if not queue_rows:
        print("ERROR queue csv has 0 rows (file and DB store)")
        return 2

    round_label = (queue_rows[0].get("round_label") or "").strip() or datetime.now(timezone.utc).strftime("round-%Y%m%dT%H%M%SZ")
    queue_size = len(queue_rows)

    priorities = Counter((row.get("rewrite_priority") or "").strip().lower() for row in queue_rows)
    avg_gap = sum(parse_int(row.get("difficulty_gap"), 0) for row in queue_rows) / max(1, queue_size)

    latest = trends_rows[-1] if trends_rows else {}
    previous = trends_rows[-2] if len(trends_rows) >= 2 else {}

    latest_pass = parse_float(latest.get("hardness_pass_rate_percent"), 0.0)
    prev_pass = parse_float(previous.get("hardness_pass_rate_percent"), latest_pass)
    pass_delta = latest_pass - prev_pass if previous else 0.0

    latest_mean_score = parse_float(latest.get("mean_difficulty_score"), 0.0)
    latest_short_stem = parse_float(latest.get("short_stem_rate_percent"), 0.0)
    latest_near_dup = parse_float(latest.get("near_duplicate_rate_percent"), 0.0)

    history_fields = [
        "run_timestamp_utc",
        "round_label",
        "queue_size",
        "high_priority_count",
        "medium_priority_count",
        "low_priority_count",
        "mean_difficulty_gap",
        "latest_hardness_pass_rate_percent",
        "pass_rate_delta_vs_prev_percent",
        "latest_mean_difficulty_score",
        "latest_short_stem_rate_percent",
        "latest_near_duplicate_rate_percent",
        "notes",
    ]

    row = {
        "run_timestamp_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "round_label": round_label,
        "queue_size": str(queue_size),
        "high_priority_count": str(priorities.get("high", 0)),
        "medium_priority_count": str(priorities.get("medium", 0)),
        "low_priority_count": str(priorities.get("low", 0)),
        "mean_difficulty_gap": f"{avg_gap:.3f}",
        "latest_hardness_pass_rate_percent": f"{latest_pass:.3f}",
        "pass_rate_delta_vs_prev_percent": f"{pass_delta:+.3f}",
        "latest_mean_difficulty_score": f"{latest_mean_score:.3f}",
        "latest_short_stem_rate_percent": f"{latest_short_stem:.3f}",
        "latest_near_duplicate_rate_percent": f"{latest_near_dup:.3f}",
        "notes": args.round_notes.strip(),
    }

    history_rows: list[dict[str, str]]
    with connect_db(bank_db_path) as conn:
        if history_path.exists():
            history_rows = read_csv(history_path)
        else:
            history_rows = read_csv_from_report_store(conn, root, history_path)

    history_rows.append(row)

    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=history_fields)
    writer.writeheader()
    writer.writerows(history_rows)
    history_content = buffer.getvalue()

    with connect_db(bank_db_path) as conn:
        upsert_report_file_store(conn, root, history_path, history_content)
        conn.commit()

    if args.persist_mode in {"file-only", "both"}:
        history_path.parent.mkdir(parents=True, exist_ok=True)
        history_path.write_text(history_content, encoding="utf-8")
        print(f"APPENDED_CALIBRATION_HISTORY {history_path.as_posix()}")

    print(f"DB_STORE_CALIBRATION_HISTORY {history_path.as_posix()}")

    print(f"ROUND_LABEL {round_label}")
    print(f"QUEUE_SIZE {queue_size}")
    print(f"HARDNESS_PASS_RATE {latest_pass:.3f}%")
    print(f"PASS_RATE_DELTA {pass_delta:+.3f}%")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
