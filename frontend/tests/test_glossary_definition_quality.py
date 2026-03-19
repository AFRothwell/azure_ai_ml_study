from __future__ import annotations

import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
GLOSSARY_PATH = ROOT / "data" / "glossary" / "glossary.md"


def _terms_blocks(markdown: str) -> list[tuple[str, str]]:
    terms_start = markdown.find("## Terms")
    if terms_start < 0:
        return []

    tools_start = markdown.find("## Tools & Services", terms_start)
    if tools_start < 0:
        return []

    section = markdown[terms_start:tools_start]
    headers = list(re.finditer(r"^###\s+(.+?)\s*$", section, flags=re.MULTILINE))
    blocks: list[tuple[str, str]] = []
    for idx, match in enumerate(headers):
        term = match.group(1).strip()
        start = match.end()
        end = headers[idx + 1].start() if idx + 1 < len(headers) else len(section)
        definition = section[start:end].strip()
        blocks.append((term, definition))
    return blocks


class GlossaryDefinitionQualityTests(unittest.TestCase):
    def test_terms_are_plain_definition_format(self) -> None:
        markdown = GLOSSARY_PATH.read_text(encoding="utf-8")
        self.assertIn("## Terms", markdown)
        self.assertIn("## Tools & Services", markdown)
        self.assertNotIn("**Definition:**", markdown)
        self.assertNotIn("**Why it matters:**", markdown)
        self.assertNotIn("**Exam trap:**", markdown)
        self.assertNotIn("**Decision rule:**", markdown)
        self.assertNotIn("**Related terms:**", markdown)
        self.assertNotIn("**Where it appears:**", markdown)

    def test_each_term_has_substantive_definition(self) -> None:
        markdown = GLOSSARY_PATH.read_text(encoding="utf-8")
        blocks = _terms_blocks(markdown)
        self.assertGreater(len(blocks), 0)

        for term, definition in blocks:
            self.assertTrue(definition, f"Missing definition for term: {term}")
            word_count = len(re.findall(r"[A-Za-z0-9][A-Za-z0-9/_-]*", definition))
            self.assertGreaterEqual(word_count, 12, f"Definition too short for term: {term}")
            self.assertNotRegex(definition, r"(?i)exam trap")
            self.assertNotRegex(definition, r"(?i)use this concept when")


if __name__ == "__main__":
    unittest.main()
