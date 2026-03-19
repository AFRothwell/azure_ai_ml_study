"""Feedback persistence module for categorized question feedback."""
from __future__ import annotations

import sqlite3
import uuid
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import List, Optional, Sequence


@dataclass
class FeedbackCategory:
    category_key: str
    display_name: str


@dataclass
class QuestionFeedback:
    feedback_id: str
    bank_question_id: str
    category_key: str
    feedback_text: str
    created_utc: str
    session_id: Optional[str] = None
    rating: Optional[int] = None


DEFAULT_FEEDBACK_CATEGORIES: Sequence[tuple[str, str]] = (
    ("incorrect_unclear_definition", "Incorrect / Unclear Definition"),
    ("missing_definition", "Missing Definition"),
    ("question_issue", "Issue With Question"),
    ("bug_report", "Bug Report"),
)


def _canonical_db_path() -> Path:
    root = Path(__file__).resolve().parent.parent
    candidates = [
        root / "backend" / "question_bank.db",
        # Legacy layout fallback
        root / "azure_ai_ml_question_maker" / "question_bank.db",
    ]
    for path in candidates:
        if path.exists():
            return path
    return candidates[0]


def ensure_feedback_categories() -> List[FeedbackCategory]:
    db_path = _canonical_db_path()
    with sqlite3.connect(db_path) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS feedback_categories (
                category_key TEXT PRIMARY KEY,
                display_name TEXT NOT NULL UNIQUE,
                is_active INTEGER NOT NULL DEFAULT 1,
                created_utc TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
            """
        )
        for category_key, display_name in DEFAULT_FEEDBACK_CATEGORIES:
            conn.execute(
                """
                INSERT INTO feedback_categories (category_key, display_name, is_active)
                VALUES (?, ?, 1)
                ON CONFLICT(category_key) DO UPDATE SET
                    display_name = excluded.display_name,
                    is_active = 1
                """,
                (category_key, display_name),
            )
        conn.commit()

    return [FeedbackCategory(category_key=key, display_name=name) for key, name in DEFAULT_FEEDBACK_CATEGORIES]


def get_feedback_categories() -> List[FeedbackCategory]:
    db_path = _canonical_db_path()
    with sqlite3.connect(db_path) as conn:
        rows = conn.execute(
            """
            SELECT category_key, display_name
            FROM feedback_categories
            WHERE is_active = 1
            ORDER BY display_name
            """
        ).fetchall()
    return [FeedbackCategory(category_key=row[0], display_name=row[1]) for row in rows]


def get_feedback_tag_suggestions(limit: int = 30) -> List[str]:
    db_path = _canonical_db_path()
    with sqlite3.connect(db_path) as conn:
        rows = conn.execute(
            """
            SELECT tag_name
            FROM feedback_tags
            ORDER BY created_utc DESC, tag_name ASC
            LIMIT ?
            """,
            (limit,),
        ).fetchall()
    return [str(row[0]) for row in rows]


def get_definition_term_suggestions(limit: int = 40) -> List[str]:
    db_path = _canonical_db_path()
    with sqlite3.connect(db_path) as conn:
        rows = conn.execute(
            """
            SELECT term
            FROM feedback_definition_terms
            GROUP BY term
            ORDER BY COUNT(*) DESC, MAX(created_utc) DESC
            LIMIT ?
            """,
            (limit,),
        ).fetchall()
    return [str(row[0]) for row in rows]


def add_feedback_category(category_key: str, display_name: str) -> None:
    normalized_key = category_key.strip().lower().replace(" ", "_")
    normalized_name = display_name.strip()
    if not normalized_key or not normalized_name:
        raise ValueError("Category key and display name are required")

    db_path = _canonical_db_path()
    with sqlite3.connect(db_path) as conn:
        conn.execute(
            """
            INSERT INTO feedback_categories (category_key, display_name, is_active)
            VALUES (?, ?, 1)
            ON CONFLICT(category_key) DO UPDATE SET
                display_name = excluded.display_name,
                is_active = 1
            """,
            (normalized_key, normalized_name),
        )
        conn.commit()


def _ensure_tag(conn: sqlite3.Connection, tag_name: str) -> str:
    clean_tag = tag_name.strip().lower()
    if not clean_tag:
        raise ValueError("Tag cannot be empty")

    existing = conn.execute(
        "SELECT tag_id FROM feedback_tags WHERE tag_name = ? COLLATE NOCASE",
        (clean_tag,),
    ).fetchone()
    if existing:
        return str(existing[0])

    tag_id = str(uuid.uuid4())
    conn.execute(
        "INSERT INTO feedback_tags (tag_id, tag_name, created_utc) VALUES (?, ?, ?)",
        (tag_id, clean_tag, datetime.utcnow().isoformat()),
    )
    return tag_id


def save_feedback(
    bank_question_id: str,
    feedback_text: str,
    category_key: str,
    tags: Optional[Sequence[str]] = None,
    flagged_terms: Optional[Sequence[str]] = None,
    session_id: Optional[str] = None,
    rating: Optional[int] = None,
) -> str:
    if rating is not None and not (1 <= rating <= 5):
        raise ValueError(f"Rating must be between 1 and 5, got {rating}")
    if not feedback_text.strip():
        raise ValueError("Feedback text cannot be empty")
    if not category_key.strip():
        raise ValueError("Feedback category is required")

    feedback_id = str(uuid.uuid4())
    db_path = _canonical_db_path()

    with sqlite3.connect(db_path) as conn:
        conn.execute("PRAGMA foreign_keys = ON")
        conn.execute(
            """
            INSERT INTO question_feedback (
                feedback_id,
                bank_question_id,
                category_key,
                feedback_text,
                created_utc,
                session_id,
                rating
            ) VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                feedback_id,
                bank_question_id,
                category_key.strip(),
                feedback_text.strip(),
                datetime.utcnow().isoformat(),
                session_id,
                rating,
            ),
        )

        if tags:
            for tag in tags:
                clean = tag.strip()
                if not clean:
                    continue
                tag_id = _ensure_tag(conn, clean)
                conn.execute(
                    """
                    INSERT OR IGNORE INTO question_feedback_tags (feedback_id, tag_id)
                    VALUES (?, ?)
                    """,
                    (feedback_id, tag_id),
                )

        if flagged_terms:
            for term in flagged_terms:
                clean_term = term.strip().lower()
                if not clean_term:
                    continue
                conn.execute(
                    """
                    INSERT OR IGNORE INTO feedback_definition_terms (feedback_id, term, created_utc)
                    VALUES (?, ?, ?)
                    """,
                    (feedback_id, clean_term, datetime.utcnow().isoformat()),
                )

        conn.commit()

    return feedback_id


def get_feedback_count(bank_question_id: str) -> int:
    db_path = _canonical_db_path()
    with sqlite3.connect(db_path) as conn:
        result = conn.execute(
            "SELECT COUNT(*) FROM question_feedback WHERE bank_question_id = ?",
            (bank_question_id,),
        ).fetchone()
    return result[0] if result else 0
