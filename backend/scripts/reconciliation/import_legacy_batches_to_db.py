#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import sqlite3
import sys
from pathlib import Path
from typing import Literal

# Keep legacy intra-script imports working after folder reorganization.
SCRIPTS_ROOT = Path(__file__).resolve().parents[1]
if str(SCRIPTS_ROOT) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_ROOT))

from build_question_bank import QuestionRecord, build_records

Mode = Literal["append", "upsert", "dry-run"]


def parse_int(value: str | None) -> int | None:
    raw_value = (value or "").strip()
    if not raw_value:
        return None
    try:
        return int(raw_value)
    except ValueError:
        return None


def normalize_run_id_from_batch(batch_id: str) -> str:
    return batch_id.replace("_", "-")


def ensure_required_tables(conn: sqlite3.Connection) -> None:
    required_tables = ["questions", "question_versions", "question_lineage", "bank_runs"]
    for table_name in required_tables:
        row = conn.execute(
            "SELECT 1 FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,),
        ).fetchone()
        if row is None:
            raise RuntimeError(f"Missing required table '{table_name}'. Run migrate_db_overhaul_v1.py first.")


def get_retired_batches(conn: sqlite3.Connection) -> set[str]:
    retired_batches: set[str] = set()
    for run_id, status in conn.execute("SELECT run_id, status FROM bank_runs"):
        if (status or "").strip().lower() == "retired" and run_id:
            retired_batches.add(str(run_id).replace("-", "_"))
    return retired_batches


def load_current_question_payload(conn: sqlite3.Connection, bank_question_id: str) -> dict[str, str | int | None] | None:
    row = conn.execute(
        """
        SELECT
            stem_text,
            selection_instruction,
            correct_answers,
            correct_count,
            question_type,
            subsection_refs,
            rationale_text,
            rationale_links
        FROM questions
        WHERE bank_question_id = ?
        """,
        (bank_question_id,),
    ).fetchone()

    if row is None:
        return None

    return {
        "stem_text": row[0],
        "selection_instruction": row[1],
        "correct_answers": row[2],
        "correct_count": row[3],
        "question_type": row[4],
        "subsection_refs": row[5],
        "rationale_text": row[6],
        "rationale_links": row[7],
    }


def to_legacy_payload(record: QuestionRecord) -> dict[str, str | int | None]:
    return {
        "stem_text": record.stem_text,
        "selection_instruction": record.selection_instruction,
        "correct_answers": record.correct_answers,
        "correct_count": parse_int(record.correct_count),
        "question_type": record.question_type,
        "subsection_refs": record.subsection_refs,
        "rationale_text": record.rationale_text,
        "rationale_links": record.rationale_links,
    }


def payload_equal(left: dict[str, str | int | None], right: dict[str, str | int | None]) -> bool:
    keys = [
        "stem_text",
        "selection_instruction",
        "correct_answers",
        "correct_count",
        "question_type",
        "subsection_refs",
        "rationale_text",
        "rationale_links",
    ]
    for key in keys:
        if (left.get(key) or "") != (right.get(key) or ""):
            return False
    return True


def upsert_legacy_question_if_missing(
    conn: sqlite3.Connection,
    record: QuestionRecord,
    mode: Mode,
) -> tuple[bool, bool]:
    exists = conn.execute(
        "SELECT 1 FROM questions WHERE bank_question_id = ?",
        (record.bank_question_id,),
    ).fetchone() is not None

    if exists:
        return True, False

    if mode == "dry-run":
        return False, True

    if mode == "append" or mode == "upsert":
        conn.execute(
            """
            INSERT INTO questions (
                bank_question_id,
                batch_id,
                question_id,
                question_type,
                selection_instruction,
                correct_answers,
                correct_count,
                subsection_refs,
                primary_subsection_ref,
                section_number,
                subsection_titles,
                stem_text,
                stem_normalized,
                rationale_text,
                rationale_links,
                source_question_file,
                source_key_file,
                rank_strategy,
                main_options_json,
                matching_items_json,
                matching_targets_json,
                hotspot_placeholders_json
            ) VALUES (
                ?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?
            )
            """,
            (
                record.bank_question_id,
                record.batch_id,
                record.question_id,
                record.question_type,
                record.selection_instruction,
                record.correct_answers,
                parse_int(record.correct_count),
                record.subsection_refs,
                record.primary_subsection_ref,
                record.section_number,
                record.subsection_titles,
                record.stem_text,
                record.stem_normalized,
                record.rationale_text,
                record.rationale_links,
                record.source_question_file,
                record.source_key_file,
                "legacy_import_unranked",
                json.dumps([], ensure_ascii=False),
                json.dumps([], ensure_ascii=False),
                json.dumps([], ensure_ascii=False),
                json.dumps({}, ensure_ascii=False),
            ),
        )

        ref_values = [reference.strip() for reference in record.subsection_refs.split("|") if reference.strip()]
        for index, reference in enumerate(ref_values, start=1):
            conn.execute(
                """
                INSERT OR IGNORE INTO question_refs(bank_question_id, ref, ref_order)
                VALUES (?, ?, ?)
                """,
                (record.bank_question_id, reference, index),
            )

    return False, True


