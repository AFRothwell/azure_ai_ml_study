from __future__ import annotations

import json
import random
import re
import time
import uuid
from hashlib import sha256
from html import escape
from pathlib import Path
from typing import Dict, List

import streamlit as st
import streamlit.components.v1 as components

from data_loader import (
    archive_all_questions_except,
    load_questions,
    load_textbook_chapters,
    set_question_archived,
)
from feedback import (
    ensure_feedback_categories,
    get_feedback_count,
    save_feedback,
)
from glossary_utils import linkify_concept_text, term_anchor_id
from grader import grade_answer
from models import GlossaryTerm, Question, TextbookChapter, TextbookNode
from voice_transcription import (
    DEFAULT_MAX_CHUNK_SECONDS,
    transcribe_audio_with_chunking,
    wav_duration_seconds,
)

st.set_page_config(page_title="Azure AI/ML Practice + Textbook", layout="wide")

ALWAYS_VISIBLE_DIRECTIVES = {"exam-tip", "decision-rule", "warning"}
DIRECTIVE_LABELS = {
    "overview": "Overview",
    "goals": "Learning Goals",
    "definition": "Definition",
    "mental-model": "Mental Model",
    "example": "Worked Example",
    "exam-tip": "Exam Tip",
    "decision-rule": "Decision Rule",
    "warning": "Warning",
    "bridge": "Bridge",
    "callback": "Callback",
    "visual": "Visual",
    "quick-check": "Quick Check",
}

INCORRECT_UNCLEAR_CATEGORY_KEY = "incorrect_unclear_definition"
MISSING_DEFINITION_CATEGORY_KEY = "missing_definition"
FEEDBACK_PLACEHOLDERS = {
    "incorrect_unclear_definition": "Describe what is incorrect or unclear and what should change.",
    "missing_definition": "Tell us which term is missing or what should be defined.",
    "question_issue": "Describe the issue in the question (ambiguity, mismatch, or formatting).",
    "bug_report": "Describe the bug and what happened when you tried to use this question.",
}

VOICE_TRANSCRIBE_LIMIT_SECONDS = DEFAULT_MAX_CHUNK_SECONDS


def _queue_feedback_text_append(question_display_id: str, extra_text: str) -> None:
    pending_key = f"feedback_dialog_pending_append::{question_display_id}"
    incoming = (extra_text or "").strip()
    if not incoming:
        return
    pending = str(st.session_state.get(pending_key, ""))
    if pending.strip():
        st.session_state[pending_key] = f"{pending.rstrip()}\n\n{incoming}"
    else:
        st.session_state[pending_key] = incoming


def _apply_pending_feedback_text(question_display_id: str) -> None:
    key = f"feedback_dialog_text::{question_display_id}"
    pending_key = f"feedback_dialog_pending_append::{question_display_id}"
    pending = str(st.session_state.get(pending_key, "")).strip()
    if not pending:
        return
    current = str(st.session_state.get(key, ""))
    if current.strip():
        st.session_state[key] = f"{current.rstrip()}\n\n{pending}"
    else:
        st.session_state[key] = pending
    st.session_state[pending_key] = ""


def _voice_clip_hash(audio_bytes: bytes) -> str:
    return sha256(audio_bytes).hexdigest()


def _parse_correct_answer_tokens(correct_answers: str) -> List[str]:
    return [token for token in re.split(r"[,\|;/\s]+", (correct_answers or "").strip()) if token]


def _expand_correct_answers(question: Question) -> List[Dict[str, str]]:
    tokens = _parse_correct_answer_tokens(question.correct_answers)
    if not tokens:
        return []

    expanded: List[Dict[str, str]] = []
    for token in tokens:
        text = question.option_map.get(token, token)
        expanded.append({"key": token, "text": text})
    return expanded


def _question_export_payload(question: Question) -> Dict[str, object]:
    answer_details = [
        {"label": label, "detail": detail}
        for label, detail in _format_rationale_sections(question.rationale_text)
    ]

    return {
        "schema_version": "question_export_v1",
        "question_identity": {
            "bank_question_id": question.display_id,
            "batch_id": question.batch_id,
            "question_id": question.question_id,
            "question_type": question.question_type,
            "subsection_refs": question.subsection_refs,
            "subsection_titles": question.subsection_titles,
        },
        "question_content": {
            "selection_instruction": question.selection_instruction,
            "stem_text": question.stem_text,
            "options": question.option_map,
            "matching_items": question.matching_items,
            "matching_targets": question.matching_targets,
            "hotspot_placeholders": question.hotspot_placeholders,
        },
        "answer": {
            "correct_answers_raw": question.correct_answers,
            "correct_count": question.correct_count,
            "correct_answers_expanded": _expand_correct_answers(question),
            "answer_details_sections": answer_details,
            "rationale_text_raw": question.rationale_text,
        },
        "edit_instructions": {
            "purpose": "Copy this JSON to external AI for improvement and keep keys unchanged for round-trip edits.",
            "required_keys": [
                "question_identity",
                "question_content",
                "answer",
            ],
        },
    }


@st.dialog("Export Question")
def _render_export_question_dialog(question: Question) -> None:
    payload = _question_export_payload(question)
    export_text = json.dumps(payload, indent=2, ensure_ascii=False)
    st.caption("Copy this JSON for external review or AI rewriting. Keep the same key structure when editing.")
    st.code(export_text, language="json")
    st.download_button(
        "Download JSON",
        data=export_text.encode("utf-8"),
        file_name=f"{question.display_id}.json",
        mime="application/json",
        use_container_width=True,
    )


@st.dialog("Export Relevant Concepts")
def _render_export_relevant_concepts_dialog(question: Question, terms: List[GlossaryTerm]) -> None:
    payload = _relevant_concepts_export_payload(question, terms)
    export_text = json.dumps(payload, indent=2, ensure_ascii=False)
    st.caption("Copy or download all currently mapped relevant concepts as JSON.")
    st.code(export_text, language="json")
    st.download_button(
        "Download Concepts JSON",
        data=export_text.encode("utf-8"),
        file_name=f"{question.display_id}_relevant_concepts.json",
        mime="application/json",
        use_container_width=True,
    )


def _strip_markdown_inline(text: str) -> str:
    cleaned = (text or "").strip()
    cleaned = re.sub(r"`([^`]*)`", r"\1", cleaned)
    cleaned = re.sub(r"\*\*([^*]+)\*\*", r"\1", cleaned)
    cleaned = re.sub(r"^\s*[-*]\s+", "", cleaned)
    return cleaned.strip()


