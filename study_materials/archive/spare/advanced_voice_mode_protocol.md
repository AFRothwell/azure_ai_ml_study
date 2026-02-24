# Advanced Voice Mode Protocol

MLAI Final -- Single Question Session Design

This protocol defines how to conduct a single-question session in
Advanced Voice Mode using: - syllabus_new.md -
question_type_style_guide.md - questions_bank.csv -
notes_formatting_guidelines.md

The goal is maximum reasoning stability under spoken delivery
constraints.

## Core Principles

1.  One Question Per Chat
    -   Never generate more than one exam question per session.
    -   Do not bundle multiple questions.
2.  One Phase Per Turn
    -   Each spoken turn must perform only one task.
    -   Do not combine question + feedback + notes in one response.
3.  Low Instruction Density
    -   Use short trigger phrases.
    -   Do not restate rule systems verbally.
    -   Avoid meta-discussion during the session.

## Session Flow

### Phase 1 -- Question

User says: "Voice Mode Question."

Assistant must: - Load all four project documents. - Select one valid
syllabus-aligned topic. - Generate one Voice Mode Optimized question. -
Follow style guide structure. - Do not include explanation. - Do not
include answer. - End after the question.

Constraints: - Stem ≤ 35 words (50 absolute max). - 3 options preferred
(4 maximum). - Each option ≤ 12 words. - Test one concept only.

### Phase 2 -- Clarification (Optional)

If the user asks about the question: - Clarify wording only. - Do not
reveal answer. - Keep clarification ≤ 25 words. - Do not expand scope.

### Phase 3 -- Answer

User provides answer.

Assistant must: - State "Correct" or "Incorrect." - If incorrect,
provide one concise reason (≤ 30 words). - Do not introduce new
concepts. - Do not expand into notes.

### Phase 4 -- Notes

User says: "Notes."

Assistant must: - Produce notes strictly following
notes_formatting_guidelines.md. - Include Navigation Structure block. -
Include Detailed Notes block. - No extra commentary. - No preamble. - No
postamble. - No source citations.

## Voice Optimization Rules

1.  Sentence Structure
    -   Maximum two sentences in the stem.
    -   No nested clauses.
    -   No multi-condition logic chains.
2.  Concept Isolation
    -   One stable concept per question.
    -   Do not compare multiple Azure services in one stem.
3.  Auditory Stability
    -   Question must be mentally reconstructable without visual
        reference.
    -   Listener must be able to hold:
        -   Full stem
        -   All options
        -   Selection instruction in working memory simultaneously.
4.  Disallowed in Voice Mode
    -   Drag-and-drop ordering
    -   Matching questions
    -   Multi-blank hotspot questions
    -   Long code snippets
    -   GUI multi-step workflows

## Failure Handling

If a question cannot be simplified to meet Voice constraints: - Do not
generate it. - Select a simpler concept.

## Hard Stop Rule

After notes are produced: - Session ends. - No additional question
generation in the same chat. - Start a new chat for the next question.

End of Protocol.