def upsert_lineage(
    conn: sqlite3.Connection,
    record: QuestionRecord,
    retired_origin: bool,
    mode: Mode,
) -> tuple[bool, bool]:
    lineage_id = f"legacy::{record.bank_question_id}"

    if mode == "dry-run":
        exists = conn.execute(
            "SELECT 1 FROM question_lineage WHERE lineage_id = ?",
            (lineage_id,),
        ).fetchone() is not None
        return exists, (not exists)

    if mode == "append":
        before = conn.total_changes
        conn.execute(
            """
            INSERT OR IGNORE INTO question_lineage (
                lineage_id,
                bank_question_id,
                origin_type,
                origin_batch_id,
                origin_question_id,
                origin_question_file,
                origin_answer_key_file,
                is_retired_origin
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                lineage_id,
                record.bank_question_id,
                "legacy_batch",
                record.batch_id,
                record.question_id,
                record.source_question_file,
                record.source_key_file,
                1 if retired_origin else 0,
            ),
        )
        inserted = conn.total_changes > before
        return (not inserted), inserted

    before = conn.total_changes
    conn.execute(
        """
        INSERT INTO question_lineage (
            lineage_id,
            bank_question_id,
            origin_type,
            origin_batch_id,
            origin_question_id,
            origin_question_file,
            origin_answer_key_file,
            is_retired_origin
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ON CONFLICT(lineage_id) DO UPDATE SET
            bank_question_id=excluded.bank_question_id,
            origin_type=excluded.origin_type,
            origin_batch_id=excluded.origin_batch_id,
            origin_question_id=excluded.origin_question_id,
            origin_question_file=excluded.origin_question_file,
            origin_answer_key_file=excluded.origin_answer_key_file,
            is_retired_origin=excluded.is_retired_origin
        """,
        (
            lineage_id,
            record.bank_question_id,
            "legacy_batch",
            record.batch_id,
            record.question_id,
            record.source_question_file,
            record.source_key_file,
            1 if retired_origin else 0,
        ),
    )
    changed = conn.total_changes > before
    return (not changed), changed


def upsert_version_row(
    conn: sqlite3.Connection,
    bank_question_id: str,
    version_number: int,
    is_current: bool,
    change_reason: str,
    author: str,
    payload: dict[str, str | int | None],
    mode: Mode,
) -> tuple[bool, bool]:
    version_id = f"{bank_question_id}::v{version_number}"

    parameters = (
        version_id,
        bank_question_id,
        version_number,
        1 if is_current else 0,
        change_reason,
        author,
        payload.get("stem_text"),
        payload.get("selection_instruction"),
        payload.get("correct_answers"),
        payload.get("correct_count"),
        payload.get("question_type"),
        payload.get("subsection_refs"),
        payload.get("rationale_text"),
        payload.get("rationale_links"),
    )

    if mode == "dry-run":
        exists = conn.execute(
            "SELECT 1 FROM question_versions WHERE version_id = ?",
            (version_id,),
        ).fetchone() is not None
        return exists, (not exists)

    if mode == "append":
        before = conn.total_changes
        conn.execute(
            """
            INSERT OR IGNORE INTO question_versions (
                version_id,
                bank_question_id,
                version_number,
                is_current,
                change_reason,
                author,
                stem_text,
                selection_instruction,
                correct_answers,
                correct_count,
                question_type,
                subsection_refs,
                rationale_text,
                rationale_links
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            parameters,
        )
        inserted = conn.total_changes > before
        return (not inserted), inserted

    before = conn.total_changes
    conn.execute(
        """
        INSERT INTO question_versions (
            version_id,
            bank_question_id,
            version_number,
            is_current,
            change_reason,
            author,
            stem_text,
            selection_instruction,
            correct_answers,
            correct_count,
            question_type,
            subsection_refs,
            rationale_text,
            rationale_links
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ON CONFLICT(version_id) DO UPDATE SET
            bank_question_id=excluded.bank_question_id,
            version_number=excluded.version_number,
            is_current=excluded.is_current,
            change_reason=excluded.change_reason,
            author=excluded.author,
            stem_text=excluded.stem_text,
            selection_instruction=excluded.selection_instruction,
            correct_answers=excluded.correct_answers,
            correct_count=excluded.correct_count,
            question_type=excluded.question_type,
            subsection_refs=excluded.subsection_refs,
            rationale_text=excluded.rationale_text,
            rationale_links=excluded.rationale_links
        """,
        parameters,
    )
    changed = conn.total_changes > before
    return (not changed), changed


def main() -> int:
    parser = argparse.ArgumentParser(description="Import legacy batch records into DB lineage/version tables")
    parser.add_argument("--workspace-root", default=".")
    parser.add_argument("--db", default="backend/question_bank.db")
    parser.add_argument("--batches-dir", default="backend/batches")
    parser.add_argument("--mode", choices=["append", "upsert", "dry-run"], default="append")
    parser.add_argument(
        "--insert-missing-questions",
        action="store_true",
        default=True,
        help="Insert legacy records that are absent from questions table (enabled by default)",
    )
    args = parser.parse_args()

    root = Path(args.workspace_root).resolve()
    database_path = root / args.db
    batches_dir = root / args.batches_dir
    mode: Mode = args.mode  # type: ignore[assignment]

    if not database_path.exists():
        print(f"ERROR missing database: {database_path.as_posix()}")
        return 2
    if not batches_dir.exists():
        print(f"ERROR missing batches directory: {batches_dir.as_posix()}")
        return 2

    records = build_records(batches_dir)

    with sqlite3.connect(database_path) as conn:
        conn.execute("PRAGMA foreign_keys = ON")
        ensure_required_tables(conn)

        retired_batches = get_retired_batches(conn)

        question_inserted = 0
        question_existing = 0

        lineage_inserted = 0
        lineage_existing = 0

        version_inserted = 0
        version_existing = 0

        for record in records:
            question_already_exists, question_was_inserted = upsert_legacy_question_if_missing(
                conn=conn,
                record=record,
                mode=mode,
            )
            if question_already_exists:
                question_existing += 1
            if question_was_inserted:
                question_inserted += 1

            retired_origin = record.batch_id in retired_batches

            lineage_already_exists, lineage_was_inserted = upsert_lineage(
                conn=conn,
                record=record,
                retired_origin=retired_origin,
                mode=mode,
            )
            if lineage_already_exists:
                lineage_existing += 1
            if lineage_was_inserted:
                lineage_inserted += 1

            legacy_payload = to_legacy_payload(record)
            current_payload = load_current_question_payload(conn, record.bank_question_id)

            if current_payload is None:
                continue

            if payload_equal(legacy_payload, current_payload):
                version_one_exists, version_one_inserted = upsert_version_row(
                    conn=conn,
                    bank_question_id=record.bank_question_id,
                    version_number=1,
                    is_current=True,
                    change_reason="legacy_import_baseline",
                    author="system_legacy_import",
                    payload=legacy_payload,
                    mode=mode,
                )
                if version_one_exists:
                    version_existing += 1
                if version_one_inserted:
                    version_inserted += 1
            else:
                version_one_exists, version_one_inserted = upsert_version_row(
                    conn=conn,
                    bank_question_id=record.bank_question_id,
                    version_number=1,
                    is_current=False,
                    change_reason="legacy_import_baseline",
                    author="system_legacy_import",
                    payload=legacy_payload,
                    mode=mode,
                )
                if version_one_exists:
                    version_existing += 1
                if version_one_inserted:
                    version_inserted += 1

                version_two_exists, version_two_inserted = upsert_version_row(
                    conn=conn,
                    bank_question_id=record.bank_question_id,
                    version_number=2,
                    is_current=True,
                    change_reason="db_current_snapshot_at_import",
                    author="system_legacy_import",
                    payload=current_payload,
                    mode=mode,
                )
                if version_two_exists:
                    version_existing += 1
                if version_two_inserted:
                    version_inserted += 1

        if mode != "dry-run":
            conn.commit()

    print(f"LEGACY_IMPORT_COMPLETE mode={mode} db={database_path.as_posix()}")
    print(f"RECORDS_TOTAL={len(records)}")
    print(f"QUESTIONS inserted={question_inserted} existing={question_existing}")
    print(f"LINEAGE inserted={lineage_inserted} existing={lineage_existing}")
    print(f"VERSIONS inserted={version_inserted} existing={version_existing}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
