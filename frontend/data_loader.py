from __future__ import annotations

import csv
import json
import re
import shlex
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Tuple, cast

from glossary_utils import extract_ref_tokens, normalize_term_key
from models import GlossaryTerm, Question, RevisionSection, TextbookChapter, TextbookNode


QUESTION_HEADER_RE = re.compile(r"^##\s+Q(\d+)\s*$", re.MULTILINE)
REVISION_SECTION_RE = re.compile(r"^##\s+((?:\d+\.){2}\d+)\s+(.+)$", re.MULTILINE)
SYLLABUS_SUBSECTION_RE = re.compile(r"^####\s+Sub-subsection\s+((?:\d+\.){2}\d+):\s+(.+)$", re.MULTILINE)
TEXTBOOK_CHAPTER_RE = re.compile(r"^##\s+((?:\d+\.){2}\d+)\s+(.+)$", re.MULTILINE)
DIRECTIVE_START_RE = re.compile(r"^:::\s*([A-Za-z0-9_-]+)(.*)$")
OPTION_RE = re.compile(r"^\s*-\s*([A-Z])\.\s+(.*)$")
PLACEHOLDER_RE = re.compile(r"^\s*-\s*(___\d+___)\s*$")
TARGET_RE = re.compile(r"^\s*-\s*(\d+)\.\s+(.*)$")
REF_PATTERN_RE = re.compile(r"^(\d+)\.(\d+)\.(\d+)$")
GLOSSARY_CARD_HEADER_RE = re.compile(r"^###\s+(.+?)\s*$", re.MULTILINE)
GLOSSARY_FIELD_RE = re.compile(
    r"^\*\*(Definition|Why it matters|Exam trap|Decision rule|Related terms|Where it appears):\*\*\s*(.*)$"
)

MAX_REVISION_SECTIONS = 4
MAX_GLOSSARY_TERMS = 10
MAX_TEXTBOOK_NODES = 12

ALWAYS_VISIBLE_DIRECTIVES = {"exam-tip", "decision-rule", "warning"}
DIRECTIVE_PRIORITY = {
    "exam-tip": 0,
    "decision-rule": 1,
    "warning": 2,
    "definition": 3,
    "quick-check": 4,
    "callback": 5,
    "mental-model": 6,
    "overview": 7,
    "goals": 8,
    "example": 9,
    "visual": 10,
    "bridge": 11,
}


def _project_root() -> Path:
    return Path(__file__).resolve().parent.parent


def _canonical_db_path() -> Path:
    root = _project_root()
    candidates = [
        root / "backend" / "question_bank.db",
        # Legacy layout fallback
        root / "azure_ai_ml_question_maker" / "question_bank.db",
    ]
    for path in candidates:
        if path.exists():
            return path
    return candidates[0]


def _candidate_csv_paths() -> List[Path]:
    root = _project_root()
    return [
        root / "backend" / "question_bank.csv",
        root / "backend" / "export" / "question_bank_export.csv",
        root / "backend" / "manifests" / "question_bank.csv",
        # Legacy layout fallbacks
        root / "azure_ai_ml_question_maker" / "question_bank.csv",
        root / "azure_ai_ml_question_maker" / "export" / "question_bank_export.csv",
        root / "azure_ai_ml_question_maker" / "manifests" / "question_bank.csv",
    ]


def _canonical_csv_path() -> Path | None:
    for path in _candidate_csv_paths():
        if path.exists():
            return path
    return None


def _revision_guide_path() -> Path:
    root = _project_root()
    candidates = [
        root / "archive" / "revision_guide_archive" / "deep-research-report.md",
        # Legacy layout fallback
        root / "revision_guide" / "revision_guide.md",
    ]
    for path in candidates:
        if path.exists():
            return path
    return candidates[-1]


def _syllabus_notes_path() -> Path:
    root = _project_root()
    candidates = [
        root / "data" / "syllabus.md",
        # Legacy layout fallback
        root / "study_materials_new" / "syllabus_new.md",
    ]
    for path in candidates:
        if path.exists():
            return path
    return candidates[0]


def _textbook_path() -> Path:
    root = _project_root()
    candidates = [
        root / "data" / "textbook" / "textbook.md",
        # Legacy layout fallback
        root / "textbook" / "textbook.md",
    ]
    for path in candidates:
        if path.exists():
            return path
    return candidates[0]


