# JSON Patch Spec for Android Content Edits

Schema ID: `content_patch_v1`

## 1) Envelope

```json
{
  "schema_version": "content_patch_v1",
  "patch_id": "patch_20260314_001",
  "author": "andrew",
  "created_utc": "2026-03-14T10:30:00Z",
  "changes": []
}
```

Required:
- `schema_version`
- `patch_id`
- `changes` (array, length >= 1)

## 2) Question Change

Supported operations:
- `replace_answer_details`
- `replace_stem`
- `set_active`

Example:

```json
{
  "entity": "question",
  "operation": "replace_answer_details",
  "id": "batch_20260223_06::Q13",
  "payload": {
    "rationale_text": "Correct Answer: A, B, C\n\nWhy Correct: ...\n\nWhy Others Are Wrong: ...\n\nConcept Anchor: ..."
  }
}
```

`rationale_text` validation:
- Must include all markers:
  - `Correct Answer:`
  - `Why Correct:`
  - `Why Others Are Wrong:`
  - `Concept Anchor:`
- `Why Correct` min target: >= 120 words
- `Why Others Are Wrong` min target: >= 100 words
- `Concept Anchor` min target: >= 40 words

## 3) Glossary Change

Supported operations:
- `upsert_term`
- `set_active` (future extension if term-level status is needed)

Example:

```json
{
  "entity": "glossary_term",
  "operation": "upsert_term",
  "id": "Dependency pinning",
  "payload": {
    "definition": "## Shorthand\n...\n\n## Longhand\n...",
    "refs": ["3.1.3"]
  }
}
```

Glossary validation:
- Term exists or can be created.
- Definition includes `Shorthand` and `Longhand` sections.
- `refs` must match `x.x.x` format.

## 4) Activation Control Change

Example for focus mode:

```json
{
  "entity": "question_set",
  "operation": "keep_only_active",
  "id": "batch_20260223_06::Q13",
  "payload": {
    "reason": "Focused review on Q13"
  }
}
```

Behavior:
- Mark target question active.
- Mark all other questions inactive.
- Keep all rows in storage.

## 5) Error Model

Validation result shape:

```json
{
  "patch_id": "patch_20260314_001",
  "ok": false,
  "errors": [
    {
      "code": "MISSING_RATIONALE_SECTION",
      "entity": "question",
      "id": "batch_20260223_06::Q13",
      "message": "Why Others Are Wrong section is missing."
    }
  ]
}
```

Apply policy:
- If any `errors` exist, patch is rejected.
- No partial writes for that patch envelope.
