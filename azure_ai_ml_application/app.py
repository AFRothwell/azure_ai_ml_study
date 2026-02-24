from __future__ import annotations

import random
import re
from typing import Dict, List

import streamlit as st

from data_loader import load_questions
from grader import grade_answer
from models import Question


st.set_page_config(page_title="Azure AI/ML Practice", layout="wide")


@st.cache_data
def get_questions() -> List[Question]:
    return load_questions()


def _ensure_state() -> None:
    st.session_state.setdefault("started", False)
    st.session_state.setdefault("current_id", "")
    st.session_state.setdefault("answered", 0)
    st.session_state.setdefault("correct", 0)
    st.session_state.setdefault("streak", 0)
    st.session_state.setdefault("checked", False)
    st.session_state.setdefault("attempted_ids", set())
    st.session_state.setdefault("search_query", "")


def _pick_random_question(questions: List[Question]) -> Question:
    current_id = st.session_state.get("current_id", "")
    if not questions:
        raise ValueError("No questions loaded")

    candidates = [q for q in questions if q.display_id != current_id]
    chosen = random.choice(candidates) if candidates else random.choice(questions)
    st.session_state["current_id"] = chosen.display_id
    st.session_state["checked"] = False
    return chosen


def _question_search_blob(question: Question) -> str:
    notes_text = " ".join(section.content for section in question.revision_sections)
    glossary_text = " ".join(
        f"{term.term} {term.definition} {term.why_it_matters}" for term in question.glossary_terms
    )
    options_text = " ".join(f"{key} {value}" for key, value in question.option_map.items())
    return " ".join(
        [
            question.display_id,
            question.subsection_refs,
            question.subsection_titles,
            question.stem_text,
            options_text,
            notes_text,
            glossary_text,
        ]
    ).lower()


def _search_questions(questions: List[Question], query: str) -> List[Question]:
    tokens = [token.strip().lower() for token in query.split() if token.strip()]
    if not tokens:
        return questions

    matched: List[Question] = []
    for question in questions:
        blob = _question_search_blob(question)
        if all(token in blob for token in tokens):
            matched.append(question)
    return matched


def _pick_random_within_pool(all_questions: List[Question], pool_ids: set[str]) -> Question:
    pool = [q for q in all_questions if q.display_id in pool_ids]
    if not pool:
        return _pick_random_question(all_questions)

    current_id = st.session_state.get("current_id", "")
    candidates = [q for q in pool if q.display_id != current_id]
    chosen = random.choice(candidates) if candidates else random.choice(pool)
    st.session_state["current_id"] = chosen.display_id
    st.session_state["checked"] = False
    return chosen


def _current_question(questions: List[Question]) -> Question:
    current_id = st.session_state.get("current_id")
    if not current_id:
        return _pick_random_question(questions)

    for question in questions:
        if question.display_id == current_id:
            return question

    return _pick_random_question(questions)


