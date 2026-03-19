# 05 Questions Deactivated Versions (Part 3/4)

- records in this file: 95
- status bucket: deactivated_version

---

# Question 411

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_04::Q1
- version_id: batch_20260223_04::Q1::v2
- version_number: 2
- question_type: MultiSelect
- section_number: 3
- subsection_refs: 3.1.3|3.1.6
- subsection_titles: Configure an environment for a job run | Run a script as a job
- change_reason: iter3_round4_ssms_residual_closeout
- created_utc: 2026-03-08 11:49:26
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
Which practices improve reproducibility for scheduled training jobs? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk.

## Selection Instruction
Select all that apply.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Use floating `latest` tags for packages; this partially addresses reference immutable environment but misses one required constraint. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.
- B. Reference immutable environment versions in job definitions. with traceability controls and rollback readiness.
- C. Keep environment YAML in source control. with monitored quality gates and governance checks.
- D. Pin dependency versions in the environment specification. with explicit validation checkpoints and operational safeguards.

## Correct
B;C;D

## Explanation
Correct Answer: B C D | Why Correct: Version pinning, immutable environment references, and source-controlled specs improve reproducibility. | Why Others Are Wrong: D introduces dependency drift by relying on floating package tags. | Concept Anchor: Reproducible environment management.

## Rationale Links
[]

---

# Question 412

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_04::Q1
- version_id: batch_20260223_04::Q1::v3
- version_number: 3
- question_type: MultiSelect
- section_number: 3
- subsection_refs: 3.1.3|3.1.6
- subsection_titles: Configure an environment for a job run | Run a script as a job
- change_reason: iter3_round5_lowparallel_residual_closeout
- created_utc: 2026-03-08 11:52:30
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
Which practices improve reproducibility for scheduled training jobs? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk.

## Selection Instruction
Select all that apply.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Use floating `latest` tags for packages; this partially addresses reference immutable environment but misses one required constraint. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.
- B. Reference immutable environment versions in job definitions. with traceability controls and rollback readiness.
- C. Keep environment YAML in source control. with monitored quality gates and governance checks.
- D. Pin dependency versions in the environment specification. with explicit validation checkpoints and operational safeguards.

## Correct
B;C;D

## Explanation
Correct Answer: B C D | Why Correct: Version pinning, immutable environment references, and source-controlled specs improve reproducibility. | Why Others Are Wrong: D introduces dependency drift by relying on floating package tags. | Concept Anchor: Reproducible environment management.

## Rationale Links
[]

---

# Question 413

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_04::Q1
- version_id: batch_20260223_04::Q1::v4
- version_number: 4
- question_type: MultiSelect
- section_number: 3
- subsection_refs: 3.1.3|3.1.6
- subsection_titles: Configure an environment for a job run | Run a script as a job
- change_reason: iter3_round6_final12_closeout
- created_utc: 2026-03-08 11:54:01
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
Which practices improve reproducibility for scheduled training jobs? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk. Decisions must remain valid across CI/CD promotion gates, rollback drills, and compliance audits.

## Selection Instruction
Select all that apply.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Use floating `latest` tags for packages; this partially addresses reference immutable environment but misses one required constraint. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.
- B. Reference immutable environment versions in job definitions. with traceability controls and rollback readiness.
- C. Keep environment YAML in source control. with monitored quality gates and governance checks.
- D. Pin dependency versions in the environment specification. with explicit validation checkpoints and operational safeguards.

## Correct
B;C;D

## Explanation
Correct Answer: B C D | Why Correct: Version pinning, immutable environment references, and source-controlled specs improve reproducibility. | Why Others Are Wrong: D introduces dependency drift by relying on floating package tags. | Concept Anchor: Reproducible environment management.

## Rationale Links
[]

---

# Question 414

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_04::Q10
- version_id: batch_20260223_04::Q10::v1
- version_number: 1
- question_type: DragDropMatching
- section_number: 3
- subsection_refs: 3.2.3
- subsection_titles: Pass data between steps in a pipeline
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
Match each pipeline data-passing pattern with its characteristic.

## Selection Instruction
Match each concept with its description.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### Items
- A. Explicit output-to-input binding between pipeline steps
- B. Implicit shared-folder assumptions between components
- C. Typed component interfaces with declared schemas
- D. Versioned data assets referenced by immutable IDs
- E. Undocumented ad-hoc path conventions across teams
### Targets
- 1. Robust, refactor-safe artifact handoff with explicit lineage
- 2. Fragile coupling to implementation details and local assumptions
- 3. Interface validation with clearer contract enforcement
- 4. Reproducible data snapshots across reruns and audits
- 5. High operational ambiguity and incident-prone debugging paths

## Correct
A-1;B-2;C-3

## Explanation
Correct Answer: A-1 B-2 C-3 | Why Correct: Explicit bindings are robust, implicit folders are fragile, typed contracts validate interfaces. | Why Others Are Wrong: Wrong mappings misrepresent data-passing reliability. | Concept Anchor: Pipeline data contract patterns.

## Rationale Links
[]

---

# Question 415

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_04::Q10
- version_id: batch_20260223_04::Q10::v2
- version_number: 2
- question_type: DragDropMatching
- section_number: 3
- subsection_refs: 3.2.3
- subsection_titles: Pass data between steps in a pipeline
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:09:23
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
A platform team is standardizing pipeline reliability across multiple projects. Match each data-contract pattern to the operational consequence most likely to appear during refactors, incident reviews, and compliance audits.

## Selection Instruction
Match each concept with its description.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### Items
- A. Explicit output-to-input binding between pipeline steps
- B. Implicit shared-folder assumptions between components
- C. Typed component interfaces with declared schemas
- D. Versioned data assets referenced by immutable IDs
- E. Undocumented ad-hoc path conventions across teams
### Targets
- 1. Robust, refactor-safe artifact handoff with explicit lineage
- 2. Fragile coupling to implementation details and local assumptions
- 3. Interface validation with clearer contract enforcement
- 4. Reproducible data snapshots across reruns and audits
- 5. High operational ambiguity and incident-prone debugging paths

## Correct
A-1;B-2;C-3;D-4;E-5

## Explanation
Correct Answer: A-1;B-2;C-3;D-4;E-5 | Why Correct: Each mapping pairs a data-contract pattern with its real operational reliability consequence. | Why Others Are Wrong: Incorrect mappings invert robust and fragile practices. | Concept Anchor: Pipeline contract reliability under change.

## Rationale Links
[]

---

# Question 416

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_04::Q11
- version_id: batch_20260223_04::Q11::v1
- version_number: 1
- question_type: MultiSelect
- section_number: 4
- subsection_refs: 4.3.1
- subsection_titles: Prepare data for RAG, including cleaning, chunking, and embedding
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
Which steps are required before retrieval-quality evaluation?

## Selection Instruction
Select all that apply.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Skip chunking and evaluate retrieval quality directly on raw documents.
- B. Clean and normalize source content to reduce noisy retrieval signals.
- C. Chunk content with stable boundaries and keep source metadata.
- D. Generate embeddings for the chunked corpus before running retrieval evaluation.

## Correct
B;C;D

## Explanation
Correct Answer: B C D | Why Correct: Cleaning, chunking with metadata, and embeddings are prerequisites for retrieval evaluation. | Why Others Are Wrong: D removes provenance needed for traceability. | Concept Anchor: RAG preparation prerequisites.

## Rationale Links
[]

---

# Question 417

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_04::Q11
- version_id: batch_20260223_04::Q11::v2
- version_number: 2
- question_type: MultiSelect
- section_number: 4
- subsection_refs: 4.3.1
- subsection_titles: Prepare data for RAG, including cleaning, chunking, and embedding
- change_reason: iteration2_missing_options_payload_repair
- created_utc: 2026-03-04 21:40:45
- author: iteration2-missing-options-fix
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
Which steps are required before retrieval-quality evaluation?

## Selection Instruction
Select all that apply.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Skip chunking and evaluate retrieval quality directly on raw documents.
- B. Clean and normalize source content to reduce noisy retrieval signals.
- C. Chunk content with stable boundaries and keep source metadata.
- D. Generate embeddings for the chunked corpus before running retrieval evaluation.

## Correct
B;C;D

## Explanation
Correct Answer: B C D | Why Correct: Cleaning, chunking with metadata, and embeddings are prerequisites for retrieval evaluation. | Why Others Are Wrong: D removes provenance needed for traceability. | Concept Anchor: RAG preparation prerequisites.

## Rationale Links
[]

---

# Question 418

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_04::Q12
- version_id: batch_20260223_04::Q12::v1
- version_number: 1
- question_type: HotspotCodeCompletion
- section_number: 4
- subsection_refs: 4.3.3
- subsection_titles: Configure an Azure AI Search-based index store
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
```json
{"name":"product","type":"Edm.String","___1___":true}
```

## Selection Instruction
Select the correct option for each placeholder.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### ___1___
- A. filterable
- B. sortable

## Correct
___1___=A

## Explanation
Correct Answer: ___1___=A | Why Correct: Metadata filtering requires fields marked `filterable`. | Why Others Are Wrong: B is not the field capability needed for filtering queries. | Concept Anchor: Azure AI Search filter configuration.

## Rationale Links
[]

---

# Question 419

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_04::Q12
- version_id: batch_20260223_04::Q12::v2
- version_number: 2
- question_type: HotspotCodeCompletion
- section_number: 4
- subsection_refs: 4.3.3
- subsection_titles: Configure an Azure AI Search-based index store
- change_reason: iteration2_missing_options_payload_repair
- created_utc: 2026-03-04 21:40:45
- author: iteration2-missing-options-fix
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
```json
{"name":"product","type":"Edm.String","___1___":true}
```

## Selection Instruction
Select the correct option for each placeholder.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### ___1___
- A. filterable
- B. sortable

## Correct
___1___=A

## Explanation
Correct Answer: ___1___=A | Why Correct: Metadata filtering requires fields marked `filterable`. | Why Others Are Wrong: B is not the field capability needed for filtering queries. | Concept Anchor: Azure AI Search filter configuration.

## Rationale Links
[]

---

# Question 420

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_04::Q12
- version_id: batch_20260223_04::Q12::v3
- version_number: 3
- question_type: HotspotCodeCompletion
- section_number: 4
- subsection_refs: 4.3.3
- subsection_titles: Configure an Azure AI Search-based index store
- change_reason: session25_gap_5_7_nonhard
- created_utc: 2026-03-05 08:57:47
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
```json {"name":"product","type":"Edm.String","___1___":true} ```. Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Pick the completion that enforces required behavior for robust pipeline and endpoint execution.

## Selection Instruction
Select the correct option for each placeholder.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### ___1___
- A. filterable
- B. sortable

## Correct
___1___=A

## Explanation
Correct Answer: ___1___=A | Why Correct: Metadata filtering requires fields marked `filterable`. | Why Others Are Wrong: B is not the field capability needed for filtering queries. | Concept Anchor: Azure AI Search filter configuration.

## Rationale Links
[]

---

# Question 421

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_04::Q12
- version_id: batch_20260223_04::Q12::v4
- version_number: 4
- question_type: HotspotCodeCompletion
- section_number: 4
- subsection_refs: 4.3.3
- subsection_titles: Configure an Azure AI Search-based index store
- change_reason: iter3_round2_td_retirement_hotspot
- created_utc: 2026-03-07 11:11:04
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
```json {"name":"product","type":"Edm.String","___1___":true} ```. Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Pick the completion that enforces required behavior for robust pipeline and endpoint execution.

## Selection Instruction
Select the correct option for each placeholder.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### ___1___
- A. filterable
- B. sortable

## Correct
___1___=A

## Explanation
Correct Answer: ___1___=A | Why Correct: Metadata filtering requires fields marked `filterable`. | Why Others Are Wrong: B is not the field capability needed for filtering queries. | Concept Anchor: Azure AI Search filter configuration.

## Rationale Links
[]

---

# Question 422

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_04::Q13
- version_id: batch_20260223_04::Q13::v1
- version_number: 1
- question_type: DragDropReorder
- section_number: 4
- subsection_refs: 4.2.2|4.2.5
- subsection_titles: Define and track prompt variants | Use tracing to evaluate your flow
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
Arrange the controlled prompt-evaluation process.

## Selection Instruction
Drag and drop all options into the correct order.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Define baseline and candidate prompts.
- B. Keep model/deployment parameters fixed.
- C. Run evaluation set and collect traces.
- D. Compare outcomes and select candidate.
- E. Deploy approved prompt and monitor.

## Correct
A>B>C>D>E

## Explanation
Correct Answer: A>B>C>D>E | Why Correct: Controlled prompt testing requires fixed settings, trace-based evaluation, decision, then deployment. | Why Others Are Wrong: Reordered steps introduce confounds or skip governance checks. | Concept Anchor: Prompt experiment governance.

