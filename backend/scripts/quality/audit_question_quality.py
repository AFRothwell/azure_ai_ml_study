#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import re
import sqlite3
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

INSTR_EXPECTED: dict[str, tuple[str, ...]] = {
    "SingleSelect": ("Select one answer.",),
    "YesNo": ("Select one answer.",),
    "MultiSelect": ("Select all that apply.", "Select two answers.", "Select three answers.", "Select four answers."),
    "DragDropReorder": ("Drag and drop",),
    "DragDropMatching": ("Match each", "Drag the items"),
    "HotspotCodeCompletion": ("Select the correct option for each placeholder.",),
}

RATIONALE_MARKERS: list[tuple[str, str]] = [
    ("Correct Answer:", "correct_answer"),
    ("Why Correct:", "why_correct"),
    ("Why Others Are Wrong:", "why_others_wrong"),
    ("Concept Anchor:", "concept_anchor"),
]

RATIONALE_MIN_TOTAL_WORDS = 30
RATIONALE_MIN_WHY_CORRECT_WORDS = 6
RATIONALE_MIN_WHY_OTHERS_WRONG_WORDS = 5
RATIONALE_MIN_CONCEPT_ANCHOR_WORDS = 3


@dataclass
class QualityIssue:
    severity: str
    bank_question_id: str
    code: str
    message: str


def parse_syllabus_refs(path: Path) -> set[str]:
    text = path.read_text(encoding="utf-8")
    return set(re.findall(r"Sub-subsection\s+(\d+\.\d+\.\d+):", text))


def check_instruction(question_type: str, instruction: str) -> bool:
    expected = INSTR_EXPECTED.get(question_type)
    if not expected:
        return True
    if question_type in {"DragDropReorder", "DragDropMatching"}:
        return any(instruction.lower().startswith(prefix.lower()) for prefix in expected)
    if question_type == "MultiSelect":
        normalized = instruction.lower().strip()
        if normalized.startswith("select all that apply."):
            return True
        return re.match(r"^select\s+(two|three|four|\d+)\s+answers?\.$", normalized) is not None
    return instruction in expected


def normalize_instruction(question_type: str, instruction: str) -> str:
    instruction = instruction.strip()
    if question_type == "HotspotCodeCompletion" and instruction == "Select the correct option for the placeholder.":
        return "Select the correct option for each placeholder."
    return instruction


def has_required_rationale_sections(text: str) -> bool:
    return (
        "Correct Answer:" in text
        and "Why Correct:" in text
        and "Why Others Are Wrong:" in text
        and "Concept Anchor:" in text
    )


def word_count(text: str) -> int:
    return len(re.findall(r"[A-Za-z0-9']+", text))


def has_sentence_ending(text: str) -> bool:
    return re.search(r"[.!?]", text) is not None


def extract_rationale_sections(text: str) -> dict[str, str]:
    sections: dict[str, str] = {}
    for index, (marker, key) in enumerate(RATIONALE_MARKERS):
        start = text.find(marker)
        if start < 0:
            sections[key] = ""
            continue

        body_start = start + len(marker)
        body_end = len(text)
        for next_marker, _ in RATIONALE_MARKERS[index + 1 :]:
            next_pos = text.find(next_marker, body_start)
            if next_pos >= 0 and next_pos < body_end:
                body_end = next_pos

        sections[key] = text[body_start:body_end].strip()
    return sections


def default_rationale(question_type: str, correct_answers: str, topic: str, stem_preview: str) -> str:
    return (
        f"Correct Answer: {correct_answers.strip()}\n"
        f"Why Correct: This keyed response aligns with the expected {question_type or 'question'} behavior for {topic}.\n"
        "Why Others Are Wrong: Alternative options/mappings conflict with the prompt constraints or required selection logic.\n"
        f"Concept Anchor: {topic} (prompt focus: {stem_preview})."
    )


