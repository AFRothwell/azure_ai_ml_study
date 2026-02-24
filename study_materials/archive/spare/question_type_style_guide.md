# Exam Question Types – Style and Formatting Guide

This guide provides strict rules and templates for generating exam questions.  
Follow these rules precisely for each question type.  
**Do not include answer keys, solution explanations, or “Correct Answer:” lines.**  
This guide is for question generation only.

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

---