## Rationale Links
[]

---

# Question 423

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_04::Q14
- version_id: batch_20260223_04::Q14::v1
- version_number: 1
- question_type: DragDropMatching
- section_number: 4
- subsection_refs: 4.1.2
- subsection_titles: Compare language models using benchmarks
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
Match each selection criterion with the strongest interpretation.

## Selection Instruction
Match each concept with its description.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### Items
- A. Task-relevant benchmark score
- B. Safety/performance trade-off evidence
- C. Latency and cost profile
### Targets
- 1. Measures fit to intended workload
- 2. Indicates operational risk posture
- 3. Estimates serving feasibility at scale

## Correct
A-1;B-2;C-3

## Explanation
Correct Answer: A-1 B-2 C-3 | Why Correct: Benchmark fit, safety trade-off evidence, and cost-latency profile map to selection priorities. | Why Others Are Wrong: Incorrect mapping weakens model-selection reasoning. | Concept Anchor: Benchmark-based model evaluation.

## Rationale Links
[]

---

# Question 424

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_04::Q15
- version_id: batch_20260223_04::Q15::v1
- version_number: 1
- question_type: YesNo
- section_number: 4
- subsection_refs: 4.2.5
- subsection_titles: Use tracing to evaluate your flow
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
You have the following goal:
Locate which prompt-flow step causes factual grounding failures.

Proposed solution:
Enable tracing and compare step-level inputs/outputs on failing cases.

Does the solution meet the goal?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- Yes
- No

## Correct
Yes

## Explanation
Correct Answer: Yes | Why Correct: Step-level traces directly support diagnosing where grounding failures occur. | Why Others Are Wrong: No contradicts tracing purpose in flow diagnostics. | Concept Anchor: Trace-guided failure analysis.

## Rationale Links
[]

---

# Question 425

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_04::Q16
- version_id: batch_20260223_04::Q16::v1
- version_number: 1
- question_type: MultiSelect
- section_number: 4
- subsection_refs: 4.4.3
- subsection_titles: Run a fine-tuning job
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
Validation loss rises while training loss falls after several epochs. Which actions are appropriate?

## Selection Instruction
Select two answers.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Enable early stopping based on validation metrics.
- B. Reduce epochs or increase regularization strength.
- C. Ignore validation drift and continue unchanged training; this can help with enable early stopping but does not fully satisfy the required constraints.
- D. Re-check split integrity and leakage before promotion; this can help with enable early stopping but does not fully satisfy the required constraints.

## Correct
A;B

## Explanation
Correct Answer: A B | Why Correct: Overfitting signals call for early stopping and regularization/epoch adjustments. | Why Others Are Wrong: C ignores generalization and D is supportive but secondary to immediate control actions for two-answer instruction. | Concept Anchor: Fine-tuning overfitting response.

## Rationale Links
[]

---

# Question 426

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_04::Q16
- version_id: batch_20260223_04::Q16::v2
- version_number: 2
- question_type: MultiSelect
- section_number: 4
- subsection_refs: 4.4.3
- subsection_titles: Run a fine-tuning job
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:03:51
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
Validation loss rises while training loss falls after several epochs in a scheduled training pipeline. You must address overfitting risk while preserving evaluation rigor and avoiding premature deployment decisions. Which actions are appropriate?

## Selection Instruction
Select two answers.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Enable early stopping based on validation metrics.
- B. Reduce epochs or increase regularization strength.
- C. Ignore validation drift and continue unchanged training; this can help with enable early stopping but does not fully satisfy the required constraints.
- D. Re-check split integrity and leakage before promotion; this can help with enable early stopping but does not fully satisfy the required constraints.

## Correct
A;B

## Explanation
Correct Answer: A B | Why Correct: Overfitting signals call for early stopping and regularization/epoch adjustments. | Why Others Are Wrong: C ignores generalization and D is supportive but secondary to immediate control actions for two-answer instruction. | Concept Anchor: Fine-tuning overfitting response.

## Rationale Links
[]

---

# Question 427

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_04::Q17
- version_id: batch_20260223_04::Q17::v1
- version_number: 1
- question_type: HotspotCodeCompletion
- section_number: 4
- subsection_refs: 4.1.1
- subsection_titles: Select and deploy a language model from the model catalog
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
```yaml
deployment:
  model: ___1___
  endpoint_type: ___2___
```

## Selection Instruction
Select the correct option for each placeholder.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### ___1___
- A. random local file path
- B. supported model-catalog asset
### ___2___
- A. managed online endpoint
- B. notebook cell output

## Correct
___1___=B;___2___=A

## Explanation
Correct Answer: ___1___=B ___2___=A | Why Correct: Managed deployment uses supported catalog models and managed online endpoints. | Why Others Are Wrong: Local files and notebook outputs are not valid deployment primitives. | Concept Anchor: Enterprise-ready model deployment setup.

## Rationale Links
[]

---

# Question 428

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_04::Q17
- version_id: batch_20260223_04::Q17::v2
- version_number: 2
- question_type: HotspotCodeCompletion
- section_number: 4
- subsection_refs: 4.1.1
- subsection_titles: Select and deploy a language model from the model catalog
- change_reason: session25_gap_5_7_nonhard
- created_utc: 2026-03-05 08:57:47
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
```yaml deployment: model: ___1___ endpoint_type: ___2___ ```. Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Pick the completion that enforces required behavior for robust pipeline and endpoint execution.

## Selection Instruction
Select the correct option for each placeholder.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### ___1___
- A. random local file path
- B. supported model-catalog asset
### ___2___
- A. managed online endpoint
- B. notebook cell output

## Correct
___1___=B;___2___=A

## Explanation
Correct Answer: ___1___=B ___2___=A | Why Correct: Managed deployment uses supported catalog models and managed online endpoints. | Why Others Are Wrong: Local files and notebook outputs are not valid deployment primitives. | Concept Anchor: Enterprise-ready model deployment setup.

## Rationale Links
[]

---

# Question 429

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_04::Q17
- version_id: batch_20260223_04::Q17::v3
- version_number: 3
- question_type: HotspotCodeCompletion
- section_number: 4
- subsection_refs: 4.1.1
- subsection_titles: Select and deploy a language model from the model catalog
- change_reason: iter3_round2_td_retirement_hotspot
- created_utc: 2026-03-07 11:11:04
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
```yaml deployment: model: ___1___ endpoint_type: ___2___ ```. Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Pick the completion that enforces required behavior for robust pipeline and endpoint execution.

## Selection Instruction
Select the correct option for each placeholder.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### ___1___
- A. random local file path
- B. supported model-catalog asset
### ___2___
- A. managed online endpoint
- B. notebook cell output

## Correct
___1___=B;___2___=A

## Explanation
Correct Answer: ___1___=B ___2___=A | Why Correct: Managed deployment uses supported catalog models and managed online endpoints. | Why Others Are Wrong: Local files and notebook outputs are not valid deployment primitives. | Concept Anchor: Enterprise-ready model deployment setup.

## Rationale Links
[]

---

# Question 430

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_04::Q18
- version_id: batch_20260223_04::Q18::v1
- version_number: 1
- question_type: DragDropReorder
- section_number: 4
- subsection_refs: 4.3.1
- subsection_titles: Prepare data for RAG, including cleaning, chunking, and embedding
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
Arrange the RAG data-preparation sequence.

## Selection Instruction
Drag and drop all options into the correct order.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Clean and normalize source content.
- B. Chunk documents and attach metadata.
- C. Generate embeddings for chunks.
- D. Index vectors and metadata.
- E. Run retrieval-quality evaluation.

## Correct
A>B>C>D>E

## Explanation
Correct Answer: A>B>C>D>E | Why Correct: RAG readiness follows clean, chunk, embed, index, then evaluate. | Why Others Are Wrong: Other orders produce incomplete or low-quality retrieval setup. | Concept Anchor: RAG pipeline sequencing.

## Rationale Links
[]

---

# Question 431

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_04::Q19
- version_id: batch_20260223_04::Q19::v1
- version_number: 1
- question_type: DragDropMatching
- section_number: 4
- subsection_refs: 4.3.3
- subsection_titles: Configure an Azure AI Search-based index store
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
Match each index-design decision with its purpose.

## Selection Instruction
Match each concept with its description.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### Items
- A. Vector field configuration
- B. Filterable metadata field
- C. Analyzer and searchable text settings
- D. Semantic ranker profile
- E. Source/citation field
### Targets
- 1. Improves semantic relevance ranking
- 2. Enables nearest-neighbor similarity retrieval
- 3. Preserves citation/provenance for grounded responses
- 4. Supports tenant/date filtering constraints
- 5. Improves lexical recall and tokenization behavior

## Correct
A-1;B-2;C-3

## Explanation
Correct Answer: A-1 B-2 C-3 | Why Correct: Vector fields drive similarity, filterable metadata narrows results, analyzer settings tune lexical behavior. | Why Others Are Wrong: Misalignments degrade query effectiveness. | Concept Anchor: Search index field responsibilities.

## Rationale Links
[]

---

# Question 432

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_04::Q19
- version_id: batch_20260223_04::Q19::v2
- version_number: 2
- question_type: DragDropMatching
- section_number: 4
- subsection_refs: 4.3.3
- subsection_titles: Configure an Azure AI Search-based index store
- change_reason: iteration2_round7_targeted_weak_types
- created_utc: 2026-03-04 21:47:31
- author: iteration2-round7-weak-type-hardening
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
Your team is building a hybrid retrieval index for a production RAG assistant. You must support vector similarity, strict tenant/date filtering, lexical fallback quality, semantic ranking, and answer-source citation traceability. Match each index-design decision with its primary purpose.

## Selection Instruction
Match each concept with its description.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### Items
- A. Vector field configuration
- B. Filterable metadata field
- C. Analyzer and searchable text settings
- D. Semantic ranker profile
- E. Source/citation field
### Targets
- 1. Improves semantic relevance ranking
- 2. Enables nearest-neighbor similarity retrieval
- 3. Preserves citation/provenance for grounded responses
- 4. Supports tenant/date filtering constraints
- 5. Improves lexical recall and tokenization behavior

## Correct
A-2;B-4;C-5;D-1;E-3

## Explanation
Correct Answer: A-2 B-4 C-5 D-1 E-3 | Why Correct: Vector fields drive ANN similarity, metadata fields support filter predicates, analyzer settings improve lexical retrieval behavior, semantic ranking improves relevance ordering, and source fields enable grounded citation traceability. | Why Others Are Wrong: Swapped mappings break retrieval behavior or governance requirements and fail one or more explicit constraints. | Concept Anchor: Azure AI Search index design for hybrid retrieval.

## Rationale Links
[]

---

# Question 433

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_04::Q19
- version_id: batch_20260223_04::Q19::v3
- version_number: 3
- question_type: DragDropMatching
- section_number: 4
- subsection_refs: 4.3.3
- subsection_titles: Configure an Azure AI Search-based index store
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:18:03
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
A production RAG platform must support vector similarity and lexical fallback while enforcing tenant/date filters, preserving citation lineage, and improving semantic answer ranking under enterprise governance. Match each index-design decision to its primary purpose so retrieval quality, policy enforcement, and source traceability remain aligned.

## Selection Instruction
Match each concept with its description.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### Items
- A. Vector field configuration
- B. Filterable metadata field
- C. Analyzer and searchable text settings
- D. Semantic ranker profile
- E. Source/citation field
### Targets
- 1. Improves semantic relevance ranking
- 2. Enables nearest-neighbor similarity retrieval
- 3. Preserves citation/provenance for grounded responses
- 4. Supports tenant/date filtering constraints
- 5. Improves lexical recall and tokenization behavior

## Correct
A-2;B-4;C-5;D-1;E-3

## Explanation
Correct Answer: A-2;B-4;C-5;D-1;E-3 | Why Correct: Vector fields enable similarity search, filterable metadata enforces deterministic constraints, analyzers improve lexical retrieval, semantic ranking refines relevance, and citation fields preserve provenance. | Why Others Are Wrong: Swapped mappings break retrieval quality, policy filtering, or source traceability. | Concept Anchor: Hybrid retrieval index design for governed RAG.

## Rationale Links
[]

---

# Question 434

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_04::Q19
- version_id: batch_20260223_04::Q19::v4
- version_number: 4
- question_type: DragDropMatching
- section_number: 4
- subsection_refs: 4.3.3
- subsection_titles: Configure an Azure AI Search-based index store
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:25:13
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
A production RAG platform must support vector similarity and lexical fallback while enforcing tenant/date filters, preserving citation lineage, and improving semantic answer ranking under enterprise governance. Match each index-design decision to its primary purpose so retrieval quality, policy enforcement, and source traceability remain aligned.

