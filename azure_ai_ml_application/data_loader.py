from __future__ import annotations

import csv
import re
from pathlib import Path
from typing import Any, Dict, List, Tuple, cast

from models import GlossaryTerm, Question, RevisionSection


QUESTION_HEADER_RE = re.compile(r"^##\s+Q(\d+)\s*$", re.MULTILINE)
REVISION_SECTION_RE = re.compile(r"^##\s+((?:\d+\.){2}\d+)\s+(.+)$", re.MULTILINE)
OPTION_RE = re.compile(r"^\s*-\s*([A-Z])\.\s+(.*)$")
PLACEHOLDER_RE = re.compile(r"^\s*-\s*(___\d+___)\s*$")
TARGET_RE = re.compile(r"^\s*-\s*(\d+)\.\s+(.*)$")
REF_PATTERN_RE = re.compile(r"^(\d+)\.(\d+)\.(\d+)$")

MAX_REVISION_SECTIONS = 4
MAX_GLOSSARY_TERMS = 10


def _project_root() -> Path:
    return Path(__file__).resolve().parent.parent


def _canonical_csv_path() -> Path:
    return _project_root() / "azure_ai_ml_question_maker" / "manifests" / "question_bank.csv"


def _revision_guide_path() -> Path:
    return _project_root() / "revision_guide" / "revision_guide.md"


def _glossary_path() -> Path:
    return _project_root() / "revision_guide" / "glossary.md"


def _split_question_blocks(markdown_text: str) -> Dict[str, str]:
    blocks: Dict[str, str] = {}
    matches = list(QUESTION_HEADER_RE.finditer(markdown_text))
    for index, match in enumerate(matches):
        qid = f"Q{match.group(1)}"
        start = match.end()
        end = matches[index + 1].start() if index + 1 < len(matches) else len(markdown_text)
        blocks[qid] = markdown_text[start:end].strip("\n")
    return blocks


def _normalize_ref(ref: str) -> str:
    return ref.strip()


def _parse_ref(ref: str) -> Tuple[int, int, int] | None:
    match = REF_PATTERN_RE.match(ref.strip())
    if not match:
        return None
    return int(match.group(1)), int(match.group(2)), int(match.group(3))


def _ref_sort_key(ref: str) -> Tuple[int, int, int]:
    parsed = _parse_ref(ref)
    if parsed is None:
        return (999, 999, 999)
    return parsed


def _expand_ref_token(token: str) -> List[str]:
    cleaned = token.strip()
    if not cleaned:
        return []

    if "-" not in cleaned:
        return [cleaned]

    start_raw, end_raw = cleaned.split("-", 1)
    start = _parse_ref(start_raw)
    end = _parse_ref(end_raw)
    if not start or not end:
        return [cleaned]

    if start[0] != end[0] or start[1] != end[1] or end[2] < start[2]:
        return [cleaned]

    return [f"{start[0]}.{start[1]}.{i}" for i in range(start[2], end[2] + 1)]


def _split_refs(refs_raw: str) -> List[str]:
    refs: List[str] = []
    normalized = refs_raw.replace("|", ",")
    for token in normalized.split(","):
        refs.extend(_expand_ref_token(token))
    return [_normalize_ref(ref) for ref in refs if _normalize_ref(ref)]


def _ref_prefix_2(ref: str) -> str:
    parts = ref.split(".")
    return ".".join(parts[:2]) if len(parts) >= 2 else ref


def _ref_prefix_1(ref: str) -> str:
    return ref.split(".")[0] if ref else ""


def _glossary_relevance_score(question_refs: List[str], term_refs: List[str]) -> Tuple[int, int, int]:
    question_set = set(question_refs)
    term_set = set(term_refs)

    exact_overlap = len(question_set & term_set)

    question_prefix_2 = {_ref_prefix_2(ref) for ref in question_set}
    term_prefix_2 = {_ref_prefix_2(ref) for ref in term_set}
    same_subtopic_overlap = len(question_prefix_2 & term_prefix_2)

    question_prefix_1 = {_ref_prefix_1(ref) for ref in question_set}
    term_prefix_1 = {_ref_prefix_1(ref) for ref in term_set}
    same_section_overlap = len(question_prefix_1 & term_prefix_1)

    return exact_overlap, same_subtopic_overlap, same_section_overlap


def _select_glossary_terms(
    scored_terms: List[Tuple[Tuple[int, int, int], GlossaryTerm]],
    limit: int,
) -> List[GlossaryTerm]:
    tier_a = [item for item in scored_terms if item[0][0] > 0 or item[0][1] > 0]
    tier_b = [item for item in scored_terms if item[0][0] == 0 and item[0][1] == 0 and item[0][2] > 0]

    selected: List[GlossaryTerm] = []
    for _, term in tier_a + tier_b:
        if term.term in {existing.term for existing in selected}:
            continue
        selected.append(term)
        if len(selected) >= limit:
            break

    return selected