def _longhand_object_from_text(longhand_text: str) -> Dict[str, object]:
    raw = (longhand_text or "").strip()
    if not raw:
        return {
            "definition": "",
            "distinction": "",
            "examples": [],
            "example_files": [],
            "code_example": [],
            "operational_note": "",
        }

    code_blocks = re.findall(r"```(?:[^\n]*)\n(.*?)```", raw, flags=re.DOTALL)
    code_example: List[str] = []
    if code_blocks:
        for line in code_blocks[0].splitlines():
            stripped = line.strip()
            if stripped:
                code_example.append(stripped)

    text_without_code = re.sub(r"```(?:[^\n]*)\n.*?```", "", raw, flags=re.DOTALL)
    paragraphs = [
        _strip_markdown_inline(paragraph)
        for paragraph in re.split(r"\n\s*\n", text_without_code)
        if paragraph.strip()
    ]
    definition = paragraphs[0] if paragraphs else _strip_markdown_inline(raw)

    distinction = ""
    for paragraph in paragraphs[1:]:
        if re.search(r"\b(while|whereas|rather than|not\b|instead)\b", paragraph, flags=re.IGNORECASE):
            distinction = paragraph
            break

    operational_note = ""
    for paragraph in reversed(paragraphs):
        if re.search(r"\b(reproduc|audit|important|trace|reliab|debug)\b", paragraph, flags=re.IGNORECASE):
            operational_note = paragraph
            break
    if not operational_note and paragraphs:
        operational_note = paragraphs[-1]

    examples = [
        _strip_markdown_inline(item)
        for item in re.findall(r"^\s*[-*]\s+(.+)$", text_without_code, flags=re.MULTILINE)
        if _strip_markdown_inline(item)
    ]

    file_like_tokens = re.findall(
        r"\b(?:azureml:[A-Za-z0-9_.\-]+|[A-Za-z0-9_\-./]+\.(?:py|pkl|png|csv|json|yml|yaml|txt|html|md))\b",
        raw,
    )
    deduped_files: List[str] = []
    seen_files: set[str] = set()
    for token in file_like_tokens:
        if token in seen_files:
            continue
        seen_files.add(token)
        deduped_files.append(token)

    return {
        "definition": definition,
        "distinction": distinction,
        "examples": examples,
        "example_files": deduped_files,
        "code_example": code_example,
        "operational_note": operational_note,
    }


def _concept_export_record(term: GlossaryTerm) -> Dict[str, object]:
    shorthand, longhand, _ = _build_definition_views(term.definition)
    definition_raw_source = (longhand or shorthand).strip()
    raw_lines: List[str] = []
    in_code_block = False
    for line in definition_raw_source.splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        if stripped.startswith("```"):
            in_code_block = not in_code_block
            continue
        if in_code_block:
            continue
        if re.fullmatch(r"\*\*\s*(Shorthand|Longhand)\s*\*\*\s*:?", stripped, flags=re.IGNORECASE):
            continue
        if re.fullmatch(r"##+\s*(Shorthand|Longhand)\s*", stripped, flags=re.IGNORECASE):
            continue
        if stripped == "---":
            continue
        cleaned = _strip_markdown_inline(stripped)
        if cleaned:
            raw_lines.append(cleaned)
    definition_raw = re.sub(r"\s+", " ", " ".join(raw_lines)).strip()

    return {
        "term": term.term,
        "shorthand": shorthand,
        "longhand": _longhand_object_from_text(longhand or shorthand),
        "definition_raw": definition_raw,
    }


def _relevant_concepts_export_payload(question: Question, terms: List[GlossaryTerm]) -> Dict[str, object]:
    return {
        "schema_version": "relevant_concepts_export_v2",
        "question_identity": {
            "bank_question_id": question.display_id,
            "subsection_refs": question.subsection_refs,
            "subsection_titles": question.subsection_titles,
        },
        "relevant_concepts": [_concept_export_record(term) for term in terms],
    }


def _render_copy_to_clipboard_icon(
    payload_text: str,
    tooltip: str,
    *,
    icon: str = "⧉",
    width: int = 34,
    height: int = 30,
) -> None:
    button_id = f"copy_{uuid.uuid4().hex[:12]}"
    encoded_payload = json.dumps(payload_text)
    safe_tooltip = escape(tooltip, quote=True)
    safe_icon = escape(icon)
    html_snippet = f"""
<div style="display:flex;justify-content:center;align-items:center;height:{height}px;">
  <button id="{button_id}" title="{safe_tooltip}" aria-label="{safe_tooltip}" style="
    border:none;
    background:transparent;
    color:#6b7280;
    font-size:14px;
    line-height:1;
    cursor:pointer;
    padding:0 4px;
  ">{safe_icon}</button>
</div>
<script>
  const btn = document.getElementById("{button_id}");
  const defaultIcon = "{safe_icon}";
  btn.addEventListener("mouseover", () => {{
    btn.style.color = "#dc2626";
  }});
  btn.addEventListener("mouseout", () => {{
    btn.style.color = "#6b7280";
  }});
  btn.addEventListener("click", async () => {{
    try {{
      await navigator.clipboard.writeText({encoded_payload});
      btn.textContent = "✓";
      btn.style.color = "#16a34a";
      setTimeout(() => {{
        btn.textContent = defaultIcon;
        btn.style.color = "#6b7280";
      }}, 900);
    }} catch (e) {{
      btn.textContent = "!";
      btn.style.color = "#dc2626";
      setTimeout(() => {{
        btn.textContent = defaultIcon;
        btn.style.color = "#6b7280";
      }}, 900);
    }}
  }});
</script>
"""
    components.html(html_snippet, width=width, height=height, scrolling=False)


def _extract_named_definition_section(definition: str, section_name: str) -> str:
    lines = definition.splitlines()
    start_patterns = [
        re.compile(rf"^\s*##+\s*{re.escape(section_name)}\s*$", flags=re.IGNORECASE),
        re.compile(rf"^\s*\*\*\s*{re.escape(section_name)}\s*\*\*\s*:?\s*$", flags=re.IGNORECASE),
    ]
    any_section_pattern = re.compile(
        r"^\s*(?:##+\s*(Shorthand|Longhand)|\*\*\s*(Shorthand|Longhand)\s*\*\*\s*:?)\s*$",
        flags=re.IGNORECASE,
    )

    start_index: int | None = None
    for idx, line in enumerate(lines):
        if any(pattern.match(line) for pattern in start_patterns):
            next_index = idx + 1
            while next_index < len(lines) and lines[next_index].strip() in {"", "---"}:
                next_index += 1
            start_index = next_index
            break

    if start_index is None:
        return ""

    collected: List[str] = []
    for line in lines[start_index:]:
        if any_section_pattern.match(line):
            break
        if line.strip() == "---":
            continue
        collected.append(line)

    return "\n".join(collected).strip()