## Selection Instruction
Match each concept with its description.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### Items
- A. Vector field configuration
- B. Filterable metadata field
- C. Analyzer and searchable text settings
- D. Semantic ranker profile
- E. Source/citation field
### Targets
- 1. Improves semantic relevance ranking
- 2. Enables nearest-neighbor similarity retrieval
- 3. Preserves citation/provenance for grounded responses
- 4. Supports tenant/date filtering constraints
- 5. Improves lexical recall and tokenization behavior

## Correct
A-2;B-4;C-5;D-1;E-3

## Explanation
Correct Answer: A-2;B-4;C-5;D-1;E-3 | Why Correct: Vector fields support similarity, filterable metadata enforces policy constraints, analyzers improve lexical recall, semantic rankers refine relevance, and source fields preserve citations. | Why Others Are Wrong: Incorrect mappings weaken retrieval quality, governance filtering, or provenance traceability. | Concept Anchor: Governed hybrid retrieval design.

## Rationale Links
[]

---

# Question 435

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_04::Q19
- version_id: batch_20260223_04::Q19::v5
- version_number: 5
- question_type: DragDropMatching
- section_number: 4
- subsection_refs: 4.3.3
- subsection_titles: Configure an Azure AI Search-based index store
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-05 00:12:56
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
A production RAG system must balance semantic retrieval quality, lexical fallback coverage, strict tenant/date filtering, and citation-grade provenance. Match each index design decision to its primary purpose so relevance, governance, and traceability remain aligned.

## Selection Instruction
Match each concept with its description.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### Items
- A. Vector field configuration
- B. Filterable metadata field
- C. Analyzer and searchable text settings
- D. Semantic ranker profile
- E. Source/citation field
### Targets
- 1. Improves semantic relevance ranking
- 2. Enables nearest-neighbor similarity retrieval
- 3. Preserves citation/provenance for grounded responses
- 4. Supports tenant/date filtering constraints
- 5. Improves lexical recall and tokenization behavior

## Correct
A-2;B-4;C-5;D-1;E-3

## Explanation
Correct Answer: A-2;B-4;C-5;D-1;E-3 | Why Correct: Vector fields drive similarity search, metadata fields enforce policy filters, analyzers improve lexical recall, semantic rankers improve relevance ordering, and source fields preserve citations. | Why Others Are Wrong: Alternative mappings break either retrieval quality, policy filtering, or provenance guarantees. | Concept Anchor: Governed hybrid retrieval architecture.

## Rationale Links
[]

---

# Question 436

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_04::Q19
- version_id: batch_20260223_04::Q19::v6
- version_number: 6
- question_type: DragDropMatching
- section_number: 4
- subsection_refs: 4.3.3
- subsection_titles: Configure an Azure AI Search-based index store
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-05 00:17:26
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
A production RAG system must balance semantic relevance, lexical fallback, tenant/date policy filtering, and citation-grade provenance. Match each index design choice to its primary retrieval or governance role.

## Selection Instruction
Match each concept with its description.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### Items
- A. Vector field configuration
- B. Filterable metadata field
- C. Analyzer and searchable text settings
- D. Semantic ranker profile
- E. Source/citation field
### Targets
- 1. Improves semantic relevance ranking
- 2. Enables nearest-neighbor similarity retrieval
- 3. Preserves citation/provenance for grounded responses
- 4. Supports tenant/date filtering constraints
- 5. Improves lexical recall and tokenization behavior

## Correct
A-2;B-4;C-5;D-1;E-3

## Explanation
Correct Answer: A-2;B-4;C-5;D-1;E-3 | Why Correct: Vector fields drive similarity, metadata fields enforce filters, analyzers improve lexical recall, semantic rankers improve relevance, and source fields preserve citations. | Why Others Are Wrong: Mis-mappings weaken retrieval quality or governance guarantees. | Concept Anchor: Governed hybrid retrieval.

## Rationale Links
[]

---

# Question 437

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_04::Q2
- version_id: batch_20260223_04::Q2::v1
- version_number: 1
- question_type: HotspotCodeCompletion
- section_number: 3
- subsection_refs: 3.1.5
- subsection_titles: Define parameters for a job
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
```yaml
command: >-
  python train.py --batch_size ___1___
inputs:
  batch_size: 64
```

## Selection Instruction
Select the correct option for each placeholder.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### ___1___
- A. ${{outputs.batch_size}}
- B. ${{inputs.batch_size}}

## Correct
___1___=B

## Explanation
Correct Answer: ___1___=B | Why Correct: Job parameters are passed via declared `${{inputs.*}}` placeholders. | Why Others Are Wrong: Output placeholders do not bind runtime input values. | Concept Anchor: Job input parameter substitution.

## Rationale Links
[]

---

# Question 438

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_04::Q20
- version_id: batch_20260223_04::Q20::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 4
- subsection_refs: 4.1.1
- subsection_titles: Select and deploy a language model from the model catalog
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
Which deployment path best fits enterprise-managed real-time inferencing with minimal infrastructure burden?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Avoid deployment and use local prompt files; this partially addresses deploy supported model but misses one required constraint.
- B. Build custom serving stack on unmanaged VMs for every team; this partially addresses deploy supported model but misses one required constraint.
- C. Use batch endpoints for interactive chat-only workloads; this partially addresses deploy supported model but misses one required constraint.
- D. Deploy supported model-catalog asset to managed endpoint. with explicit validation checkpoints and operational safeguards.

## Correct
D

## Explanation
Correct Answer: D | Why Correct: Managed catalog-to-endpoint deployment provides scalable enterprise serving with less operational burden. | Why Others Are Wrong: B is costly and complex, C mismatches real-time use, D is not deployment. | Concept Anchor: Managed model deployment best fit.

## Rationale Links
[]

---

# Question 439

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_04::Q20
- version_id: batch_20260223_04::Q20::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 4
- subsection_refs: 4.1.1
- subsection_titles: Select and deploy a language model from the model catalog
- change_reason: iter3_round4_ssms_residual_closeout
- created_utc: 2026-03-08 11:49:26
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
Which deployment path best fits enterprise-managed real-time inferencing with minimal infrastructure burden? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk.

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Avoid deployment and use local prompt files; this partially addresses deploy supported model but misses one required constraint.
- B. Build custom serving stack on unmanaged VMs for every team; this partially addresses deploy supported model but misses one required constraint.
- C. Use batch endpoints for interactive chat-only workloads; this partially addresses deploy supported model but misses one required constraint.
- D. Deploy supported model-catalog asset to managed endpoint. with explicit validation checkpoints and operational safeguards.

## Correct
D

## Explanation
Correct Answer: D | Why Correct: Managed catalog-to-endpoint deployment provides scalable enterprise serving with less operational burden. | Why Others Are Wrong: B is costly and complex, C mismatches real-time use, D is not deployment. | Concept Anchor: Managed model deployment best fit.

## Rationale Links
[]

---

# Question 440

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_04::Q3
- version_id: batch_20260223_04::Q3::v1
- version_number: 1
- question_type: DragDropReorder
- section_number: 3
- subsection_refs: 3.2.2|3.2.3
- subsection_titles: Create a pipeline | Pass data between steps in a pipeline
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
Arrange the pipeline implementation flow.

## Selection Instruction
Drag and drop all options into the correct order.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Define component interfaces.
- B. Build pipeline graph.
- C. Bind component outputs to downstream inputs.
- D. Submit and monitor run.
- E. Promote artifact after validation.

## Correct
A>B>C>D>E

## Explanation
Correct Answer: A>B>C>D>E | Why Correct: Interfaces and graph come before explicit bindings, execution, and promotion. | Why Others Are Wrong: Other orders skip dependency-aware pipeline setup. | Concept Anchor: Pipeline authoring order.

## Rationale Links
[]

---

# Question 441

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_04::Q4
- version_id: batch_20260223_04::Q4::v1
- version_number: 1
- question_type: DragDropMatching
- section_number: 3
- subsection_refs: 3.3.1
- subsection_titles: Define the signature in the MLmodel file
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
Match each issue with the relevant signature outcome.

## Selection Instruction
Match each concept with its description.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### Items
- A. Wrong input column type
- B. Missing expected response field
- C. Early integration check
### Targets
- 1. Signature enforces expected input schema
- 2. Signature clarifies output contract
- 3. Signature helps pre-production validation

## Correct
A-1;B-2;C-3

## Explanation
Correct Answer: A-1 B-2 C-3 | Why Correct: Signature addresses input schema, output contract, and validation readiness. | Why Others Are Wrong: Mismatched pairs reduce contract reliability. | Concept Anchor: Signature-driven interface assurance.

## Rationale Links
[]

---

# Question 442

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_04::Q5
- version_id: batch_20260223_04::Q5::v1
- version_number: 1
- question_type: YesNo
- section_number: 3
- subsection_refs: 3.2.2
- subsection_titles: Create a pipeline
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
You have the following goal:
Create modular training orchestration with reusable components.

Proposed solution:
Place all preprocessing, training, and evaluation logic in one script job with no component boundaries.

Does the solution meet the goal?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- Yes
- No

## Correct
No

## Explanation
Correct Answer: No | Why Correct: Monolithic jobs conflict with reusable, modular component-based orchestration goals. | Why Others Are Wrong: Yes ignores the stated modularity objective. | Concept Anchor: Pipeline modular design.

## Rationale Links
[]

---

# Question 443

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_04::Q5
- version_id: batch_20260223_04::Q5::v2
- version_number: 2
- question_type: YesNo
- section_number: 3
- subsection_refs: 3.2.2
- subsection_titles: Create a pipeline
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:25:13
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
You have the following goal:
Create modular training orchestration with reusable components that can be versioned, tested independently, and composed across teams.

Proposed solution:
Place all preprocessing, training, and evaluation logic in one script job with no component boundaries and rely on comments to document reuse intent.

Does the solution meet the goal?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- Yes
- No

## Correct
No

## Explanation
Correct Answer: No | Why Correct: A monolithic script without component boundaries conflicts with reusable, testable, versioned orchestration design goals. | Why Others Are Wrong: A Yes answer ignores modularity and independent-step governance requirements. | Concept Anchor: Componentized pipeline architecture.

## Rationale Links
[]

---

# Question 444

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_04::Q6
- version_id: batch_20260223_04::Q6::v1
- version_number: 1
- question_type: MultiSelect
- section_number: 3
- subsection_refs: 3.1.1|3.1.5
- subsection_titles: Consume data in a job | Define parameters for a job
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
A job must consume training data that varies per run. Which approaches are correct?

## Selection Instruction
Select two answers.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Define a job input and pass `${{inputs.training_data}}` into command arguments.
- B. Parse the provided path argument in the training script.
- C. Hard-code `C:\\data\\train.csv` in production scripts.
- D. Copy files manually into containers for each run.

## Correct
A;B

## Explanation
Correct Answer: A B | Why Correct: Runtime data should be passed via declared inputs and parsed by script arguments. | Why Others Are Wrong: C and D are brittle and non-scalable practices. | Concept Anchor: Data input handling in command jobs.

## Rationale Links
[]

---

# Question 445

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_04::Q7
- version_id: batch_20260223_04::Q7::v1
- version_number: 1
- question_type: HotspotCodeCompletion
- section_number: 3
- subsection_refs: 3.1.5
- subsection_titles: Define parameters for a job
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
```yaml
command: >-
  python train.py --lr ___1___ --epochs ___2___
inputs:
  learning_rate: 0.001
  epochs: 10
```

## Selection Instruction
Select the correct option for each placeholder.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### ___1___
- A. ${{inputs.learning_rate}}
- B. ${{inputs.compute_name}}
- C. ${{outputs.learning_rate}}
### ___2___
- A. ${{outputs.epochs}}
- B. ${{inputs.epochs}}
- C. ${{inputs.training_epochs}}

## Correct
___1___=A;___2___=B

## Explanation
Correct Answer: ___1___=A ___2___=B | Why Correct: Both placeholders map to declared job inputs using `${{inputs.*}}`. | Why Others Are Wrong: Non-input placeholders do not resolve required values. | Concept Anchor: Multi-parameter command binding.

## Rationale Links
[]

---

# Question 446

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_04::Q8
- version_id: batch_20260223_04::Q8::v1
- version_number: 1
- question_type: DragDropReorder
- section_number: 3
- subsection_refs: 3.1.3|3.1.6
- subsection_titles: Configure an environment for a job run | Run a script as a job
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
Arrange the environment lifecycle for repeatable training.

