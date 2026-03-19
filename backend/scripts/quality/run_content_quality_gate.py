#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import os
import re
import sqlite3
import sys
from collections import Counter
from datetime import datetime, timezone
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

MARKERS = [
    ("Correct Answer:", "correct_answer"),
    ("Why Correct:", "why_correct"),
    ("Why Others Are Wrong:", "why_others_wrong"),
    ("Concept Anchor:", "concept_anchor"),
]
OPTION_BASED = {"SingleSelect", "MultiSelect", "YesNo"}


def connect_db(db_path: Path) -> sqlite3.Connection:
    conn = sqlite3.connect(db_path)
    conn.execute("PRAGMA foreign_keys = ON")
    conn.execute("PRAGMA busy_timeout = 5000")
    conn.execute("PRAGMA journal_mode = WAL")
    return conn


def load_yaml(path: Path) -> dict[str, Any]:
    if yaml is None:
        raise SystemExit("ERROR PyYAML is required. Install with: pip install pyyaml")
    with path.open("r", encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


def word_count(text: str) -> int:
    return len(re.findall(r"[A-Za-z0-9']+", text or ""))


def tokenize(text: str) -> set[str]:
    clean = re.sub(r"[^a-z0-9\s]", " ", (text or "").lower())
    return {token for token in clean.split() if token}


def split_refs(raw: str) -> list[str]:
    return [part.strip() for part in (raw or "").split("|") if part.strip()]


def ref_prefix_2(ref: str) -> str:
    parts = ref.split(".")
    return ".".join(parts[:2]) if len(parts) >= 2 else ref


def ref_prefix_1(ref: str) -> str:
    return ref.split(".")[0] if ref else ""


def normalize_term_key(term: str) -> str:
    clean = re.sub(r"[^a-z0-9\s]", " ", (term or "").lower())
    return re.sub(r"\s+", " ", clean).strip()


def parse_sections(rationale_text: str) -> dict[str, str]:
    out: dict[str, str] = {}
    for i, (marker, key) in enumerate(MARKERS):
        start = rationale_text.find(marker)
        if start < 0:
            out[key] = ""
            continue
        s = start + len(marker)
        e = len(rationale_text)
        for next_marker, _ in MARKERS[i + 1 :]:
            p = rationale_text.find(next_marker, s)
            if p >= 0 and p < e:
                e = p
        out[key] = rationale_text[s:e].strip()
    return out


def parse_json_options(raw: str) -> dict[str, str]:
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
    for i, item in enumerate(payload, start=1):
        if isinstance(item, dict):
            label = str(item.get("label", "")).strip() or str(i)
            value = str(item.get("text", "")).strip()
        else:
            label = str(i)
            value = str(item).strip()
        if label and value:
            out[label] = value
    return out


def parse_correct_labels(question_type: str, correct_answers: str) -> list[str]:
    raw = (correct_answers or "").strip()
    if not raw:
        return []
    if question_type in {"SingleSelect", "MultiSelect"}:
        return [t.strip() for t in raw.split(";") if t.strip()]
    if question_type == "YesNo":
        return [raw.capitalize()]
    return []


def mentioned_labels(text: str) -> set[str]:
    labels: set[str] = set()
    patterns = [
        r"\b([A-Z])\b\s*:",
        r"[-*]\s*([A-Z])\b",
        r"\b([A-Z])\b\s+(?:is|are|does|introduces|causes|fails|misses|ignores|conflicts)",
        r"\b(Yes|No)\b\s*:",
        r"\b(Yes|No)\b\s+(?:is|are|does|introduces|causes|fails|misses|ignores|conflicts)",
    ]
    for pattern in patterns:
        for m in re.finditer(pattern, text or "", flags=re.IGNORECASE | re.MULTILINE):
            t = m.group(1).strip()
            if not t:
                continue
            labels.add(t.upper() if len(t) == 1 else t.capitalize())
    return labels


def parse_glossary_entries(glossary_text: str) -> dict[str, str]:
    out: dict[str, str] = {}
    matches = list(re.finditer(r"(?m)^###\s+(.+?)\s*$", glossary_text))
    for i, m in enumerate(matches):
        term = m.group(1).strip()
        s = m.end()
        e = matches[i + 1].start() if i + 1 < len(matches) else len(glossary_text)
        out[term] = glossary_text[s:e].strip()
    return out


def extract_subsection(block: str, title: str) -> str:
    start_patterns = [
        re.compile(rf"(?mi)^##+\s*{re.escape(title)}\s*$"),
        re.compile(rf"(?mi)^\s*\*\*\s*{re.escape(title)}\s*\*\*\s*:?\s*$"),
    ]
    any_section = re.compile(
        r"(?mi)^\s*(?:##+\s*(Shorthand|Longhand)|\*\*\s*(Shorthand|Longhand)\s*\*\*\s*:?)\s*$"
    )

    start_match = None
    for pattern in start_patterns:
        start_match = pattern.search(block)
        if start_match:
            break
    if not start_match:
        return ""

    s = start_match.end()
    tail = block[s:]
    n = any_section.search(tail)
    e = s + n.start() if n else len(block)
    section = block[s:e]
    cleaned_lines = [line for line in section.splitlines() if line.strip() != "---"]
    return "\n".join(cleaned_lines).strip()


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


def upsert_report(conn: sqlite3.Connection, root: Path, file_path: Path, content: str) -> None:
    ensure_report_file_store_table(conn)
    rel = file_path.relative_to(root).as_posix()
    sha = hashlib.sha256(content.encode("utf-8")).hexdigest()
    utc = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    conn.execute(
        """
        INSERT INTO report_file_store(file_path,file_name,file_ext,content,sha256,byte_size,imported_utc)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        ON CONFLICT(file_path) DO UPDATE SET
          file_name=excluded.file_name,
          file_ext=excluded.file_ext,
          content=excluded.content,
          sha256=excluded.sha256,
          byte_size=excluded.byte_size,
          imported_utc=excluded.imported_utc
        """,
        (rel, file_path.name, file_path.suffix.lower(), content, sha, len(content.encode("utf-8")), utc),
    )


def render_csv(fieldnames: list[str], rows: list[dict[str, str]]) -> str:
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)
    return buf.getvalue()