def _summarize_definition(normalized_text: str) -> str:
    sentences = [item.strip() for item in re.split(r"(?<=[.!?])\s+", normalized_text) if item.strip()]
    if not sentences:
        return normalized_text

    short = sentences[0]
    if len(sentences) > 1:
        second = sentences[1]
        if second.lower().startswith(("important because", "this is important because")):
            short = f"{short} {second}"
        else:
            compact_second = second.rstrip(".")
            if compact_second:
                if len(compact_second) > 1 and compact_second[0].isalpha():
                    compact_second = compact_second[0].lower() + compact_second[1:]
                short = f"{short} Important because {compact_second}."
    return short


def _build_definition_views(definition: str) -> tuple[str, str, bool]:
    raw = (definition or "").strip()
    if not raw:
        return "", "", False

    has_explicit_sections = bool(
        re.search(
            r"(?mi)^\s*(?:##+\s*(Shorthand|Longhand)|\*\*\s*(Shorthand|Longhand)\s*\*\*\s*:?)\s*$",
            raw,
        )
    )
    if has_explicit_sections:
        short_section = _extract_named_definition_section(raw, "Shorthand")
        long_section = _extract_named_definition_section(raw, "Longhand")
        if not long_section:
            long_section = short_section or raw
        if not short_section:
            normalized_long = " ".join(long_section.split())
            short_section = _summarize_definition(normalized_long)
        return short_section, long_section, True

    normalized = " ".join(definition.split())
    if not normalized:
        return "", "", False

    short = _summarize_definition(normalized)
    return short, normalized, False


def _render_concept_card(term: GlossaryTerm, term_names: List[str], question: Question) -> bool:
    question_display_id = question.display_id
    anchor_id = term_anchor_id(term.term)
    short_definition, long_definition, has_markdown_sections = _build_definition_views(term.definition)
    short_html = linkify_concept_text(short_definition, term.term, term_names)
    feedback_clicked = False
    concept_export_text = json.dumps(
        {
            "schema_version": "relevant_concepts_export_v2",
            "question_identity": {
                "bank_question_id": question_display_id,
                "subsection_refs": question.subsection_refs,
                "subsection_titles": question.subsection_titles,
            },
            "relevant_concepts": [_concept_export_record(term)],
        },
        indent=2,
        ensure_ascii=False,
    )

    st.markdown(
        f'<a id="{anchor_id}" class="relevant-concept-anchor"></a>',
        unsafe_allow_html=True,
    )

    with st.container(border=True):
        expand_state_key = f"concept_expand::{question_display_id}::{anchor_id}"
        expanded = bool(st.session_state.get(expand_state_key, False))
        title_col, expand_col, copy_col, icon_col = st.columns([17, 1, 1, 1], vertical_alignment="center")
        with title_col:
            st.markdown(f"**{escape(term.term)}**")
        with expand_col:
            expand_label = "▾" if expanded else "▸"
            expand_clicked = st.button(
                expand_label,
                key=f"concept_expand_toggle::{question_display_id}::{anchor_id}",
                help="Show or hide concept details",
                type="tertiary",
                use_container_width=False,
            )
            if expand_clicked:
                st.session_state[expand_state_key] = not expanded
                st.rerun()
        with copy_col:
            _render_copy_to_clipboard_icon(
                concept_export_text,
                tooltip="Copy this concept JSON",
            )
        with icon_col:
            feedback_clicked = st.button(
                "?",
                key=f"concept_feedback::{question_display_id}::{anchor_id}",
                help="Report incorrect/unclear definition for this concept",
                type="tertiary",
                use_container_width=True,
            )
        if has_markdown_sections:
            st.markdown(short_definition or "_No shorthand summary provided._")
        else:
            st.markdown(short_html, unsafe_allow_html=True)

        if expanded:
            st.markdown("---")
            st.markdown(long_definition or short_definition or "No longhand details available yet.")
    return feedback_clicked


