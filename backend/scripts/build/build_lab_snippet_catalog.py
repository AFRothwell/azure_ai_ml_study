#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

SUBSUBSECTION_RE = re.compile(r"^####\s+Sub-subsection\s+(\d+\.\d+\.\d+):\s+(.+?)\s*$", re.MULTILINE)
CODE_BLOCK_RE = re.compile(r"```(?:[a-zA-Z0-9_+-]*)\n(.*?)```", re.DOTALL)
WORD_RE = re.compile(r"[a-zA-Z][a-zA-Z0-9_-]{2,}")

STOPWORDS = {
    "the",
    "and",
    "for",
    "with",
    "from",
    "that",
    "this",
    "into",
    "using",
    "use",
    "your",
    "you",
    "are",
    "can",
    "when",
    "where",
    "which",
    "will",
    "has",
    "have",
    "more",
    "than",
    "their",
    "they",
    "them",
    "also",
    "only",
    "been",
    "being",
    "should",
    "must",
    "across",
    "about",
    "under",
    "within",
    "each",
    "other",
    "some",
    "such",
    "through",
    "within",
    "between",
}


def tokenize(text: str) -> set[str]:
    tokens = {token.lower() for token in WORD_RE.findall(text)}
    return {token for token in tokens if token not in STOPWORDS and len(token) >= 3}


def read_json(path: Path) -> list[dict]:
    with path.open("r", encoding="utf-8") as f:
        data = json.load(f)
    if isinstance(data, list):
        return [item for item in data if isinstance(item, dict)]
    return []


def parse_syllabus_refs(syllabus_md: str) -> list[dict[str, object]]:
    matches = list(SUBSUBSECTION_RE.finditer(syllabus_md))
    refs: list[dict[str, object]] = []
    for index, match in enumerate(matches):
        ref = match.group(1).strip()
        title = match.group(2).strip()
        start = match.end()
        end = matches[index + 1].start() if index + 1 < len(matches) else len(syllabus_md)
        section_text = syllabus_md[start:end]
        keyword_source = f"{title}\n{section_text}"
        refs.append(
            {
                "subsection_ref": ref,
                "title": title,
                "keywords": sorted(tokenize(keyword_source)),
            }
        )
    return refs


def select_mapped_refs(
    text: str,
    ref_keywords: dict[str, set[str]],
    top_k: int,
) -> list[tuple[str, int]]:
    text_tokens = tokenize(text)
    if not text_tokens:
        return []

    scored: list[tuple[str, int]] = []
    for ref, keywords in ref_keywords.items():
        if not keywords:
            continue
        overlap = len(text_tokens & keywords)
        if overlap > 0:
            scored.append((ref, overlap))

    scored.sort(key=lambda item: (-item[1], item[0]))
    return scored[: max(0, top_k)]


def trim_text(value: str, limit: int = 320) -> str:
    one_line = re.sub(r"\s+", " ", value.strip())
    if len(one_line) <= limit:
        return one_line
    return one_line[: limit - 3].rstrip() + "..."