## Selection Instruction
Drag and drop all options into the correct order.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Define environment dependencies. with explicit validation, observability evidence, and rollback checkpoints.
- B. Version and register environment. with explicit validation, observability evidence, and rollback checkpoints.
- C. Reference environment version in job spec. with explicit validation, observability evidence, and rollback checkpoints.
- D. Submit job run. with explicit validation, observability evidence, and rollback checkpoints.
- E. Record run metadata for traceability. with explicit validation, observability evidence, and rollback checkpoints.

## Correct
A>B>C>D>E

## Explanation
Correct Answer: A>B>C>D>E | Why Correct: Define, version, reference, run, and record is the reproducible environment lifecycle. | Why Others Are Wrong: Alternate orders break traceability or repeatability. | Concept Anchor: Environment-to-run lifecycle control.

## Rationale Links
[]

---

# Question 447

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_04::Q8
- version_id: batch_20260223_04::Q8::v2
- version_number: 2
- question_type: DragDropReorder
- section_number: 3
- subsection_refs: 3.1.3|3.1.6
- subsection_titles: Configure an environment for a job run | Run a script as a job
- change_reason: iter3_round5_lowparallel_residual_closeout
- created_utc: 2026-03-08 11:52:30
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
Arrange the environment lifecycle for repeatable training. Assume production controls require validation gates, observability, and rollback readiness at each step.

## Selection Instruction
Drag and drop all options into the correct order.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Define environment dependencies. with explicit validation, observability evidence, and rollback checkpoints.
- B. Version and register environment. with explicit validation, observability evidence, and rollback checkpoints.
- C. Reference environment version in job spec. with explicit validation, observability evidence, and rollback checkpoints.
- D. Submit job run. with explicit validation, observability evidence, and rollback checkpoints.
- E. Record run metadata for traceability. with explicit validation, observability evidence, and rollback checkpoints.

## Correct
A>B>C>D>E

## Explanation
Correct Answer: A>B>C>D>E | Why Correct: Define, version, reference, run, and record is the reproducible environment lifecycle. | Why Others Are Wrong: Alternate orders break traceability or repeatability. | Concept Anchor: Environment-to-run lifecycle control.

## Rationale Links
[]

---

# Question 448

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_04::Q9
- version_id: batch_20260223_04::Q9::v1
- version_number: 1
- question_type: MultiSelect
- section_number: 3
- subsection_refs: 3.3.1
- subsection_titles: Define the signature in the MLmodel file
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
Which controls reduce runtime payload errors after deployment?

## Selection Instruction
Select all that apply.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Validate scoring payloads against expected schema in testing.
- B. Remove input checks for lower latency.
- C. Define model signature in MLmodel.
- D. Require contract checks in deployment gates.

## Correct
A;C;D

## Explanation
Correct Answer: A C D | Why Correct: Signature plus schema validation and deployment gates reduce malformed request risk. | Why Others Are Wrong: C removes safeguards and increases runtime failures. | Concept Anchor: Inference contract enforcement.

## Rationale Links
[]

---

# Question 449

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_05::Q1
- version_id: batch_20260223_05::Q1::v1
- version_number: 1
- question_type: MultiSelect
- section_number: 1
- subsection_refs: 1.1.1
- subsection_titles: Identify the structure and format for datasets
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
Which steps are appropriate when preparing a tabular dataset with mixed data types and inconsistent labels?

## Selection Instruction
Select all that apply.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Normalize label encoding before training.
- B. Randomly drop columns with inferred type conflicts; this partially addresses normalize label encoding but misses one required constraint.
- C. Validate null handling for required target fields.
- D. Enforce a stable schema definition at ingestion.

## Correct
A;C;D

## Explanation
Correct Answer: A C D | Why Correct: Label normalization, schema stability, and target-field validation are core data-readiness controls. | Why Others Are Wrong: C is destructive and not a systematic fix. | Concept Anchor: Dataset consistency before training.

## Rationale Links
[]

---

# Question 450

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_05::Q10
- version_id: batch_20260223_05::Q10::v1
- version_number: 1
- question_type: DragDropReorder
- section_number: 2
- subsection_refs: 2.3.1|2.3.2|2.3.3|2.3.4
- subsection_titles: Select a sampling method | Define the search space | Define the primary metric | Define early termination options
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
Arrange the hyperparameter sweep setup sequence.

## Selection Instruction
Drag and drop all options into the correct order.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Choose sampling strategy. with explicit validation checkpoints and operational safeguards.
- B. Define search space. with traceability controls and rollback readiness.
- C. Select primary metric and objective direction.
- D. Configure early termination. with explicit validation checkpoints and operational safeguards.
- E. Execute sweep run. with traceability controls and rollback readiness.

## Correct
A>B>C>D>E

## Explanation
Correct Answer: A>B>C>D>E | Why Correct: Strategy, space, objective, termination, then execution is the correct setup flow. | Why Others Are Wrong: Reordered steps can misconfigure optimization or termination logic. | Concept Anchor: Hyperparameter sweep workflow.

## Rationale Links
[]

---

# Question 451

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_05::Q11
- version_id: batch_20260223_05::Q11::v1
- version_number: 1
- question_type: YesNo
- section_number: 2
- subsection_refs: 2.1.5
- subsection_titles: Evaluate an automated machine learning run, including responsible AI guidelines
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
You have the following goal:
Prevent promotion of models that underperform for specific user subgroups.

Proposed solution:
Add subgroup-level fairness checks to evaluation gates before deployment.

Does the solution meet the goal?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- Yes
- No

## Correct
Yes

## Explanation
Correct Answer: Yes | Why Correct: Subgroup fairness gates directly address underperformance risk before promotion. | Why Others Are Wrong: No would ignore responsible AI evaluation requirements. | Concept Anchor: Fairness-aware model gating.

## Rationale Links
[]

---

# Question 452

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_05::Q11
- version_id: batch_20260223_05::Q11::v2
- version_number: 2
- question_type: YesNo
- section_number: 2
- subsection_refs: 2.1.5
- subsection_titles: Evaluate an automated machine learning run, including responsible AI guidelines
- change_reason: iteration2_round7_targeted_weak_types
- created_utc: 2026-03-04 21:47:31
- author: iteration2-round7-weak-type-hardening
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
You have the following goal:
Prevent promotion of models that underperform for specific user subgroups without blocking healthy releases unnecessarily.

Proposed solution:
Require per-cohort minimum recall and disparity thresholds as release gates, and allow promotion only when any failing cohort has a documented mitigation or approved exception.

Does the solution meet the goal?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- Yes
- No

## Correct
Yes

## Explanation
Correct Answer: Yes | Why Correct: The proposal adds explicit subgroup-level gating and controlled exception handling, which aligns with pre-promotion fairness governance. | Why Others Are Wrong: A No response overlooks that the approach enforces subgroup safeguards while still allowing governed release decisions. | Concept Anchor: Fairness-aware model promotion policy.

## Rationale Links
[]

---

# Question 453

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_05::Q11
- version_id: batch_20260223_05::Q11::v3
- version_number: 3
- question_type: YesNo
- section_number: 2
- subsection_refs: 2.1.5
- subsection_titles: Evaluate an automated machine learning run, including responsible AI guidelines
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:03:51
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
You have the following goal:
Prevent promotion of models that underperform for specific user subgroups while keeping release decisions fast, auditable, and governed.

Proposed solution:
Require per-cohort minimum recall and disparity thresholds as release gates, and allow promotion only when failing cohorts have documented mitigations or approved exceptions.

Does the solution meet the goal?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- Yes
- No

## Correct
Yes

## Explanation
Correct Answer: Yes | Why Correct: The proposal adds explicit subgroup-level gating and controlled exception handling, which aligns with pre-promotion fairness governance. | Why Others Are Wrong: A No response overlooks that the approach enforces subgroup safeguards while still allowing governed release decisions. | Concept Anchor: Fairness-aware model promotion policy.

## Rationale Links
[]

---

# Question 454

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_05::Q11
- version_id: batch_20260223_05::Q11::v4
- version_number: 4
- question_type: YesNo
- section_number: 2
- subsection_refs: 2.1.5
- subsection_titles: Evaluate an automated machine learning run, including responsible AI guidelines
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:18:03
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
You have the following goal:
Prevent promotion of models that underperform for specific user subgroups while keeping release decisions fast, auditable, and governed across repeated release cycles and exception reviews.

Proposed solution:
Require per-cohort minimum recall and disparity thresholds as release gates, and allow promotion only when failing cohorts have documented mitigations or approved exceptions with owner sign-off.

Does the solution meet the goal?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- Yes
- No

## Correct
Yes

## Explanation
Correct Answer: Yes | Why Correct: The proposal enforces subgroup-level performance and disparity gates with controlled exception governance, which directly supports fair, auditable promotion decisions. | Why Others Are Wrong: A No answer ignores that both governance speed and subgroup protections are explicitly addressed. | Concept Anchor: Fairness-aware release gating.

## Rationale Links
[]

---

# Question 455

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_05::Q11
- version_id: batch_20260223_05::Q11::v5
- version_number: 5
- question_type: YesNo
- section_number: 2
- subsection_refs: 2.1.5
- subsection_titles: Evaluate an automated machine learning run, including responsible AI guidelines
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:25:13
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
You have the following goal:
Prevent promotion of models that underperform for specific user subgroups while keeping release decisions fast, auditable, and governed across repeated release cycles and exception reviews.

Proposed solution:
Require per-cohort minimum recall and disparity thresholds as release gates, and allow promotion only when failing cohorts have documented mitigations or approved exceptions with owner sign-off and review timestamps.

Does the solution meet the goal?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- Yes
- No

## Correct
Yes

## Explanation
Correct Answer: Yes | Why Correct: The proposal enforces subgroup-level quality gates and controlled exception governance, which directly supports fair and auditable promotion decisions under release pressure. | Why Others Are Wrong: A No answer ignores that the gate design explicitly covers both governance traceability and subgroup protections. | Concept Anchor: Fairness-aware release governance.

## Rationale Links
[]

---

# Question 456

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_05::Q12
- version_id: batch_20260223_05::Q12::v1
- version_number: 1
- question_type: MultiSelect
- section_number: 3
- subsection_refs: 3.1.3|3.1.6
- subsection_titles: Configure an environment for a job run | Run a script as a job
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
Which practices improve reproducibility of job runs?

## Selection Instruction
Select all that apply.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Install dependencies manually per run; this partially addresses reference immutable environment but misses one required constraint. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.
- B. Reference immutable environment versions in jobs. with traceability controls and rollback readiness.
- C. Pin package versions in environment definitions. with monitored quality gates and governance checks.
- D. Track environment specs in source control. with explicit validation checkpoints and operational safeguards.

## Correct
B;C;D

## Explanation
Correct Answer: B C D | Why Correct: Pinning, immutable references, and source control reduce environment drift. | Why Others Are Wrong: C creates non-repeatable runs. | Concept Anchor: Reproducible job environments.

## Rationale Links
[]

---

# Question 457

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_05::Q12
- version_id: batch_20260223_05::Q12::v2
- version_number: 2
- question_type: MultiSelect
- section_number: 3
- subsection_refs: 3.1.3|3.1.6
- subsection_titles: Configure an environment for a job run | Run a script as a job
- change_reason: iter3_round4_ssms_residual_closeout
- created_utc: 2026-03-08 11:49:26
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
Which practices improve reproducibility of job runs? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk.

## Selection Instruction
Select all that apply.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Install dependencies manually per run; this partially addresses reference immutable environment but misses one required constraint. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.
- B. Reference immutable environment versions in jobs. with traceability controls and rollback readiness.
- C. Pin package versions in environment definitions. with monitored quality gates and governance checks.
- D. Track environment specs in source control. with explicit validation checkpoints and operational safeguards.

## Correct
B;C;D

## Explanation
Correct Answer: B C D | Why Correct: Pinning, immutable references, and source control reduce environment drift. | Why Others Are Wrong: C creates non-repeatable runs. | Concept Anchor: Reproducible job environments.

## Rationale Links
[]

---

# Question 458

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_05::Q12
- version_id: batch_20260223_05::Q12::v3
- version_number: 3
- question_type: MultiSelect
- section_number: 3
- subsection_refs: 3.1.3|3.1.6
- subsection_titles: Configure an environment for a job run | Run a script as a job
- change_reason: iter3_round5_lowparallel_residual_closeout
- created_utc: 2026-03-08 11:52:30
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
Which practices improve reproducibility of job runs? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk.

## Selection Instruction
Select all that apply.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Install dependencies manually per run; this partially addresses reference immutable environment but misses one required constraint. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.
- B. Reference immutable environment versions in jobs. with traceability controls and rollback readiness.
- C. Pin package versions in environment definitions. with monitored quality gates and governance checks.
- D. Track environment specs in source control. with explicit validation checkpoints and operational safeguards.