@st.dialog("Send Feedback")
def _render_feedback_dialog(question: Question) -> None:
    categories = ensure_feedback_categories()
    category_lookup = {category.display_name: category.category_key for category in categories}
    key_to_display = {category.category_key: category.display_name for category in categories}
    category_options = list(category_lookup.keys())
    category_widget_key = f"feedback_category::{question.display_id}"
    category_prefill_key = f"feedback_prefill_category::{question.display_id}"
    term_prefill_key = f"feedback_prefill_term::{question.display_id}"

    if category_widget_key not in st.session_state and category_options:
        st.session_state[category_widget_key] = category_options[0]

    prefill_category = str(st.session_state.get(category_prefill_key, "")).strip()
    if prefill_category and prefill_category in key_to_display:
        st.session_state[category_widget_key] = key_to_display[prefill_category]
        st.session_state[category_prefill_key] = ""

    category_display = st.selectbox("Category", options=category_options, key=category_widget_key)
    selected_category_key = category_lookup[category_display]

    st.caption("Keep each report focused on one issue so fixes are faster.")

    feedback_text_key = f"feedback_dialog_text::{question.display_id}"
    st.session_state.setdefault(feedback_text_key, "")
    selected_term = ""

    if selected_category_key == MISSING_DEFINITION_CATEGORY_KEY:
        selected_term = st.text_input(
            "Missing term",
            key=f"feedback_missing_term::{question.display_id}",
            placeholder="Enter the term that needs a definition",
        ).strip()
    elif selected_category_key == INCORRECT_UNCLEAR_CATEGORY_KEY:
        concept_options = sorted({term.term for term in question.glossary_terms if term.term.strip()}, key=str.lower)
        concept_widget_key = f"feedback_concept_term::{question.display_id}"
        if concept_widget_key not in st.session_state:
            st.session_state[concept_widget_key] = ""

        prefill_term = str(st.session_state.get(term_prefill_key, "")).strip()
        if prefill_term and prefill_term in concept_options:
            st.session_state[concept_widget_key] = prefill_term
            st.session_state[term_prefill_key] = ""

        if concept_options:
            selected_term = st.selectbox(
                "Relevant concept",
                options=[""] + concept_options,
                key=concept_widget_key,
                format_func=lambda value: "Choose a concept..." if value == "" else value,
            )
        else:
            st.warning("No relevant concepts were mapped for this question. Enter the concept name manually.")
            selected_term = st.text_input(
                "Relevant concept",
                key=f"feedback_concept_term_fallback::{question.display_id}",
                placeholder="Enter the concept name",
            ).strip()

    _apply_pending_feedback_text(question.display_id)
    feedback_text = st.text_area(
        "Feedback",
        key=feedback_text_key,
        placeholder=FEEDBACK_PLACEHOLDERS.get(selected_category_key, "Describe what should be fixed."),
        height=120,
    )

    st.markdown("#### Voice Transcription")
    st.caption(
        "Record voice note and stop recording. Transcription starts automatically and appends to feedback text."
    )
    voice_clip = st.audio_input(
        "Record voice note",
        key=f"feedback_voice_clip::{question.display_id}",
    )
    last_processed_hash_key = f"feedback_voice_last_processed_hash::{question.display_id}"

    if voice_clip is not None:
        clip_bytes = voice_clip.getvalue()
        current_clip_hash = _voice_clip_hash(clip_bytes)
        if current_clip_hash != st.session_state.get(last_processed_hash_key, ""):
            duration = wav_duration_seconds(clip_bytes)
            progress_status = st.empty()
            progress_bar = st.progress(0.0)
            started_at = time.perf_counter()

            def _progress_update(done_chunks: int, total_chunks: int) -> None:
                total = max(total_chunks, 1)
                done = max(0, min(done_chunks, total))
                elapsed = max(0.0, time.perf_counter() - started_at)
                remaining_seconds = None
                if done > 0:
                    remaining_seconds = max(0.0, (elapsed / done) * (total - done))
                progress_bar.progress(done / total)
                if remaining_seconds is None:
                    progress_status.info(f"Transcribing... chunk {done}/{total} | elapsed {elapsed:.0f}s")
                else:
                    progress_status.info(
                        f"Transcribing... chunk {done}/{total} | elapsed {elapsed:.0f}s | "
                        f"est remaining {remaining_seconds:.0f}s"
                    )

            if duration:
                progress_status.info(f"Voice clip captured ({duration:.1f}s). Starting transcription...")
            else:
                progress_status.info("Voice clip captured. Starting transcription...")

            try:
                outcome = transcribe_audio_with_chunking(
                    clip_bytes,
                    max_chunk_seconds=VOICE_TRANSCRIBE_LIMIT_SECONDS,
                    progress_callback=_progress_update,
                )
            except Exception as exc:
                progress_status.error(str(exc))
            else:
                st.session_state[last_processed_hash_key] = current_clip_hash
                progress_bar.progress(1.0)
                if not outcome.text.strip():
                    progress_status.warning("No transcript text detected. Try recording again.")
                else:
                    _queue_feedback_text_append(question.display_id, outcome.text)
                    elapsed = time.perf_counter() - started_at
                    progress_status.success(f"Transcription complete in {elapsed:.1f}s.")
                    st.toast("Voice note transcribed and appended.")
                    st.session_state[f"feedback_dialog_reopen::{question.display_id}"] = True
                    st.rerun()

    requires_concept = selected_category_key == INCORRECT_UNCLEAR_CATEGORY_KEY
    requires_missing_term = selected_category_key == MISSING_DEFINITION_CATEGORY_KEY
    submit_disabled = (
        not feedback_text.strip()
        or (requires_concept and not selected_term.strip())
        or (requires_missing_term and not selected_term.strip())
    )

    submit = st.button("Submit Feedback", type="primary", disabled=submit_disabled, use_container_width=True)
    if not submit:
        return

    if "session_id" not in st.session_state:
        st.session_state["session_id"] = str(uuid.uuid4())

    flagged_terms: List[str] = []
    if selected_category_key in {MISSING_DEFINITION_CATEGORY_KEY, INCORRECT_UNCLEAR_CATEGORY_KEY}:
        if selected_term.strip():
            flagged_terms.append(selected_term.strip().lower())
        flagged_terms = sorted(set(flagged_terms))

    feedback_id = save_feedback(
        bank_question_id=question.display_id,
        feedback_text=feedback_text,
        category_key=selected_category_key,
        flagged_terms=flagged_terms or None,
        session_id=st.session_state.get("session_id"),
    )

    st.session_state[f"feedback_notice::{question.display_id}"] = {
        "category_display": category_display,
        "feedback_id": feedback_id,
    }
    st.toast(f"Feedback sent: {category_display}")
    st.session_state[f"feedback_dialog_reopen::{question.display_id}"] = False
    if feedback_text_key in st.session_state:
        del st.session_state[feedback_text_key]
    st.rerun()


def _path_signature(path: Path) -> str:
    if not path.exists():
        return f"{path.as_posix()}::missing"
    stat = path.stat()
    return f"{path.as_posix()}::{stat.st_mtime_ns}::{stat.st_size}"


def _question_data_signature() -> str:
    root = Path(__file__).resolve().parent.parent
    paths = [
        root / "backend" / "question_bank.db",
        root / "data" / "glossary" / "glossary.md",
        root / "data" / "glossary" / "term_refs.json",
        root / "data" / "syllabus.md",
        root / "archive" / "revision_guide_archive" / "deep-research-report.md",
        root / "data" / "textbook" / "textbook.md",
    ]
    return "|".join(_path_signature(path) for path in paths)


def _textbook_data_signature() -> str:
    root = Path(__file__).resolve().parent.parent
    return _path_signature(root / "data" / "textbook" / "textbook.md")


@st.cache_data
def get_questions(_data_signature: str, include_archived: bool) -> List[Question]:
    return load_questions(include_archived=include_archived)


@st.cache_data
def get_textbook_chapters(_data_signature: str) -> List[TextbookChapter]:
    return load_textbook_chapters()


def _project_root() -> Path:
    return Path(__file__).resolve().parent.parent


def _parse_ref(ref: str) -> tuple[int, int, int] | None:
    parts = ref.split(".")
    if len(parts) != 3:
        return None
    try:
        return int(parts[0]), int(parts[1]), int(parts[2])
    except ValueError:
        return None


def _ref_sort_key(ref: str) -> tuple[int, int, int]:
    parsed = _parse_ref(ref)
    if parsed is None:
        return (999, 999, 999)
    return parsed


def _split_refs(raw: str) -> List[str]:
    refs: List[str] = []
    normalized = raw.replace("|", ",")
    for token in normalized.split(","):
        token = token.strip()
        if not token:
            continue
        if "-" not in token:
            refs.append(token)
            continue

        start_raw, end_raw = token.split("-", 1)
        start_parts = start_raw.strip().split(".")
        end_parts = end_raw.strip().split(".")
        if len(start_parts) != 3 or len(end_parts) != 3 or start_parts[:2] != end_parts[:2]:
            refs.append(token)
            continue

        try:
            start_idx = int(start_parts[2])
            end_idx = int(end_parts[2])
        except ValueError:
            refs.append(token)
            continue

        if end_idx < start_idx:
            refs.append(token)
            continue

        prefix = f"{start_parts[0]}.{start_parts[1]}"
        refs.extend(f"{prefix}.{idx}" for idx in range(start_idx, end_idx + 1))

    return refs