def build_snippets_for_lab(
    lab: dict,
    ref_keywords: dict[str, set[str]],
    max_snippets_per_lab: int,
    refs_per_snippet: int,
) -> list[dict[str, object]]:
    snippets: list[dict[str, object]] = []

    order = lab.get("order")
    local_file = str(lab.get("local_file") or "").strip()
    title = str(lab.get("title") or "").strip()
    markdown_text = str(lab.get("markdown_text") or "")
    numbered_steps = lab.get("numbered_steps")
    if not isinstance(numbered_steps, list):
        numbered_steps = []

    # Prefer code realism first.
    code_blocks = CODE_BLOCK_RE.findall(markdown_text)
    for code in code_blocks:
        cleaned = code.strip()
        if len(cleaned) < 20:
            continue
        mapping = select_mapped_refs(f"{title}\n{cleaned}", ref_keywords, refs_per_snippet)
        if not mapping:
            continue
        snippets.append(
            {
                "snippet_type": "code",
                "snippet_text": trim_text(cleaned, 500),
                "syllabus_refs": [ref for ref, _ in mapping],
                "mapping_overlap_score": sum(score for _, score in mapping),
            }
        )
        if len(snippets) >= max_snippets_per_lab:
            break

    # Add concise action-oriented steps.
    if len(snippets) < max_snippets_per_lab:
        for step in numbered_steps:
            if not isinstance(step, str):
                continue
            cleaned = step.strip()
            if len(cleaned) < 25:
                continue
            mapping = select_mapped_refs(f"{title}\n{cleaned}", ref_keywords, refs_per_snippet)
            if not mapping:
                continue
            snippets.append(
                {
                    "snippet_type": "step",
                    "snippet_text": trim_text(cleaned, 320),
                    "syllabus_refs": [ref for ref, _ in mapping],
                    "mapping_overlap_score": sum(score for _, score in mapping),
                }
            )
            if len(snippets) >= max_snippets_per_lab:
                break

    for index, item in enumerate(snippets, start=1):
        item["snippet_id"] = f"lab-{order:03d}-{index:02d}" if isinstance(order, int) else f"lab-{index:02d}"
        item["lab_order"] = order
        item["lab_title"] = title
        item["lab_local_file"] = local_file

    return snippets


def main() -> int:
    parser = argparse.ArgumentParser(description="Build syllabus-mapped lab snippet catalog for question generation")
    parser.add_argument("--workspace-root", default=".")
    parser.add_argument(
        "--labs-content-json",
        default="tools/azure_ai_ml_lab_fetcher/labs_content_data.json",
        help="Path to labs content JSON",
    )
    parser.add_argument(
        "--syllabus-md",
        default="data/syllabus.md",
        help="Path to syllabus markdown used for ref mapping",
    )
    parser.add_argument(
        "--out-json",
        default="backend/config/lab_snippet_catalog.json",
        help="Output snippet catalog JSON",
    )
    parser.add_argument("--max-snippets-per-lab", type=int, default=12)
    parser.add_argument("--refs-per-snippet", type=int, default=3)
    args = parser.parse_args()

    root = Path(args.workspace_root).resolve()
    labs_path = root / args.labs_content_json
    syllabus_path = root / args.syllabus_md
    out_path = root / args.out_json

    if not labs_path.exists():
        print(f"ERROR missing labs content json: {labs_path.as_posix()}")
        return 2
    if not syllabus_path.exists():
        print(f"ERROR missing syllabus markdown: {syllabus_path.as_posix()}")
        return 2

    labs = read_json(labs_path)
    syllabus_text = syllabus_path.read_text(encoding="utf-8")
    refs = parse_syllabus_refs(syllabus_text)

    ref_keywords: dict[str, set[str]] = {}
    for item in refs:
        ref = str(item.get("subsection_ref") or "").strip()
        if not ref:
            continue
        keywords_raw = item.get("keywords")
        if isinstance(keywords_raw, list):
            ref_keywords[ref] = {str(token).strip().lower() for token in keywords_raw if str(token).strip()}
        else:
            ref_keywords[ref] = set()

    catalog_snippets: list[dict[str, object]] = []
    for lab in labs:
        catalog_snippets.extend(
            build_snippets_for_lab(
                lab=lab,
                ref_keywords=ref_keywords,
                max_snippets_per_lab=max(1, args.max_snippets_per_lab),
                refs_per_snippet=max(1, args.refs_per_snippet),
            )
        )

    out_payload = {
        "version": 1,
        "source_labs_path": args.labs_content_json,
        "source_syllabus_path": args.syllabus_md,
        "total_labs": len(labs),
        "total_subsubsections": len(refs),
        "total_snippets": len(catalog_snippets),
        "snippets": catalog_snippets,
    }

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(out_payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    print(f"WROTE_LAB_SNIPPET_CATALOG {out_path.as_posix()} snippets={len(catalog_snippets)}")
    print(f"SOURCE_LABS {labs_path.as_posix()} rows={len(labs)}")
    print(f"SOURCE_SYLLABUS_REFS {len(refs)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
