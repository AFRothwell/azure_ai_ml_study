# Hardening Examples (Authoring Aid)

Purpose: show how to transform shallow items into hard-first items without ambiguity.

## General rules

- Keep every item syllabus-anchored.
- Increase hardness through multi-constraint reasoning, not trick wording.
- Keep distractors same-family and plausibly confusable.
- Do not use “All of the above” or “None of the above”.
- Favor realistic Azure ML context (workspace, pipeline, endpoint, MLflow, compute, data paths).

## SingleSelect

### Weak pattern
- Stem asks for one fact with minimal context.
- One option is obviously broad/correct while others are unrelated.

### Hardened pattern
- Stem includes 2-4 constraints (for example: governance, latency, cost, and reproducibility).
- Options are all plausible and from the same decision family.
- Correct option is the one that satisfies all constraints, while distractors violate one specific constraint each.

## MultiSelect

### Weak pattern
- “Select two” but only two options are remotely plausible.
- Distractors are generic and easy to reject.

### Hardened pattern
- Require selecting exactly N options where each chosen option covers a distinct requirement.
- Ensure non-selected options are plausible but fail one subtle condition.
- Avoid overlaps where one option trivially implies all others.

## DragDropReorder

### Weak pattern
- Steps are obvious and loosely phrased.

### Hardened pattern
- Include prerequisite dependencies and ordering constraints.
- Use concrete Azure ML workflow actions that can be confused if sequencing is not understood.
- Ensure only one valid order under stated constraints.

## DragDropMatching

### Weak pattern
- Terms and definitions are from different specificity levels.

### Hardened pattern
- Keep all terms in one semantic family.
- Use near-neighbor distractors (similar capabilities with different limits/scope).
- Require understanding of operational tradeoffs, not memorized labels.

## HotspotCodeCompletion

### Weak pattern
- Single missing token with obvious syntax cue.

### Hardened pattern
- Missing fragment requires both API and intent understanding.
- Surrounding code includes realistic context (workspace objects, job config, endpoint settings).
- Candidate inserts are syntactically valid; only one is semantically correct.

## YesNo

### Weak pattern
- Absolute claims (“always/never”) that are trivial to reject.

### Hardened pattern
- Use concise scenario with one conditional caveat.
- Yes/No depends on policy/behavior under explicit constraints.
- Keep wording precise; avoid hidden assumptions.

## Rewrite checklist (quick)

- Stem has at least 2 independent constraints.
- Distractors are same-family and plausibly confusable.
- No banned throwaway options.
- The correct choice is not identifiable by length or tone.
- Item can be explained with a short, deterministic rationale tied to constraints.