def _ensure_state(chapter_refs: List[str]) -> None:
    st.session_state.setdefault("started", False)
    st.session_state.setdefault("view", "practice")
    st.session_state.setdefault("current_id", "")
    st.session_state.setdefault("answered", 0)
    st.session_state.setdefault("correct", 0)
    st.session_state.setdefault("streak", 0)
    st.session_state.setdefault("checked", False)
    st.session_state.setdefault("attempted_ids", set())
    st.session_state.setdefault("search_query", "")
    st.session_state.setdefault("textbook_ref", chapter_refs[0] if chapter_refs else "")

    chapter_query = st.query_params.get("chapter", "")
    if isinstance(chapter_query, list):
        chapter_query = chapter_query[0] if chapter_query else ""
    if chapter_query and chapter_query in chapter_refs:
        st.session_state["textbook_ref"] = chapter_query

    if st.session_state.get("textbook_ref", "") not in chapter_refs and chapter_refs:
        st.session_state["textbook_ref"] = chapter_refs[0]


def _node_label(node_type: str) -> str:
    return DIRECTIVE_LABELS.get(node_type, node_type.replace("-", " ").title())


def _truncate_sentences(text: str, limit: int) -> str:
    sentences = re.split(r"(?<=[.!?])\s+", text.strip())
    trimmed = [item.strip() for item in sentences if item.strip()]
    if len(trimmed) <= limit:
        return " ".join(trimmed)
    return " ".join(trimmed[:limit])


def _compact_node_body(node: TextbookNode) -> str:
    text = node.body.strip()
    if not text:
        return ""

    if node.type in ALWAYS_VISIBLE_DIRECTIVES:
        return text

    if node.type == "overview":
        return _truncate_sentences(text, 2)
    if node.type == "goals":
        bullets = [line.strip() for line in text.splitlines() if line.strip().startswith("- ")]
        if bullets:
            return "\n".join(bullets[:4])
        return _truncate_sentences(text, 2)
    if node.type == "definition":
        return _truncate_sentences(text, 1)
    if node.type == "example":
        return _truncate_sentences(text, 2)
    if node.type == "visual":
        kind = node.meta.get("kind", "visual")
        path = node.meta.get("path", "")
        summary = _truncate_sentences(text, 1)
        extra = f"\nAsset: `{path}`" if path else ""
        return f"Type: {kind}. {summary}{extra}".strip()
    if node.type == "callback":
        target = node.meta.get("target", "")
        base = _truncate_sentences(text, 1)
        return f"{base}\n\nTarget: `{target}`" if target else base

    return _truncate_sentences(text, 2)


def _render_visual(node: TextbookNode, mode: str) -> None:
    path = node.meta.get("path", "")
    kind = node.meta.get("kind", "image")

    if mode == "compact":
        st.markdown(_compact_node_body(node))
        return

    if path:
        raw = Path(path)
        full = raw if raw.is_absolute() else _project_root() / raw
        if full.exists():
            st.image(str(full), use_container_width=True)
        else:
            st.warning(f"Visual asset not found: `{path}`")

    if node.body:
        if kind == "diagram":
            st.code(node.body, language="markdown")
        else:
            st.markdown(node.body)


def _render_textbook_node(node: TextbookNode, mode: str, chapter_lookup: Dict[str, TextbookChapter]) -> None:
    if mode == "compact":
        if node.type not in ALWAYS_VISIBLE_DIRECTIVES and node.visibility not in {"compact", "both"}:
            return
        title = f"{node.ref} - {_node_label(node.type)}"
        with st.expander(title, expanded=node.type in ALWAYS_VISIBLE_DIRECTIVES):
            if node.type == "visual":
                _render_visual(node, mode="compact")
            else:
                st.markdown(_compact_node_body(node))
        return

    if node.type not in ALWAYS_VISIBLE_DIRECTIVES and node.visibility not in {"full", "both"}:
        return

    st.markdown(f"#### {_node_label(node.type)}")
    if node.type == "visual":
        _render_visual(node, mode="full")
        return

    if node.type == "callback":
        st.info(node.body)
        target = node.meta.get("target", "")
        if target and target in chapter_lookup:
            if st.button(f"Jump to {target}", key=f"callback::{node.node_id}"):
                st.session_state["textbook_ref"] = target
                st.query_params["chapter"] = target
                st.rerun()
        return

    if node.type == "quick-check":
        st.info(node.body)
        answer = node.meta.get("answer", "")
        if answer:
            with st.expander("Reveal Suggested Answer"):
                st.markdown(answer)
        return

    st.markdown(node.body)

def _option_label(letter: str, option_map: Dict[str, str]) -> str:
    text = option_map.get(letter, "")
    return f"{letter}. {text}" if text else letter


def _question_target_ref(question: Question, chapter_lookup: Dict[str, TextbookChapter]) -> str:
    if question.primary_ref and question.primary_ref in chapter_lookup:
        return question.primary_ref
    for ref in _split_refs(question.subsection_refs):
        if ref in chapter_lookup:
            return ref
    if question.textbook_nodes:
        first = question.textbook_nodes[0].ref
        if first in chapter_lookup:
            return first
    return ""


def _format_rationale_sections(rationale_text: str) -> List[tuple[str, str]]:
    if not rationale_text.strip():
        return []

    label_aliases = {
        "correct answer": "Correct answer",
        "correct": "Correct answer",
        "why correct": "Why correct",
        "why it is correct": "Why correct",
        "why others are wrong": "Why others are wrong",
        "why wrong": "Why others are wrong",
        "concept anchor": "Concept anchor",
        "concept": "Concept anchor",
        "details": "Details",
    }
    marker_pattern = re.compile(
        r"(?is)(Correct Answer|Why Correct|Why Others Are Wrong|Concept Anchor)\s*:\s*(.*?)(?=(?:\n\s*(?:Correct Answer|Why Correct|Why Others Are Wrong|Concept Anchor)\s*:)|\Z)"
    )
    matches = list(marker_pattern.finditer(rationale_text))
    if matches:
        sections: List[tuple[str, str]] = []
        for match in matches:
            raw_label = match.group(1).strip().lower()
            detail = match.group(2).strip()
            canonical_label = label_aliases.get(raw_label, match.group(1).strip())
            if detail:
                sections.append((canonical_label, detail))
        if sections:
            return sections

    # Legacy fallback: pipe-delimited compact rationale format.
    raw_segments = [segment.strip(" []") for segment in rationale_text.split("|") if segment.strip()]
    sections: List[tuple[str, str]] = []
    for segment in raw_segments:
        if ":" in segment:
            label, detail = segment.split(":", 1)
            raw_label = label.strip().lower()
            canonical_label = label_aliases.get(raw_label, label.strip().title())
            normalized_detail = detail.strip()
            if normalized_detail:
                sections.append((canonical_label, normalized_detail))
        else:
            sections.append(("Details", segment.strip()))

    return sections


