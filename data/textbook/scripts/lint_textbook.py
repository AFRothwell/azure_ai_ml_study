from __future__ import annotations

import re
import shlex
from dataclasses import dataclass
from pathlib import Path


VALID_DIRECTIVES = {
    "overview",
    "goals",
    "definition",
    "mental-model",
    "example",
    "exam-tip",
    "decision-rule",
    "warning",
    "bridge",
    "callback",
    "visual",
    "quick-check",
}

REQUIRED_META = {
    "definition": {"term"},
    "callback": {"target", "kind"},
    "visual": {"kind", "path", "alt"},
}

REQUIRED_CHAPTER_TYPES = {"overview", "goals", "mental-model", "example", "bridge"}

CHAPTER_RE = re.compile(r"^##\s+((?:\d+\.){2}\d+)\s+(.+)$")
DIRECTIVE_RE = re.compile(r"^:::\s*([A-Za-z0-9_-]+)(.*)$")


@dataclass
class Node:
    ref: str
    directive: str
    meta: dict[str, str]
    body: str
    line_no: int


@dataclass
class Chapter:
    ref: str
    title: str
    nodes: list[Node]
    line_no: int


def _project_root() -> Path:
    return Path(__file__).resolve().parents[2]


def _textbook_path() -> Path:
    return _project_root() / "textbook" / "textbook.md"


def _glossary_path() -> Path:
    return _project_root() / "glossary" / "glossary.md"


def _parse_meta(raw: str) -> dict[str, str]:
    cleaned = raw.strip()
    if not cleaned:
        return {}
    try:
        tokens = shlex.split(cleaned, posix=True)
    except ValueError:
        tokens = cleaned.split()

    meta: dict[str, str] = {}
    for token in tokens:
        if "=" not in token:
            continue
        key, value = token.split("=", 1)
        key = key.strip().lower()
        value = value.strip().strip('"').strip("'")
        if key:
            meta[key] = value
    return meta


def parse_textbook(text: str) -> tuple[list[Chapter], list[str]]:
    lines = text.splitlines()
    chapters: list[Chapter] = []
    errors: list[str] = []
    current_ref = ""
    current_title = ""
    current_nodes: list[Node] = []
    current_line = 1

    def flush_chapter() -> None:
        if current_ref:
            chapters.append(Chapter(ref=current_ref, title=current_title, nodes=list(current_nodes), line_no=current_line))
            current_nodes.clear()

    idx = 0
    while idx < len(lines):
        line = lines[idx]
        chapter_match = CHAPTER_RE.match(line)
        if chapter_match:
            flush_chapter()
            current_ref = chapter_match.group(1).strip()
            current_title = chapter_match.group(2).strip()
            current_line = idx + 1
            idx += 1
            continue

        if not current_ref:
            idx += 1
            continue

        directive_match = DIRECTIVE_RE.match(line.strip())
        if not directive_match:
            idx += 1
            continue

        directive = directive_match.group(1).strip().lower()
        if directive == "end":
            idx += 1
            continue

        meta = _parse_meta(directive_match.group(2))
        body_lines: list[str] = []
        start_line = idx + 1
        idx += 1
        while idx < len(lines) and not lines[idx].strip().startswith(":::end"):
            body_lines.append(lines[idx])
            idx += 1
        body = "\n".join(body_lines).strip()
        current_nodes.append(Node(ref=current_ref, directive=directive, meta=meta, body=body, line_no=start_line))
        if idx < len(lines) and lines[idx].strip().startswith(":::end"):
            idx += 1

    flush_chapter()
    return chapters, errors


def _load_glossary_terms(path: Path) -> set[str]:
    if not path.exists():
        return set()

    terms: set[str] = set()
    in_terms = False
    for line in path.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if stripped == "## Terms":
            in_terms = True
            continue
        if in_terms and stripped.startswith("## ") and stripped != "## Terms":
            break
        if not in_terms:
            continue
        if not stripped.startswith("|") or stripped.startswith("| Term |") or stripped.startswith("|---"):
            continue
        cells = [cell.strip() for cell in stripped.strip("|").split("|")]
        if not cells:
            continue
        terms.add(cells[0].lower())
    return terms


def lint_chapters(chapters: list[Chapter], glossary_terms: set[str]) -> list[str]:
    problems: list[str] = []
    refs = {chapter.ref for chapter in chapters}

    for chapter in chapters:
        types = [node.directive for node in chapter.nodes]
        type_set = set(types)

        missing = REQUIRED_CHAPTER_TYPES - type_set
        if missing:
            problems.append(f"{chapter.ref}: missing required directive(s): {', '.join(sorted(missing))}")

        if "definition" not in type_set:
            problems.append(f"{chapter.ref}: missing at least one definition directive")
        if "exam-tip" not in type_set and "decision-rule" not in type_set:
            problems.append(f"{chapter.ref}: missing exam-tip or decision-rule directive")

        for node in chapter.nodes:
            if node.directive not in VALID_DIRECTIVES:
                problems.append(
                    f"{chapter.ref} line {node.line_no}: unknown directive '{node.directive}'"
                )

            required_meta = REQUIRED_META.get(node.directive, set())
            missing_meta = [key for key in sorted(required_meta) if not node.meta.get(key, "").strip()]
            if missing_meta:
                problems.append(
                    f"{chapter.ref} line {node.line_no}: '{node.directive}' missing meta {missing_meta}"
                )

            if node.directive == "callback":
                target = node.meta.get("target", "").strip()
                kind = node.meta.get("kind", "").strip()
                if target and target not in refs:
                    problems.append(
                        f"{chapter.ref} line {node.line_no}: callback target '{target}' does not exist"
                    )
                if kind and kind not in {"recall", "foreshadow"}:
                    problems.append(
                        f"{chapter.ref} line {node.line_no}: callback kind must be recall|foreshadow"
                    )

            if node.directive == "visual":
                kind = node.meta.get("kind", "").strip()
                if kind and kind not in {"diagram", "chart", "image"}:
                    problems.append(
                        f"{chapter.ref} line {node.line_no}: visual kind must be diagram|chart|image"
                    )

            if node.directive == "definition":
                term = node.meta.get("term", "").strip().lower()
                if term and term not in glossary_terms:
                    problems.append(
                        f"{chapter.ref} line {node.line_no}: definition term '{term}' missing from glossary"
                    )

    return problems


def main() -> int:
    textbook_path = _textbook_path()
    glossary_path = _glossary_path()

    if not textbook_path.exists():
        print(f"Missing textbook file: {textbook_path}")
        return 1

    chapters, parse_errors = parse_textbook(textbook_path.read_text(encoding="utf-8"))
    glossary_terms = _load_glossary_terms(glossary_path)
    problems = list(parse_errors)
    problems.extend(lint_chapters(chapters, glossary_terms))

    if problems:
        print("Textbook lint failed:")
        for item in problems:
            print(f"- {item}")
        return 1

    print(f"Textbook lint passed. Chapters: {len(chapters)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