def main() -> int:
    parser = argparse.ArgumentParser(description="Run content quality pass-gate for question answers and glossary.")
    parser.add_argument("--workspace-root", default=".")
    parser.add_argument("--bank-db", default="backend/question_bank.db")
    parser.add_argument("--question-rubric-yaml", default="backend/config/question_answer_rubric.yaml")
    parser.add_argument("--glossary-rubric-yaml", default="backend/config/glossary_rubric.yaml")
    parser.add_argument("--glossary-md", default="data/glossary/glossary.md")
    parser.add_argument("--term-refs-json", default="data/glossary/term_refs.json")
    parser.add_argument("--syllabus", default="data/syllabus.md")
    parser.add_argument("--out-question-csv", default="backend/reports/question_answer_quality_gate.csv")
    parser.add_argument("--out-glossary-csv", default="backend/reports/glossary_quality_gate.csv")
    parser.add_argument("--out-summary-md", default="backend/reports/content_quality_gate_summary.md")
    parser.add_argument("--min-question-pass-rate", type=float, default=90.0)
    parser.add_argument("--min-glossary-pass-rate", type=float, default=75.0)
    parser.add_argument("--min-question-alignment-rate", type=float, default=99.0)
    parser.add_argument("--persist-mode", choices=["db-only", "file-only", "both"], default="db-only")
    parser.add_argument("--acceptance-mode", action="store_true")
    parser.add_argument("--run-context", default="")
    args = parser.parse_args()

    root = Path(args.workspace_root).resolve()
    require_acceptance_context(
        acceptance_mode=bool(args.acceptance_mode),
        run_context_path=(root / args.run_context) if args.run_context.strip() else None,
        script_name="run_content_quality_gate.py",
        secret=(None if not args.acceptance_mode else os.environ.get(SECRET_ENV_VAR)),
        required_completed_stages=["final_validated"] if args.acceptance_mode else None,
    )
    bank_db = root / args.bank_db
    q_rubric = load_yaml(root / args.question_rubric_yaml)
    g_rubric = load_yaml(root / args.glossary_rubric_yaml)
    glossary_text = (root / args.glossary_md).read_text(encoding="utf-8")
    term_refs = json.loads((root / args.term_refs_json).read_text(encoding="utf-8"))
    syllabus_refs = set(re.findall(r"Sub-subsection\s+(\d+\.\d+\.\d+):", (root / args.syllabus).read_text(encoding="utf-8")))

    with connect_db(bank_db) as conn:
        conn.row_factory = sqlite3.Row
        q_rows = conn.execute(
            """
            SELECT bank_question_id,question_type,selection_instruction,correct_answers,subsection_refs,stem_text,rationale_text,COALESCE(main_options_json,'[]') AS main_options_json
            FROM questions
            ORDER BY CASE WHEN quality_rank IS NULL THEN 999999 ELSE quality_rank END, bank_question_id
            """
        ).fetchall()

    q_pass_threshold = int(q_rubric.get("scoring", {}).get("pass_threshold", 32))
    q_max_total = int(q_rubric.get("scoring", {}).get("max_total", 40))
    q_dims = q_rubric.get("scoring", {}).get("dimensions", {})
    min_wc = int(q_rubric.get("heuristics", {}).get("min_words_why_correct", 120))
    min_wow = int(q_rubric.get("heuristics", {}).get("min_words_why_others_wrong", 100))
    min_anchor = int(q_rubric.get("heuristics", {}).get("min_words_concept_anchor", 40))
    generic = [str(p).lower() for p in q_rubric.get("heuristics", {}).get("disallowed_generic_phrases", [])]

    q_out: list[dict[str, str]] = []
    q_passed = 0
    q_hard = 0
    q_warn_counter: Counter[str] = Counter()
    q_hard_counter: Counter[str] = Counter()
    refs_used_by_questions: set[str] = set()

    for row in q_rows:
        qid = str(row["bank_question_id"] or "")
        qtype = str(row["question_type"] or "")
        refs = split_refs(str(row["subsection_refs"] or ""))
        refs_used_by_questions.update(refs)
        options = parse_json_options(str(row["main_options_json"] or ""))
        if qtype == "YesNo" and not options:
            options = {"Yes": "Yes", "No": "No"}
        correct = parse_correct_labels(qtype, str(row["correct_answers"] or ""))
        correct_set = set(correct)
        all_labels = set(options.keys())
        non_key = sorted(all_labels - correct_set)
        sections = parse_sections(str(row["rationale_text"] or ""))

        hard: list[str] = []
        warn: list[str] = []
        notes: list[str] = []
        if any(not sections.get(key, "").strip() for _, key in MARKERS):
            hard.append("MISSING_RATIONALE_SECTION")
        if qtype in OPTION_BASED and not correct_set.issubset(all_labels):
            hard.append("KEY_CARDINALITY_MISMATCH")

        why_others = sections.get("why_others_wrong", "")
        mentioned = mentioned_labels(why_others)
        if mentioned & correct_set:
            hard.append("CORRECT_OPTION_MENTIONED_AS_WRONG")
        unknown = {lab for lab in mentioned if lab not in all_labels and lab not in {"Yes", "No"}}
        if unknown:
            hard.append("NONEXISTENT_OPTION_LABEL_REFERENCED")

        stem_words = word_count(str(row["stem_text"] or ""))
        connectors = len(re.findall(r"\b(must|while|without|across|before|after|unless|requires)\b", str(row["stem_text"] or "").lower()))
        stem_score = min(int(q_dims.get("stem_context_and_constraints", {}).get("weight", 5)), (2 if stem_words >= 75 else 1 if stem_words >= 45 else 0) + (2 if connectors >= 2 else 1 if connectors == 1 else 0) + 1)
        key_score = int(q_dims.get("key_and_option_alignment", {}).get("weight", 5)) if not hard else 0
        why_correct = sections.get("why_correct", "")
        why_correct_words = word_count(why_correct)
        why_correct_score = min(int(q_dims.get("why_correct_depth", {}).get("weight", 7)), (3 if why_correct_words >= min_wc else 2 if why_correct_words >= 80 else 1 if why_correct_words >= 40 else 0) + (2 if len(re.split(r"\n\s*\n", why_correct.strip())) >= 2 else 1) + (2 if len(tokenize(why_correct) - tokenize(str(row["stem_text"] or ""))) >= 20 else 1))
        if why_correct_words < min_wc:
            warn.append("THIN_WHY_CORRECT")

        why_others_words = word_count(why_others)
        coverage = 0.0 if not non_key else len([lab for lab in non_key if lab in mentioned]) / len(non_key)
        why_others_score = min(int(q_dims.get("why_others_wrong_coverage", {}).get("weight", 7)), (2 if why_others_words >= min_wow else 1 if why_others_words >= 60 else 0) + (3 if coverage == 1 else 2 if coverage >= 0.67 else 1 if coverage > 0 else 0) + (2 if re.search(r"\b(because|introduces|causes|fails|breaks|conflicts|violates)\b", why_others.lower()) else 0))
        if why_others_words < min_wow:
            warn.append("THIN_WHY_OTHERS_WRONG")
        if qtype in OPTION_BASED and non_key and coverage < 1:
            notes.append("missing_non_key_coverage")

        anchor = sections.get("concept_anchor", "")
        anchor_words = word_count(anchor)
        anchor_score = min(int(q_dims.get("concept_anchor_instructional_value", {}).get("weight", 6)), (2 if anchor_words >= min_anchor else 1 if anchor_words >= 25 else 0) + (2 if re.search(r"\b(when|if|rule|checklist|ensure|verify|keep|change|use|evaluate)\b", anchor.lower()) else 0) + (2 if re.search(r"[\n;•*-]", anchor) else 0))
        if anchor_words < min_anchor:
            warn.append("THIN_CONCEPT_ANCHOR")

        option_score = int(q_dims.get("option_quality_and_parallelism", {}).get("weight", 5))
        if qtype in OPTION_BASED and options:
            lengths = [max(1, word_count(v)) for v in options.values()]
            ratio = min(lengths) / max(lengths) if lengths else 0.0
            option_score = (2 if ratio >= 0.35 else 1 if ratio >= 0.2 else 0)
            key_tokens = set()
            for label in correct_set:
                key_tokens |= tokenize(options.get(label, ""))
            overlap = 0 if not non_key else len([lab for lab in non_key if tokenize(options.get(lab, "")) & key_tokens]) / len(non_key)
            option_score += 2 if overlap >= 0.67 else 1 if overlap > 0 else 0
            option_score += 1
            option_score = min(int(q_dims.get("option_quality_and_parallelism", {}).get("weight", 5)), option_score)

        clarity_weight = int(q_dims.get("clarity_precision_and_auditability", {}).get("weight", 5))
        gh = sum(1 for phrase in generic if phrase and phrase in str(row["rationale_text"] or "").lower())
        clarity_score = max(0, clarity_weight - min(3, gh) - (2 if "CORRECT_OPTION_MENTIONED_AS_WRONG" in hard else 0))
        if gh > 0:
            warn.append("GENERIC_EXPLANATION_PHRASES")

        total = stem_score + option_score + key_score + why_correct_score + why_others_score + anchor_score + clarity_score
        passed = (total >= q_pass_threshold) and (len(hard) == 0)
        if passed:
            q_passed += 1
        if hard:
            q_hard += 1
        q_warn_counter.update(set(warn))
        q_hard_counter.update(set(hard))

        q_out.append({
            "bank_question_id": qid,
            "question_type": qtype,
            "total_score": str(total),
            "max_total": str(q_max_total),
            "pass_threshold": str(q_pass_threshold),
            "passed": "true" if passed else "false",
            "hard_fail_codes": "|".join(sorted(set(hard))),
            "warning_codes": "|".join(sorted(set(warn))),
            "stem_context_and_constraints": str(stem_score),
            "option_quality_and_parallelism": str(option_score),
            "key_and_option_alignment": str(key_score),
            "why_correct_depth": str(why_correct_score),
            "why_others_wrong_coverage": str(why_others_score),
            "concept_anchor_instructional_value": str(anchor_score),
            "clarity_precision_and_auditability": str(clarity_score),
            "notes": " | ".join(notes),
        })

    entries = parse_glossary_entries(glossary_text)
    if not isinstance(term_refs, dict):
        raise SystemExit("ERROR term_refs.json must be a JSON object")
    norm_refs = {normalize_term_key(str(term)): [str(ref).strip() for ref in refs if str(ref).strip()] for term, refs in term_refs.items() if isinstance(refs, list)}

    g_pass_threshold = int(g_rubric.get("scoring", {}).get("pass_threshold", 24))
    g_max_total = int(g_rubric.get("scoring", {}).get("max_total", 30))
    g_dims = g_rubric.get("scoring", {}).get("dimensions", {})
    g_heur = g_rubric.get("heuristics", {})
    g_hard_codes = {
        str(code).strip()
        for code in g_rubric.get("hard_fail", {}).get("codes", [])
        if str(code).strip()
    }
    ex_tokens = [str(t).lower() for t in g_heur.get("require_example_tokens", [])]
    fm_tokens = [str(t).lower() for t in g_heur.get("require_failure_mode_tokens", [])]
    contradiction_tokens = [str(t).lower() for t in g_heur.get("contradiction_tokens", [])]
    require_ref_mapping = bool(g_heur.get("require_ref_mapping_in_term_refs_json", False))
    g_out: list[dict[str, str]] = []
    g_passed = 0
    g_warn_counter: Counter[str] = Counter()
    g_hard_counter: Counter[str] = Counter()

    for term, block in entries.items():
        short = extract_subsection(block, "Shorthand")
        long = extract_subsection(block, "Longhand")
        mapped = norm_refs.get(normalize_term_key(term), [])
        valid = [ref for ref in mapped if ref in syllabus_refs]
        used = [ref for ref in mapped if ref in refs_used_by_questions]
        hard: list[str] = []
        warn: list[str] = []
        if not block.strip() and "EMPTY_TERM_ENTRY" in g_hard_codes:
            hard.append("EMPTY_TERM_ENTRY")
        if not short.strip():
            warn.append("MISSING_SHORTHAND_SECTION")
        if not long.strip():
            warn.append("MISSING_LONGHAND_SECTION")
        if require_ref_mapping and not mapped and "OFF_SYLLABUS_CLAIMS" in g_hard_codes:
            hard.append("OFF_SYLLABUS_CLAIMS")
        if mapped and not valid and "OFF_SYLLABUS_CLAIMS" in g_hard_codes:
            hard.append("OFF_SYLLABUS_CLAIMS")
        if not short.strip() and not long.strip() and "DEFINITION_INCORRECT" in g_hard_codes:
            hard.append("DEFINITION_INCORRECT")
        if contradiction_tokens and long.strip():
            lowered_long = long.lower()
            if any(token in lowered_long for token in contradiction_tokens) and "CONTRADICTS_CANONICAL_WORKFLOW" in g_hard_codes:
                hard.append("CONTRADICTS_CANONICAL_WORKFLOW")

        score = 0
        sw = word_count(short)
        lw = word_count(long)
        short_w = int(g_dims.get("shorthand_recall_trigger", {}).get("weight", 5))
        long_w = int(g_dims.get("longhand_conceptual_depth", {}).get("weight", 7))
        ex_w = int(g_dims.get("operational_example_quality", {}).get("weight", 6))
        fm_w = int(g_dims.get("failure_mode_coverage", {}).get("weight", 6))
        al_w = int(g_dims.get("syllabus_alignment_and_relevance", {}).get("weight", 6))
        if short.strip():
            smin = int(g_heur.get("shorthand_word_min", 18))
            smax = int(g_heur.get("shorthand_word_max", 55))
            score += short_w if sw >= smin and sw <= smax else max(1, short_w - 2) if sw >= max(8, smin // 2) else 0
        if long.strip():
            lmin = int(g_heur.get("longhand_word_min", 120))
            score += long_w if lw >= lmin else max(2, long_w - 2) if lw >= 80 else max(1, long_w - 4) if lw >= 40 else 0
        if any(tok in long.lower() for tok in ex_tokens):
            score += ex_w
        else:
            warn.append("MISSING_EXAMPLE")
        if any(tok in long.lower() for tok in fm_tokens):
            score += fm_w
        else:
            warn.append("MISSING_FAILURE_MODE")
        align_score = (3 if valid else 0) + (3 if used else 0)
        if mapped and not valid:
            warn.append("WEAK_SUBSECTION_ALIGNMENT")
        score += min(al_w, align_score)

        passed = (score >= g_pass_threshold) and not hard
        if passed:
            g_passed += 1
        g_warn_counter.update(set(warn))
        g_hard_counter.update(set(hard))
        g_out.append({
            "term": term,
            "total_score": str(score),
            "max_total": str(g_max_total),
            "pass_threshold": str(g_pass_threshold),
            "passed": "true" if passed else "false",
            "hard_fail_codes": "|".join(sorted(set(hard))),
            "warning_codes": "|".join(sorted(set(warn))),
            "shorthand_words": str(sw),
            "longhand_words": str(lw),
            "mapped_ref_count": str(len(mapped)),
            "valid_ref_count": str(len(valid)),
            "refs_used_by_questions_count": str(len(used)),
        })

    # Question-glossary alignment summary.
    by_exact: dict[str, set[str]] = {}
    by_sub: dict[str, set[str]] = {}
    by_sec: dict[str, set[str]] = {}
    for term_key, refs in norm_refs.items():
        for ref in refs:
            by_exact.setdefault(ref, set()).add(term_key)
            by_sub.setdefault(ref_prefix_2(ref), set()).add(term_key)
            by_sec.setdefault(ref_prefix_1(ref), set()).add(term_key)
    align = Counter()
    for row in q_rows:
        refs = split_refs(str(row["subsection_refs"] or ""))
        exact = set().union(*[by_exact.get(ref, set()) for ref in refs]) if refs else set()
        sub = set().union(*[by_sub.get(ref_prefix_2(ref), set()) for ref in refs]) if refs else set()
        sec = set().union(*[by_sec.get(ref_prefix_1(ref), set()) for ref in refs]) if refs else set()
        sub -= exact
        sec -= (exact | sub)
        if exact:
            align["exact"] += 1
        elif sub:
            align["same_subtopic"] += 1
        elif sec:
            align["same_section_fallback"] += 1
        else:
            align["no_match"] += 1

    total_q = len(q_out)
    total_g = len(g_out)
    q_rate = (100.0 * q_passed / total_q) if total_q else 0.0
    g_rate = (100.0 * g_passed / total_g) if total_g else 0.0
    align_rate = (100.0 * (total_q - align.get("no_match", 0)) / total_q) if total_q else 0.0
    gate_pass = q_rate >= args.min_question_pass_rate and g_rate >= args.min_glossary_pass_rate and align_rate >= args.min_question_alignment_rate

    q_csv = render_csv([
        "bank_question_id","question_type","total_score","max_total","pass_threshold","passed","hard_fail_codes","warning_codes",
        "stem_context_and_constraints","option_quality_and_parallelism","key_and_option_alignment","why_correct_depth","why_others_wrong_coverage",
        "concept_anchor_instructional_value","clarity_precision_and_auditability","notes"
    ], q_out)
    g_csv = render_csv([
        "term","total_score","max_total","pass_threshold","passed","hard_fail_codes","warning_codes","shorthand_words",
        "longhand_words","mapped_ref_count","valid_ref_count","refs_used_by_questions_count"
    ], g_out)

    summary_lines = [
        "# Content Quality Gate Summary",
        "",
        f"- generated_utc: {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%SZ')}",
        f"- question_pass_rate: {q_rate:.2f}% ({q_passed}/{total_q})",
        f"- glossary_pass_rate: {g_rate:.2f}% ({g_passed}/{total_g})",
        f"- question_glossary_alignment_rate: {align_rate:.2f}%",
        f"- min_question_pass_rate: {args.min_question_pass_rate:.2f}%",
        f"- min_glossary_pass_rate: {args.min_glossary_pass_rate:.2f}%",
        f"- min_question_alignment_rate: {args.min_question_alignment_rate:.2f}%",
        "",
        "## Alignment Breakdown",
        "",
        f"- exact_overlap_questions: {align.get('exact', 0)}",
        f"- same_subtopic_questions: {align.get('same_subtopic', 0)}",
        f"- same_section_fallback_questions: {align.get('same_section_fallback', 0)}",
        f"- no_match_questions: {align.get('no_match', 0)}",
        "",
        "## Top Question Hard-Fail Codes",
        "",
    ]
    if q_hard_counter:
        summary_lines.extend(f"- {k}: {v}" for k, v in q_hard_counter.most_common(10))
    else:
        summary_lines.append("- (none): 0")

    summary_lines.extend([
        "",
        "## Top Question Warning Codes",
        "",
    ])
    if q_warn_counter:
        summary_lines.extend(f"- {k}: {v}" for k, v in q_warn_counter.most_common(10))
    else:
        summary_lines.append("- (none): 0")

    summary_lines.extend([
        "",
        "## Top Glossary Hard-Fail Codes",
        "",
    ])
    if g_hard_counter:
        summary_lines.extend(f"- {k}: {v}" for k, v in g_hard_counter.most_common(10))
    else:
        summary_lines.append("- (none): 0")

    summary_lines.extend([
        "",
        "## Top Glossary Warning Codes",
        "",
    ])
    if g_warn_counter:
        summary_lines.extend(f"- {k}: {v}" for k, v in g_warn_counter.most_common(10))
    else:
        summary_lines.append("- (none): 0")

    summary_lines.extend([
        "",
        "## Gate Verdict",
        "",
        f"- status: {'PASS' if gate_pass else 'FAIL'}",
        "",
    ])
    summary = "\n".join(summary_lines)

    out_q = root / args.out_question_csv
    out_g = root / args.out_glossary_csv
    out_s = root / args.out_summary_md
    if args.persist_mode in {"file-only", "both"}:
        out_q.parent.mkdir(parents=True, exist_ok=True)
        out_q.write_text(q_csv, encoding="utf-8")
        out_g.write_text(g_csv, encoding="utf-8")
        out_s.write_text(summary, encoding="utf-8")
        print(f"WROTE_CONTENT_QUESTION_REPORT {out_q.as_posix()}")
        print(f"WROTE_CONTENT_GLOSSARY_REPORT {out_g.as_posix()}")
        print(f"WROTE_CONTENT_SUMMARY {out_s.as_posix()}")

    if args.persist_mode in {"db-only", "both"}:
        with connect_db(bank_db) as conn:
            upsert_report(conn, root, out_q, q_csv)
            upsert_report(conn, root, out_g, g_csv)
            upsert_report(conn, root, out_s, summary)
            conn.commit()
        print(f"DB_STORE_CONTENT_QUESTION_REPORT {out_q.as_posix()} rows={len(q_out)}")
        print(f"DB_STORE_CONTENT_GLOSSARY_REPORT {out_g.as_posix()} rows={len(g_out)}")
        print(f"DB_STORE_CONTENT_SUMMARY {out_s.as_posix()}")
    print(f"CONTENT_GATE_STATUS {'PASS' if gate_pass else 'FAIL'}")
    print(f"CONTENT_GATE_METRICS question_pass_rate={q_rate:.2f}% glossary_pass_rate={g_rate:.2f}% alignment_rate={align_rate:.2f}%")
    return 0 if gate_pass else 1


if __name__ == "__main__":
    raise SystemExit(main())
