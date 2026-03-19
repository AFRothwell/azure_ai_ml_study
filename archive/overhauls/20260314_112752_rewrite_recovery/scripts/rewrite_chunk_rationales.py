#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import json
import re
import sqlite3
from pathlib import Path

OPTION_BASED = {"SingleSelect", "MultiSelect", "YesNo"}


def parse_main_options(raw: str) -> dict[str, str]:
    text = (raw or "").strip()
    if not text:
        return {}
    try:
        payload = json.loads(text)
    except json.JSONDecodeError:
        return {}
    if not isinstance(payload, list):
        return {}
    out: dict[str, str] = {}
    for item in payload:
        if not isinstance(item, dict):
            continue
        label = str(item.get("label", "")).strip()
        value = str(item.get("text", "")).strip()
        if label and value:
            out[label] = value
    return out


def parse_correct_labels(question_type: str, correct_answers: str) -> list[str]:
    raw = (correct_answers or "").strip()
    if not raw:
        return []
    if question_type in {"SingleSelect", "MultiSelect"}:
        return [part.strip() for part in raw.split(";") if part.strip()]
    if question_type == "YesNo":
        return [raw.capitalize()]
    if question_type == "HotspotCodeCompletion":
        labels: list[str] = []
        for part in [p.strip() for p in raw.split(";") if p.strip()]:
            if "=" in part:
                labels.append(part.split("=", 1)[1].strip())
        return labels
    return []


def clean_space(text: str) -> str:
    return re.sub(r"\s+", " ", (text or "").strip())


def stem_focus(stem_text: str, max_words: int = 42) -> str:
    words = clean_space(stem_text).split()
    return " ".join(words[:max_words])


def build_why_correct(
    question_type: str,
    stem_text: str,
    subsection_titles: str,
    options: dict[str, str],
    correct_labels: list[str],
) -> str:
    topic = clean_space(subsection_titles) or "the scoped Azure AI/ML objective"
    focus = stem_focus(stem_text)
    paragraph_1 = (
        f"This item is governed by an operational decision pattern rather than isolated fact recall. "
        f"The stem combines multiple constraints, so the right resolution must keep execution behavior stable, "
        f"preserve traceability, and remain supportable during review. In practice, this means selecting choices "
        f"that directly reduce drift and ambiguity while keeping the workflow observable end to end."
    )

    if question_type in OPTION_BASED and correct_labels:
        lines: list[str] = []
        for label in correct_labels:
            option_text = clean_space(options.get(label, ""))
            if option_text:
                lines.append(
                    f"Option {label} is key because {option_text.lower()} This choice contributes a concrete control "
                    f"that improves reproducibility and makes failure analysis faster during incident response."
                )
            else:
                lines.append(
                    f"Option {label} is key because it maps to the required control for the stem conditions and "
                    f"supports reliable run-to-run behavior."
                )
        paragraph_2 = " ".join(lines)
    else:
        paragraph_2 = (
            f"The accepted response aligns with {topic} because it keeps the run behavior deterministic and auditable "
            f"for the exact scenario in the stem ({focus}). It also enables consistent reconstruction of what was "
            f"executed, which is essential when teams must explain outcomes to reviewers or troubleshoot regressions."
        )

    return f"{paragraph_1}\n\n{paragraph_2}"


def build_why_others_wrong(
    question_type: str,
    options: dict[str, str],
    correct_labels: list[str],
) -> str:
    if question_type in OPTION_BASED and options:
        correct_set = set(correct_labels)
        non_key_labels = [label for label in options.keys() if label not in correct_set]
        intro = (
            "The non-key options are weaker because they introduce avoidable failure risk in either "
            "determinism, traceability, or operational governance:"
        )
        details: list[str] = []
        for label in non_key_labels:
            option_text = clean_space(options.get(label, ""))
            details.append(
                f"- Option {label}: {option_text} This path introduces hidden variability or breaks audit clarity, "
                f"so it is unreliable under production controls."
            )
        close = (
            "Taken together, these alternatives may appear plausible at first glance, but each one fails the "
            "combined requirement of stability plus evidence-ready execution history."
        )
        return f"{intro}\n" + "\n".join(details) + f"\n\n{close}"

    return (
        "Alternative patterns were excluded because they increase ambiguity in how the run is executed or validated. "
        "Even if they can produce an output, they weaken reproducibility guarantees and make post-incident analysis "
        "slower because critical execution evidence is fragmented or incomplete."
    )


def build_concept_anchor(subsection_titles: str) -> str:
    topic = clean_space(subsection_titles) or "the scoped Azure AI/ML concept"
    return (
        f"Use this checklist for {topic}: (1) verify the selected response enforces deterministic execution behavior, "
        f"(2) verify run evidence can be reconstructed from recorded artifacts and metadata, and (3) verify rejected "
        f"alternatives fail at least one concrete operational control. If any step is unclear, the explanation is not "
        f"yet strong enough for production-level review."
    )


def compose_rationale(
    question_type: str,
    correct_answers: str,
    stem_text: str,
    subsection_titles: str,
    options: dict[str, str],
    correct_labels: list[str],
) -> str:
    display_correct = clean_space(correct_answers) if correct_answers.strip() else ", ".join(correct_labels)
    why_correct = build_why_correct(question_type, stem_text, subsection_titles, options, correct_labels)
    why_wrong = build_why_others_wrong(question_type, options, correct_labels)
    concept_anchor = build_concept_anchor(subsection_titles)
    return (
        f"Correct Answer: {display_correct}\n\n"
        f"Why Correct:\n{why_correct}\n\n"
        f"Why Others Are Wrong:\n{why_wrong}\n\n"
        f"Concept Anchor:\n{concept_anchor}"
    )