def _render_answer_controls(question: Question) -> object:
    answer_key = f"answer::{question.display_id}"

    if question.question_type == "SingleSelect":
        options = list(question.option_map.keys())
        return st.radio(
            "Select one answer",
            options=options,
            key=answer_key,
            format_func=lambda letter: _option_label(letter, question.option_map),
            index=None,
        )

    if question.question_type == "YesNo":
        return st.radio("Select one answer", options=["Yes", "No"], key=answer_key, index=None)

    if question.question_type == "MultiSelect":
        options = list(question.option_map.keys())
        return st.multiselect(
            "Select all that apply",
            options=options,
            key=answer_key,
            format_func=lambda letter: _option_label(letter, question.option_map),
        )

    if question.question_type == "DragDropReorder":
        options = list(question.option_map.keys())
        selected_order: List[str] = []
        for index in range(len(options)):
            choice = st.selectbox(
                f"Position {index + 1}",
                options=[""] + options,
                key=f"{answer_key}::pos::{index}",
                format_func=lambda letter: _option_label(letter, question.option_map) if letter else "-- Select --",
            )
            if choice:
                selected_order.append(choice)
        return selected_order

    if question.question_type == "DragDropMatching":
        target_lookup = {target_id: text for target_id, text in question.matching_targets}
        result: Dict[str, str] = {}
        for item_id, item_text in question.matching_items:
            selected_target = st.selectbox(
                f"{item_id}. {item_text}",
                options=[""] + [target_id for target_id, _ in question.matching_targets],
                key=f"{answer_key}::match::{item_id}",
                format_func=lambda tid: f"{tid}. {target_lookup.get(tid, '')}" if tid else "-- Select target --",
            )
            if selected_target:
                result[item_id] = selected_target
        return result

    if question.question_type == "HotspotCodeCompletion":
        result: Dict[str, str] = {}
        for placeholder, options in question.hotspot_placeholders.items():
            option_map = {letter: text for letter, text in options}
            selected = st.selectbox(
                placeholder,
                options=[""] + list(option_map.keys()),
                key=f"{answer_key}::hotspot::{placeholder}",
                format_func=lambda letter: _option_label(letter, option_map) if letter else "-- Select --",
            )
            if selected:
                result[placeholder] = selected
        return result

    st.error(f"Unsupported question type: {question.question_type}")
    return None


def _increment_stats(question: Question, is_correct: bool) -> None:
    attempted_ids = st.session_state["attempted_ids"]
    if question.display_id in attempted_ids:
        return
    attempted_ids.add(question.display_id)
    st.session_state["answered"] += 1
    if is_correct:
        st.session_state["correct"] += 1
        st.session_state["streak"] += 1
    else:
        st.session_state["streak"] = 0


def _render_study_context(question: Question) -> str:
    if not question.glossary_terms:
        st.markdown("### Relevant Concepts")
        st.caption("No mapped concepts found for this question yet.")
        return ""

    sorted_terms = sorted(question.glossary_terms, key=lambda item: item.term.lower())
    header_col, action_col = st.columns([10, 1], vertical_alignment="center")
    with header_col:
        st.markdown("### Relevant Concepts")
    with action_col:
        if st.button(
            "⧉",
            key=f"open-concepts-export::{question.display_id}",
            help="Export all relevant concepts as JSON",
            type="tertiary",
            use_container_width=True,
        ):
            _render_export_relevant_concepts_dialog(question, sorted_terms)

    st.markdown(
        """
<style>
.relevant-concept-anchor {
  scroll-margin-top: 4rem;
}
</style>
""",
        unsafe_allow_html=True,
    )

    term_names = [term.term for term in sorted_terms]
    selected_feedback_term = ""
    for term in sorted_terms:
        if _render_concept_card(term, term_names, question):
            selected_feedback_term = term.term
    return selected_feedback_term


def _search_questions(questions: List[Question], query: str) -> List[Question]:
    tokens = [token.strip().lower() for token in query.split() if token.strip()]
    if not tokens:
        return questions

    matches: List[Question] = []
    for question in questions:
        blob = " ".join(
            [
                question.display_id,
                question.subsection_refs,
                question.subsection_titles,
                question.stem_text,
                " ".join(section.content for section in question.revision_sections),
                " ".join(node.body for node in question.textbook_nodes),
                " ".join(
                    f"{term.term} {term.definition}"
                    for term in question.glossary_terms
                ),
            ]
        ).lower()
        if all(token in blob for token in tokens):
            matches.append(question)
    return matches


def _refresh_question_cache() -> None:
    get_questions.clear()


def _filter_question_browser_rows(
    questions: List[Question],
    search_query: str,
    ref_query: str,
    status_filter: str,
    selected_types: List[str],
) -> List[Question]:
    filtered = _search_questions(questions, search_query)
    normalized_ref = ref_query.strip().lower()
    if normalized_ref:
        filtered = [
            question
            for question in filtered
            if normalized_ref in question.subsection_refs.lower()
            or normalized_ref in question.subsection_titles.lower()
        ]

    if status_filter == "Active only":
        filtered = [question for question in filtered if not question.is_archived]
    elif status_filter == "Inactive only":
        filtered = [question for question in filtered if question.is_archived]

    if selected_types:
        allowed_types = set(selected_types)
        filtered = [question for question in filtered if question.question_type in allowed_types]

    return filtered