def _option_label(letter: str, option_map: Dict[str, str]) -> str:
    text = option_map.get(letter, "")
    return f"{letter}. {text}" if text else letter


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
        options = ["Yes", "No"]
        return st.radio("Select one answer", options=options, key=answer_key, index=None)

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
        st.caption("Select the order for each position.")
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
        if not question.matching_items or not question.matching_targets:
            st.warning("Matching options are missing for this item.")
            return {}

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
        placeholder_options = question.hotspot_placeholders
        if not placeholder_options:
            st.warning("Placeholder options are missing for this hotspot item.")
            return {}

        result: Dict[str, str] = {}
        for placeholder, options in placeholder_options.items():
            option_map = {letter: text for letter, text in options}
            selected = st.selectbox(
                f"{placeholder}",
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


def _format_revision_content(content: str) -> str:
    formatted_lines: List[str] = []
    for line in content.splitlines():
        stripped = line.strip()
        if stripped.startswith("### "):
            heading = stripped.removeprefix("### ").strip()
            formatted_lines.append(f"### **{heading}**")
            continue

        bullet_match = re.match(r"^\s*-\s+([^:]{2,80}):\s+(.+)$", line)
        if bullet_match:
            lead = bullet_match.group(1).strip()
            tail = bullet_match.group(2).strip()
            formatted_lines.append(f"- **{lead}**: {tail}")
            continue

        formatted_lines.append(line)

    return "\n".join(formatted_lines)


def _render_study_context(question: Question) -> None:
    st.markdown("### Study Context")

    notes_tab, glossary_tab = st.tabs(["Relevant Notes", "Relevant Glossary"])

    with notes_tab:
        if not question.revision_sections:
            st.caption("No mapped revision notes found for this question.")
        else:
            for section in question.revision_sections:
                with st.expander(f"{section.ref} — {section.title}", expanded=False):
                    st.markdown(_format_revision_content(section.content))

    with glossary_tab:
        if not question.glossary_terms:
            st.caption("No mapped glossary terms found for this question.")
        else:
            glossary_terms_sorted = sorted(question.glossary_terms, key=lambda item: item.term.lower())
            for index, term in enumerate(glossary_terms_sorted):
                st.markdown(f"**{term.term}** — {term.definition}")
                st.caption(f"Why it matters: {term.why_it_matters}")
                if index < len(glossary_terms_sorted) - 1:
                    st.divider()


def main() -> None:
    questions = get_questions()
    _ensure_state()

    if not st.session_state["started"]:
        st.write("Practice random questions locally with deterministic grading.")
        if st.button("Start Practice", type="primary"):
            st.session_state["started"] = True
            _pick_random_question(questions)
            st.rerun()
        return

    current = _current_question(questions)

    main_col, context_col = st.columns([2, 1], gap="large", vertical_alignment="top")

    with main_col:
        st.title("Azure AI/ML Random Practice")

    with st.sidebar:
        st.subheader("Search")
        search_query_raw = st.text_input(
            "Find by question text, notes, or glossary",
            value=st.session_state["search_query"],
            key="search_query_input",
            placeholder="e.g. early termination bandit",
        )
        search_query = search_query_raw or ""
        st.session_state["search_query"] = search_query

        matched_questions = _search_questions(questions, search_query)
        st.caption(f"Matches: {len(matched_questions)}")

        if search_query.strip() and matched_questions:
            selected_match_id = st.selectbox(
                "Jump to result",
                options=[q.display_id for q in matched_questions],
                key="search_jump",
                format_func=lambda qid: next(
                    (
                        f"{qid} — {q.subsection_titles}"
                        for q in matched_questions
                        if q.display_id == qid
                    ),
                    qid,
                ),
            )
            if st.button("Go To Match"):
                st.session_state["current_id"] = selected_match_id
                st.session_state["checked"] = False
                st.rerun()

            if st.button("Clear Search"):
                st.session_state["search_query"] = ""
                st.session_state["search_query_input"] = ""
                st.rerun()
        elif search_query.strip() and not matched_questions:
            st.warning("No matches found for current search.")
            if st.button("Clear Search"):
                st.session_state["search_query"] = ""
                st.session_state["search_query_input"] = ""
                st.rerun()

        st.subheader("Session Stats")
        st.metric("Answered", st.session_state["answered"])
        st.metric("Correct", st.session_state["correct"])
        st.metric("Streak", st.session_state["streak"])
        accuracy = (
            (st.session_state["correct"] / st.session_state["answered"]) * 100
            if st.session_state["answered"]
            else 0.0
        )
        st.metric("Accuracy", f"{accuracy:.1f}%")

    with main_col:
        st.caption(f"Question ID: {current.display_id}")
        st.caption(f"Subsection Refs: {current.subsection_refs}")
        st.caption(f"Subsection Title(s): {current.subsection_titles}")

        st.subheader("Question")
        st.markdown(current.stem_text)
        if current.selection_instruction:
            st.info(current.selection_instruction)

        user_answer = _render_answer_controls(current)

        action_col_1, action_col_2, action_col_3 = st.columns(3)

        with action_col_1:
            check_clicked = st.button("Check Answer", type="primary")
        with action_col_2:
            show_reason_clicked = st.button("Show Reason")
        with action_col_3:
            next_clicked = st.button("Next Random")

    with context_col:
        context_scroll = st.container(height=780, border=False)
        with context_scroll:
            _render_study_context(current)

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

    if show_reason_clicked:
        st.session_state[f"show_reason::{current.display_id}"] = True

    if st.session_state.get(f"show_reason::{current.display_id}", False):
        with main_col:
            st.subheader("Reason")
            st.write(current.rationale_text)

    if next_clicked:
        if st.session_state.get("search_query", "").strip():
            matched = _search_questions(questions, st.session_state["search_query"])
            matched_ids = {question.display_id for question in matched}
            _pick_random_within_pool(questions, matched_ids)
        else:
            _pick_random_question(questions)
        st.rerun()


if __name__ == "__main__":
    main()