def _glossary_path() -> Path:
    root = _project_root()
    candidates = [
        root / "data" / "glossary" / "glossary.md",
        # Legacy layout fallbacks
        root / "glossary" / "glossary.md",
        root / "revision_guide" / "glossary.md",
    ]
    for path in candidates:
        if path.exists():
            return path
    return candidates[0]


def _glossary_refs_path() -> Path:
    root = _project_root()
    return root / "data" / "glossary" / "term_refs.json"


def _ensure_question_state_columns(conn: sqlite3.Connection) -> None:
    columns = {str(row[1]) for row in conn.execute("PRAGMA table_info(questions)")}
    if "is_archived" not in columns:
        conn.execute("ALTER TABLE questions ADD COLUMN is_archived INTEGER NOT NULL DEFAULT 0")
    if "archived_utc" not in columns:
        conn.execute("ALTER TABLE questions ADD COLUMN archived_utc TEXT")
    if "archive_reason" not in columns:
        conn.execute("ALTER TABLE questions ADD COLUMN archive_reason TEXT")
    conn.commit()


def _read_rows_from_db(path: Path, include_archived: bool = False) -> List[Dict[str, str]]:
    with sqlite3.connect(path) as conn:
        conn.row_factory = sqlite3.Row
        _ensure_question_state_columns(conn)
        where_clause = "" if include_archived else "WHERE COALESCE(is_archived, 0) = 0"
        query = """
            SELECT
              bank_question_id,
              batch_id,
              question_id,
              question_type,
              selection_instruction,
              correct_answers,
              COALESCE(correct_count, '') AS correct_count,
              subsection_refs,
              subsection_titles,
              stem_text,
              rationale_text,
              COALESCE(rationale_links, '') AS rationale_links,
              source_question_file,
              source_key_file,
              COALESCE(quality_score, 0) AS quality_score,
              COALESCE(quality_rank, 0) AS quality_rank,
              COALESCE(is_archived, 0) AS is_archived,
              COALESCE(archived_utc, '') AS archived_utc,
              COALESCE(archive_reason, '') AS archive_reason,
              COALESCE(main_options_json, '[]') AS main_options_json,
              COALESCE(matching_items_json, '[]') AS matching_items_json,
              COALESCE(matching_targets_json, '[]') AS matching_targets_json,
              COALESCE(hotspot_placeholders_json, '{{}}') AS hotspot_placeholders_json
            FROM questions
            {where_clause}
            ORDER BY
              CASE WHEN quality_rank IS NULL THEN 999999 ELSE quality_rank END,
              bank_question_id
            """.format(where_clause=where_clause)
        rows = conn.execute(query).fetchall()

    out: List[Dict[str, str]] = []
    for row in rows:
        normalized = {key: ("" if row[key] is None else str(row[key])) for key in row.keys()}
        out.append(normalized)
    return out


