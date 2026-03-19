from __future__ import annotations

import html
import re


ALNUM_BOUNDARY = r"[A-Za-z0-9]"


def normalize_term_key(term: str) -> str:
    return re.sub(r"\s+", " ", (term or "").strip().lower())


def term_anchor_id(term: str) -> str:
    normalized = normalize_term_key(term)
    slug = re.sub(r"[^a-z0-9]+", "-", normalized).strip("-")
    return f"concept-{slug}" if slug else "concept-term"


def extract_ref_tokens(raw: str) -> list[str]:
    return re.findall(r"\b\d+\.\d+\.\d+\b", raw or "")


def order_terms_for_focus(terms: list[str], focused_term: str) -> list[str]:
    normalized_focus = normalize_term_key(focused_term)
    if not normalized_focus:
        return terms

    focused = [term for term in terms if normalize_term_key(term) == normalized_focus]
    remaining = [term for term in terms if normalize_term_key(term) != normalized_focus]
    return focused + remaining


def _compile_link_pattern(terms: list[str]) -> re.Pattern[str] | None:
    deduped = []
    seen: set[str] = set()
    for term in terms:
        cleaned = (term or "").strip()
        key = normalize_term_key(cleaned)
        if not cleaned or key in seen:
            continue
        seen.add(key)
        deduped.append(cleaned)

    if not deduped:
        return None

    escaped_terms = sorted((re.escape(term) for term in deduped), key=len, reverse=True)
    pattern = rf"(?<!{ALNUM_BOUNDARY})(?:{'|'.join(escaped_terms)})(?!{ALNUM_BOUNDARY})"
    return re.compile(pattern, flags=re.IGNORECASE)


def linkify_concept_text(text: str, current_term: str, known_terms: list[str]) -> str:
    content = text or ""
    current_key = normalize_term_key(current_term)
    canonical_by_key = {normalize_term_key(term): term for term in known_terms if term.strip()}
    candidates = [term for term in known_terms if normalize_term_key(term) != current_key]
    pattern = _compile_link_pattern(candidates)
    if pattern is None:
        return html.escape(content)

    parts: list[str] = []
    cursor = 0
    for match in pattern.finditer(content):
        parts.append(html.escape(content[cursor : match.start()]))
        matched = content[match.start() : match.end()]
        canonical = canonical_by_key.get(normalize_term_key(matched), matched)
        href = f"#{term_anchor_id(canonical)}"
        parts.append(
            f'<a href="{href}" style="text-decoration: underline; color: inherit;">'
            f"{html.escape(matched)}"
            "</a>"
        )
        cursor = match.end()

    parts.append(html.escape(content[cursor:]))
    return "".join(parts)
