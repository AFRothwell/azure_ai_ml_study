from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List, Tuple


@dataclass
class RevisionSection:
    ref: str
    title: str
    content: str


@dataclass
class GlossaryTerm:
    term: str
    definition: str
    why_it_matters: str


@dataclass
class Question:
    bank_question_id: str
    batch_id: str
    question_id: str
    question_type: str
    selection_instruction: str
    correct_answers: str
    correct_count: int
    subsection_refs: str
    subsection_titles: str
    stem_text: str
    rationale_text: str
    source_question_file: str
    source_key_file: str
    option_map: Dict[str, str] = field(default_factory=dict)
    matching_items: List[Tuple[str, str]] = field(default_factory=list)
    matching_targets: List[Tuple[str, str]] = field(default_factory=list)
    hotspot_placeholders: Dict[str, List[Tuple[str, str]]] = field(default_factory=dict)
    revision_sections: List[RevisionSection] = field(default_factory=list)
    glossary_terms: List[GlossaryTerm] = field(default_factory=list)

    @property
    def display_id(self) -> str:
        return self.bank_question_id or f"{self.batch_id}::{self.question_id}"