def _read_rows_from_csv(path: Path) -> List[Dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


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
    selected_terms: set[str] = set()
    for _, term in tier_a + tier_b:
        if term.term in selected_terms:
            continue
        selected.append(term)
        selected_terms.add(term.term)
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
    if path.exists():
        text = path.read_text(encoding="utf-8")
        matches = list(REVISION_SECTION_RE.finditer(text))
    else:
        syllabus_path = _syllabus_notes_path()
        if not syllabus_path.exists():
            return {}
        text = syllabus_path.read_text(encoding="utf-8")
        matches = list(SYLLABUS_SUBSECTION_RE.finditer(text))

    if not matches:
        return {}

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

    full_text = path.read_text(encoding="utf-8")
    section_text = _extract_glossary_terms_section(full_text)
    if not section_text.strip():
        return []

    refs_by_term = _load_glossary_refs()
    parsed_cards = _parse_glossary_term_cards(section_text, refs_by_term=refs_by_term)
    if parsed_cards:
        return parsed_cards

    return _parse_glossary_terms_legacy_table(section_text, refs_by_term=refs_by_term)


def _extract_glossary_terms_section(full_text: str) -> str:
    lines = full_text.splitlines()
    in_terms = False
    section_lines: List[str] = []
    for line in lines:
        stripped = line.strip()
        if stripped == "## Terms":
            in_terms = True
            continue
        if in_terms and stripped.startswith("## "):
            normalized_header = re.sub(r"\s+", " ", stripped.lower())
            # Keep in-term hierarchy blocks (for authored glossary cards)
            # and stop only when we hit a new top-level glossary section.
            if normalized_header not in {"## shorthand", "## longhand"}:
                break
        if in_terms:
            section_lines.append(line)
    return "\n".join(section_lines)


def _load_glossary_refs() -> Dict[str, List[str]]:
    path = _glossary_refs_path()
    if not path.exists():
        return {}

    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return {}

    if not isinstance(payload, dict):
        return {}

    refs_by_term: Dict[str, List[str]] = {}
    for raw_term, raw_refs in payload.items():
        key = normalize_term_key(str(raw_term))
        if not key:
            continue

        refs: List[str] = []
        if isinstance(raw_refs, list):
            for item in raw_refs:
                refs.extend(extract_ref_tokens(str(item)))
        else:
            refs.extend(extract_ref_tokens(str(raw_refs)))

        deduped: List[str] = []
        seen: set[str] = set()
        for ref in refs:
            if ref in seen:
                continue
            seen.add(ref)
            deduped.append(ref)

        if deduped:
            refs_by_term[key] = sorted(deduped, key=_ref_sort_key)

    return refs_by_term


def _normalize_definition_text(raw: str) -> str:
    lines = [line.strip() for line in (raw or "").splitlines() if line.strip()]
    cleaned = [re.sub(r"^\-\s+", "", line) for line in lines]
    text = " ".join(cleaned)
    return re.sub(r"\s+", " ", text).strip()


def _ensure_sentence(text: str) -> str:
    value = _normalize_definition_text(text)
    if not value:
        return ""
    if value[-1] not in ".!?":
        return f"{value}."
    return value


def _sanitize_definition_fragment(text: str) -> str:
    value = _normalize_definition_text(text)
    if not value:
        return ""
    value = re.sub(r"\bcommon exam trap\b", "common confusion", value, flags=re.IGNORECASE)
    value = re.sub(r"\bexam scenarios?\b", "real-world scenarios", value, flags=re.IGNORECASE)
    value = re.sub(r"\bexam\b", "assessment", value, flags=re.IGNORECASE)
    return value


def _lower_first(text: str) -> str:
    if not text:
        return ""
    if len(text) > 1 and text[0].isupper() and text[1].isupper():
        return text
    return text[0].lower() + text[1:] if text[0].isalpha() else text


def _compose_legacy_definition(term_text: str, fields: Dict[str, str], raw_block: str) -> str:
    parts: List[str] = []

    base = _ensure_sentence(_sanitize_definition_fragment(fields.get("definition", "")))
    if base:
        parts.append(base)

    why = _sanitize_definition_fragment(fields.get("why_it_matters", ""))
    if why:
        why_sentence = _ensure_sentence(why)
        if why.lower().startswith(("this ", "it ", "in ", "when ", "because ")):
            parts.append(why_sentence)
        else:
            parts.append(_ensure_sentence(f"This is important because {_lower_first(why)}"))

    decision_rule = _normalize_definition_text(fields.get("decision_rule", ""))
    if decision_rule:
        decision_rule = _sanitize_definition_fragment(decision_rule)
        decision_rule = re.sub(r";\s*rule out.*$", "", decision_rule, flags=re.IGNORECASE)
        decision_rule = re.sub(
            r"^Choose\s+(?:this concept|this|.+?)\s+when\s+",
            "It is most relevant when ",
            decision_rule,
            flags=re.IGNORECASE,
        )
        decision_rule = re.sub(
            r"^Use\s+this\s+concept\s+when\s+",
            "It is most relevant when ",
            decision_rule,
            flags=re.IGNORECASE,
        )
        focused_on = re.search(r"focuses on\s+(.+)$", decision_rule, flags=re.IGNORECASE)
        if focused_on:
            parts.append(_ensure_sentence(f"It is most relevant when {_lower_first(focused_on.group(1))}"))
        elif decision_rule.lower().startswith("it is most relevant when"):
            parts.append(_ensure_sentence(decision_rule))
        elif len(" ".join(parts).split()) < 18:
            parts.append(_ensure_sentence(decision_rule))

    if not parts:
        return _sanitize_definition_fragment(raw_block)

    merged = " ".join(parts)
    return re.sub(r"\s+", " ", merged).strip()


def _parse_glossary_term_cards(
    section_text: str,
    refs_by_term: Dict[str, List[str]] | None = None,
) -> List[Tuple[GlossaryTerm, List[str]]]:
    refs_lookup = refs_by_term or {}
    matches = list(GLOSSARY_CARD_HEADER_RE.finditer(section_text))
    if not matches:
        return []

    terms: List[Tuple[GlossaryTerm, List[str]]] = []
    for index, match in enumerate(matches):
        term_text = match.group(1).strip()
        start = match.end()
        end = matches[index + 1].start() if index + 1 < len(matches) else len(section_text)
        block = section_text[start:end].strip()
        fields = _parse_glossary_card_fields(block)

        has_structured_fields = any(value for value in fields.values())
        if has_structured_fields:
            definition = _compose_legacy_definition(term_text, fields, block)
            where_refs = extract_ref_tokens(fields.get("where_appears", ""))
        else:
            raw_block = block.strip()
            has_shorthand_longhand_sections = bool(
                re.search(
                    r"(?mi)^\s*(?:##+\s*(Shorthand|Longhand)|\*\*\s*(Shorthand|Longhand)\s*\*\*\s*:?)\s*$",
                    raw_block,
                )
            )
            definition = raw_block if has_shorthand_longhand_sections else _normalize_definition_text(raw_block)
            where_refs = []

        if not where_refs:
            where_refs = refs_lookup.get(normalize_term_key(term_text), [])

        if not definition:
            continue

        term = GlossaryTerm(
            term=term_text,
            definition=definition,
        )
        terms.append((term, where_refs))

    return terms


def _parse_glossary_card_fields(block: str) -> Dict[str, str]:
    field_key_map = {
        "definition": "definition",
        "why it matters": "why_it_matters",
        "exam trap": "exam_trap",
        "decision rule": "decision_rule",
        "where it appears": "where_appears",
    }

    parsed: Dict[str, str] = {
        "definition": "",
        "why_it_matters": "",
        "exam_trap": "",
        "decision_rule": "",
        "where_appears": "",
    }
    current_key = ""
    for raw_line in block.splitlines():
        stripped = raw_line.strip()
        if not stripped:
            continue

        field_match = GLOSSARY_FIELD_RE.match(stripped)
        if field_match:
            label = field_match.group(1).strip().lower()
            current_key = field_key_map.get(label, "")
            if current_key:
                parsed[current_key] = field_match.group(2).strip()
            continue

        if current_key:
            parsed[current_key] = f"{parsed[current_key]} {stripped}".strip()

    return parsed


def _parse_glossary_terms_legacy_table(
    section_text: str,
    refs_by_term: Dict[str, List[str]] | None = None,
) -> List[Tuple[GlossaryTerm, List[str]]]:
    refs_lookup = refs_by_term or {}
    terms: List[Tuple[GlossaryTerm, List[str]]] = []
    for raw_line in section_text.splitlines():
        stripped = raw_line.strip()
        if not stripped.startswith("|"):
            continue
        if stripped.startswith("| Term |") or stripped.startswith("|---"):
            continue

        cells = [cell.strip() for cell in stripped.strip("|").split("|")]
        if len(cells) < 2:
            continue

        term_text = cells[0]
        definition = _normalize_definition_text(cells[1])
        where_appears = cells[3] if len(cells) >= 4 else ""
        refs = _split_refs(where_appears) if where_appears else refs_lookup.get(normalize_term_key(term_text), [])
        if not definition:
            continue
        terms.append(
            (
                GlossaryTerm(
                    term=term_text,
                    definition=definition,
                ),
                refs,
            )
        )
    return terms


def _parse_directive_meta(raw: str) -> Dict[str, str]:
    meta: Dict[str, str] = {}
    cleaned = raw.strip()
    if not cleaned:
        return meta

    try:
        tokens = shlex.split(cleaned, posix=True)
    except ValueError:
        tokens = cleaned.split()

    for token in tokens:
        if "=" not in token:
            continue
        key, value = token.split("=", 1)
        normalized_key = key.strip().lower()
        normalized_value = value.strip().strip('"').strip("'")
        if normalized_key:
            meta[normalized_key] = normalized_value

    return meta


def _normalize_visibility(raw: str) -> str:
    visibility = (raw or "full").strip().lower()
    if visibility not in {"full", "compact", "both"}:
        return "full"
    return visibility


def _directive_priority(node_type: str) -> int:
    return DIRECTIVE_PRIORITY.get(node_type, 100)


def _create_narrative_node(ref: str, body: str, index: int) -> TextbookNode:
    return TextbookNode(
        type="overview",
        ref=ref,
        node_id=f"{ref}:overview:{index}",
        title="",
        meta={"generated": "true", "visibility": "both"},
        body=body,
        visibility="both",
    )


def _parse_textbook_chapters() -> List[TextbookChapter]:
    path = _textbook_path()
    if not path.exists():
        return []

    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()

    chapters: List[TextbookChapter] = []
    current_ref = ""
    current_title = ""
    current_nodes: List[TextbookNode] = []
    node_counter = 0
    narrative_buffer: List[str] = []

    def flush_narrative() -> None:
        nonlocal node_counter, narrative_buffer
        body = "\n".join(narrative_buffer).strip()
        if body and current_ref:
            node_counter += 1
            current_nodes.append(_create_narrative_node(current_ref, body, node_counter))
        narrative_buffer = []

    def flush_chapter() -> None:
        nonlocal current_nodes, node_counter, current_ref, current_title
        flush_narrative()
        if current_ref:
            chapters.append(TextbookChapter(ref=current_ref, title=current_title, nodes=current_nodes))
        current_nodes = []
        node_counter = 0

    idx = 0
    while idx < len(lines):
        line = lines[idx]
        chapter_match = TEXTBOOK_CHAPTER_RE.match(line)
        if chapter_match:
            flush_chapter()
            current_ref = chapter_match.group(1).strip()
            current_title = chapter_match.group(2).strip()
            idx += 1
            continue

        if not current_ref:
            idx += 1
            continue

        directive_match = DIRECTIVE_START_RE.match(line.strip())
        if directive_match:
            directive_type = directive_match.group(1).strip().lower()
            if directive_type == "end":
                idx += 1
                continue

            flush_narrative()
            raw_meta = directive_match.group(2)
            meta = _parse_directive_meta(raw_meta)
            visibility = _normalize_visibility(meta.get("visibility", "full"))
            meta["visibility"] = visibility

            body_lines: List[str] = []
            idx += 1
            while idx < len(lines):
                inner = lines[idx].strip()
                if inner.startswith(":::end"):
                    break
                body_lines.append(lines[idx])
                idx += 1

            body = "\n".join(body_lines).strip()
            node_counter += 1
            node_id = meta.get("id") or f"{current_ref}:{directive_type}:{node_counter}"
            title = meta.get("title", "")
            current_nodes.append(
                TextbookNode(
                    type=directive_type,
                    ref=current_ref,
                    node_id=node_id,
                    title=title,
                    meta=meta,
                    body=body,
                    visibility=visibility,
                )
            )

            if idx < len(lines) and lines[idx].strip().startswith(":::end"):
                idx += 1
            continue

        narrative_buffer.append(line)
        idx += 1

    flush_chapter()

    chapters.sort(key=lambda chapter: _ref_sort_key(chapter.ref))
    return chapters


def _textbook_relevance_score(question_refs: List[str], node_ref: str) -> Tuple[int, int, int, int]:
    question_set = set(question_refs)
    exact_match = 1 if node_ref in question_set else 0

    node_prefix_2 = _ref_prefix_2(node_ref)
    node_prefix_1 = _ref_prefix_1(node_ref)

    question_prefix_2 = {_ref_prefix_2(ref) for ref in question_set}
    question_prefix_1 = {_ref_prefix_1(ref) for ref in question_set}

    same_subtopic = 1 if node_prefix_2 in question_prefix_2 else 0
    same_section = 1 if node_prefix_1 in question_prefix_1 else 0

    node_tuple = _parse_ref(node_ref)
    if node_tuple is None:
        proximity = 999
    else:
        distances = []
        for ref in question_refs:
            ref_tuple = _parse_ref(ref)
            if ref_tuple and ref_tuple[0] == node_tuple[0] and ref_tuple[1] == node_tuple[1]:
                distances.append(abs(node_tuple[2] - ref_tuple[2]))
        proximity = min(distances) if distances else 999

    return exact_match, same_subtopic, same_section, proximity


def _node_visible_in_compact(node: TextbookNode) -> bool:
    if node.type in ALWAYS_VISIBLE_DIRECTIVES:
        return True
    return node.visibility in {"compact", "both"}


def _select_textbook_nodes_for_question(question_refs: List[str], chapters: List[TextbookChapter]) -> List[TextbookNode]:
    scored: List[Tuple[Tuple[int, int, int, int], TextbookNode]] = []
    for chapter in chapters:
        for node in chapter.nodes:
            score = _textbook_relevance_score(question_refs, node.ref)
            if score[2] > 0:
                scored.append((score, node))

    scored.sort(
        key=lambda item: (
            -item[0][0],
            -item[0][1],
            -item[0][2],
            item[0][3],
            _directive_priority(item[1].type),
            item[1].node_id,
        )
    )

    selected: List[TextbookNode] = []
    selected_ids: set[str] = set()
    for _, node in scored:
        if node.node_id in selected_ids:
            continue
        if not _node_visible_in_compact(node):
            continue
        selected.append(node)
        selected_ids.add(node.node_id)
        if len(selected) >= MAX_TEXTBOOK_NODES:
            break

    return selected


def load_textbook_chapters() -> List[TextbookChapter]:
    return _parse_textbook_chapters()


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


def _parse_json(raw: str, default: Any) -> Any:
    text = (raw or "").strip()
    if not text:
        return default
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        return default


def _decode_option_pairs(raw: str) -> List[Tuple[str, str]]:
    payload = _parse_json(raw, [])
    out: List[Tuple[str, str]] = []
    if not isinstance(payload, list):
        return out

    for index, item in enumerate(payload, start=1):
        if isinstance(item, dict):
            label = str(item.get("label", "")).strip() or str(index)
            text = str(item.get("text", "")).strip()
        else:
            label = str(index)
            text = str(item).strip()
        if text:
            out.append((label, text))
    return out


def _decode_hotspot_placeholders(raw: str) -> Dict[str, List[Tuple[str, str]]]:
    payload = _parse_json(raw, {})
    out: Dict[str, List[Tuple[str, str]]] = {}
    if not isinstance(payload, dict):
        return out

    for placeholder, options in payload.items():
        placeholder_key = str(placeholder).strip()
        if not placeholder_key:
            continue
        pairs: List[Tuple[str, str]] = []
        if isinstance(options, list):
            for index, item in enumerate(options, start=1):
                if isinstance(item, dict):
                    label = str(item.get("label", "")).strip() or str(index)
                    text = str(item.get("text", "")).strip()
                else:
                    label = str(index)
                    text = str(item).strip()
                if text:
                    pairs.append((label, text))
        if pairs:
            out[placeholder_key] = pairs

    return out


def _decode_rationale_links(raw: str) -> List[str]:
    text = (raw or "").strip()
    if not text or text == "[]":
        return []

    payload = _parse_json(text, None)
    links: List[str] = []
    if isinstance(payload, list):
        links = [str(item).strip() for item in payload if str(item).strip()]
    elif isinstance(payload, str):
        links = [payload.strip()] if payload.strip() else []
    else:
        links = [part.strip() for part in re.split(r"[|,]", text) if part.strip()]

    deduped: List[str] = []
    seen: set[str] = set()
    for link in links:
        if link in seen:
            continue
        seen.add(link)
        deduped.append(link)
    return deduped


def _safe_int(value: str, default: int = 0) -> int:
    try:
        return int((value or "").strip())
    except ValueError:
        return default


def _safe_bool(value: str) -> bool:
    return str(value).strip().lower() in {"1", "true", "yes"}


def _build_questions_from_rows(rows: List[Dict[str, str]], from_db: bool) -> List[Question]:
    question_file_cache: Dict[str, Dict[str, Dict[str, object]]] = {}
    revision_sections_by_ref = _parse_revision_sections()
    all_revision_sections = list(revision_sections_by_ref.values())
    glossary_terms = _parse_glossary_terms()
    textbook_chapters = _parse_textbook_chapters()

    questions: List[Question] = []
    for row in rows:
        source_question_file = row.get("source_question_file", "")

        option_map: Dict[str, str] = {}
        matching_items: List[Tuple[str, str]] = []
        matching_targets: List[Tuple[str, str]] = []
        hotspot_placeholders: Dict[str, List[Tuple[str, str]]] = {}

        if from_db:
            option_pairs = _decode_option_pairs(row.get("main_options_json", ""))
            option_map = {label: text for label, text in option_pairs}

            matching_items = _decode_option_pairs(row.get("matching_items_json", ""))
            matching_targets = _decode_option_pairs(row.get("matching_targets_json", ""))
            hotspot_placeholders = _decode_hotspot_placeholders(row.get("hotspot_placeholders_json", ""))

            if row.get("question_type", "") == "YesNo" and not option_map:
                option_map = {"Yes": "Yes", "No": "No"}
        else:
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
        textbook_nodes = _select_textbook_nodes_for_question(question_refs, textbook_chapters)

        question = Question(
            bank_question_id=row.get("bank_question_id", ""),
            batch_id=row.get("batch_id", ""),
            question_id=row.get("question_id", ""),
            question_type=row.get("question_type", ""),
            selection_instruction=row.get("selection_instruction", ""),
            correct_answers=row.get("correct_answers", ""),
            correct_count=_safe_int(row.get("correct_count", "0")),
            subsection_refs=row.get("subsection_refs", ""),
            subsection_titles=row.get("subsection_titles", ""),
            stem_text=row.get("stem_text", ""),
            rationale_text=row.get("rationale_text", ""),
            source_question_file=source_question_file,
            source_key_file=row.get("source_key_file", ""),
            rationale_links=_decode_rationale_links(row.get("rationale_links", "")),
            option_map=option_map,
            matching_items=matching_items,
            matching_targets=matching_targets,
            hotspot_placeholders=hotspot_placeholders,
            revision_sections=revision_sections,
            glossary_terms=glossary_for_question,
            textbook_nodes=textbook_nodes,
            primary_ref=question_refs[0] if question_refs else "",
            quality_score=_safe_int(row.get("quality_score", "0")),
            quality_rank=_safe_int(row.get("quality_rank", "0")),
            is_archived=_safe_bool(row.get("is_archived", "0")),
            archived_utc=row.get("archived_utc", ""),
            archive_reason=row.get("archive_reason", ""),
        )
        questions.append(question)

    return questions


def load_questions(include_archived: bool = False) -> List[Question]:
    db_path = _canonical_db_path()
    if not db_path.exists():
        raise FileNotFoundError(f"Canonical question bank DB not found: {db_path}")

    rows = _read_rows_from_db(db_path, include_archived=include_archived)
    return _build_questions_from_rows(rows, from_db=True)


def set_question_archived(bank_question_id: str, archived: bool, reason: str = "") -> None:
    db_path = _canonical_db_path()
    utc_now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    with sqlite3.connect(db_path) as conn:
        _ensure_question_state_columns(conn)
        if archived:
            archive_reason = reason.strip() or "Marked inactive for review."
            conn.execute(
                """
                UPDATE questions
                SET is_archived = 1,
                    archived_utc = ?,
                    archive_reason = ?
                WHERE bank_question_id = ?
                """,
                (utc_now, archive_reason, bank_question_id),
            )
        else:
            conn.execute(
                """
                UPDATE questions
                SET is_archived = 0,
                    archived_utc = NULL,
                    archive_reason = ''
                WHERE bank_question_id = ?
                """,
                (bank_question_id,),
            )
        conn.commit()


def archive_all_questions_except(bank_question_id: str, reason: str = "") -> None:
    db_path = _canonical_db_path()
    utc_now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    archive_reason = reason.strip() or f"Marked inactive while focusing review on {bank_question_id}."
    with sqlite3.connect(db_path) as conn:
        _ensure_question_state_columns(conn)
        conn.execute(
            """
            UPDATE questions
            SET is_archived = 1,
                archived_utc = ?,
                archive_reason = ?
            WHERE bank_question_id <> ?
            """,
            (utc_now, archive_reason, bank_question_id),
        )
        conn.execute(
            """
            UPDATE questions
            SET is_archived = 0,
                archived_utc = NULL,
                archive_reason = ''
            WHERE bank_question_id = ?
            """,
            (bank_question_id,),
        )
        conn.commit()