def _render_question_browser_page(all_questions: List[Question]) -> None:
    st.title("Question Browser")
    st.caption("Browse question metadata and control whether items appear in Practice.")

    active_count = sum(1 for question in all_questions if not question.is_archived)
    inactive_count = len(all_questions) - active_count
    stats_col_1, stats_col_2, stats_col_3 = st.columns(3)
    with stats_col_1:
        st.metric("Total Questions", len(all_questions))
    with stats_col_2:
        st.metric("Active", active_count)
    with stats_col_3:
        st.metric("Inactive", inactive_count)

    filter_col_1, filter_col_2, filter_col_3 = st.columns([2.2, 1.3, 2.5])
    with filter_col_1:
        search_query = st.text_input(
            "Search",
            key="browser_search_query",
            placeholder="Question ID, stem, glossary, or textbook context",
        )
    with filter_col_2:
        status_filter = st.selectbox(
            "Status",
            options=["All", "Active only", "Inactive only"],
            key="browser_status_filter",
        )
    with filter_col_3:
        ref_query = st.text_input(
            "Ref Filter",
            key="browser_ref_filter",
            placeholder="Example: 3.1.3 or 4.4",
        )

    type_options = sorted({question.question_type for question in all_questions})
    selected_types = st.multiselect(
        "Question Types",
        options=type_options,
        default=type_options,
        key="browser_type_filter",
    )

    filtered_questions = _filter_question_browser_rows(
        all_questions,
        search_query=search_query,
        ref_query=ref_query,
        status_filter=status_filter,
        selected_types=selected_types,
    )

    st.caption(f"Showing {len(filtered_questions)} of {len(all_questions)} questions.")
    browser_rows = [
        {
            "Status": "Inactive" if question.is_archived else "Active",
            "Question ID": question.display_id,
            "Type": question.question_type,
            "Refs": question.subsection_refs,
            "Quality Rank": question.quality_rank,
            "Quality Score": question.quality_score,
            "Correct": question.correct_answers,
            "Archive Reason": question.archive_reason,
        }
        for question in filtered_questions
    ]
    st.dataframe(browser_rows, use_container_width=True, hide_index=True)

    if not filtered_questions:
        st.info("No questions match the current filters.")
        return

    filtered_ids = [question.display_id for question in filtered_questions]
    selected_id = st.selectbox(
        "Selected Question",
        options=filtered_ids,
        key="browser_selected_question",
    )
    selected_question = next(question for question in filtered_questions if question.display_id == selected_id)

    st.markdown(f"**Selected:** `{selected_question.display_id}`")
    st.caption(
        f"Type: `{selected_question.question_type}` | Refs: `{selected_question.subsection_refs}` | "
        f"Status: `{'Inactive' if selected_question.is_archived else 'Active'}`"
    )
    st.markdown(selected_question.stem_text)

    action_col_1, action_col_2, action_col_3 = st.columns([1.4, 1.4, 1.8])
    with action_col_1:
        if st.button("Open In Practice", key=f"browser_open::{selected_id}", use_container_width=True):
            st.session_state["view"] = "practice"
            st.session_state["current_id"] = selected_question.display_id
            st.session_state["checked"] = False
            st.rerun()
    with action_col_2:
        archive_label = "Mark Active" if selected_question.is_archived else "Mark Inactive"
        if st.button(archive_label, key=f"browser_toggle_archive::{selected_id}", use_container_width=True):
            set_question_archived(
                selected_question.display_id,
                archived=not selected_question.is_archived,
                reason="Toggled from Question Browser.",
            )
            _refresh_question_cache()
            if selected_question.display_id == st.session_state.get("current_id") and not selected_question.is_archived:
                st.session_state["current_id"] = ""
            st.rerun()
    with action_col_3:
        if st.button("Keep Only This Active", key=f"browser_keep_only::{selected_id}", use_container_width=True):
            archive_all_questions_except(
                selected_question.display_id,
                reason=f"Focused review set anchored on {selected_question.display_id}.",
            )
            _refresh_question_cache()
            st.session_state["current_id"] = selected_question.display_id
            st.session_state["checked"] = False
            st.rerun()


def _render_practice_sidebar(questions: List[Question]) -> None:
    st.sidebar.subheader("Search")
    search_query = st.sidebar.text_input(
        "Find by question text, notes, or glossary",
        value=st.session_state["search_query"],
        key="search_query_input",
    )
    st.session_state["search_query"] = search_query

    matched = _search_questions(questions, search_query)
    st.sidebar.caption(f"Matches: {len(matched)}")
    if search_query.strip() and matched:
        selected_match_id = st.sidebar.selectbox(
            "Jump to result",
            options=[q.display_id for q in matched],
            key="search_jump",
        )
        if st.sidebar.button("Go To Match"):
            st.session_state["current_id"] = selected_match_id
            st.session_state["checked"] = False
            st.rerun()

    st.sidebar.subheader("Session Stats")
    st.sidebar.metric("Answered", st.session_state["answered"])
    st.sidebar.metric("Correct", st.session_state["correct"])
    st.sidebar.metric("Streak", st.session_state["streak"])


def _render_textbook_sidebar(chapters: List[TextbookChapter]) -> None:
    if not chapters:
        st.sidebar.caption("No textbook chapters found yet.")
        return

    refs = [chapter.ref for chapter in chapters]
    current_ref = st.session_state.get("textbook_ref", refs[0])
    if current_ref not in refs:
        current_ref = refs[0]

    labels = {chapter.ref: f"{chapter.ref} - {chapter.title}" for chapter in chapters}
    selected_ref = st.sidebar.selectbox(
        "Textbook Chapter",
        options=refs,
        index=refs.index(current_ref),
        key="textbook_sidebar_ref",
        format_func=lambda ref: labels.get(ref, ref),
    )
    if selected_ref != current_ref:
        st.session_state["textbook_ref"] = selected_ref
        st.query_params["chapter"] = selected_ref
        st.rerun()


def _render_textbook_page(chapters: List[TextbookChapter], chapter_lookup: Dict[str, TextbookChapter]) -> None:
    if not chapters:
        st.title("Textbook")
        st.warning("`data/textbook/textbook.md` was not found.")
        return

    refs = [chapter.ref for chapter in chapters]
    current_ref = st.session_state.get("textbook_ref", refs[0])
    if current_ref not in refs:
        current_ref = refs[0]
    st.query_params["chapter"] = current_ref

    chapter = chapter_lookup[current_ref]
    idx = refs.index(current_ref)

    top1, top2, top3 = st.columns(3)
    with top1:
        if st.button("Back To Practice"):
            st.session_state["view"] = "practice"
            st.rerun()
    with top2:
        if st.button("Previous", disabled=idx == 0):
            st.session_state["textbook_ref"] = refs[idx - 1]
            st.rerun()
    with top3:
        if st.button("Next", disabled=idx >= len(refs) - 1):
            st.session_state["textbook_ref"] = refs[idx + 1]
            st.rerun()

    st.title("Azure AI/ML Textbook")
    st.caption(f"Chapter {chapter.ref}")
    st.subheader(chapter.title)

    callback_targets = []
    for node in chapter.nodes:
        if node.type == "callback":
            target = node.meta.get("target", "")
            if target and target in chapter_lookup and target not in callback_targets:
                callback_targets.append(target)

    if callback_targets:
        st.markdown("**You'll Need This From Nearby Chapters**")
        cols = st.columns(min(4, len(callback_targets)))
        for i, target in enumerate(callback_targets):
            with cols[i % len(cols)]:
                if st.button(f"Open {target}", key=f"callback-jump::{chapter.ref}::{target}"):
                    st.session_state["textbook_ref"] = target
                    st.query_params["chapter"] = target
                    st.rerun()

    for node in chapter.nodes:
        _render_textbook_node(node, mode="full", chapter_lookup=chapter_lookup)


