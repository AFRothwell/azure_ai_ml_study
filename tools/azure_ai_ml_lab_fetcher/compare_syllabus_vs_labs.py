#!/usr/bin/env python3
from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

ROOT = Path(__file__).resolve().parent
LABS_JSON = ROOT / "labs_content_data.json"
SYLLABUS_DIR = ROOT / "syllabus"

STOPWORDS = {
    "the",
    "and",
    "for",
    "with",
    "from",
    "that",
    "this",
    "into",
    "your",
    "using",
    "use",
    "azure",
    "machine",
    "learning",
    "model",
    "models",
    "data",
    "lab",
    "in",
    "to",
    "of",
    "a",
    "an",
    "on",
    "by",
    "or",
    "as",
}

GENERIC_HEADERS = {
    "before you start",
    "delete azure resources",
    "clone the lab materials",
    "provision an azure machine learning workspace",
}


@dataclass
class TopicCheck:
    topic: str
    covered: bool
    score: float
    matched_heading: str


def normalize(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def tokenize(text: str) -> list[str]:
    return [t for t in normalize(text).split() if len(t) > 2 and t not in STOPWORDS]


def load_labs() -> list[dict]:
    payload = json.loads(LABS_JSON.read_text(encoding="utf-8"))
    payload = [x for x in payload if x.get("included_in_original_list") is True]
    payload.sort(key=lambda x: int(x.get("order", 9999)))
    return payload


def read_syllabus_corpus(core_only: bool = False) -> tuple[str, list[str]]:
    texts: list[str] = []
    headings: list[str] = []

    for path in sorted(SYLLABUS_DIR.iterdir()):
        if path.suffix.lower() not in {".md", ".csv", ".txt"}:
            continue
        if core_only and path.name.lower() not in {"syllabus_new.md", "study_guide.md"}:
            continue
        content = path.read_text(encoding="utf-8", errors="ignore")
        texts.append(content)

        if path.suffix.lower() == ".md":
            for line in content.splitlines():
                if re.match(r"^#{1,6}\s+", line):
                    headings.append(re.sub(r"^#{1,6}\s+", "", line).strip())

    return "\n".join(texts), headings


def jaccard(a: Iterable[str], b: Iterable[str]) -> float:
    sa = set(a)
    sb = set(b)
    if not sa or not sb:
        return 0.0
    return len(sa & sb) / len(sa | sb)


def topic_is_covered(topic: str, corpus_norm: str, headings: list[str], strict: bool = False) -> TopicCheck:
    topic_norm = normalize(topic)
    if topic_norm and topic_norm in corpus_norm:
        return TopicCheck(topic=topic, covered=True, score=1.0, matched_heading="Exact phrase in syllabus")

    topic_tokens = tokenize(topic)
    corpus_tokens = set(corpus_norm.split())
    if topic_tokens and not strict:
        token_hit_ratio = sum(1 for t in set(topic_tokens) if t in corpus_tokens) / max(1, len(set(topic_tokens)))
        if token_hit_ratio >= 0.75:
            return TopicCheck(topic=topic, covered=True, score=token_hit_ratio, matched_heading="Token coverage in syllabus corpus")

    best_score = 0.0
    best_heading = ""

    for heading in headings:
        score = jaccard(topic_tokens, tokenize(heading))
        if score > best_score:
            best_score = score
            best_heading = heading

    covered = best_score >= (0.5 if strict else 0.35)
    return TopicCheck(topic=topic, covered=covered, score=best_score, matched_heading=best_heading)


def build_report(labs: list[dict], corpus_norm: str, headings: list[str], strict: bool = False) -> str:
    lines: list[str] = []
    lines.append("# Labs vs Syllabus Gap Report")
    lines.append("")
    lines.append("Compares required labs against current `syllabus` folder content.")
    lines.append("")

    lab_missing_count = 0
    total_labs = len(labs)

    missing_details: list[tuple[int, str, list[TopicCheck]]] = []

    for lab in labs:
        order = int(lab.get("order", 0))
        title = str(lab.get("title", "Untitled"))
        headers = [h for h in (lab.get("section_headers") or []) if isinstance(h, str)]
        headers = [h for h in headers if normalize(h) not in GENERIC_HEADERS]

        title_check = topic_is_covered(title, corpus_norm, headings, strict=strict)
        header_checks = [topic_is_covered(h, corpus_norm, headings, strict=strict) for h in headers]

        uncovered_headers = [c for c in header_checks if not c.covered]
        lab_missing = (not title_check.covered) or (len(uncovered_headers) > max(1, len(headers) // 2))

        if lab_missing:
            lab_missing_count += 1
            missing_details.append((order, title, uncovered_headers[:8]))

    lines.append(f"- Required labs checked: **{total_labs}**")
    lines.append(f"- Labs likely missing/underrepresented in syllabus: **{lab_missing_count}**")
    lines.append("")

    lines.append("## Missing or Weakly Covered Labs")
    lines.append("")
    lines.append("| Order | Lab | Missing topics from lab (examples) |")
    lines.append("|---:|---|---|")

    if missing_details:
        for order, title, uncovered in sorted(missing_details, key=lambda x: x[0]):
            if uncovered:
                topics = "; ".join(u.topic for u in uncovered[:4])
            else:
                topics = "Lab title not clearly found in syllabus"
            topics = topics.replace("|", "\\|")
            lines.append(f"| {order} | {title} | {topics} |")
    else:
        lines.append("| - | None | Required labs appear broadly covered in current syllabus text |")

    lines.append("")
    lines.append("## Suggested Next Additions")
    lines.append("")

    suggestions: list[str] = []
    for _, _, uncovered in missing_details:
        for u in uncovered:
            suggestions.append(u.topic)

    seen = set()
    deduped: list[str] = []
    for s in suggestions:
        key = normalize(s)
        if key and key not in seen:
            seen.add(key)
            deduped.append(s)

    for topic in deduped[:20]:
        lines.append(f"- {topic}")

    if not deduped:
        lines.append("- No major topic gaps detected; focus on adding deeper code-level practice items")

    return "\n".join(lines) + "\n"


def main() -> int:
    import argparse

    parser = argparse.ArgumentParser(description="Compare required labs vs syllabus coverage")
    parser.add_argument("--core-only", action="store_true", help="Compare only syllabus_new.md and study_guide.md")
    parser.add_argument("--strict", action="store_true", help="Use stricter phrase-level matching")
    parser.add_argument("--out", default="", help="Output report path")
    args = parser.parse_args()

    if not LABS_JSON.exists():
        raise FileNotFoundError(f"Missing labs JSON: {LABS_JSON}")
    if not SYLLABUS_DIR.exists():
        raise FileNotFoundError(f"Missing syllabus folder: {SYLLABUS_DIR}")

    labs = load_labs()
    corpus_text, headings = read_syllabus_corpus(core_only=args.core_only)
    corpus_norm = normalize(corpus_text)

    report = build_report(labs, corpus_norm, headings, strict=args.strict)
    out_path = Path(args.out) if args.out else (
        SYLLABUS_DIR
        / (
            "labs_vs_syllabus_core_strict_gap_report.md"
            if args.core_only and args.strict
            else "labs_vs_syllabus_core_gap_report.md"
            if args.core_only
            else "labs_vs_syllabus_strict_gap_report.md"
            if args.strict
            else "labs_vs_syllabus_gap_report.md"
        )
    )
    out_path.write_text(report, encoding="utf-8")

    print(f"Generated: {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
