# Exam Question Types – Style and Formatting Guide

This guide provides strict rules and templates for generating exam questions.  
Follow these rules precisely for each question type.  
**Do not include answer keys, solution explanations, or “Correct Answer:” lines.**  
This guide is for question generation only.

## Global Output Contract (mandatory)

- Emit only the requested question content.
- Do not add preambles, postambles, commentary, validation notes, or process text.
- Keep one blank line between logical blocks; avoid excessive whitespace.
- Always include a selection instruction line immediately before options/interactive content.
- For `SingleSelect`, there must be exactly one best answer.
- For `MultiSelect`, explicitly state required count (`Select all that apply.` or `Select two answers.` etc.).
- Do not use placeholders like `TBD`, `N/A`, or incomplete option text.

## Bank Replay Contract (mandatory)

When a question is delivered from `question_bank.md`:

- Preserve stem wording, option labels, and selection instruction exactly.
- Minor formatting normalization is allowed (blank lines, list indentation, code fence cleanup).
- Do not rewrite question intent, difficulty, or distractors unless the user explicitly asks for a variant.
- Do not append answer keys, rationale, or hints during question delivery.

## Option Quality Contract (mandatory)

- Options must be parallel in type and granularity (resource vs resource, metric vs metric, action vs action).
- Avoid obviously wrong distractors that can be eliminated without domain reasoning.
- Avoid overlapping options where more than one could be interpreted as correct unless the question type explicitly allows multiple correct answers.
- Do not use “All of the above” or “None of the above”.
- Keep option wording concise and unambiguous.

---

## 1. Multiple Choice Questions

**Format:**  
- Present a question followed by a list of possible answers.

**Selection instruction:**  
- If only one answer must be selected, the prompt must explicitly state:  
  - `Select one answer.`  
- If more than one answer must be selected, the prompt must explicitly state:  
  - `Select all that apply.`  
  - or specify: `Select two answers.` (or other number as appropriate)

**Template:**
```
[Question text]  
[Selection instruction]

- A. [Option 1]  
- B. [Option 2]  
- C. [Option 3]  
- D. [Option 4]  
```

---

## 2. Case Study / Scenario Questions

**Format:**  
- Provide a scenario or context, followed by one or more questions and options.

**Selection instruction:**  
- End with `Select one answer.` or specify number:  
  - `Select all that apply.`  
  - `Select two answers.` etc.

**Template:**
```
[Scenario or context]  
[Specific question]  
[Selection instruction]

- A. [Option 1]  
- B. [Option 2]  
- C. [Option 3]  
- D. [Option 4]  
```

---

## 3. Drag-and-Drop (Reorder Steps) Questions

**Format:**  
- Present unordered steps/items that must be arranged in the correct sequence.

**Selection instruction:**  
- `Drag and drop all options into the correct order.`  
- or `Drag and drop the correct [number] steps into the right order.`

**Template:**
```
[Instruction to order steps]  
[Selection instruction]

- A. [Step 1]  
- B. [Step 2]  
- C. [Step 3]  
- D. [Step 4]  
- E. [Step 5]  
```

---

## 4. Code Snippet Interpretation

**Format:**  
- Show a code snippet and ask about its result, purpose, or missing element.

**Selection instruction:**  
- `Select one answer.` or `Select all that apply.`

**Template:**
```
[Related question]  
[Selection instruction]

- A. [Option 1]  
- B. [Option 2]  
- C. [Option 3]  
- D. [Option 4]  
```

---

## 5. Yes/No Judgment Questions

**Format:**  
- Provide a scenario and proposed solution; ask if it meets the goal.

**Selection instruction:**  
- Always show both:  
  - `Yes`  
  - `No`

**Template:**
```
You have the following goal:  
[Describe goal]

Proposed solution:  
[Describe solution]

Does the solution meet the goal?  
Select one answer.

- Yes  
- No  
```

---

## 6. GUI or Interface-Based Questions

**Format:**  
- Ask which GUI option or interface workflow is correct.

**Selection instruction:**  
- `Select one answer.` or `Select all that apply.`

**Template:**
```
[Question about interface or configuration]  
[Selection instruction]

- A. [Option 1]  
- B. [Option 2]  
- C. [Option 3]  
- D. [Option 4]  
```

---

## 7. Drag-and-Drop Matching Questions

**Format:**  
- Require matching items to categories or completing blanks.

**Selection instruction:**  
- `Drag the items on the left to the correct targets on the right.`  
- or `Match each concept with its description.`

**Template:**
```
[Matching instruction]  
[Selection instruction]

Items:
- A. [Item 1]  
- B. [Item 2]  
- C. [Item 3]  

Targets:
- 1. [Target 1]  
- 2. [Target 2]  
- 3. [Target 3]  
```

---

## 8. Hotspot / Code Completion Questions

**Format:**  
- Present a partial configuration or code block with blanks to fill.

**Selection instruction:**  
- `Select the correct option for each placeholder.`

**Template:**
```[language]
[Code/config with placeholders like ___1___, ___2___]
```

For each blank, select the correct option:
- ___1___  
  - A. [Option A1]  
  - B. [Option B1]  
- ___2___  
  - A. [Option A2]  
  - B. [Option B2]  
```

---

## General Rule

- Never include the correct answer, explanations, or “Correct Answer:” lines.  
- Always specify if more than one answer is required.  
- Default to `Select one answer.` if unspecified.  
- Keep question wording neutral and concise.

## Chat-Compatible Delivery Rules (mandatory)

Use these rules when generating in chat environments that do not support true GUI interactions.

- Keep the original question type intent, but render it in text form.
- Do not skip a question type only because native UI interaction is unavailable.
- Do not add answer keys, explanations, or hidden markers in generated output.

### Drag-and-Drop (Reorder Steps)

- Keep the reorder prompt.
- Present unordered options with letter labels.
- If interaction is not supported, retain the same instruction text and leave ordering to the learner.

### Drag-and-Drop Matching

- Present two clearly separated lists (`Items` and `Targets`).
- Keep matching instruction text exactly.
- Do not convert matching questions into multiple-choice unless explicitly requested.

### GUI/Interface-Based Questions

- Describe interface choices textually using product-native names.
- Ensure options represent realistic portal/SDK/CLI choices from in-scope content.

### Hotspot / Code Completion

- Use placeholders exactly (for example `___1___`, `___2___`).
- Provide options per placeholder using the template structure.
- Keep code fragments short enough for chat readability while preserving technical meaning.

## Consistency and Quality Rules (mandatory)

- Option sets must be internally consistent in granularity (for example, all options are resources, all are metrics, all are actions).
- Avoid obviously invalid distractors that can be eliminated without reasoning.
- Use Azure terminology precisely when relevant to the syllabus.
- Do not append meta text such as “Style reference” or protocol commentary to final question output.

## Validation Checklist (mandatory)

Before final output, verify all of the following:

- Question type matches requested type and template.
- Selection instruction is present and consistent with answer cardinality.
- Option labels are complete and correctly formatted.
- No answer key, explanation, rationale, or correctness hint is present.
- No extra non-question text is present.

---
