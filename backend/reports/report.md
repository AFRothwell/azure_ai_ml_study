# Backend Health Review: Azure AI / ML Question Bank Pipeline

## Executive Summary

At a high level, this backend is a **governed question-bank pipeline** with three main flows:

* **Flow A:** generate and integrate new questions
* **Flow B:** rewrite and recalibrate weak existing questions
* **Flow C:** export questions for delivery

The core system is **not failing at topic coverage, subsection alignment, or difficulty**. The core failure is that the generated **instructional scaffolding** is too thin for the quality bar the backend is actually enforcing.

In other words:

* the system can generate questions that are **aligned**
* the system can generate questions that **look difficult**
* but it does **not yet reliably generate the explanation and glossary depth** required by its own content gate

That is the central problem.

---

## What the Backend Is Actually Doing Well

A lot of the backend design is already strong.

### **1. The overall process design is sound**

The separation between generation, rewrite/calibration, and export/delivery is sensible. The system clearly has an intended lifecycle rather than being a loose collection of prompts.

### **2. The difficulty model is coherent**

The difficulty framework is not arbitrary. It captures useful dimensions such as:

* constraint density
* distractor plausibility
* option parallelism
* reasoning depth
* realistic context
* ambiguity control

That is a strong basis for difficulty evaluation.

### **3. The validation mindset is good**

The backend already understands that quality is multi-dimensional. It is not only checking whether a question exists, but whether it is:

* structurally valid
* correctly typed
* realistically grounded
* non-duplicative
* balanced across answer positions
* supported by glossary and rationale material

So the backend is **not broken**. It is better described as:

**well-governed in principle, but under-enforced in implementation**

---

## Core Diagnosis

## **The system is not failing at coverage. It is failing at teaching value.**

The current bank is broadly producing the **right kinds of topics**, and it is often producing them in a way that appears **exam-like** or **difficult**.

But the explanations, concept anchors, and glossary entries are not consistently meeting the depth and structure required by the content quality system.

That means the backend is currently evaluating against something closer to:

**a mini teaching note per question**

rather than:

**a standard exam explanation**

This distinction matters. The generator appears to be writing like a **question writer**, while the evaluator is grading like an **instructional authoring system**.

That mismatch is why the bank can be:

* aligned
* difficult
* plausible

and still fail the content gate at scale.

---

# Structural Problems

## **1. Stable source contracts and review snapshots are being blurred together**

The backend operates against two very different classes of artifacts:

### **Stable source-contract artifacts**

These define intended behavior.

Examples:

* the **question type style guide**
* the **syllabus**

These should determine:

* what valid question output looks like
* how each question type must behave
* what subject matter is in scope
* what operational realism should look like

### **Diagnostic snapshot artifacts**

These describe the current condition of the bank.

Examples:

* content quality summaries
* rewrite logs
* quality issue reports
* readiness or audit outputs

These should tell you:

* what is currently failing
* which issues are most common
* where remediation is needed

The problem is that these two layers can easily get mixed. The stable files should define the contract. The snapshots should diagnose failure **against** that contract, not redefine it.

---

## **2. The generator is optimizing for the wrong success target**

Right now, the model appears to have learned how to make questions **look hard**.

It can do things like:

* write longer scenario stems
* add multiple constraints
* use realistic Azure-flavored context
* produce plausible options
* present code-like or workflow-like framing

But that is not the same as satisfying the backend’s true evaluation target.

The real target includes:

* deep `Why Correct` explanations
* thorough `Why Others Are Wrong` coverage
* meaningful `Concept Anchor` content
* structured glossary support

So the system is not primarily misaligned with the Azure subject matter.

It is misaligned with the **instructional quality target**.

---

## **3. The question type style guide is still being treated too much like documentation**

The question type style guide should be treated as an **executable contract**.

It already contains concrete rules about things like:

* outputting **question content only**
* placing selection instructions correctly
* preserving bank wording during replay
* keeping runtime types structurally correct
* not appending answer keys or explanations during delivery

These are not soft preferences. They are core behavioral requirements.

If they stay only in markdown and prompts, the model is being asked to self-police. That is fragile.

