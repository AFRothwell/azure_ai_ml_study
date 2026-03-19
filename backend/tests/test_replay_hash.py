from __future__ import annotations

import unittest

from backend.scripts.pipeline import replay_hash


class ReplayHashTests(unittest.TestCase):
    def test_excluded_metadata_changes_do_not_change_hash(self) -> None:
        include_fields = [
            "bank_question_id",
            "stem_text",
            "selection_instruction",
            "question_type",
            "correct_answers",
            "subsection_refs",
            "primary_subsection_ref",
            "main_options_json",
            "rationale_correct_answer",
            "rationale_why_correct",
            "rationale_why_others_wrong",
            "rationale_concept_anchor",
        ]
        base = {
            "bank_question_id": "BQ-1",
            "stem_text": "  You need reproducible deployment.  ",
            "selection_instruction": "Select one answer.",
            "question_type": "SingleSelect",
            "correct_answers": "B",
            "subsection_refs": "1.2.3",
            "primary_subsection_ref": "1.2.3",
            "main_options_json": '{"B":"Track in registry","A":"Use random image tags"}',
            "rationale_text": (
                "Correct Answer: B\n"
                "Why Correct: Registry lineage enables reproducible promotion.\n"
                "Why Others Are Wrong: Random tags break traceability.\n"
                "Concept Anchor: Reproducibility and lineage."
            ),
            "quality_rank": "1",
            "generated_utc": "2026-03-17T10:00:00Z",
        }
        changed_excluded = dict(base)
        changed_excluded["quality_rank"] = "999"
        changed_excluded["generated_utc"] = "2099-01-01T00:00:00Z"

        left_hash, left_projection = replay_hash.row_hash(base, include_fields=include_fields)
        right_hash, right_projection = replay_hash.row_hash(changed_excluded, include_fields=include_fields)

        self.assertEqual(left_hash, right_hash)
        self.assertEqual(left_projection, right_projection)

    def test_json_and_text_are_canonicalized(self) -> None:
        include_fields = ["bank_question_id", "main_options_json", "rationale_why_correct"]
        row_a = {
            "bank_question_id": "BQ-2",
            "main_options_json": '{ "A": "x", "B": "y" }',
            "rationale_text": "Why Correct:  Because  of   strict   version pinning.",
        }
        row_b = {
            "bank_question_id": "BQ-2",
            "main_options_json": '{"B":"y","A":"x"}',
            "rationale_text": "Why Correct: Because of strict version pinning.",
        }

        hash_a, _ = replay_hash.row_hash(row_a, include_fields=include_fields)
        hash_b, _ = replay_hash.row_hash(row_b, include_fields=include_fields)
        self.assertEqual(hash_a, hash_b)


if __name__ == "__main__":
    unittest.main()

