#!/usr/bin/env python3
from __future__ import annotations

import argparse
import re
import sqlite3
from pathlib import Path


def run_query(
    db_path: Path,
    question: str,
    top_k: int,
    required_only: bool,
    code_only: bool,
) -> list[tuple]:
    conn = sqlite3.connect(db_path)

    where = []
    params: list[object] = [question]

    if required_only:
        where.append("c.included = 1")
    if code_only:
        where.append("c.chunk_type = 'code'")

    where_sql = ""
    if where:
        where_sql = "WHERE " + " AND ".join(where)
        where_sql += " AND chunks_fts MATCH ?"
    else:
        where_sql = "WHERE chunks_fts MATCH ?"

    tokens = [t for t in re.findall(r"[A-Za-z0-9_]+", question.lower()) if len(t) >= 2]
    fts_query = " OR ".join(tokens) if tokens else question

    sql = f"""
        SELECT
            c.chunk_id,
            c.ord,
            c.repo,
            c.title,
            c.local_file,
            c.chunk_type,
            c.section_name,
            c.language,
            c.content,
            bm25(chunks_fts) AS score
        FROM chunks_fts
        JOIN chunks c ON c.chunk_id = chunks_fts.chunk_id
        {where_sql}
        ORDER BY score ASC
        LIMIT ?
    """

    params[0] = fts_query
    params.append(top_k)

    rows = conn.execute(sql, params).fetchall()

    if not rows and tokens:
        like_where = []
        like_params: list[object] = []

        if required_only:
            like_where.append("included = 1")
        if code_only:
            like_where.append("chunk_type = 'code'")

        token_clauses = []
        for token in tokens[:8]:
            token_clauses.append("(content LIKE ? OR title LIKE ? OR section_name LIKE ?)")
            like_params.extend([f"%{token}%", f"%{token}%", f"%{token}%"])

        if token_clauses:
            like_where.append("(" + " OR ".join(token_clauses) + ")")

        where_sql_like = "WHERE " + " AND ".join(like_where) if like_where else ""

        fallback_sql = f"""
            SELECT
                chunk_id,
                ord,
                repo,
                title,
                local_file,
                chunk_type,
                section_name,
                language,
                content,
                0.0 AS score
            FROM chunks
            {where_sql_like}
            LIMIT ?
        """
        like_params.append(top_k)
        rows = conn.execute(fallback_sql, like_params).fetchall()

    conn.close()
    return rows


def main() -> int:
    parser = argparse.ArgumentParser(description="Query local labs RAG DB")
    parser.add_argument("question", help="Your query text")
    parser.add_argument("--db", default="labs_rag/rag.db", help="Path to rag.db")
    parser.add_argument("--top-k", type=int, default=8, help="Number of results")
    parser.add_argument("--required-only", action="store_true", help="Only return required-lab chunks")
    parser.add_argument("--code-only", action="store_true", help="Only return code chunks")
    args = parser.parse_args()

    db_path = Path(args.db)
    if not db_path.exists():
        raise FileNotFoundError(f"DB not found: {db_path}")

    rows = run_query(
        db_path=db_path,
        question=args.question,
        top_k=args.top_k,
        required_only=args.required_only,
        code_only=args.code_only,
    )

    if not rows:
        print("No matches found.")
        return 0

    for i, row in enumerate(rows, start=1):
        chunk_id, order, repo, title, local_file, chunk_type, section_name, language, content, score = row
        preview = content if len(content) <= 700 else content[:700] + "..."
        print(f"\n[{i}] score={score:.4f} | {repo} | lab #{order} | {title}")
        print(f"    file={local_file} | type={chunk_type} | section={section_name} | language={language or '-'}")
        print("    ---")
        print(preview)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
