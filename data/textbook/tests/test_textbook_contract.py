from __future__ import annotations

import sys
import unittest
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT / "textbook" / "scripts"))

from lint_textbook import lint_chapters, parse_textbook  # noqa: E402


class TextbookContractTests(unittest.TestCase):
    def test_parser_handles_unknown_directive_without_crashing(self) -> None:
        text = """
## 9.9.9 Test Chapter
:::mystery id="x"
Unknown block body.
:::end
"""
        chapters, errors = parse_textbook(text)
        self.assertEqual(errors, [])
        self.assertEqual(len(chapters), 1)
        self.assertEqual(chapters[0].nodes[0].directive, "mystery")

    def test_callback_target_lint_detects_missing_target(self) -> None:
        text = """
## 1.1.1 A
:::overview
hello
:::end
:::goals
- one
:::end
:::definition term="foo"
bar
:::end
:::mental-model
baz
:::end
:::example
qux
:::end
:::decision-rule
rule
:::end
:::callback target="1.1.2" kind="foreshadow"
jump
:::end
:::bridge
next
:::end
"""
        chapters, _ = parse_textbook(text)
        issues = lint_chapters(chapters, glossary_terms={"foo"})
        self.assertTrue(any("callback target '1.1.2' does not exist" in issue for issue in issues))

    def test_chapter_completion_lint(self) -> None:
        text = """
## 1.1.1 A
:::overview
hello
:::end
"""
        chapters, _ = parse_textbook(text)
        issues = lint_chapters(chapters, glossary_terms=set())
        self.assertTrue(any("missing required directive" in issue for issue in issues))


if __name__ == "__main__":
    unittest.main()