## Correct
B;C;D

## Explanation
Correct Answer: B C D | Why Correct: Pinning, immutable references, and source control reduce environment drift. | Why Others Are Wrong: C creates non-repeatable runs. | Concept Anchor: Reproducible job environments.

## Rationale Links
[]

---

# Question 459

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_05::Q12
- version_id: batch_20260223_05::Q12::v4
- version_number: 4
- question_type: MultiSelect
- section_number: 3
- subsection_refs: 3.1.3|3.1.6
- subsection_titles: Configure an environment for a job run | Run a script as a job
- change_reason: iter3_round6_final12_closeout
- created_utc: 2026-03-08 11:54:01
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
Which practices improve reproducibility of job runs? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk. Decisions must remain valid across CI/CD promotion gates, rollback drills, and compliance audits.

## Selection Instruction
Select all that apply.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Install dependencies manually per run; this partially addresses reference immutable environment but misses one required constraint. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.
- B. Reference immutable environment versions in jobs. with traceability controls and rollback readiness.
- C. Pin package versions in environment definitions. with monitored quality gates and governance checks.
- D. Track environment specs in source control. with explicit validation checkpoints and operational safeguards.

## Correct
B;C;D

## Explanation
Correct Answer: B C D | Why Correct: Pinning, immutable references, and source control reduce environment drift. | Why Others Are Wrong: C creates non-repeatable runs. | Concept Anchor: Reproducible job environments.

## Rationale Links
[]

---

# Question 460

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_05::Q13
- version_id: batch_20260223_05::Q13::v1
- version_number: 1
- question_type: HotspotCodeCompletion
- section_number: 3
- subsection_refs: 3.1.5
- subsection_titles: Define parameters for a job
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
```yaml
command: >-
  python train.py --epochs ___1___ --lr ___2___
inputs:
  epochs: 20
  learning_rate: 0.0007
```

## Selection Instruction
Select the correct option for each placeholder.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### ___1___
- A. ${{outputs.epochs}}
- B. ${{inputs.epochs}}
- C. ${{inputs.compute_name}}
### ___2___
- A. ${{inputs.learning_rate}}
- B. ${{inputs.compute_name}}
- C. ${{outputs.learning_rate}}

## Correct
___1___=B;___2___=A

## Explanation
Correct Answer: ___1___=B ___2___=A | Why Correct: Command placeholders must map to declared input values. | Why Others Are Wrong: Output/unrelated placeholders do not bind required inputs. | Concept Anchor: Parameter binding in job YAML.

## Rationale Links
[]

---

# Question 461

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_05::Q14
- version_id: batch_20260223_05::Q14::v1
- version_number: 1
- question_type: DragDropMatching
- section_number: 3
- subsection_refs: 3.3.1
- subsection_titles: Define the signature in the MLmodel file
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
Match each deployment risk to the signature-related mitigation.

## Selection Instruction
Match each concept with its description.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### Items
- A. Wrong input type at scoring
- B. Unexpected output format for consumers
- C. Late-stage integration failures
### Targets
- 1. Signature enforces expected input schema
- 2. Signature documents expected output structure
- 3. Signature aids contract checks pre-release

## Correct
A-1;B-2;C-3

## Explanation
Correct Answer: A-1 B-2 C-3 | Why Correct: Signature constrains input schema, clarifies outputs, and supports release-time contract checks. | Why Others Are Wrong: Wrong mappings weaken interface reliability. | Concept Anchor: MLmodel signature contract.

## Rationale Links
[]

---

# Question 462

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_05::Q15
- version_id: batch_20260223_05::Q15::v1
- version_number: 1
- question_type: DragDropReorder
- section_number: 3
- subsection_refs: 3.2.2|3.2.3
- subsection_titles: Create a pipeline | Pass data between steps in a pipeline
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
Arrange the pipeline orchestration flow.

## Selection Instruction
Drag and drop all options into the correct order.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Define component interfaces.
- B. Build pipeline graph.
- C. Bind outputs to downstream inputs.
- D. Run and monitor pipeline.
- E. Register validated model artifact.

## Correct
A>B>C>D>E

## Explanation
Correct Answer: A>B>C>D>E | Why Correct: Interface definition and graph assembly precede bindings, execution, and registration. | Why Others Are Wrong: Other orders skip dependency-aware construction. | Concept Anchor: Pipeline orchestration sequence.

## Rationale Links
[]

---

# Question 463

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_05::Q16
- version_id: batch_20260223_05::Q16::v1
- version_number: 1
- question_type: MultiSelect
- section_number: 3
- subsection_refs: 3.1.1|3.1.5
- subsection_titles: Consume data in a job | Define parameters for a job
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
Which actions are correct for runtime data input handling?

## Selection Instruction
Select two answers.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Pass `${{inputs.training_data}}` through command arguments. with explicit validation checkpoints and operational safeguards.
- B. Parse data path argument inside script. with traceability controls and rollback readiness. with explicit constraints for reproducibility, traceability, and rollback safety.
- C. Hard-code local file paths for production jobs; this partially addresses pass inputs training but misses one required constraint. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.
- D. Copy files manually into containers each run; this partially addresses pass inputs training but misses one required constraint. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.

## Correct
A;B

## Explanation
Correct Answer: A B | Why Correct: Runtime data inputs should be passed explicitly and parsed by script logic. | Why Others Are Wrong: C and D are brittle/non-scalable operational patterns. | Concept Anchor: Runtime data input handling.

## Rationale Links
[]

---

# Question 464

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_05::Q16
- version_id: batch_20260223_05::Q16::v2
- version_number: 2
- question_type: MultiSelect
- section_number: 3
- subsection_refs: 3.1.1|3.1.5
- subsection_titles: Consume data in a job | Define parameters for a job
- change_reason: iter3_round4_ssms_residual_closeout
- created_utc: 2026-03-08 11:49:26
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
Which actions are correct for runtime data input handling? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk.

## Selection Instruction
Select two answers.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Pass `${{inputs.training_data}}` through command arguments. with explicit validation checkpoints and operational safeguards.
- B. Parse data path argument inside script. with traceability controls and rollback readiness. with explicit constraints for reproducibility, traceability, and rollback safety.
- C. Hard-code local file paths for production jobs; this partially addresses pass inputs training but misses one required constraint. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.
- D. Copy files manually into containers each run; this partially addresses pass inputs training but misses one required constraint. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.

## Correct
A;B

## Explanation
Correct Answer: A B | Why Correct: Runtime data inputs should be passed explicitly and parsed by script logic. | Why Others Are Wrong: C and D are brittle/non-scalable operational patterns. | Concept Anchor: Runtime data input handling.

## Rationale Links
[]

---

# Question 465

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_05::Q16
- version_id: batch_20260223_05::Q16::v3
- version_number: 3
- question_type: MultiSelect
- section_number: 3
- subsection_refs: 3.1.1|3.1.5
- subsection_titles: Consume data in a job | Define parameters for a job
- change_reason: iter3_round5_lowparallel_residual_closeout
- created_utc: 2026-03-08 11:52:30
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
Which actions are correct for runtime data input handling? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk.

## Selection Instruction
Select two answers.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Pass `${{inputs.training_data}}` through command arguments. with explicit validation checkpoints and operational safeguards.
- B. Parse data path argument inside script. with traceability controls and rollback readiness. with explicit constraints for reproducibility, traceability, and rollback safety.
- C. Hard-code local file paths for production jobs; this partially addresses pass inputs training but misses one required constraint. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.
- D. Copy files manually into containers each run; this partially addresses pass inputs training but misses one required constraint. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.

## Correct
A;B

## Explanation
Correct Answer: A B | Why Correct: Runtime data inputs should be passed explicitly and parsed by script logic. | Why Others Are Wrong: C and D are brittle/non-scalable operational patterns. | Concept Anchor: Runtime data input handling.

## Rationale Links
[]

---

# Question 466

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_05::Q16
- version_id: batch_20260223_05::Q16::v4
- version_number: 4
- question_type: MultiSelect
- section_number: 3
- subsection_refs: 3.1.1|3.1.5
- subsection_titles: Consume data in a job | Define parameters for a job
- change_reason: iter3_round6_final12_closeout
- created_utc: 2026-03-08 11:54:01
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
Which actions are correct for runtime data input handling? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk. Decisions must remain valid across CI/CD promotion gates, rollback drills, and compliance audits.

## Selection Instruction
Select two answers.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Pass `${{inputs.training_data}}` through command arguments. with explicit validation checkpoints and operational safeguards.
- B. Parse data path argument inside script. with traceability controls and rollback readiness. with explicit constraints for reproducibility, traceability, and rollback safety.
- C. Hard-code local file paths for production jobs; this partially addresses pass inputs training but misses one required constraint. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.
- D. Copy files manually into containers each run; this partially addresses pass inputs training but misses one required constraint. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.

## Correct
A;B

## Explanation
Correct Answer: A B | Why Correct: Runtime data inputs should be passed explicitly and parsed by script logic. | Why Others Are Wrong: C and D are brittle/non-scalable operational patterns. | Concept Anchor: Runtime data input handling.

## Rationale Links
[]

---

# Question 467

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_05::Q16
- version_id: batch_20260223_05::Q16::v5
- version_number: 5
- question_type: MultiSelect
- section_number: 3
- subsection_refs: 3.1.1|3.1.5
- subsection_titles: Consume data in a job | Define parameters for a job
- change_reason: iter3_round7_final9_closeout
- created_utc: 2026-03-08 12:13:28
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
Which actions are correct for runtime data input handling? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk. Decisions must remain valid across CI/CD promotion gates, rollback drills, and compliance audits. Choose the option set that satisfies all constraints while preserving reproducibility and rollback safety.

## Selection Instruction
Select two answers.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Pass `${{inputs.training_data}}` through command arguments. with explicit validation checkpoints and operational safeguards.
- B. Parse data path argument inside script. with traceability controls and rollback readiness. with explicit constraints for reproducibility, traceability, and rollback safety.
- C. Hard-code local file paths for production jobs; this partially addresses pass inputs training but misses one required constraint. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.
- D. Copy files manually into containers each run; this partially addresses pass inputs training but misses one required constraint. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.

## Correct
A;B

## Explanation
Correct Answer: A B | Why Correct: Runtime data inputs should be passed explicitly and parsed by script logic. | Why Others Are Wrong: C and D are brittle/non-scalable operational patterns. | Concept Anchor: Runtime data input handling.

## Rationale Links
[]

---

# Question 468

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_05::Q17
- version_id: batch_20260223_05::Q17::v1
- version_number: 1
- question_type: MultiSelect
- section_number: 4
- subsection_refs: 4.3.1
- subsection_titles: Prepare data for RAG, including cleaning, chunking, and embedding
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
Which steps are required before retrieval quality evaluation?

## Selection Instruction
Select all that apply.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Clean/normalize source text. with explicit validation checkpoints and operational safeguards.
- B. Remove provenance identifiers; this partially addresses clean normalize source but misses one required constraint.
- C. Generate embeddings for chunks. with monitored quality gates and governance checks.
- D. Chunk documents with metadata retained. with explicit validation checkpoints and operational safeguards.

## Correct
A;C;D

## Explanation
Correct Answer: A C D | Why Correct: Cleaning, chunking+metadata, and embeddings are core RAG preparation steps. | Why Others Are Wrong: D harms citation and traceability. | Concept Anchor: RAG preparation pipeline.

## Rationale Links
[]

---

# Question 469

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_05::Q17
- version_id: batch_20260223_05::Q17::v2
- version_number: 2
- question_type: MultiSelect
- section_number: 4
- subsection_refs: 4.3.1
- subsection_titles: Prepare data for RAG, including cleaning, chunking, and embedding
- change_reason: iter3_round4_ssms_residual_closeout
- created_utc: 2026-03-08 11:49:26
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
Which steps are required before retrieval quality evaluation? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk.

## Selection Instruction
Select all that apply.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Clean/normalize source text. with explicit validation checkpoints and operational safeguards.
- B. Remove provenance identifiers; this partially addresses clean normalize source but misses one required constraint.
- C. Generate embeddings for chunks. with monitored quality gates and governance checks.
- D. Chunk documents with metadata retained. with explicit validation checkpoints and operational safeguards.

## Correct
A;C;D

## Explanation
Correct Answer: A C D | Why Correct: Cleaning, chunking+metadata, and embeddings are core RAG preparation steps. | Why Others Are Wrong: D harms citation and traceability. | Concept Anchor: RAG preparation pipeline.

## Rationale Links
[]

---

