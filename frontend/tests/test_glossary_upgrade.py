from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from data_loader import _parse_glossary_term_cards, _parse_glossary_terms_legacy_table
from glossary_utils import linkify_concept_text, term_anchor_id


class GlossaryParserTests(unittest.TestCase):
    def test_parse_card_format(self) -> None:
        section = """
### Feature store
**Definition:** Managed feature definitions.
**Why it matters:** Keeps train/serve logic aligned.
**Exam trap:** Confusing it with one-off feature engineering.
**Decision rule:** Choose this when reuse and consistency are required.
**Where it appears:** 2.2.4, 3.3.2
"""
        parsed = _parse_glossary_term_cards(section)
        self.assertEqual(len(parsed), 1)
        term, refs = parsed[0]
        self.assertEqual(term.term, "Feature store")
        self.assertIn("Managed feature definitions.", term.definition)
        self.assertIn("keeps train/serve logic aligned.", term.definition.lower())
        self.assertEqual(refs, ["2.2.4", "3.3.2"])

    def test_parse_simple_term_block(self) -> None:
        section = """
### Artifact
Versioned output produced by a run, such as a model file, metrics package, or logs bundle.
Artifacts are stored so you can reproduce, compare, and deploy with traceability.
"""
        parsed = _parse_glossary_term_cards(section, refs_by_term={"artifact": ["3.1.4"]})
        self.assertEqual(len(parsed), 1)
        term, refs = parsed[0]
        self.assertEqual(term.term, "Artifact")
        self.assertIn("Versioned output produced by a run", term.definition)
        self.assertIn("reproduce, compare, and deploy with traceability", term.definition)
        self.assertEqual(refs, ["3.1.4"])

    def test_parse_shorthand_longhand_markdown_block(self) -> None:
        section = """
### Lineage
## Shorthand
Record of origin and transformation history for a data or model artifact.

## Longhand
Lineage links upstream inputs to downstream outputs across the pipeline lifecycle.

```id="lineage-example"
raw_data -> feature_table -> model -> predictions
```
"""
        parsed = _parse_glossary_term_cards(section)
        self.assertEqual(len(parsed), 1)
        term, refs = parsed[0]
        self.assertEqual(term.term, "Lineage")
        self.assertIn("## Shorthand", term.definition)
        self.assertIn("## Longhand", term.definition)
        self.assertIn("```id=\"lineage-example\"", term.definition)
        self.assertEqual(refs, [])

    def test_parse_legacy_table_format(self) -> None:
        section = """
| Term | Plain-English definition | Why it matters in questions | Where it appears |
|---|---|---|---|
| Dataset split | Split train/validation/test. | Avoids leakage. | 1.1.1, 2.2.6 |
"""
        parsed = _parse_glossary_terms_legacy_table(section)
        self.assertEqual(len(parsed), 1)
        term, refs = parsed[0]
        self.assertEqual(term.term, "Dataset split")
        self.assertEqual(term.definition, "Split train/validation/test.")
        self.assertEqual(refs, ["1.1.1", "2.2.6"])


class GlossaryLinkingTests(unittest.TestCase):
    def test_linkify_uses_exact_matches_and_excludes_self(self) -> None:
        text = "Feature store improves train/serve consistency and feature engineering reuse."
        html = linkify_concept_text(
            text=text,
            current_term="Feature store",
            known_terms=["Feature store", "Feature engineering", "Train/serve consistency"],
        )
        self.assertNotIn(f'#{term_anchor_id("Feature store")}', html)
        self.assertIn(f'#{term_anchor_id("Feature engineering")}', html)
        self.assertIn(f'#{term_anchor_id("Train/serve consistency")}', html)

    def test_linkify_does_not_link_partial_words(self) -> None:
        text = "XML payloads are not the same as ML workflows."
        html = linkify_concept_text(text=text, current_term="", known_terms=["ML"])
        self.assertIn(f'#{term_anchor_id("ML")}', html)
        self.assertNotIn('href="#concept-xml"', html)


if __name__ == "__main__":
    unittest.main()