These rules should be enforced directly in validation code.

---

## **4. The syllabus is underused as an operational realism source**

The syllabus should not be used only as a mapping or tagging reference.

It contains much more than topical labels. It reflects:

* practitioner responsibilities
* execution workflows
* expected tools
* workflow order
* lab-derived patterns
* success checks and operational criteria

That means strong questions should test things like:

* choosing the correct action in a workflow
* interpreting operational trade-offs
* validating configuration readiness
* recognizing realistic Azure ML / AI behavior

The syllabus should not just answer:
**“what topic is this?”**

It should also help answer:
**“does this feel like a real task a practitioner would actually do?”**

---

## **5. The current pipeline over-rewards “looks hard” relative to “teaches well”**

At the moment, the system appears capable of letting structurally difficult questions survive even when their instructional value is weak.

That is a ranking problem.

If difficulty contributes materially to integration or export eligibility **before** content quality is enforced, then the bank will keep accumulating questions that are:

* difficult-looking
* plausible-looking
* aligned-looking

but still weak as learning material.

The fix is simple:

### **Content-pass gating should happen before ranking/export**

Difficulty should rank questions **within a content-pass pool**, not compensate for weak rationale or glossary quality.

---

## **6. Glossary generation is being treated like a side effect**

Glossary debt is not a minor cleanup issue.

If glossary entries are consistently missing things like:

* shorthand
* longhand
* examples
* failure modes
* operational relevance

then glossary writing is not being treated as a governed artifact.

It is being treated as an afterthought attached to question generation.

That is a structural problem.

Glossary authoring should either be:

* its **own pipeline**, or
* a clearly governed second-stage expansion step

It should not be assumed to happen well “for free” during question writing.

---

## **7. Too much of the quality system still lives in guidance rather than enforcement**

A recurring issue across the backend is that many of the most important standards still live in:

* checklists
* playbooks
* markdown docs
* operator discipline
* prompt phrasing

That is not enough.

Anything that repeatedly fails should stop existing only as prose guidance and start existing as **hard validation**.

Examples include:

* minimum explanation depth
* label-by-label distractor coverage
* concept-anchor structure
* type-specific output rules
* duplicate and near-duplicate detection
* realism checks for workflow-heavy items

If the backend already knows what repeatedly goes wrong, those checks should become executable.

---

## **8. The bank itself may be teaching the generator bad habits**

This is one of the biggest structural risks.

If the generator is allowed to learn style from a bank that already contains many weak or low-passing items, then the system creates a contamination loop:

1. the bank contains thin explanations or repetitive structures
2. the generator reads those as examples
3. the generator reproduces those patterns
4. the content gate fails again

That means the bank can become a **source of regression**.

Generation should not be conditioned on the full general bank.

It should instead use a **curated exemplar set** built only from:

* content-pass items
* structurally correct items
* question-type-appropriate items
* pedagogically strong items

---

## **9. Generation, evaluation, and replay/delivery should be treated as separate contracts**

These are not just three phases of one generic task. They are **different behaviors** and should stay distinct.

### **Generation**

Creates new question material.

### **Evaluation**

Judges that material against rubrics and gates.

### **Replay/Delivery**

Presents accepted bank content without mutating its meaning or structure.

Blurring these together causes drift.

In particular, delivery paths should **not** quietly rewrite authored bank content. Once content is accepted into the bank, replay should preserve it except for narrow formatting cleanup.

---

## **10. Operational question types need stronger realism grounding**

Scenario-heavy and workflow-heavy types are especially vulnerable to drifting into generic cloud-flavored text.

This applies in particular to:

* scenario questions
* GUI interaction questions
* reorder items
* matching items
* hotspot/code-completion items

These types should require stronger grounding against:

* the syllabus
* lab-derived workflows
* realistic Azure ML / AI operational patterns

Without that, the system risks generating questions that are technically formatted correctly but operationally hollow.

---

## **11. The system is showing signs of rubric-gaming behavior**

The issue pattern suggests the generator is learning visible cues from the scoring system without consistently learning the deeper quality target.

This can show up as:

* stem-bloat
* generic explanations
* self-labeling options
* keyword leakage
* implausible distractors
* near-duplicate questions
* structurally compliant but low-insight rationale

That should be treated as a **system-level optimization problem**, not as isolated bad rows.

The solution is not just “write better prompts.”
The solution is to reduce opportunities for gaming by separating roles and enforcing real acceptance criteria.

---

## **12. Reporting needs clearer distinction between contract and health state**

Snapshot-based diagnostics are useful, but they must be clearly marked as diagnostics.

Every review artifact should make clear:

* when it was generated
* what scope it covers
* what thresholds were in force
* whether it describes intended policy or current health state

Otherwise, decisions get made from mixed-state evidence and people start arguing from stale numbers or incompatible snapshots.

Stable contract documents should remain stable.
Snapshot reports should describe current health **against** those contracts.

---

# Recommended Architecture Changes

## **1. Split question authoring from explanation/glossary expansion**

The current workflow is trying to do too much in one pass.

A single generation pass is being asked to handle:

* question design
* answer selection
* formatting compliance
* rationale writing
* glossary updates
* realism
* distribution balancing

That is too much.

A stronger design would use two stages:

### **Stage 1: Question-shell generation**

Generate:

* stem
* options
* correct answer(s)
* mappings
* type-correct formatting
* lab/syllabus grounding markers

### **Stage 2: Instructional expansion**

Generate:

* `Why Correct`
* `Why Others Are Wrong`
* `Concept Anchor`
* touched glossary entries

Then run the content gate **after Stage 2**.

That better matches the actual failure pattern.

---

## **2. Promote the style guide into executable validation**

Do not leave core rules in prose if they can be checked automatically.

Examples of what should become hard validation:

* exact type structure requirements
* instruction-line placement
* `SingleSelect` uniqueness
* `MultiSelect` cardinality
* replay invariants
* prohibited answer/explanation leakage in generation or delivery

---

## **3. Gate on content quality before ranking or export**

Do not let difficulty score rescue weak instructional content.

The correct order is:

1. structural validity
2. content quality pass
3. realism/duplicate checks
4. ranking within the surviving set
5. export/delivery eligibility

---

## **4. Use curated high-quality exemplars only**

Do not condition the generator on the whole question bank.

Instead, maintain a separate exemplar library containing only:

* content-pass items
* type-correct items
* non-duplicative items
* strong rationale/glossary support

That helps prevent the bank from teaching the generator the wrong style.

---

## **5. Make glossary handling a governed process**

Glossary entries should not be incidental.

Either:

* give glossary generation its own pass and validator, or
* only update glossary entries during explicit expansion/rewrite stages

But do not assume glossary quality will emerge automatically from question writing.

---

## **6. Add stronger realism checks for workflow-heavy items**

For scenario, GUI, reorder, matching, hotspot, and code-completion items, require evidence of realistic workflow anchoring.

That could include:

* syllabus-linked workflow alignment
* lab-derived phrasing or task structure
* operational plausibility checks
* rejection of invented or vague pseudo-workflows

---

# Immediate Priorities

## **Priority 1**

**Enforce the question type style guide in code**, not just prompts.

## **Priority 2**

**Separate question-shell generation from instructional expansion**.

## **Priority 3**

**Gate on content quality before ranking/export**.

## **Priority 4**

**Stop using low-quality bank content as a generation exemplar source**.

## **Priority 5**

**Strengthen realism grounding for workflow-heavy question types**.

## **Priority 6**

**Normalize reporting so stable contract documents and current-state diagnostics are never conflated**.

---

# Bottom Line

The backend is **conceptually strong**.

Its problem is not that it lacks standards.
Its problem is that it has **strong standards**, but the current generation workflow is still shaped like a **question writer**, while the evaluation system expects a **teaching-note writer**.

That is why the bank can look aligned and difficult while still failing the content gate.

The highest-value fix is to stop treating rationale and glossary generation as side paragraphs attached to question authoring. They should become their **own governed generation stage**, with direct validation against the rubric.

Once that is in place, the next most important step is to enforce the stable source contracts as code-level rules and treat the current review snapshots as health diagnostics rather than as replacements for the contract itself.