# Question 470

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_05::Q18
- version_id: batch_20260223_05::Q18::v1
- version_number: 1
- question_type: HotspotCodeCompletion
- section_number: 4
- subsection_refs: 4.3.3
- subsection_titles: Configure an Azure AI Search-based index store
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
```json
{
  "name": "region",
  "type": "Edm.String",
  "___1___": true
}
```

## Selection Instruction
Select the correct option for each placeholder.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### ___1___
- A. vectorOnly
- B. filterable

## Correct
___1___=B

## Explanation
Correct Answer: ___1___=B | Why Correct: Structured metadata filtering requires `filterable` field configuration. | Why Others Are Wrong: B is not the capability used for metadata filter queries. | Concept Anchor: Azure AI Search metadata filtering.

## Rationale Links
[]

---

# Question 471

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_05::Q18
- version_id: batch_20260223_05::Q18::v2
- version_number: 2
- question_type: HotspotCodeCompletion
- section_number: 4
- subsection_refs: 4.3.3
- subsection_titles: Configure an Azure AI Search-based index store
- change_reason: session25_gap_5_7_nonhard
- created_utc: 2026-03-05 08:57:47
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
```json { "name": "region", "type": "Edm.String", "___1___": true } ```. Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Pick the completion that enforces required behavior for robust pipeline and endpoint execution.

## Selection Instruction
Select the correct option for each placeholder.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### ___1___
- A. vectorOnly
- B. filterable

## Correct
___1___=B

## Explanation
Correct Answer: ___1___=B | Why Correct: Structured metadata filtering requires `filterable` field configuration. | Why Others Are Wrong: B is not the capability used for metadata filter queries. | Concept Anchor: Azure AI Search metadata filtering.

## Rationale Links
[]

---

# Question 472

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_05::Q18
- version_id: batch_20260223_05::Q18::v3
- version_number: 3
- question_type: HotspotCodeCompletion
- section_number: 4
- subsection_refs: 4.3.3
- subsection_titles: Configure an Azure AI Search-based index store
- change_reason: iter3_round2_td_retirement_hotspot
- created_utc: 2026-03-07 11:11:04
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
```json { "name": "region", "type": "Edm.String", "___1___": true } ```. Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Pick the completion that enforces required behavior for robust pipeline and endpoint execution.

## Selection Instruction
Select the correct option for each placeholder.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### ___1___
- A. vectorOnly
- B. filterable

## Correct
___1___=B

## Explanation
Correct Answer: ___1___=B | Why Correct: Structured metadata filtering requires `filterable` field configuration. | Why Others Are Wrong: B is not the capability used for metadata filter queries. | Concept Anchor: Azure AI Search metadata filtering.

## Rationale Links
[]

---

# Question 473

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_05::Q19
- version_id: batch_20260223_05::Q19::v1
- version_number: 1
- question_type: DragDropMatching
- section_number: 4
- subsection_refs: 4.1.2
- subsection_titles: Compare language models using benchmarks
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
Match each criterion to its strongest purpose.

## Selection Instruction
Match each concept with its description.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### Items
- A. Task-relevant benchmark score
- B. Safety evaluation evidence
- C. Cost/latency profile
### Targets
- 1. Indicates workload fit
- 2. Indicates risk profile for deployment
- 3. Indicates operational feasibility

## Correct
A-1;B-2;C-3

## Explanation
Correct Answer: A-1 B-2 C-3 | Why Correct: Benchmark fit, safety evidence, and cost/latency each map to selection feasibility dimensions. | Why Others Are Wrong: Misaligned mappings distort model-selection criteria. | Concept Anchor: Benchmark-led model comparison.

## Rationale Links
[]

---

# Question 474

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_05::Q2
- version_id: batch_20260223_05::Q2::v1
- version_number: 1
- question_type: HotspotCodeCompletion
- section_number: 1
- subsection_refs: 1.1.2
- subsection_titles: Determine the compute specifications for machine learning workloads
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
```yaml
compute:
  notebook: ___1___
  training: ___2___
```

## Selection Instruction
Select the correct option for each placeholder.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### ___1___
- A. online endpoint
- B. compute instance
### ___2___
- A. autoscaling compute cluster
- B. local laptop only

## Correct
___1___=B;___2___=A

## Explanation
Correct Answer: ___1___=B ___2___=A | Why Correct: Interactive development maps to compute instance, while scalable training maps to autoscaling cluster. | Why Others Are Wrong: Endpoint/laptop choices do not meet production training requirements. | Concept Anchor: Workload-aligned compute selection.

## Rationale Links
[]

---

# Question 475

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_05::Q2
- version_id: batch_20260223_05::Q2::v2
- version_number: 2
- question_type: HotspotCodeCompletion
- section_number: 1
- subsection_refs: 1.1.2
- subsection_titles: Determine the compute specifications for machine learning workloads
- change_reason: session25_gap_5_7_nonhard
- created_utc: 2026-03-05 08:57:47
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
```yaml compute: notebook: ___1___ training: ___2___ ```. Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Pick the completion that enforces required behavior for robust pipeline and endpoint execution.

## Selection Instruction
Select the correct option for each placeholder.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### ___1___
- A. online endpoint
- B. compute instance
### ___2___
- A. autoscaling compute cluster
- B. local laptop only

## Correct
___1___=B;___2___=A

## Explanation
Correct Answer: ___1___=B ___2___=A | Why Correct: Interactive development maps to compute instance, while scalable training maps to autoscaling cluster. | Why Others Are Wrong: Endpoint/laptop choices do not meet production training requirements. | Concept Anchor: Workload-aligned compute selection.

## Rationale Links
[]

---

# Question 476

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_05::Q2
- version_id: batch_20260223_05::Q2::v3
- version_number: 3
- question_type: HotspotCodeCompletion
- section_number: 1
- subsection_refs: 1.1.2
- subsection_titles: Determine the compute specifications for machine learning workloads
- change_reason: iter3_round2_td_retirement_hotspot
- created_utc: 2026-03-07 11:11:04
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
```yaml compute: notebook: ___1___ training: ___2___ ```. Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Pick the completion that enforces required behavior for robust pipeline and endpoint execution.

## Selection Instruction
Select the correct option for each placeholder.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### ___1___
- A. online endpoint
- B. compute instance
### ___2___
- A. autoscaling compute cluster
- B. local laptop only

## Correct
___1___=B;___2___=A

## Explanation
Correct Answer: ___1___=B ___2___=A | Why Correct: Interactive development maps to compute instance, while scalable training maps to autoscaling cluster. | Why Others Are Wrong: Endpoint/laptop choices do not meet production training requirements. | Concept Anchor: Workload-aligned compute selection.

## Rationale Links
[]

---

# Question 477

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_05::Q20
- version_id: batch_20260223_05::Q20::v1
- version_number: 1
- question_type: DragDropReorder
- section_number: 4
- subsection_refs: 4.2.2|4.2.5
- subsection_titles: Define and track prompt variants | Use tracing to evaluate your flow
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
Arrange the prompt-variant rollout process.

## Selection Instruction
Drag and drop all options into the correct order.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Define baseline and candidate prompts.
- B. Hold model/deployment parameters constant.
- C. Run evaluation set and collect traces.
- D. Choose candidate based on evidence.
- E. Deploy and monitor outcomes.

## Correct
A>B>C>D>E

## Explanation
Correct Answer: A>B>C>D>E | Why Correct: Controlled variant design, fixed settings, trace evidence, decision, then monitored rollout is best practice. | Why Others Are Wrong: Reordering introduces confounds or skips governance gates. | Concept Anchor: Prompt variant rollout discipline.

## Rationale Links
[]

---

# Question 478

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_05::Q3
- version_id: batch_20260223_05::Q3::v1
- version_number: 1
- question_type: DragDropMatching
- section_number: 1
- subsection_refs: 1.2.2
- subsection_titles: Create and manage datastores
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
Match each datastore security approach to its characteristic.

## Selection Instruction
Match each concept with its description.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### Items
- A. Managed identity + RBAC
- B. Embedded storage key in YAML
- C. Per-run manual SAS token
### Targets
- 1. Centralized credential governance with least secret sprawl
- 2. High secret leakage and rotation burden
- 3. Operationally brittle token handling

## Correct
A-1;B-2;C-3

## Explanation
Correct Answer: A-1 B-2 C-3 | Why Correct: Managed identity centralizes governance, embedded keys create leakage risk, and manual SAS is operationally brittle. | Why Others Are Wrong: Incorrect mappings misstate security and operations trade-offs. | Concept Anchor: Datastore authentication patterns.

## Rationale Links
[]

---

# Question 479

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_05::Q4
- version_id: batch_20260223_05::Q4::v1
- version_number: 1
- question_type: YesNo
- section_number: 1
- subsection_refs: 1.2.4
- subsection_titles: Set up Git integration for source control
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
You have the following goal:
Trace each trained model to an exact reviewed source revision.

Proposed solution:
Use pull requests and store the commit SHA in run metadata.

Does the solution meet the goal?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- Yes
- No

## Correct
Yes

## Explanation
Correct Answer: Yes | Why Correct: PR controls plus commit SHA logging directly support code-to-model traceability. | Why Others Are Wrong: No ignores explicit lineage capture. | Concept Anchor: Source control traceability.

## Rationale Links
[]

---

# Question 480

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_05::Q5
- version_id: batch_20260223_05::Q5::v1
- version_number: 1
- question_type: DragDropReorder
- section_number: 1
- subsection_refs: 1.1.1|1.2.2
- subsection_titles: Identify the structure and format for datasets | Create and manage datastores
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
Arrange the data-readiness flow before training jobs.

## Selection Instruction
Drag and drop all options into the correct order.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Register datastore access using managed identity or approved credential scope.
- B. Ingest source extracts and run profiling for nulls, skew, and outlier patterns.
- C. Define target-label semantics and explicitly exclude leakage-prone fields.
- D. Apply cleaning/encoding transformations and publish a versioned curated data asset.
- E. Validate train/validation split strategy and lock asset version for the run.

## Correct
A>B>C>D>E

## Explanation
Correct Answer: A>B>C>D>E | Why Correct: Secure access precedes ingestion, followed by normalization, validation, then training execution. | Why Others Are Wrong: Other orders either skip prerequisites or invert dependencies. | Concept Anchor: Data onboarding pipeline order.

## Rationale Links
[]

---

# Question 481

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_05::Q5
- version_id: batch_20260223_05::Q5::v2
- version_number: 2
- question_type: DragDropReorder
- section_number: 1
- subsection_refs: 1.1.1|1.2.2
- subsection_titles: Identify the structure and format for datasets | Create and manage datastores
- change_reason: iteration2_round7_targeted_weak_types
- created_utc: 2026-03-04 21:47:31
- author: iteration2-round7-weak-type-hardening
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
Before launching training jobs, your team must guarantee secure data access, detect quality issues, prevent label leakage, and preserve reproducibility through versioned assets. Arrange the data-readiness flow.

## Selection Instruction
Drag and drop all options into the correct order.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Register datastore access using managed identity or approved credential scope.
- B. Ingest source extracts and run profiling for nulls, skew, and outlier patterns.
- C. Define target-label semantics and explicitly exclude leakage-prone fields.
- D. Apply cleaning/encoding transformations and publish a versioned curated data asset.
- E. Validate train/validation split strategy and lock asset version for the run.

## Correct
A>B>C>D>E

## Explanation
Correct Answer: A>B>C>D>E | Why Correct: Secure access and profiling precede leakage controls, then transformation/versioning, followed by split validation and run-locking for reproducibility. | Why Others Are Wrong: Out-of-order flows either transform unvalidated data or postpone critical leakage controls. | Concept Anchor: Data preparation and governed asset workflow.

## Rationale Links
[]

---

# Question 482

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_05::Q6
- version_id: batch_20260223_05::Q6::v1
- version_number: 1
- question_type: MultiSelect
- section_number: 1
- subsection_refs: 1.2.2|1.2.4
- subsection_titles: Create and manage datastores | Set up Git integration for source control
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
Which actions strengthen governance and reproducibility for data access configuration?

## Selection Instruction
Select two answers.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Store long-lived account keys directly in notebooks for convenience.
- B. Use RBAC-based datastore authentication for least-privilege access.
- C. Version datastore and pipeline definitions in source control.
- D. Copy secrets manually into each script to avoid shared configs.

## Correct
B;C

## Explanation
Correct Answer: B C | Why Correct: RBAC auth plus source-controlled configs improve governance and reproducibility. | Why Others Are Wrong: C and D are weak manual-secret practices. | Concept Anchor: Governed data-access configuration.

## Rationale Links
[]

---