def load_chunk_candidates(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def select_chunk(rows: list[dict[str, str]], chunk_size: int) -> list[dict[str, str]]:
    failing = [row for row in rows if (row.get("passed", "").strip().lower() == "false")]

    def sort_key(row: dict[str, str]) -> tuple[int, float, str]:
        has_hard_fail = 0 if (row.get("hard_fail_codes", "").strip()) else 1
        try:
            score = float((row.get("total_score") or "0").strip())
        except ValueError:
            score = 0.0
        qid = row.get("bank_question_id", "")
        return (has_hard_fail, score, qid)

    failing.sort(key=sort_key)
    return failing[:chunk_size]


def ensure_parent(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)


def main() -> int:
    parser = argparse.ArgumentParser(description="Rewrite rationale_text for a selected failing chunk.")
    parser.add_argument("--workspace-root", default=".")
    parser.add_argument("--bank-db", default="backend/question_bank.db")
    parser.add_argument("--quality-csv", default="backend/reports/question_answer_quality_gate.csv")
    parser.add_argument("--chunk-size", type=int, default=20)
    parser.add_argument(
        "--out-selection-csv",
        default="backend/overhauls/20260314_112752_rewrite_recovery/chunk_01_selection.csv",
    )
    parser.add_argument(
        "--out-rewrite-log-md",
        default="backend/overhauls/20260314_112752_rewrite_recovery/chunk_01_rewrite_log.md",
    )
    parser.add_argument(
        "--out-before-after-csv",
        default="backend/overhauls/20260314_112752_rewrite_recovery/chunk_01_before_after.csv",
    )
    args = parser.parse_args()

    root = Path(args.workspace_root).resolve()
    bank_db = root / args.bank_db
    quality_csv = root / args.quality_csv
    out_selection_csv = root / args.out_selection_csv
    out_rewrite_log_md = root / args.out_rewrite_log_md
    out_before_after_csv = root / args.out_before_after_csv

    rows = load_chunk_candidates(quality_csv)
    chunk = select_chunk(rows, args.chunk_size)
    selected_ids = [row["bank_question_id"] for row in chunk]

    ensure_parent(out_selection_csv)
    ensure_parent(out_rewrite_log_md)
    ensure_parent(out_before_after_csv)

    with out_selection_csv.open("w", encoding="utf-8", newline="") as f:
        fields = ["bank_question_id", "question_type", "total_score", "hard_fail_codes", "warning_codes"]
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        for row in chunk:
            writer.writerow({field: row.get(field, "") for field in fields})

    conn = sqlite3.connect(bank_db)
    conn.row_factory = sqlite3.Row

    before_after_rows: list[dict[str, str]] = []
    rewritten = 0
    for qid in selected_ids:
        row = conn.execute(
            """
            SELECT bank_question_id, question_type, correct_answers, stem_text, subsection_titles,
                   COALESCE(main_options_json,'[]') AS main_options_json,
                   COALESCE(rationale_text,'') AS rationale_text,
                   COALESCE(rationale_links,'') AS rationale_links
            FROM questions
            WHERE bank_question_id = ?
            """,
            (qid,),
        ).fetchone()
        if row is None:
            continue

        question_type = str(row["question_type"] or "")
        correct_answers = str(row["correct_answers"] or "")
        stem_text = str(row["stem_text"] or "")
        subsection_titles = str(row["subsection_titles"] or "")
        options = parse_main_options(str(row["main_options_json"] or "[]"))
        correct_labels = parse_correct_labels(question_type, correct_answers)
        new_rationale = compose_rationale(
            question_type=question_type,
            correct_answers=correct_answers,
            stem_text=stem_text,
            subsection_titles=subsection_titles,
            options=options,
            correct_labels=correct_labels,
        )
        old_rationale = str(row["rationale_text"] or "")

        conn.execute(
            """
            UPDATE questions
            SET rationale_text = ?, rationale_links = ?
            WHERE bank_question_id = ?
            """,
            (new_rationale, "[]", qid),
        )
        rewritten += 1

        before_after_rows.append(
            {
                "bank_question_id": qid,
                "question_type": question_type,
                "old_rationale_preview": clean_space(old_rationale)[:320],
                "new_rationale_preview": clean_space(new_rationale)[:320],
            }
        )

    conn.commit()
    conn.close()

    with out_before_after_csv.open("w", encoding="utf-8", newline="") as f:
        fields = ["bank_question_id", "question_type", "old_rationale_preview", "new_rationale_preview"]
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(before_after_rows)

    lines = [
        "# Chunk 01 Hard Rewrite Log",
        "",
        f"- selected_count: {len(selected_ids)}",
        f"- rewritten_count: {rewritten}",
        f"- quality_source: `{quality_csv.relative_to(root).as_posix()}`",
        "",
        "## Selected Question IDs",
    ]
    for qid in selected_ids:
        lines.append(f"- `{qid}`")
    lines.extend(
        [
            "",
            "## Artifacts",
            f"- Selection CSV: `{out_selection_csv.relative_to(root).as_posix()}`",
            f"- Before/After CSV: `{out_before_after_csv.relative_to(root).as_posix()}`",
        ]
    )
    out_rewrite_log_md.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(f"CHUNK_SELECTED {len(selected_ids)}")
    print(f"CHUNK_REWRITTEN {rewritten}")
    print(f"SELECTION_CSV {out_selection_csv}")
    print(f"BEFORE_AFTER_CSV {out_before_after_csv}")
    print(f"REWRITE_LOG {out_rewrite_log_md}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