def _revision_relevance_score(question_refs: List[str], section_ref: str) -> Tuple[int, int, int, int]:
    question_set = set(question_refs)
    exact_match = 1 if section_ref in question_set else 0

    section_prefix_2 = _ref_prefix_2(section_ref)
    section_prefix_1 = _ref_prefix_1(section_ref)

    question_prefix_2 = {_ref_prefix_2(ref) for ref in question_set}
    question_prefix_1 = {_ref_prefix_1(ref) for ref in question_set}

    same_subtopic = 1 if section_prefix_2 in question_prefix_2 else 0
    same_section = 1 if section_prefix_1 in question_prefix_1 else 0

    section_tuple = _parse_ref(section_ref)
    if section_tuple is None:
        proximity = 999
    else:
        distances = []
        for ref in question_refs:
            ref_tuple = _parse_ref(ref)
            if ref_tuple and ref_tuple[0] == section_tuple[0] and ref_tuple[1] == section_tuple[1]:
                distances.append(abs(section_tuple[2] - ref_tuple[2]))
        proximity = min(distances) if distances else 999

    return exact_match, same_subtopic, same_section, proximity


def _parse_revision_sections() -> Dict[str, RevisionSection]:
    path = _revision_guide_path()
    if not path.exists():
        return {}

    text = path.read_text(encoding="utf-8")
    matches = list(REVISION_SECTION_RE.finditer(text))
    sections: Dict[str, RevisionSection] = {}

    for index, match in enumerate(matches):
        ref = match.group(1).strip()
        title = match.group(2).strip()
        start = match.end()
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        content = text[start:end].strip()
        sections[ref] = RevisionSection(ref=ref, title=title, content=content)

    return sections


def _parse_glossary_terms() -> List[Tuple[GlossaryTerm, List[str]]]:
    path = _glossary_path()
    if not path.exists():
        return []

    lines = path.read_text(encoding="utf-8").splitlines()
    terms: List[Tuple[GlossaryTerm, List[str]]] = []

    in_terms_table = False
    for line in lines:
        stripped = line.strip()
        if stripped == "## Terms":
            in_terms_table = True
            continue

        if in_terms_table and stripped.startswith("## ") and stripped != "## Terms":
            break

        if not in_terms_table:
            continue

        if not stripped.startswith("|"):
            continue

        if stripped.startswith("| Term |") or stripped.startswith("|---"):
            continue

        cells = [cell.strip() for cell in stripped.strip("|").split("|")]
        if len(cells) < 4:
            continue

        term_text, definition, why_it_matters, where_appears = cells[:4]
        refs = _split_refs(where_appears)
        terms.append(
            (
                GlossaryTerm(
                    term=term_text,
                    definition=definition,
                    why_it_matters=why_it_matters,
                ),
                refs,
            )
        )

    return terms


def _extract_choice_lines(block_lines: List[str]) -> Dict[str, str]:
    option_map: Dict[str, str] = {}
    for line in block_lines:
        option_match = OPTION_RE.match(line)
        if option_match:
            option_map[option_match.group(1)] = option_match.group(2).strip()
    return option_map


def _extract_matching_sections(block_lines: List[str]) -> Tuple[List[Tuple[str, str]], List[Tuple[str, str]]]:
    items: List[Tuple[str, str]] = []
    targets: List[Tuple[str, str]] = []

    current_section = ""
    for raw_line in block_lines:
        line = raw_line.strip()
        if line.lower() == "items:":
            current_section = "items"
            continue
        if line.lower() == "targets:":
            current_section = "targets"
            continue

        if current_section == "items":
            item_match = OPTION_RE.match(raw_line)
            if item_match:
                items.append((item_match.group(1), item_match.group(2).strip()))
        elif current_section == "targets":
            target_match = TARGET_RE.match(raw_line)
            if target_match:
                targets.append((target_match.group(1), target_match.group(2).strip()))

    return items, targets


def _extract_hotspot_placeholders(block_lines: List[str]) -> Dict[str, List[Tuple[str, str]]]:
    placeholders: Dict[str, List[Tuple[str, str]]] = {}
    index = 0

    while index < len(block_lines):
        placeholder_match = PLACEHOLDER_RE.match(block_lines[index])
        if not placeholder_match:
            index += 1
            continue

        placeholder = placeholder_match.group(1)
        placeholder_options: List[Tuple[str, str]] = []
        index += 1

        while index < len(block_lines):
            option_match = OPTION_RE.match(block_lines[index])
            if option_match:
                placeholder_options.append((option_match.group(1), option_match.group(2).strip()))
                index += 1
                continue

            next_placeholder = PLACEHOLDER_RE.match(block_lines[index])
            if next_placeholder or block_lines[index].strip().startswith("## Q"):
                break

            if block_lines[index].strip() and not block_lines[index].lstrip().startswith("-"):
                break

            index += 1

        placeholders[placeholder] = placeholder_options

    return placeholders