# Question 483

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_05::Q7
- version_id: batch_20260223_05::Q7::v1
- version_number: 1
- question_type: MultiSelect
- section_number: 2
- subsection_refs: 2.1.1|2.1.4
- subsection_titles: Use automated machine learning for tabular data | Select and understand training options, including preprocessing and algorithms
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
For an imbalanced binary classification task, which choices are appropriate?

## Selection Instruction
Select two answers.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Use an imbalance-aware metric. with explicit validation checkpoints and operational safeguards.
- B. Switch to regression to simplify evaluation; this partially addresses imbalance aware metric but misses one required constraint.
- C. Disable validation split; this partially addresses imbalance aware metric but misses one required constraint.
- D. Configure classification task type. with explicit validation checkpoints and operational safeguards.

## Correct
A;D

## Explanation
Correct Answer: A D | Why Correct: Imbalanced tabular tasks require classification setup with suitable metric selection. | Why Others Are Wrong: C and D undermine valid model evaluation. | Concept Anchor: AutoML task/metric alignment.

## Rationale Links
[]

---

# Question 484

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_05::Q7
- version_id: batch_20260223_05::Q7::v2
- version_number: 2
- question_type: MultiSelect
- section_number: 2
- subsection_refs: 2.1.1|2.1.4
- subsection_titles: Use automated machine learning for tabular data | Select and understand training options, including preprocessing and algorithms
- change_reason: iter3_round4_ssms_residual_closeout
- created_utc: 2026-03-08 11:49:26
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
For an imbalanced binary classification task, which choices are appropriate? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk.

## Selection Instruction
Select two answers.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Use an imbalance-aware metric. with explicit validation checkpoints and operational safeguards.
- B. Switch to regression to simplify evaluation; this partially addresses imbalance aware metric but misses one required constraint.
- C. Disable validation split; this partially addresses imbalance aware metric but misses one required constraint.
- D. Configure classification task type. with explicit validation checkpoints and operational safeguards.

## Correct
A;D

## Explanation
Correct Answer: A D | Why Correct: Imbalanced tabular tasks require classification setup with suitable metric selection. | Why Others Are Wrong: C and D undermine valid model evaluation. | Concept Anchor: AutoML task/metric alignment.

## Rationale Links
[]

---

# Question 485

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_05::Q8
- version_id: batch_20260223_05::Q8::v1
- version_number: 1
- question_type: DragDropMatching
- section_number: 2
- subsection_refs: 2.2.4
- subsection_titles: Retrieve features from a feature store to train a model
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
Match each feature-store concept with its role.

## Selection Instruction
Match each concept with its description.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### Items
- A. Retrieval specification
- B. Point-in-time join
- C. Offline feature set
### Targets
- 1. Defines which features and transformations are fetched for a training scenario.
- 2. Aligns features to event timestamps to prevent future-data leakage.
- 3. Materialized table used as model-training input.

## Correct
A-1;B-2;C-3

## Explanation
Correct Answer: A-1 B-2 C-3 | Why Correct: Retrieval spec defines logic, point-in-time avoids leakage, offline set supports training. | Why Others Are Wrong: Incorrect pairs break temporal correctness and feature semantics. | Concept Anchor: Feature store retrieval design.

## Rationale Links
[]

---

# Question 486

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_05::Q8
- version_id: batch_20260223_05::Q8::v2
- version_number: 2
- question_type: DragDropMatching
- section_number: 2
- subsection_refs: 2.2.4
- subsection_titles: Retrieve features from a feature store to train a model
- change_reason: iteration2_missing_options_payload_repair
- created_utc: 2026-03-04 21:40:45
- author: iteration2-missing-options-fix
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
Match each feature-store concept with its role.

## Selection Instruction
Match each concept with its description.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### Items
- A. Retrieval specification
- B. Point-in-time join
- C. Offline feature set
### Targets
- 1. Defines which features and transformations are fetched for a training scenario.
- 2. Aligns features to event timestamps to prevent future-data leakage.
- 3. Materialized table used as model-training input.

## Correct
A-1;B-2;C-3

## Explanation
Correct Answer: A-1 B-2 C-3 | Why Correct: Retrieval spec defines logic, point-in-time avoids leakage, offline set supports training. | Why Others Are Wrong: Incorrect pairs break temporal correctness and feature semantics. | Concept Anchor: Feature store retrieval design.

## Rationale Links
[]

---

# Question 487

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_05::Q9
- version_id: batch_20260223_05::Q9::v1
- version_number: 1
- question_type: HotspotCodeCompletion
- section_number: 2
- subsection_refs: 2.3.2|2.3.3
- subsection_titles: Define the search space | Define the primary metric
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
```python
sweep = {
  "search_space": {"lr": ___1___},
  "primary_metric": ___2___
}
```

## Selection Instruction
Select the correct option for each placeholder.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### ___1___
- A. "random"
- B. "grid"
### ___2___
- A. {"uniform": [0.0001, 0.01]}
- B. {"choice": [0.001]}
### ___3___
- A. "validation_auc"
- B. "training_loss"

## Correct
___1___=B;___2___=A

## Explanation
Correct Answer: ___1___=B ___2___=A | Why Correct: Useful sweeps need real search diversity and a valid optimization metric. | Why Others Are Wrong: Single-value space and random labels reduce optimization quality. | Concept Anchor: Sweep configuration quality.

## Rationale Links
[]

---

# Question 488

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_05::Q9
- version_id: batch_20260223_05::Q9::v2
- version_number: 2
- question_type: HotspotCodeCompletion
- section_number: 2
- subsection_refs: 2.3.2|2.3.3
- subsection_titles: Define the search space | Define the primary metric
- change_reason: iteration2_round7_targeted_weak_types
- created_utc: 2026-03-04 21:47:31
- author: iteration2-round7-weak-type-hardening
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
```python
sweep = {
  "sampling_algorithm": ___1___,
  "search_space": {"lr": ___2___},
  "objective": {"primary_metric": ___3___, "goal": "Maximize"}
}
```

## Selection Instruction
Select the correct option for each placeholder.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### ___1___
- A. "random"
- B. "grid"
### ___2___
- A. {"uniform": [0.0001, 0.01]}
- B. {"choice": [0.001]}
### ___3___
- A. "validation_auc"
- B. "training_loss"

## Correct
___1___=A;___2___=A;___3___=A

## Explanation
Correct Answer: ___1___=A ___2___=A ___3___=A | Why Correct: Random sampling plus a continuous LR range supports useful exploration, and validation AUC aligns with imbalanced classification ranking quality. | Why Others Are Wrong: Single-point choice under-explores LR, and training loss is not the target deployment ranking metric. | Concept Anchor: Sweep configuration and objective alignment.

## Rationale Links
[]

---

# Question 489

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_06::Q1
- version_id: batch_20260223_06::Q1::v1
- version_number: 1
- question_type: MultiSelect
- section_number: 1
- subsection_refs: 1.1.1
- subsection_titles: Identify the structure and format for datasets
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_answer_key.csv

## Stem
Which steps improve supervised tabular data readiness before training?

## Selection Instruction
Select all that apply.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Convert all numeric columns to free text.
- B. Validate schema and feature data types.
- C. Handle missing target rows according to policy.
- D. Normalize label values into a consistent encoding.

## Correct
B;C;D

## Explanation
Correct Answer: B C D | Why Correct: Stable label encoding, schema validation, and target null handling are required preparation controls. | Why Others Are Wrong: C removes numeric meaning and harms model readiness. | Concept Anchor: Tabular data readiness for supervised ML.

## Rationale Links
[]

---

# Question 490

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_06::Q10
- version_id: batch_20260223_06::Q10::v1
- version_number: 1
- question_type: DragDropMatching
- section_number: 2
- subsection_refs: 2.2.4
- subsection_titles: Retrieve features from a feature store to train a model
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_answer_key.csv

## Stem
Match each feature-store concept with its purpose.

## Selection Instruction
Match each concept with its description.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### Items
- A. Retrieval specification
- B. Point-in-time join
- C. Offline feature set
### Targets
- 1. Defines which features and transformations are fetched for a training scenario.
- 2. Aligns features to event timestamps to prevent future-data leakage.
- 3. Materialized table used as model-training input.

## Correct
A-1;B-2;C-3

## Explanation
Correct Answer: A-1 B-2 C-3 | Why Correct: Retrieval specs define logic, point-in-time prevents leakage, offline set is training-ready output. | Why Others Are Wrong: Swapped mappings break temporal and semantic correctness. | Concept Anchor: Feature store retrieval semantics.

## Rationale Links
[]

---

# Question 491

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_06::Q10
- version_id: batch_20260223_06::Q10::v2
- version_number: 2
- question_type: DragDropMatching
- section_number: 2
- subsection_refs: 2.2.4
- subsection_titles: Retrieve features from a feature store to train a model
- change_reason: iteration2_missing_options_payload_repair
- created_utc: 2026-03-04 21:40:45
- author: iteration2-missing-options-fix
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_answer_key.csv

## Stem
Match each feature-store concept with its purpose.

## Selection Instruction
Match each concept with its description.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### Items
- A. Retrieval specification
- B. Point-in-time join
- C. Offline feature set
### Targets
- 1. Defines which features and transformations are fetched for a training scenario.
- 2. Aligns features to event timestamps to prevent future-data leakage.
- 3. Materialized table used as model-training input.

## Correct
A-1;B-2;C-3

## Explanation
Correct Answer: A-1 B-2 C-3 | Why Correct: Retrieval specs define logic, point-in-time prevents leakage, offline set is training-ready output. | Why Others Are Wrong: Swapped mappings break temporal and semantic correctness. | Concept Anchor: Feature store retrieval semantics.

## Rationale Links
[]

---

# Question 492

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_06::Q11
- version_id: batch_20260223_06::Q11::v1
- version_number: 1
- question_type: DragDropReorder
- section_number: 2
- subsection_refs: 2.3.1|2.3.2|2.3.3|2.3.4
- subsection_titles: Select a sampling method | Define the search space | Define the primary metric | Define early termination options
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_answer_key.csv

## Stem
Arrange the sweep setup flow.

## Selection Instruction
Drag and drop all options into the correct order.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Define optimization metric and objective direction aligned to business risk.
- B. Constrain search space to realistic ranges and invalid-combination guards.
- C. Choose sampling strategy and early-termination policy for budget-aware exploration.
- D. Set compute parallelism and trial budget limits.
- E. Submit sweep and compare trial telemetry before selecting promoted run.

## Correct
A>B>C>D>E

## Explanation
Correct Answer: A>B>C>D>E | Why Correct: Strategy, space, objective, termination, then execution is the standard sweep design flow. | Why Others Are Wrong: Reordered setups can misconfigure optimization behavior. | Concept Anchor: Hyperparameter tuning workflow.

## Rationale Links
[]

---

# Question 493

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_06::Q11
- version_id: batch_20260223_06::Q11::v2
- version_number: 2
- question_type: DragDropReorder
- section_number: 2
- subsection_refs: 2.3.1|2.3.2|2.3.3|2.3.4
- subsection_titles: Select a sampling method | Define the search space | Define the primary metric | Define early termination options
- change_reason: iteration2_round7_targeted_weak_types
- created_utc: 2026-03-04 21:47:31
- author: iteration2-round7-weak-type-hardening
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_answer_key.csv

## Stem
A team is configuring a sweep for imbalanced classification under a limited compute budget. They need reproducible search coverage, early pruning of weak trials, and a business-aligned objective. Arrange the sweep setup flow in the most defensible order.

## Selection Instruction
Drag and drop all options into the correct order.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Define optimization metric and objective direction aligned to business risk.
- B. Constrain search space to realistic ranges and invalid-combination guards.
- C. Choose sampling strategy and early-termination policy for budget-aware exploration.
- D. Set compute parallelism and trial budget limits.
- E. Submit sweep and compare trial telemetry before selecting promoted run.

## Correct
A>B>C>D>E

## Explanation
Correct Answer: A>B>C>D>E | Why Correct: Objective alignment must be explicit before defining feasible search bounds, sampling/pruning strategy, resource limits, and final trial comparison. | Why Others Are Wrong: Reordered sequences risk optimizing the wrong metric or wasting trials before constraints are set. | Concept Anchor: Hyperparameter sweep design in Azure ML.

## Rationale Links
[]

---

# Question 494

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_06::Q12
- version_id: batch_20260223_06::Q12::v1
- version_number: 1
- question_type: YesNo
- section_number: 2
- subsection_refs: 2.1.5
- subsection_titles: Evaluate an automated machine learning run, including responsible AI guidelines
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_answer_key.csv

## Stem
You have the following goal:
Block promotion when subgroup performance is unacceptable.

Proposed solution:
Add subgroup-level fairness checks as release gates.

Does the solution meet the goal?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- Yes
- No