def _render_practice_page(questions: List[Question], chapter_lookup: Dict[str, TextbookChapter]) -> None:
    current = next((q for q in questions if q.display_id == st.session_state.get("current_id")), None)
    if current is None:
        current = random.choice(questions)
        st.session_state["current_id"] = current.display_id

    reopen_key = f"feedback_dialog_reopen::{current.display_id}"
    if st.session_state.get(reopen_key, False):
        st.session_state[reopen_key] = False
        _render_feedback_dialog(current)

    main_col, context_col = st.columns([1, 1], gap="large")
    with main_col:
        feedback_count = get_feedback_count(current.display_id)
        header_col, action_col = st.columns([6, 1.7], vertical_alignment="center")
        with header_col:
            st.subheader("Question")
        with action_col:
            export_col, report_col = st.columns(2, gap="small")
            with export_col:
                if st.button(
                    "⧉",
                    key=f"open-export::{current.display_id}",
                    help="Export current question as JSON",
                    type="tertiary",
                    use_container_width=True,
                ):
                    _render_export_question_dialog(current)
            with report_col:
                report_help = f"Report issue ({feedback_count})" if feedback_count > 0 else "Report issue"
                if st.button(
                    "?",
                    key=f"open-feedback::{current.display_id}",
                    help=report_help,
                    type="tertiary",
                    use_container_width=True,
                ):
                    st.session_state[f"feedback_prefill_category::{current.display_id}"] = ""
                    st.session_state[f"feedback_prefill_term::{current.display_id}"] = ""
                    _render_feedback_dialog(current)

        meta_col_1, meta_col_2 = st.columns(2, gap="small")
        with meta_col_1:
            st.caption(f"Question ID: `{current.display_id}`")
        with meta_col_2:
            st.caption(f"Subsection Refs: `{current.subsection_refs}`")

        feedback_notice = st.session_state.get(f"feedback_notice::{current.display_id}")
        if feedback_notice:
            notice_category = feedback_notice.get("category_display", "Feedback")
            notice_id = str(feedback_notice.get("feedback_id", ""))[:8]
            notice_suffix = f" (ref {notice_id})" if notice_id else ""
            st.success(f"Feedback sent: {notice_category}{notice_suffix}. Saved to the question bank.")

        st.markdown(current.stem_text)
        if current.selection_instruction:
            st.info(current.selection_instruction)

        user_answer = _render_answer_controls(current)
        reason_state_key = f"show_reason::{current.display_id}"
        show_answer_details = bool(st.session_state.get(reason_state_key, False))

        check_col, reason_col, spacer_col, next_col = st.columns([1.3, 1.8, 2.1, 1.3], gap="small")
        with check_col:
            check_clicked = st.button(
                "Check Answer",
                type="primary",
                key=f"check_answer::{current.display_id}",
                use_container_width=True,
            )
        with reason_col:
            reason_button_label = "Hide Answer Details" if show_answer_details else "Show Answer Details"
            reason_toggle_clicked = st.button(
                reason_button_label,
                type="secondary",
                key=f"toggle_reason::{current.display_id}",
                use_container_width=True,
            )
        with spacer_col:
            st.empty()
        with next_col:
            next_clicked = st.button(
                "Next Random",
                type="secondary",
                key=f"next_random::{current.display_id}",
                use_container_width=True,
            )

        if reason_toggle_clicked:
            st.session_state[reason_state_key] = not show_answer_details
            st.rerun()

    with context_col:
        concept_container = st.container(height=760, border=True)
        with concept_container:
            selected_feedback_term = _render_study_context(current)
        if selected_feedback_term:
            st.session_state[f"feedback_prefill_category::{current.display_id}"] = INCORRECT_UNCLEAR_CATEGORY_KEY
            st.session_state[f"feedback_prefill_term::{current.display_id}"] = selected_feedback_term
            _render_feedback_dialog(current)

    result_key = f"result::{current.display_id}"
    if check_clicked:
        result = grade_answer(current, user_answer)
        st.session_state[result_key] = result
        st.session_state["checked"] = True
        _increment_stats(current, result.is_correct)

    if st.session_state.get("checked") and result_key in st.session_state:
        result = st.session_state[result_key]
        if result.is_correct:
            st.success("Correct")
        else:
            st.error(f"Incorrect. Expected: {result.expected}")

    if show_answer_details:
        with main_col:
            with st.container(border=True):
                st.markdown("#### Answer Details")
                sections = _format_rationale_sections(current.rationale_text)
                if sections:
                    for label, detail in sections:
                        st.markdown(f"**{label}:**")
                        st.markdown(detail)
                else:
                    st.caption("No answer details available for this question yet.")

                if current.rationale_links:
                    st.markdown("**Source Links**")
                    for link in current.rationale_links:
                        st.markdown(f"- [{link}]({link})")

    if next_clicked:
        candidates = [q for q in questions if q.display_id != current.display_id]
        st.session_state["current_id"] = random.choice(candidates).display_id if candidates else current.display_id
        st.session_state["checked"] = False
        if f"feedback_notice::{current.display_id}" in st.session_state:
            del st.session_state[f"feedback_notice::{current.display_id}"]
        st.rerun()


def main() -> None:
    question_signature = _question_data_signature()
    questions = get_questions(question_signature, include_archived=False)
    all_questions = get_questions(question_signature, include_archived=True)
    chapters = get_textbook_chapters(_textbook_data_signature())
    chapter_lookup = {chapter.ref: chapter for chapter in chapters}
    chapter_refs = sorted(chapter_lookup.keys(), key=_ref_sort_key)

    _ensure_state(chapter_refs)

    st.sidebar.markdown("### Azure AI/ML Study")
    st.sidebar.radio(
        "View",
        options=["practice", "browser", "textbook"],
        key="view",
        format_func=lambda mode: {
            "practice": "Practice",
            "browser": "Question Browser",
            "textbook": "Textbook",
        }.get(mode, mode.title()),
    )

    if not st.session_state["started"]:
        st.title("Azure AI/ML Practice + Textbook")
        st.write("Study with random questions and linked textbook chapters in one app.")
        if st.button("Start Study Session", type="primary"):
            st.session_state["started"] = True
            if questions:
                st.session_state["current_id"] = random.choice(questions).display_id
            st.rerun()
        return

    if st.session_state["view"] == "browser":
        _render_question_browser_page(all_questions)
    elif st.session_state["view"] == "textbook":
        _render_textbook_sidebar(chapters)
        _render_textbook_page(chapters, chapter_lookup)
    else:
        if not questions:
            st.title("Practice")
            st.warning("No active questions are available right now. Use Question Browser to reactivate one or more items.")
            if st.button("Open Question Browser", type="primary"):
                st.session_state["view"] = "browser"
                st.rerun()
            return
        _render_practice_sidebar(questions)
        _render_practice_page(questions, chapter_lookup)


if __name__ == "__main__":
    main()