def read_bank_rows_from_db(path: Path) -> list[dict[str, str]]:
    with sqlite3.connect(path) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute(
            """
            SELECT
              bank_question_id,
              question_type,
              selection_instruction,
              subsection_refs,
              rationale_text,
              rationale_links,
              correct_answers,
              stem_text,
              subsection_titles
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


def update_bank_rows_in_db(path: Path, rows: list[dict[str, str]]) -> None:
    updates: list[tuple[str, str, str, str]] = []
    for row in rows:
        qid = (row.get("bank_question_id") or "").strip()
        if not qid:
            continue
        updates.append(
            (
                (row.get("selection_instruction") or "").strip(),
                (row.get("rationale_text") or "").strip(),
                (row.get("rationale_links") or "").strip(),
                qid,
            )
        )
    with sqlite3.connect(path) as conn:
        conn.executemany(
            """
            UPDATE questions
            SET selection_instruction = ?,
                rationale_text = ?,
                rationale_links = ?
            WHERE bank_question_id = ?
            """,
            updates,
        )
        conn.commit()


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


def audit_canonical_bank_rows(
    rows: list[dict[str, str]],
    syllabus_refs: set[str],
    apply_fixes: bool,
) -> tuple[list[QualityIssue], list[dict[str, str]], int]:
    issues: list[QualityIssue] = []
    fixes = 0

    for row in rows:
        qid = (row.get("bank_question_id") or "").strip()
        qtype = (row.get("question_type") or "").strip()
        instruction = (row.get("selection_instruction") or "").strip()
        refs = [r.strip() for r in (row.get("subsection_refs") or "").split("|") if r.strip()]
        rationale_text = (row.get("rationale_text") or "").strip()
        correct_answers = (row.get("correct_answers") or "").strip()
        stem_text = (row.get("stem_text") or "").strip()
        topic = (row.get("subsection_titles") or "the referenced syllabus topic").strip()

        if not refs:
            issues.append(QualityIssue("error", qid, "MISSING_SUBSECTION_REFS", "subsection_refs is empty"))
        for ref in refs:
            if ref not in syllabus_refs:
                issues.append(QualityIssue("error", qid, "BAD_SYLLABUS_REF", f"Reference {ref} not found in syllabus"))

        normalized_instruction = normalize_instruction(qtype, instruction)
        if apply_fixes and normalized_instruction != instruction:
            row["selection_instruction"] = normalized_instruction
            instruction = normalized_instruction
            fixes += 1

        if not check_instruction(qtype, instruction):
            issues.append(QualityIssue("error", qid, "BAD_INSTRUCTION", f"Instruction '{instruction}' not valid for {qtype}"))

        if not stem_text:
            issues.append(QualityIssue("error", qid, "EMPTY_STEM", "stem_text is empty"))

        if apply_fixes and not has_required_rationale_sections(rationale_text):
            stem_preview = re.sub(r"\s+", " ", stem_text)[:180] if stem_text else "n/a"
            row["rationale_text"] = default_rationale(qtype, correct_answers, topic, stem_preview)
            rationale_text = row["rationale_text"]
            fixes += 1

        if not has_required_rationale_sections(rationale_text):
            issues.append(QualityIssue("error", qid, "RATIONALE_STRUCTURE", "Missing required rationale sections"))
        else:
            rationale_sections = extract_rationale_sections(rationale_text)

            total_words = word_count(rationale_text)
            if total_words < RATIONALE_MIN_TOTAL_WORDS:
                issues.append(
                    QualityIssue(
                        "error",
                        qid,
                        "RATIONALE_TOO_SHORT",
                        (
                            f"Rationale has {total_words} words; "
                            f"minimum required is {RATIONALE_MIN_TOTAL_WORDS}"
                        ),
                    )
                )

            why_correct_words = word_count(rationale_sections.get("why_correct", ""))
            if why_correct_words < RATIONALE_MIN_WHY_CORRECT_WORDS:
                issues.append(
                    QualityIssue(
                        "error",
                        qid,
                        "RATIONALE_WHY_CORRECT_THIN",
                        (
                            f"'Why Correct' has {why_correct_words} words; "
                            f"minimum required is {RATIONALE_MIN_WHY_CORRECT_WORDS}"
                        ),
                    )
                )

            why_others_words = word_count(rationale_sections.get("why_others_wrong", ""))
            if why_others_words < RATIONALE_MIN_WHY_OTHERS_WRONG_WORDS:
                issues.append(
                    QualityIssue(
                        "error",
                        qid,
                        "RATIONALE_WHY_OTHERS_THIN",
                        (
                            f"'Why Others Are Wrong' has {why_others_words} words; "
                            f"minimum required is {RATIONALE_MIN_WHY_OTHERS_WRONG_WORDS}"
                        ),
                    )
                )

            concept_anchor_words = word_count(rationale_sections.get("concept_anchor", ""))
            if concept_anchor_words < RATIONALE_MIN_CONCEPT_ANCHOR_WORDS:
                issues.append(
                    QualityIssue(
                        "error",
                        qid,
                        "RATIONALE_CONCEPT_ANCHOR_THIN",
                        (
                            f"'Concept Anchor' has {concept_anchor_words} words; "
                            f"minimum required is {RATIONALE_MIN_CONCEPT_ANCHOR_WORDS}"
                        ),
                    )
                )

            if not has_sentence_ending(rationale_sections.get("why_correct", "")):
                issues.append(
                    QualityIssue(
                        "error",
                        qid,
                        "RATIONALE_CLARITY_WHY_CORRECT",
                        "'Why Correct' should contain at least one complete sentence.",
                    )
                )

            if not has_sentence_ending(rationale_sections.get("why_others_wrong", "")):
                issues.append(
                    QualityIssue(
                        "error",
                        qid,
                        "RATIONALE_CLARITY_WHY_OTHERS",
                        "'Why Others Are Wrong' should contain at least one complete sentence.",
                    )
                )

            if "This keyed response aligns with the expected" in rationale_text:
                issues.append(
                    QualityIssue(
                        "error",
                        qid,
                        "RATIONALE_GENERIC_TEMPLATE",
                        "Rationale uses generic template wording; replace with item-specific explanation.",
                    )
                )

        if apply_fixes:
            links = (row.get("rationale_links") or "").strip()
            if not links:
                row["rationale_links"] = "[]"
                fixes += 1

    return issues, rows, fixes


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit question quality using canonical bank DB")
    parser.add_argument("--workspace-root", default=".")
    parser.add_argument("--bank-db", default="backend/question_bank.db")
    parser.add_argument("--syllabus", default="data/syllabus.md")
    parser.add_argument("--report-csv", default="backend/reports/question_quality_audit.csv")
    parser.add_argument("--apply-fixes", action="store_true")
    parser.add_argument(
        "--persist-mode",
        choices=["db-only", "file-only", "both"],
        default="db-only",
        help="Where to persist audit report: db-only (default), file-only, or both.",
    )
    args = parser.parse_args()

    root = Path(args.workspace_root).resolve()
    bank_db_path = root / args.bank_db
    syllabus_path = root / args.syllabus
    report_path = root / args.report_csv

    if not bank_db_path.exists():
        print(f"ERROR missing bank db: {bank_db_path.as_posix()}")
        return 2

    rows = read_bank_rows_from_db(bank_db_path)

    syllabus_refs = parse_syllabus_refs(syllabus_path)
    issues, rows, fixes = audit_canonical_bank_rows(rows, syllabus_refs, args.apply_fixes)

    if args.apply_fixes and rows:
        update_bank_rows_in_db(bank_db_path, rows)

    csv_buffer = io.StringIO()
    writer = csv.DictWriter(csv_buffer, fieldnames=["severity", "bank_question_id", "code", "message"])
    writer.writeheader()
    for issue in issues:
        writer.writerow({
            "severity": issue.severity,
            "bank_question_id": issue.bank_question_id,
            "code": issue.code,
            "message": issue.message,
        })
    csv_content = csv_buffer.getvalue()

    with sqlite3.connect(bank_db_path) as conn:
        upsert_report_file_store(conn, root, report_path, csv_content)
        conn.commit()

    if args.persist_mode in {"file-only", "both"}:
        report_path.parent.mkdir(parents=True, exist_ok=True)
        report_path.write_text(csv_content, encoding="utf-8")
        print(f"QUALITY_AUDIT_REPORT {report_path.as_posix()}")

    print(f"DB_STORE_QUALITY_AUDIT_REPORT {report_path.as_posix()}")

    errors = sum(1 for i in issues if i.severity == "error")
    warns = sum(1 for i in issues if i.severity == "warn")
    print(f"ISSUES errors={errors} warnings={warns} total={len(issues)}")
    if args.apply_fixes:
        print(f"AUTO_FIXES_APPLIED {fixes}")

    return 1 if errors > 0 else 0


if __name__ == "__main__":
    raise SystemExit(main())