## Correct
Yes

## Explanation
Correct Answer: Yes | Why Correct: Subgroup fairness gates are a direct control to prevent harmful promotions. | Why Others Are Wrong: No would bypass responsible AI safeguards. | Concept Anchor: Responsible AI release gating.

## Rationale Links
[]

---

# Question 495

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_06::Q12
- version_id: batch_20260223_06::Q12::v2
- version_number: 2
- question_type: YesNo
- section_number: 2
- subsection_refs: 2.1.5
- subsection_titles: Evaluate an automated machine learning run, including responsible AI guidelines
- change_reason: iteration2_round7_targeted_weak_types
- created_utc: 2026-03-04 21:47:31
- author: iteration2-round7-weak-type-hardening
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_answer_key.csv

## Stem
You have the following goal:
Block promotion when subgroup performance is unacceptable while maintaining a fast release cadence.

Proposed solution:
Gate releases only on aggregate validation AUC; review subgroup metrics in a monthly dashboard after deployment.

Does the solution meet the goal?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- Yes
- No

## Correct
No

## Explanation
Correct Answer: No | Why Correct: Aggregate-only gating can hide subgroup degradation and fails the stated pre-promotion fairness control requirement. | Why Others Are Wrong: A Yes response ignores the explicit need to block releases before deployment when subgroup performance is unacceptable. | Concept Anchor: Responsible AI gating before promotion.

## Rationale Links
[]

---

# Question 496

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_06::Q13
- version_id: batch_20260223_06::Q13::v1
- version_number: 1
- question_type: MultiSelect
- section_number: 3
- subsection_refs: 3.1.3|3.1.6
- subsection_titles: Configure an environment for a job run | Run a script as a job
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_answer_key.csv

## Stem
Which actions improve run reproducibility?

## Selection Instruction
Select all that apply.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Pin package versions with lockfiles and enforce dependency validation before promotion so runtime resolution cannot drift between runs.
- B. Use immutable, versioned environment artifacts (for example, environment version + image digest) and promote only approved versions.
- C. Store environment definitions in source control and link each run and deployment to commit SHA plus run ID for end-to-end traceability.
- D. Install dependencies manually on each run so engineers can pick the latest compatible patches without rebuilding registered artifacts.

## Correct
A;B;C

## Explanation
Correct Answer: A B C | Why Correct: Pinning, immutable references, and source-controlled definitions reduce run-to-run drift. | Why Others Are Wrong: C introduces unreproducible runtime variance. | Concept Anchor: Reproducible environment operations.

## Rationale Links
[]

---

# Question 497

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_06::Q13
- version_id: batch_20260223_06::Q13::v2
- version_number: 2
- question_type: MultiSelect
- section_number: 3
- subsection_refs: 3.1.3|3.1.6
- subsection_titles: Configure an environment for a job run | Run a script as a job
- change_reason: iter3_round4_ssms_residual_closeout
- created_utc: 2026-03-08 11:49:26
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_answer_key.csv

## Stem
Which actions improve run reproducibility? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk.

## Selection Instruction
Select all that apply.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Pin package versions with lockfiles and enforce dependency validation before promotion so runtime resolution cannot drift between runs.
- B. Use immutable, versioned environment artifacts (for example, environment version + image digest) and promote only approved versions.
- C. Store environment definitions in source control and link each run and deployment to commit SHA plus run ID for end-to-end traceability.
- D. Install dependencies manually on each run so engineers can pick the latest compatible patches without rebuilding registered artifacts.

## Correct
A;B;C

## Explanation
Correct Answer: A B C | Why Correct: Pinning, immutable references, and source-controlled definitions reduce run-to-run drift. | Why Others Are Wrong: C introduces unreproducible runtime variance. | Concept Anchor: Reproducible environment operations.

## Rationale Links
[]

---

# Question 498

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_06::Q13
- version_id: batch_20260223_06::Q13::v3
- version_number: 3
- question_type: MultiSelect
- section_number: 3
- subsection_refs: 3.1.3|3.1.6
- subsection_titles: Configure an environment for a job run | Run a script as a job
- change_reason: iter3_round5_lowparallel_residual_closeout
- created_utc: 2026-03-08 11:52:30
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_answer_key.csv

## Stem
Which actions improve run reproducibility? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk.

## Selection Instruction
Select all that apply.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Pin package versions with lockfiles and enforce dependency validation before promotion so runtime resolution cannot drift between runs.
- B. Use immutable, versioned environment artifacts (for example, environment version + image digest) and promote only approved versions.
- C. Store environment definitions in source control and link each run and deployment to commit SHA plus run ID for end-to-end traceability.
- D. Install dependencies manually on each run so engineers can pick the latest compatible patches without rebuilding registered artifacts.

## Correct
A;B;C

## Explanation
Correct Answer: A B C | Why Correct: Pinning, immutable references, and source-controlled definitions reduce run-to-run drift. | Why Others Are Wrong: C introduces unreproducible runtime variance. | Concept Anchor: Reproducible environment operations.

## Rationale Links
[]

---

# Question 499

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_06::Q13
- version_id: batch_20260223_06::Q13::v4
- version_number: 4
- question_type: MultiSelect
- section_number: 3
- subsection_refs: 3.1.3|3.1.6
- subsection_titles: Configure an environment for a job run | Run a script as a job
- change_reason: iter3_round6_final12_closeout
- created_utc: 2026-03-08 11:54:01
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_answer_key.csv

## Stem
Which actions improve run reproducibility? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk. Decisions must remain valid across CI/CD promotion gates, rollback drills, and compliance audits.

## Selection Instruction
Select all that apply.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Pin package versions with lockfiles and enforce dependency validation before promotion so runtime resolution cannot drift between runs.
- B. Use immutable, versioned environment artifacts (for example, environment version + image digest) and promote only approved versions.
- C. Store environment definitions in source control and link each run and deployment to commit SHA plus run ID for end-to-end traceability.
- D. Install dependencies manually on each run so engineers can pick the latest compatible patches without rebuilding registered artifacts.

## Correct
A;B;C

## Explanation
Correct Answer: A B C | Why Correct: Pinning, immutable references, and source-controlled definitions reduce run-to-run drift. | Why Others Are Wrong: C introduces unreproducible runtime variance. | Concept Anchor: Reproducible environment operations.

## Rationale Links
[]

---

# Question 500

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_06::Q14
- version_id: batch_20260223_06::Q14::v1
- version_number: 1
- question_type: HotspotCodeCompletion
- section_number: 3
- subsection_refs: 3.1.5
- subsection_titles: Define parameters for a job
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_answer_key.csv

## Stem
```yaml
command: >-
  python train.py --epochs ___1___ --lr ___2___
inputs:
  epochs: 16
  learning_rate: 0.001
```

## Selection Instruction
Select the correct option for each placeholder.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### ___1___
- A. ${{inputs.epochs}}
- B. ${{outputs.model_path}}
### ___2___
- A. ${{outputs.model_path}}
- B. ${{inputs.learning_rate}}

## Correct
___1___=A;___2___=B

## Explanation
Correct Answer: ___1___=A ___2___=B | Why Correct: Input placeholders must reference declared `${{inputs.*}}` fields. | Why Others Are Wrong: Output/unrelated placeholders do not bind command parameters correctly. | Concept Anchor: Job parameter wiring.

## Rationale Links
[]

---

# Question 501

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_06::Q14
- version_id: batch_20260223_06::Q14::v2
- version_number: 2
- question_type: HotspotCodeCompletion
- section_number: 3
- subsection_refs: 3.1.5
- subsection_titles: Define parameters for a job
- change_reason: iteration2_missing_options_payload_repair
- created_utc: 2026-03-04 21:40:45
- author: iteration2-missing-options-fix
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_answer_key.csv

## Stem
```yaml
command: >-
  python train.py --epochs ___1___ --lr ___2___
inputs:
  epochs: 16
  learning_rate: 0.001
```

## Selection Instruction
Select the correct option for each placeholder.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### ___1___
- A. ${{inputs.epochs}}
- B. ${{outputs.model_path}}
### ___2___
- A. ${{outputs.model_path}}
- B. ${{inputs.learning_rate}}

## Correct
___1___=A;___2___=B

## Explanation
Correct Answer: ___1___=A ___2___=B | Why Correct: Input placeholders must reference declared `${{inputs.*}}` fields. | Why Others Are Wrong: Output/unrelated placeholders do not bind command parameters correctly. | Concept Anchor: Job parameter wiring.

## Rationale Links
[]

---

# Question 502

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_06::Q14
- version_id: batch_20260223_06::Q14::v3
- version_number: 3
- question_type: HotspotCodeCompletion
- section_number: 3
- subsection_refs: 3.1.5
- subsection_titles: Define parameters for a job
- change_reason: session24_nearpass_gap_le_4
- created_utc: 2026-03-05 01:41:56
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_answer_key.csv

## Stem
```yaml command: >- python train.py --epochs ___1___ --lr ___2___ inputs: epochs: 16 learning_rate: 0.001 ```. Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Pick the completion that enforces required behavior in pipeline and endpoint execution without unintended side effects.

## Selection Instruction
Select the correct option for each placeholder.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### ___1___
- A. ${{inputs.epochs}}
- B. ${{outputs.model_path}}
### ___2___
- A. ${{outputs.model_path}}
- B. ${{inputs.learning_rate}}

## Correct
___1___=A;___2___=B

## Explanation
Correct Answer: ___1___=A ___2___=B | Why Correct: Input placeholders must reference declared `${{inputs.*}}` fields. | Why Others Are Wrong: Output/unrelated placeholders do not bind command parameters correctly. | Concept Anchor: Job parameter wiring.

## Rationale Links
[]

---

# Question 503

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_06::Q14
- version_id: batch_20260223_06::Q14::v4
- version_number: 4
- question_type: HotspotCodeCompletion
- section_number: 3
- subsection_refs: 3.1.5
- subsection_titles: Define parameters for a job
- change_reason: iter3_round2_td_retirement_hotspot
- created_utc: 2026-03-07 11:11:04
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_answer_key.csv

## Stem
```yaml command: >- python train.py --epochs ___1___ --lr ___2___ inputs: epochs: 16 learning_rate: 0.001 ```. Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Pick the completion that enforces required behavior in pipeline and endpoint execution without unintended side effects.

## Selection Instruction
Select the correct option for each placeholder.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### ___1___
- A. ${{inputs.epochs}}
- B. ${{outputs.model_path}}
### ___2___
- A. ${{outputs.model_path}}
- B. ${{inputs.learning_rate}}

## Correct
___1___=A;___2___=B

## Explanation
Correct Answer: ___1___=A ___2___=B | Why Correct: Input placeholders must reference declared `${{inputs.*}}` fields. | Why Others Are Wrong: Output/unrelated placeholders do not bind command parameters correctly. | Concept Anchor: Job parameter wiring.

## Rationale Links
[]

---

# Question 504

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_06::Q15
- version_id: batch_20260223_06::Q15::v1
- version_number: 1
- question_type: DragDropReorder
- section_number: 3
- subsection_refs: 3.2.2|3.2.3
- subsection_titles: Create a pipeline | Pass data between steps in a pipeline
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_answer_key.csv

## Stem
Arrange the component pipeline flow.

## Selection Instruction
Drag and drop all options into the correct order.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Define component interfaces.
- B. Compose pipeline graph.
- C. Bind outputs to downstream inputs.
- D. Submit and monitor run.
- E. Register validated artifact.

## Correct
A>B>C>D>E

## Explanation
Correct Answer: A>B>C>D>E | Why Correct: Interface design precedes graph composition, binding, execution, and artifact registration. | Why Others Are Wrong: Other orders skip contract-first pipeline design. | Concept Anchor: Pipeline composition lifecycle.

## Rationale Links
[]

---

# Question 505

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_06::Q16
- version_id: batch_20260223_06::Q16::v1
- version_number: 1
- question_type: DragDropMatching
- section_number: 3
- subsection_refs: 3.3.1
- subsection_titles: Define the signature in the MLmodel file
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_answer_key.csv

## Stem
Match each inference concern to the signature benefit.

## Selection Instruction
Match each concept with its description.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### Items
- A. Invalid input payload fields
- B. Unexpected output structure
- C. Pre-release interface verification
### Targets
- 1. Enforces expected input schema
- 2. Clarifies output contract
- 3. Supports deployment-time contract checks

## Correct
A-1;B-2;C-3

## Explanation
Correct Answer: A-1 B-2 C-3 | Why Correct: Signature governs inputs/outputs and supports release-time interface verification. | Why Others Are Wrong: Incorrect pairs dilute contract enforcement meaning. | Concept Anchor: MLmodel signature assurance.

## Rationale Links
[]

---