def _parse_question_file(path_str: str) -> Dict[str, Dict[str, object]]:
    path = Path(path_str)
    if not path.exists():
        return {}

    text = path.read_text(encoding="utf-8")
    blocks = _split_question_blocks(text)

    parsed: Dict[str, Dict[str, object]] = {}
    for question_id, block in blocks.items():
        block_lines = block.splitlines()
        option_map = _extract_choice_lines(block_lines)
        matching_items, matching_targets = _extract_matching_sections(block_lines)
        hotspot_placeholders = _extract_hotspot_placeholders(block_lines)

        parsed[question_id] = {
            "option_map": option_map,
            "matching_items": matching_items,
            "matching_targets": matching_targets,
            "hotspot_placeholders": hotspot_placeholders,
        }

    return parsed


def load_questions() -> List[Question]:
    csv_path = _canonical_csv_path()
    if not csv_path.exists():
        raise FileNotFoundError(f"Canonical question bank not found: {csv_path}")

    with csv_path.open("r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))

    question_file_cache: Dict[str, Dict[str, Dict[str, object]]] = {}
    revision_sections_by_ref = _parse_revision_sections()
    all_revision_sections = list(revision_sections_by_ref.values())
    glossary_terms = _parse_glossary_terms()

    questions: List[Question] = []
    for row in rows:
        source_question_file = row.get("source_question_file", "")
        if source_question_file not in question_file_cache:
            question_file_cache[source_question_file] = _parse_question_file(source_question_file)

        block_info = question_file_cache[source_question_file].get(row.get("question_id", ""), {})
        option_map = cast(Dict[str, str], block_info.get("option_map", {}))
        matching_items = cast(List[Tuple[str, str]], block_info.get("matching_items", []))
        matching_targets = cast(List[Tuple[str, str]], block_info.get("matching_targets", []))
        hotspot_placeholders = cast(
            Dict[str, List[Tuple[str, str]]],
            block_info.get("hotspot_placeholders", {}),
        )
        question_refs = _split_refs(row.get("subsection_refs", ""))
        scored_revision_sections: List[Tuple[Tuple[int, int, int, int], RevisionSection]] = []
        for section in all_revision_sections:
            score = _revision_relevance_score(question_refs, section.ref)
            if score[1] > 0:
                scored_revision_sections.append((score, section))

        scored_revision_sections.sort(
            key=lambda item: (
                -item[0][0],
                -item[0][1],
                -item[0][2],
                item[0][3],
                item[1].ref,
            )
        )

        revision_sections = [section for _, section in scored_revision_sections[:MAX_REVISION_SECTIONS]]
        revision_sections.sort(key=lambda section: _ref_sort_key(section.ref))
        scored_glossary_terms: List[Tuple[Tuple[int, int, int], GlossaryTerm]] = []
        for term, term_refs in glossary_terms:
            score = _glossary_relevance_score(question_refs, term_refs)
            if score[2] > 0:
                scored_glossary_terms.append((score, term))

        scored_glossary_terms.sort(key=lambda item: (-item[0][0], -item[0][1], -item[0][2], item[1].term.lower()))
        glossary_for_question = _select_glossary_terms(scored_glossary_terms, MAX_GLOSSARY_TERMS)

        question = Question(
            bank_question_id=row.get("bank_question_id", ""),
            batch_id=row.get("batch_id", ""),
            question_id=row.get("question_id", ""),
            question_type=row.get("question_type", ""),
            selection_instruction=row.get("selection_instruction", ""),
            correct_answers=row.get("correct_answers", ""),
            correct_count=int(row.get("correct_count") or 0),
            subsection_refs=row.get("subsection_refs", ""),
            subsection_titles=row.get("subsection_titles", ""),
            stem_text=row.get("stem_text", ""),
            rationale_text=row.get("rationale_text", ""),
            source_question_file=source_question_file,
            source_key_file=row.get("source_key_file", ""),
            option_map=option_map,
            matching_items=matching_items,
            matching_targets=matching_targets,
            hotspot_placeholders=hotspot_placeholders,
            revision_sections=revision_sections,
            glossary_terms=glossary_for_question,
        )
        questions.append(question)

    return questions
