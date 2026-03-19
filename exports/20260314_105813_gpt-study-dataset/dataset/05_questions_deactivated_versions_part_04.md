# 05 Questions Deactivated Versions (Part 4/4)

- records in this file: 89
- status bucket: deactivated_version

---

# Question 506

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_06::Q17
- version_id: batch_20260223_06::Q17::v1
- version_number: 1
- question_type: MultiSelect
- section_number: 4
- subsection_refs: 4.3.1
- subsection_titles: Prepare data for RAG, including cleaning, chunking, and embedding
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_answer_key.csv

## Stem
Which tasks are required before retrieval evaluation?

## Selection Instruction
Select all that apply.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Clean and normalize source text.
- B. Generate embeddings for chunks.
- C. Remove source identifiers.
- D. Chunk with metadata retained.

## Correct
A;B;D

## Explanation
Correct Answer: A B D | Why Correct: Cleaning, chunking with metadata, and embeddings are foundational RAG preparation steps. | Why Others Are Wrong: Removing source identifiers harms provenance and citation quality. | Concept Anchor: RAG preparation essentials.

## Rationale Links
[]

---

# Question 507

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_06::Q18
- version_id: batch_20260223_06::Q18::v1
- version_number: 1
- question_type: HotspotCodeCompletion
- section_number: 4
- subsection_refs: 4.3.3
- subsection_titles: Configure an Azure AI Search-based index store
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_answer_key.csv

## Stem
```json
{
  "name": "product_line",
  "type": "Edm.String",
  "___1___": true
}
```

## Selection Instruction
Select the correct option for each placeholder.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### ___1___
- A. filterable
- B. hiddenOnly

## Correct
___1___=A

## Explanation
Correct Answer: ___1___=A | Why Correct: Metadata filters require fields marked filterable in index schema. | Why Others Are Wrong: HiddenOnly does not provide filter query capability. | Concept Anchor: Azure AI Search field capabilities.

## Rationale Links
[]

---

# Question 508

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_06::Q18
- version_id: batch_20260223_06::Q18::v2
- version_number: 2
- question_type: HotspotCodeCompletion
- section_number: 4
- subsection_refs: 4.3.3
- subsection_titles: Configure an Azure AI Search-based index store
- change_reason: session24_nearpass_gap_le_4
- created_utc: 2026-03-05 01:41:56
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_answer_key.csv

## Stem
```json { "name": "product_line", "type": "Edm.String", "___1___": true } ```. Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Pick the completion that enforces required behavior in pipeline and endpoint execution without unintended side effects.

## Selection Instruction
Select the correct option for each placeholder.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### ___1___
- A. filterable
- B. hiddenOnly

## Correct
___1___=A

## Explanation
Correct Answer: ___1___=A | Why Correct: Metadata filters require fields marked filterable in index schema. | Why Others Are Wrong: HiddenOnly does not provide filter query capability. | Concept Anchor: Azure AI Search field capabilities.

## Rationale Links
[]

---

# Question 509

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_06::Q18
- version_id: batch_20260223_06::Q18::v3
- version_number: 3
- question_type: HotspotCodeCompletion
- section_number: 4
- subsection_refs: 4.3.3
- subsection_titles: Configure an Azure AI Search-based index store
- change_reason: iter3_round2_td_retirement_hotspot
- created_utc: 2026-03-07 11:11:04
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_answer_key.csv

## Stem
```json { "name": "product_line", "type": "Edm.String", "___1___": true } ```. Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Pick the completion that enforces required behavior in pipeline and endpoint execution without unintended side effects.

## Selection Instruction
Select the correct option for each placeholder.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### ___1___
- A. filterable
- B. hiddenOnly

## Correct
___1___=A

## Explanation
Correct Answer: ___1___=A | Why Correct: Metadata filters require fields marked filterable in index schema. | Why Others Are Wrong: HiddenOnly does not provide filter query capability. | Concept Anchor: Azure AI Search field capabilities.

## Rationale Links
[]

---

# Question 510

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_06::Q19
- version_id: batch_20260223_06::Q19::v1
- version_number: 1
- question_type: DragDropMatching
- section_number: 4
- subsection_refs: 4.1.2
- subsection_titles: Compare language models using benchmarks
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_answer_key.csv

## Stem
Match each model-selection criterion with its strongest use.

## Selection Instruction
Match each concept with its description.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### Items
- A. Task benchmark score
- B. Safety evidence
- C. Cost/latency profile
### Targets
- 1. Workload fitness estimate
- 2. Deployment risk estimate
- 3. Operational feasibility estimate

## Correct
A-1;B-2;C-3

## Explanation
Correct Answer: A-1 B-2 C-3 | Why Correct: Benchmarks indicate fit, safety evidence indicates risk, and cost/latency indicate feasibility. | Why Others Are Wrong: Misaligned criteria weaken model selection rigor. | Concept Anchor: Multi-factor model evaluation.

## Rationale Links
[]

---

# Question 511

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_06::Q2
- version_id: batch_20260223_06::Q2::v1
- version_number: 1
- question_type: HotspotCodeCompletion
- section_number: 1
- subsection_refs: 1.1.2
- subsection_titles: Determine the compute specifications for machine learning workloads
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_answer_key.csv

## Stem
```yaml
compute:
  dev: ___1___
  train: ___2___
```

## Selection Instruction
Select the correct option for each placeholder.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### ___1___
- A. compute instance
- B. batch endpoint
### ___2___
- A. notebook kernel
- B. autoscaling compute cluster

## Correct
___1___=A;___2___=B

## Explanation
Correct Answer: ___1___=A ___2___=B | Why Correct: Interactive development maps to compute instance; scalable scheduled training maps to autoscaling cluster. | Why Others Are Wrong: B choices do not represent correct compute roles. | Concept Anchor: Workload-specific compute design.

## Rationale Links
[]

---

# Question 512

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_06::Q2
- version_id: batch_20260223_06::Q2::v2
- version_number: 2
- question_type: HotspotCodeCompletion
- section_number: 1
- subsection_refs: 1.1.2
- subsection_titles: Determine the compute specifications for machine learning workloads
- change_reason: session25_gap_5_7_nonhard
- created_utc: 2026-03-05 08:57:47
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_answer_key.csv

## Stem
```yaml compute: dev: ___1___ train: ___2___ ```. Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Pick the completion that enforces required behavior for robust pipeline and endpoint execution.

## Selection Instruction
Select the correct option for each placeholder.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### ___1___
- A. compute instance
- B. batch endpoint
### ___2___
- A. notebook kernel
- B. autoscaling compute cluster

## Correct
___1___=A;___2___=B

## Explanation
Correct Answer: ___1___=A ___2___=B | Why Correct: Interactive development maps to compute instance; scalable scheduled training maps to autoscaling cluster. | Why Others Are Wrong: B choices do not represent correct compute roles. | Concept Anchor: Workload-specific compute design.

## Rationale Links
[]

---

# Question 513

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_06::Q2
- version_id: batch_20260223_06::Q2::v3
- version_number: 3
- question_type: HotspotCodeCompletion
- section_number: 1
- subsection_refs: 1.1.2
- subsection_titles: Determine the compute specifications for machine learning workloads
- change_reason: iter3_round2_td_retirement_hotspot
- created_utc: 2026-03-07 11:11:04
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_answer_key.csv

## Stem
```yaml compute: dev: ___1___ train: ___2___ ```. Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Pick the completion that enforces required behavior for robust pipeline and endpoint execution.

## Selection Instruction
Select the correct option for each placeholder.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### ___1___
- A. compute instance
- B. batch endpoint
### ___2___
- A. notebook kernel
- B. autoscaling compute cluster

## Correct
___1___=A;___2___=B

## Explanation
Correct Answer: ___1___=A ___2___=B | Why Correct: Interactive development maps to compute instance; scalable scheduled training maps to autoscaling cluster. | Why Others Are Wrong: B choices do not represent correct compute roles. | Concept Anchor: Workload-specific compute design.

## Rationale Links
[]

---

# Question 514

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_06::Q20
- version_id: batch_20260223_06::Q20::v1
- version_number: 1
- question_type: DragDropReorder
- section_number: 4
- subsection_refs: 4.2.2|4.2.5
- subsection_titles: Define and track prompt variants | Use tracing to evaluate your flow
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_answer_key.csv

## Stem
Arrange the controlled prompt rollout process.

## Selection Instruction
Drag and drop all options into the correct order.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Define baseline and candidate prompts.
- B. Keep model/deployment settings fixed.
- C. Run evaluation set with tracing.
- D. Select candidate from evidence.
- E. Deploy and monitor outcomes.

## Correct
A>B>C>D>E

## Explanation
Correct Answer: A>B>C>D>E | Why Correct: Define candidates, control variables, evaluate via traces, decide, then deploy/monitor. | Why Others Are Wrong: Other sequences introduce confounds or skip safeguards. | Concept Anchor: Prompt-variant rollout discipline.

## Rationale Links
[]

---

# Question 515

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_06::Q3
- version_id: batch_20260223_06::Q3::v1
- version_number: 1
- question_type: DragDropMatching
- section_number: 1
- subsection_refs: 1.2.2
- subsection_titles: Create and manage datastores
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_answer_key.csv

## Stem
Match each datastore approach with its operational characteristic.

## Selection Instruction
Match each concept with its description.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### Items
- A. Managed identity + RBAC
- B. Embedded key in YAML
- C. Manual SAS refresh workflow
### Targets
- 1. Lower secret sprawl and centralized access control
- 2. High leakage risk and maintenance burden
- 3. Operationally fragile token management

## Correct
A-1;B-2;C-3

## Explanation
Correct Answer: A-1 B-2 C-3 | Why Correct: Managed identity is governed, embedded keys are risky, and manual SAS refresh is brittle. | Why Others Are Wrong: Incorrect mapping misstates security and operational characteristics. | Concept Anchor: Datastore authentication governance.

## Rationale Links
[]

---

# Question 516

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_06::Q4
- version_id: batch_20260223_06::Q4::v1
- version_number: 1
- question_type: YesNo
- section_number: 1
- subsection_refs: 1.2.4
- subsection_titles: Set up Git integration for source control
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_answer_key.csv

## Stem
You have the following goal:
Reproduce exactly which reviewed code produced a model.

Proposed solution:
Require PR merges and log commit SHA in run metadata.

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
Correct Answer: Yes | Why Correct: PR controls plus commit SHA metadata provide direct code-to-model traceability. | Why Others Are Wrong: No ignores explicit lineage mechanisms in the proposal. | Concept Anchor: Git-based model lineage.

## Rationale Links
[]

---

# Question 517

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_06::Q5
- version_id: batch_20260223_06::Q5::v1
- version_number: 1
- question_type: DragDropReorder
- section_number: 1
- subsection_refs: 1.1.1|1.2.2
- subsection_titles: Identify the structure and format for datasets | Create and manage datastores
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_answer_key.csv

## Stem
Arrange the data onboarding sequence before model training.

## Selection Instruction
Drag and drop all options into the correct order.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Register secure datastore access.
- B. Ingest source data.
- C. Normalize schema and labels.
- D. Validate quality constraints.
- E. Launch training run.

## Correct
A>B>C>D>E

## Explanation
Correct Answer: A>B>C>D>E | Why Correct: Secure access and ingestion precede normalization/validation before training execution. | Why Others Are Wrong: Other orders break prerequisites or data quality gates. | Concept Anchor: Data onboarding execution order.

## Rationale Links
[]

---

# Question 518

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_06::Q6
- version_id: batch_20260223_06::Q6::v1
- version_number: 1
- question_type: MultiSelect
- section_number: 1
- subsection_refs: 1.1.2
- subsection_titles: Determine the compute specifications for machine learning workloads
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_answer_key.csv

## Stem
Which choices are suitable for cost-efficient, scalable training architecture?

## Selection Instruction
Select two answers.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Use an autoscaling cluster for scheduled retraining jobs.
- B. Use a compute instance for interactive exploration and debugging.
- C. Consolidate all workloads onto a single fixed VM to reduce variance.
- D. Use online endpoint serving infrastructure as the primary training runtime.

## Correct
A;B

## Explanation
Correct Answer: A B | Why Correct: Autoscaling clusters suit scheduled training and compute instances suit interactive development. | Why Others Are Wrong: C and D do not provide balanced scalable compute architecture. | Concept Anchor: Cost-aware compute allocation.

## Rationale Links
[]

---

# Question 519

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_06::Q6
- version_id: batch_20260223_06::Q6::v2
- version_number: 2
- question_type: MultiSelect
- section_number: 1
- subsection_refs: 1.1.2
- subsection_titles: Determine the compute specifications for machine learning workloads
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:09:23
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_answer_key.csv

## Stem
A platform team must design compute architecture for weekly retraining plus daily feature exploration. The target state is cost-efficient, scalable under burst load, and aligned to the intended workload type. Which two choices are most suitable?

## Selection Instruction
Select two answers.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Use an autoscaling cluster for scheduled retraining jobs.
- B. Use a compute instance for interactive exploration and debugging.
- C. Consolidate all workloads onto a single fixed VM to reduce variance.
- D. Use online endpoint serving infrastructure as the primary training runtime.

## Correct
A;B

## Explanation
Correct Answer: A;B | Why Correct: Autoscaling clusters fit scheduled training, while compute instances support interactive development. | Why Others Are Wrong: Single fixed VMs and endpoint-first training degrade cost/performance alignment. | Concept Anchor: Workload-aligned compute strategy.

## Rationale Links
[]

---

# Question 520

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_06::Q7
- version_id: batch_20260223_06::Q7::v1
- version_number: 1
- question_type: DragDropMatching
- section_number: 1
- subsection_refs: 1.2.1
- subsection_titles: Create and manage a workspace
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_answer_key.csv

## Stem
Match each workspace element with its role.

## Selection Instruction
Match each concept with its description.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### Items
- A. Workspace governance boundary
- B. Default artifact storage account
- C. Secret management key vault
- D. Managed identity principal
- E. RBAC role assignment policy
### Targets
- 1. Stores run artifacts and default workspace data assets.
- 2. Logical boundary that organizes experiments, jobs, and model assets.
- 3. Stores connection secrets and credential material.
- 4. Accesses Azure resources without embedding long-lived secrets in code.
- 5. Grants principals permission to perform scoped management actions.

## Correct
A-1;B-2;C-3

## Explanation
Correct Answer: A-1 B-2 C-3 | Why Correct: Workspace organizes assets, storage holds artifacts, Key Vault secures secrets. | Why Others Are Wrong: Wrong pairings confuse core workspace dependencies. | Concept Anchor: Azure ML workspace dependency model.

## Rationale Links
[]

---

# Question 521

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_06::Q7
- version_id: batch_20260223_06::Q7::v2
- version_number: 2
- question_type: DragDropMatching
- section_number: 1
- subsection_refs: 1.2.1
- subsection_titles: Create and manage a workspace
- change_reason: iteration2_round7_targeted_weak_types
- created_utc: 2026-03-04 21:47:31
- author: iteration2-round7-weak-type-hardening
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_answer_key.csv

## Stem
An enterprise Azure ML platform needs governed experimentation, secure secret handling, least-privilege access to dependent resources, and clear authorization of who can submit jobs or manage compute. Match each workspace element with its role.

## Selection Instruction
Match each concept with its description.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### Items
- A. Workspace governance boundary
- B. Default artifact storage account
- C. Secret management key vault
- D. Managed identity principal
- E. RBAC role assignment policy
### Targets
- 1. Stores run artifacts and default workspace data assets.
- 2. Logical boundary that organizes experiments, jobs, and model assets.
- 3. Stores connection secrets and credential material.
- 4. Accesses Azure resources without embedding long-lived secrets in code.
- 5. Grants principals permission to perform scoped management actions.

## Correct
A-2;B-1;C-3;D-4;E-5

## Explanation
Correct Answer: A-2 B-1 C-3 D-4 E-5 | Why Correct: These mappings align governance boundaries, secret handling, identity-based access, and authorization controls in Azure ML workspace operations. | Why Others Are Wrong: Alternative pairings confuse identity vs authorization or conflate storage with workspace scope. | Concept Anchor: Azure ML workspace and access model fundamentals.

## Rationale Links
[]

---

# Question 522

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_06::Q8
- version_id: batch_20260223_06::Q8::v1
- version_number: 1
- question_type: HotspotCodeCompletion
- section_number: 1
- subsection_refs: 1.2.3
- subsection_titles: Create and manage data assets
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_answer_key.csv

## Stem
```yaml
data:
  path: ___1___
  type: ___2___
```

## Selection Instruction
Select the correct option for each placeholder.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### ___1___
- A. amlcompute
- B. computeinstance
### ___2___
- A. 0
- B. 1
### ___3___
- A. 1
- B. 6

## Correct
___1___=A;___2___=B

## Explanation
Correct Answer: ___1___=A ___2___=B | Why Correct: Data assets should use workspace datastore paths and valid asset types like MLTable. | Why Others Are Wrong: Local-only paths and random types are not governed asset definitions. | Concept Anchor: Data asset registration basics.

## Rationale Links
[]

---

# Question 523

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_06::Q8
- version_id: batch_20260223_06::Q8::v2
- version_number: 2
- question_type: HotspotCodeCompletion
- section_number: 1
- subsection_refs: 1.2.3
- subsection_titles: Create and manage data assets
- change_reason: iteration2_round7_targeted_weak_types
- created_utc: 2026-03-04 21:47:31
- author: iteration2-round7-weak-type-hardening
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_answer_key.csv

## Stem
```yaml
compute:
  type: ___1___
  min_instances: ___2___
  max_instances: ___3___
```

## Selection Instruction
Select the correct option for each placeholder.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### ___1___
- A. amlcompute
- B. computeinstance
### ___2___
- A. 0
- B. 1
### ___3___
- A. 1
- B. 6

## Correct
___1___=A;___2___=A;___3___=B

## Explanation
Correct Answer: ___1___=A ___2___=A ___3___=B | Why Correct: AmlCompute supports autoscale behavior with min 0 for idle cost control and higher max instances for burst capacity. | Why Others Are Wrong: Compute instances are single-node dev targets and min=1 enforces idle spend. | Concept Anchor: Azure ML compute cluster autoscale configuration.

## Rationale Links
[]

---

# Question 524

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_06::Q9
- version_id: batch_20260223_06::Q9::v1
- version_number: 1
- question_type: MultiSelect
- section_number: 2
- subsection_refs: 2.1.1|2.1.4
- subsection_titles: Use automated machine learning for tabular data | Select and understand training options, including preprocessing and algorithms
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_answer_key.csv

## Stem
Which setup choices are appropriate for imbalanced churn classification?

## Selection Instruction
Select two answers.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Regression objective; this partially addresses classification task type but misses one required constraint.
- B. Disable validation strategy; this partially addresses classification task type but misses one required constraint.
- C. Classification task type with monitored quality gates and governance checks.
- D. Imbalance-aware primary metric with explicit validation checkpoints and operational safeguards.

## Correct
C;D

## Explanation
Correct Answer: C D | Why Correct: Imbalanced churn uses classification with imbalance-aware metrics. | Why Others Are Wrong: Regression objective and no validation are unsuitable. | Concept Anchor: AutoML task/metric correctness.

## Rationale Links
[]

---

# Question 525

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_06::Q9
- version_id: batch_20260223_06::Q9::v2
- version_number: 2
- question_type: MultiSelect
- section_number: 2
- subsection_refs: 2.1.1|2.1.4
- subsection_titles: Use automated machine learning for tabular data | Select and understand training options, including preprocessing and algorithms
- change_reason: iter3_round4_ssms_residual_closeout
- created_utc: 2026-03-08 11:49:26
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_answer_key.csv

## Stem
Which setup choices are appropriate for imbalanced churn classification? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk.

## Selection Instruction
Select two answers.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Regression objective; this partially addresses classification task type but misses one required constraint.
- B. Disable validation strategy; this partially addresses classification task type but misses one required constraint.
- C. Classification task type with monitored quality gates and governance checks.
- D. Imbalance-aware primary metric with explicit validation checkpoints and operational safeguards.

## Correct
C;D

## Explanation
Correct Answer: C D | Why Correct: Imbalanced churn uses classification with imbalance-aware metrics. | Why Others Are Wrong: Regression objective and no validation are unsuitable. | Concept Anchor: AutoML task/metric correctness.

## Rationale Links
[]

---

# Question 526

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_s2_01::Q10
- version_id: batch_20260223_s2_01::Q10::v1
- version_number: 1
- question_type: DragDropReorder
- section_number: 2
- subsection_refs: 2.3.1|2.3.2|2.3.3|2.3.4
- subsection_titles: Select a sampling method | Define the search space | Define the primary metric | Define early termination options
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
Arrange the sweep configuration workflow in the best order.

## Selection Instruction
Drag and drop all options into the correct order.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Choose sampling method. with explicit validation checkpoints and operational safeguards.
- B. Define parameter search space. with traceability controls and rollback readiness.
- C. Specify primary metric and optimization direction.
- D. Configure early termination policy. with explicit validation checkpoints and operational safeguards.
- E. Submit sweep job. with traceability controls and rollback readiness.

## Correct
A>B>C>D>E

## Explanation
Correct Answer: A>B>C>D>E
Why Correct: The keyed response is consistent with the expected DragDropReorder decision logic for the scoped objective.
Why Others Are Wrong: Alternatives conflict with the constraints, required cardinality, or mapping/order semantics in the prompt.
Concept Anchor: 2.3.1|2.3.2|2.3.3|2.3.4.

## Rationale Links
[]

---

# Question 527

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_s2_01::Q11
- version_id: batch_20260223_s2_01::Q11::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.3.1
- subsection_titles: Select a sampling method
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
You have a large hyperparameter search space and a limited trial budget. Which sampling method is generally most efficient?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Use full grid search before applying any pruning strategy; this can help with random sampling maximize but does not fully satisfy the required constraints.
- B. Enumerate parameter combinations deterministically by fixed order; this can help with random sampling maximize but does not fully satisfy the required constraints.
- C. Select one trial at a time manually from prior experience; this can help with random sampling maximize but does not fully satisfy the required constraints.
- D. Use random sampling to maximize early coverage under budget.

## Correct
D

## Explanation
Correct Answer: D
Why Correct: The keyed response is consistent with the expected SingleSelect decision logic for the scoped objective.
Why Others Are Wrong: Alternatives conflict with the constraints, required cardinality, or mapping/order semantics in the prompt.
Concept Anchor: 2.3.1.

## Rationale Links
[]

---

# Question 528

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_s2_01::Q11
- version_id: batch_20260223_s2_01::Q11::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.3.1
- subsection_titles: Select a sampling method
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:30:10
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
You are running hyperparameter tuning for a transformer model with a large mixed search space (continuous + categorical), a hard 40-trial budget, and high variance in trial outcomes. You need broad early exploration before narrowing follow-up runs. Which sampling method is generally most efficient for this first sweep?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Use full grid search before applying any pruning strategy; this can help with random sampling maximize but does not fully satisfy the required constraints.
- B. Enumerate parameter combinations deterministically by fixed order; this can help with random sampling maximize but does not fully satisfy the required constraints.
- C. Select one trial at a time manually from prior experience; this can help with random sampling maximize but does not fully satisfy the required constraints.
- D. Use random sampling to maximize early coverage under budget.

## Correct
D

## Explanation
Correct Answer: D | Why Correct: Random sampling efficiently explores large mixed search spaces under constrained trial budgets before narrowing strategies. | Why Others Are Wrong: Grid and manual/deterministic schemes under-explore or waste budget in high-dimensional settings. | Concept Anchor: Budget-aware hyperparameter exploration.

## Rationale Links
[]

---

# Question 529

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_s2_01::Q11
- version_id: batch_20260223_s2_01::Q11::v3
- version_number: 3
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.3.1
- subsection_titles: Select a sampling method
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-05 00:12:56
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
You must run a first-pass sweep for a transformer with mixed hyperparameter types under a strict 40-trial budget. Outcomes are noisy, and the goal is to cover the search space broadly before narrowing with focused follow-up experiments. Which sampling method is most efficient for this initial phase?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Use full grid search before applying any pruning strategy; this can help with random sampling maximize but does not fully satisfy the required constraints.
- B. Enumerate parameter combinations deterministically by fixed order; this can help with random sampling maximize but does not fully satisfy the required constraints.
- C. Select one trial at a time manually from prior experience; this can help with random sampling maximize but does not fully satisfy the required constraints.
- D. Use random sampling to maximize early coverage under budget.

## Correct
D

## Explanation
Correct Answer: D | Why Correct: Random sampling offers broad, efficient first-pass coverage in large mixed spaces under tight trial budgets. | Why Others Are Wrong: Grid/manual/deterministic ordering under-utilizes budget and narrows exploration prematurely. | Concept Anchor: Budget-aware sweep exploration.

## Rationale Links
[]

---

# Question 530

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_s2_01::Q11
- version_id: batch_20260223_s2_01::Q11::v4
- version_number: 4
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.3.1
- subsection_titles: Select a sampling method
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-05 00:17:26
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
You need an initial hyperparameter sweep for a transformer with mixed search dimensions and a strict 40-trial budget. The first pass should maximize broad exploration before any focused narrowing. Which sampling method is generally most efficient for this stage?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Use full grid search before applying any pruning strategy; this can help with random sampling maximize but does not fully satisfy the required constraints.
- B. Enumerate parameter combinations deterministically by fixed order; this can help with random sampling maximize but does not fully satisfy the required constraints.
- C. Select one trial at a time manually from prior experience; this can help with random sampling maximize but does not fully satisfy the required constraints.
- D. Use random sampling to maximize early coverage under budget.

## Correct
D

## Explanation
Correct Answer: D | Why Correct: Random sampling provides broad first-pass exploration in large mixed spaces under limited budgets. | Why Others Are Wrong: Grid or manual/deterministic strategies reduce coverage efficiency in early sweeps. | Concept Anchor: Budget-aware hyperparameter exploration.

## Rationale Links
[]

---

# Question 531

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_s2_01::Q11
- version_id: batch_20260223_s2_01::Q11::v5
- version_number: 5
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.3.1
- subsection_titles: Select a sampling method
- change_reason: session24_nearpass_gap_le_4
- created_utc: 2026-03-05 01:41:56
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
You need an initial hyperparameter sweep for a transformer with mixed search dimensions and a strict 40-trial budget. The first pass should maximize broad exploration before any focused narrowing. Which sampling method is generally most efficient for this stage? Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Choose the single best option that satisfies all constraints and avoids creating downstream operational risk.

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Use full grid search before applying any pruning strategy; this can help with random sampling maximize but does not fully satisfy the required constraints.
- B. Enumerate parameter combinations deterministically by fixed order; this can help with random sampling maximize but does not fully satisfy the required constraints.
- C. Select one trial at a time manually from prior experience; this can help with random sampling maximize but does not fully satisfy the required constraints.
- D. Use random sampling to maximize early coverage under budget.

## Correct
D

## Explanation
Correct Answer: D | Why Correct: Random sampling provides broad first-pass exploration in large mixed spaces under limited budgets. | Why Others Are Wrong: Grid or manual/deterministic strategies reduce coverage efficiency in early sweeps. | Concept Anchor: Budget-aware hyperparameter exploration.

## Rationale Links
[]

---

# Question 532

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_s2_01::Q12
- version_id: batch_20260223_s2_01::Q12::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.3.2
- subsection_titles: Define the search space
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
Which search-space definition is best for learning rate tuning?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Continuous/log-scale range across plausible values. with explicit validation checkpoints and operational safeguards.
- B. Categorical values using model names; this partially addresses continuous scale range but misses one required constraint.
- C. Single fixed value only; this partially addresses continuous scale range but misses one required constraint.
- D. Endpoint URL list; this partially addresses continuous scale range but misses one required constraint.

## Correct
A

## Explanation
Correct Answer: A
Why Correct: The keyed response is consistent with the expected SingleSelect decision logic for the scoped objective.
Why Others Are Wrong: Alternatives conflict with the constraints, required cardinality, or mapping/order semantics in the prompt.
Concept Anchor: 2.3.2.

## Rationale Links
[]

---

# Question 533

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_s2_01::Q12
- version_id: batch_20260223_s2_01::Q12::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.3.2
- subsection_titles: Define the search space
- change_reason: iter3_round4_ssms_residual_closeout
- created_utc: 2026-03-08 11:49:26
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
Which search-space definition is best for learning rate tuning? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk.

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Continuous/log-scale range across plausible values. with explicit validation checkpoints and operational safeguards.
- B. Categorical values using model names; this partially addresses continuous scale range but misses one required constraint.
- C. Single fixed value only; this partially addresses continuous scale range but misses one required constraint.
- D. Endpoint URL list; this partially addresses continuous scale range but misses one required constraint.

## Correct
A

## Explanation
Correct Answer: A
Why Correct: The keyed response is consistent with the expected SingleSelect decision logic for the scoped objective.
Why Others Are Wrong: Alternatives conflict with the constraints, required cardinality, or mapping/order semantics in the prompt.
Concept Anchor: 2.3.2.

## Rationale Links
[]

---

# Question 534

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_s2_01::Q13
- version_id: batch_20260223_s2_01::Q13::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.3.3
- subsection_titles: Define the primary metric
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
A binary classification project prioritizes balanced precision/recall. Which metric is best as primary optimization target?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Accuracy score that can mask class imbalance and miss the precision-recall trade-off.
- B. F1 score. with traceability controls and rollback readiness. with explicit constraints for reproducibility, traceability, and rollback safety.
- C. Precision score alone, which can reduce recall and miss balanced precision-recall objectives.
- D. Recall score alone, which can reduce precision and miss balanced precision-recall objectives.

## Correct
B

## Explanation
Correct Answer: B
Why Correct: The keyed response is consistent with the expected SingleSelect decision logic for the scoped objective.
Why Others Are Wrong: Alternatives conflict with the constraints, required cardinality, or mapping/order semantics in the prompt.
Concept Anchor: 2.3.3.

## Rationale Links
[]

---

# Question 535

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_s2_01::Q13
- version_id: batch_20260223_s2_01::Q13::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.3.3
- subsection_titles: Define the primary metric
- change_reason: iter3_round4_ssms_residual_closeout
- created_utc: 2026-03-08 11:49:26
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
A binary classification project prioritizes balanced precision/recall. Which metric is best as primary optimization target? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk.

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Accuracy score that can mask class imbalance and miss the precision-recall trade-off.
- B. F1 score. with traceability controls and rollback readiness. with explicit constraints for reproducibility, traceability, and rollback safety.
- C. Precision score alone, which can reduce recall and miss balanced precision-recall objectives.
- D. Recall score alone, which can reduce precision and miss balanced precision-recall objectives.

## Correct
B

## Explanation
Correct Answer: B
Why Correct: The keyed response is consistent with the expected SingleSelect decision logic for the scoped objective.
Why Others Are Wrong: Alternatives conflict with the constraints, required cardinality, or mapping/order semantics in the prompt.
Concept Anchor: 2.3.3.

## Rationale Links
[]

---

# Question 536

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_s2_01::Q13
- version_id: batch_20260223_s2_01::Q13::v3
- version_number: 3
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.3.3
- subsection_titles: Define the primary metric
- change_reason: iter3_round5_lowparallel_residual_closeout
- created_utc: 2026-03-08 11:52:30
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
A binary classification project prioritizes balanced precision/recall. Which metric is best as primary optimization target? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk.

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Accuracy score that can mask class imbalance and miss the precision-recall trade-off.
- B. F1 score. with traceability controls and rollback readiness. with explicit constraints for reproducibility, traceability, and rollback safety.
- C. Precision score alone, which can reduce recall and miss balanced precision-recall objectives.
- D. Recall score alone, which can reduce precision and miss balanced precision-recall objectives.

## Correct
B

## Explanation
Correct Answer: B
Why Correct: The keyed response is consistent with the expected SingleSelect decision logic for the scoped objective.
Why Others Are Wrong: Alternatives conflict with the constraints, required cardinality, or mapping/order semantics in the prompt.
Concept Anchor: 2.3.3.

## Rationale Links
[]

---

# Question 537

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_s2_01::Q13
- version_id: batch_20260223_s2_01::Q13::v4
- version_number: 4
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.3.3
- subsection_titles: Define the primary metric
- change_reason: iter3_round6_final12_closeout
- created_utc: 2026-03-08 11:54:01
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
A binary classification project prioritizes balanced precision/recall. Which metric is best as primary optimization target? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk. Decisions must remain valid across CI/CD promotion gates, rollback drills, and compliance audits.

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Accuracy score that can mask class imbalance and miss the precision-recall trade-off.
- B. F1 score. with traceability controls and rollback readiness. with explicit constraints for reproducibility, traceability, and rollback safety.
- C. Precision score alone, which can reduce recall and miss balanced precision-recall objectives.
- D. Recall score alone, which can reduce precision and miss balanced precision-recall objectives.

## Correct
B

## Explanation
Correct Answer: B
Why Correct: The keyed response is consistent with the expected SingleSelect decision logic for the scoped objective.
Why Others Are Wrong: Alternatives conflict with the constraints, required cardinality, or mapping/order semantics in the prompt.
Concept Anchor: 2.3.3.

## Rationale Links
[]

---

# Question 538

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_s2_01::Q13
- version_id: batch_20260223_s2_01::Q13::v5
- version_number: 5
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.3.3
- subsection_titles: Define the primary metric
- change_reason: iter3_round7_final9_closeout
- created_utc: 2026-03-08 12:13:28
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
A binary classification project prioritizes balanced precision/recall. Which metric is best as primary optimization target? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk. Decisions must remain valid across CI/CD promotion gates, rollback drills, and compliance audits. Choose the option set that satisfies all constraints while preserving reproducibility and rollback safety.

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Accuracy score that can mask class imbalance and miss the precision-recall trade-off.
- B. F1 score. with traceability controls and rollback readiness. with explicit constraints for reproducibility, traceability, and rollback safety.
- C. Precision score alone, which can reduce recall and miss balanced precision-recall objectives.
- D. Recall score alone, which can reduce precision and miss balanced precision-recall objectives.

## Correct
B

## Explanation
Correct Answer: B
Why Correct: The keyed response is consistent with the expected SingleSelect decision logic for the scoped objective.
Why Others Are Wrong: Alternatives conflict with the constraints, required cardinality, or mapping/order semantics in the prompt.
Concept Anchor: 2.3.3.

## Rationale Links
[]

---

# Question 539

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_s2_01::Q13
- version_id: batch_20260223_s2_01::Q13::v6
- version_number: 6
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.3.3
- subsection_titles: Define the primary metric
- change_reason: iter3_round8_final4_closeout
- created_utc: 2026-03-08 12:14:04
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
A binary classification project prioritizes balanced precision/recall. Which metric is best as primary optimization target? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk. Decisions must remain valid across CI/CD promotion gates, rollback drills, and compliance audits. Choose the option set that satisfies all constraints while preserving reproducibility and rollback safety.

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Accuracy score that can mask class imbalance and miss the precision-recall trade-off.
- B. F1 score. with traceability controls and rollback readiness. with explicit constraints for reproducibility, traceability, and rollback safety.
- C. Precision score alone, which can reduce recall and miss balanced precision-recall objectives.
- D. Recall score alone, which can reduce precision and miss balanced precision-recall objectives.

## Correct
B

## Explanation
Correct Answer: B
Why Correct: The keyed response is consistent with the expected SingleSelect decision logic for the scoped objective.
Why Others Are Wrong: Alternatives conflict with the constraints, required cardinality, or mapping/order semantics in the prompt.
Concept Anchor: 2.3.3.

## Rationale Links
[]

---

# Question 540

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_s2_01::Q14
- version_id: batch_20260223_s2_01::Q14::v1
- version_number: 1
- question_type: HotspotCodeCompletion
- section_number: 2
- subsection_refs: 2.3.4
- subsection_titles: Define early termination options
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
```yaml
limits:
  max_total_trials: 40
  max_concurrent_trials: 4
early_termination:
  policy: ___1___
```

## Selection Instruction
Select the correct option for the placeholder.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### ___1___
- A. Disable all termination to run every trial fully
- B. BanditPolicy to stop poor-performing trials early

## Correct
___1___=B

## Explanation
Correct Answer: ___1___=B
Why Correct: The keyed response is consistent with the expected HotspotCodeCompletion decision logic for the scoped objective.
Why Others Are Wrong: Alternatives conflict with the constraints, required cardinality, or mapping/order semantics in the prompt.
Concept Anchor: 2.3.4.

## Rationale Links
[]

---

# Question 541

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_s2_01::Q15
- version_id: batch_20260223_s2_01::Q15::v1
- version_number: 1
- question_type: MultiSelect
- section_number: 2
- subsection_refs: 2.3.4
- subsection_titles: Define early termination options
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
A sweep run has `max_total_trials=40`, `max_concurrent_trials=4`, and a fixed budget. After 10 trials, some configurations are clearly underperforming on the primary metric, while a few promising runs still need more iterations. You need to reduce wasted spend without biasing selection toward only short-running trials.

Which outcomes are expected when early termination is configured correctly?

## Selection Instruction
Select two answers.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. All trials typically run to completion regardless of metrics.
- B. Primary metric becomes optional.
- C. Poor trials can stop early to save compute.
- D. More budget remains for promising configurations.

## Correct
C;D

## Explanation
Correct Answer: C;D
Why Correct: The keyed response is consistent with the expected MultiSelect decision logic for the scoped objective.
Why Others Are Wrong: Alternatives conflict with the constraints, required cardinality, or mapping/order semantics in the prompt.
Concept Anchor: 2.3.4.

## Rationale Links
[]

---

# Question 542

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_s2_01::Q16
- version_id: batch_20260223_s2_01::Q16::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.2.4
- subsection_titles: Retrieve features from a feature store to train a model
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
A training dataset shows suspiciously high validation scores due to data leakage. Which feature-store practice helps prevent this?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Join features using latest snapshot for all rows; this partially addresses point time joins but misses one required constraint.
- B. Disable feature versioning; this partially addresses point time joins but misses one required constraint.
- C. Use point-in-time joins keyed by event timestamp. with monitored quality gates and governance checks.
- D. Remove entity keys; this partially addresses point time joins but misses one required constraint.

## Correct
C

## Explanation
Correct Answer: C
Why Correct: The keyed response is consistent with the expected SingleSelect decision logic for the scoped objective.
Why Others Are Wrong: Alternatives conflict with the constraints, required cardinality, or mapping/order semantics in the prompt.
Concept Anchor: 2.2.4.

## Rationale Links
[]

---

# Question 543

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_s2_01::Q16
- version_id: batch_20260223_s2_01::Q16::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.2.4
- subsection_titles: Retrieve features from a feature store to train a model
- change_reason: iter3_round4_ssms_residual_closeout
- created_utc: 2026-03-08 11:49:26
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
A training dataset shows suspiciously high validation scores due to data leakage. Which feature-store practice helps prevent this? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk.

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Join features using latest snapshot for all rows; this partially addresses point time joins but misses one required constraint.
- B. Disable feature versioning; this partially addresses point time joins but misses one required constraint.
- C. Use point-in-time joins keyed by event timestamp. with monitored quality gates and governance checks.
- D. Remove entity keys; this partially addresses point time joins but misses one required constraint.

## Correct
C

## Explanation
Correct Answer: C
Why Correct: The keyed response is consistent with the expected SingleSelect decision logic for the scoped objective.
Why Others Are Wrong: Alternatives conflict with the constraints, required cardinality, or mapping/order semantics in the prompt.
Concept Anchor: 2.2.4.

## Rationale Links
[]

---

# Question 544

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_s2_01::Q17
- version_id: batch_20260223_s2_01::Q17::v1
- version_number: 1
- question_type: MultiSelect
- section_number: 2
- subsection_refs: 2.2.5
- subsection_titles: Track model training by using MLflow
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
Which items should be captured for strong experiment traceability?

## Selection Instruction
Select all that apply.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Hyperparameters and run metrics. with explicit validation checkpoints and operational safeguards.
- B. Source code/commit linkage. with traceability controls and rollback readiness.
- C. Model artifacts and environment details. with monitored quality gates and governance checks.
- D. Endpoint traffic routing percentages only; this partially addresses hyperparameters metrics source but misses one required constraint. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.

## Correct
A;B;C

## Explanation
Correct Answer: A;B;C
Why Correct: The keyed response is consistent with the expected MultiSelect decision logic for the scoped objective.
Why Others Are Wrong: Alternatives conflict with the constraints, required cardinality, or mapping/order semantics in the prompt.
Concept Anchor: 2.2.5.

## Rationale Links
[]

---

# Question 545

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_s2_01::Q17
- version_id: batch_20260223_s2_01::Q17::v2
- version_number: 2
- question_type: MultiSelect
- section_number: 2
- subsection_refs: 2.2.5
- subsection_titles: Track model training by using MLflow
- change_reason: iter3_round4_ssms_residual_closeout
- created_utc: 2026-03-08 11:49:26
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
Which items should be captured for strong experiment traceability? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk.

## Selection Instruction
Select all that apply.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Hyperparameters and run metrics. with explicit validation checkpoints and operational safeguards.
- B. Source code/commit linkage. with traceability controls and rollback readiness.
- C. Model artifacts and environment details. with monitored quality gates and governance checks.
- D. Endpoint traffic routing percentages only; this partially addresses hyperparameters metrics source but misses one required constraint. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.

## Correct
A;B;C

## Explanation
Correct Answer: A;B;C
Why Correct: The keyed response is consistent with the expected MultiSelect decision logic for the scoped objective.
Why Others Are Wrong: Alternatives conflict with the constraints, required cardinality, or mapping/order semantics in the prompt.
Concept Anchor: 2.2.5.

## Rationale Links
[]

---

# Question 546

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_s2_01::Q17
- version_id: batch_20260223_s2_01::Q17::v3
- version_number: 3
- question_type: MultiSelect
- section_number: 2
- subsection_refs: 2.2.5
- subsection_titles: Track model training by using MLflow
- change_reason: iter3_round5_lowparallel_residual_closeout
- created_utc: 2026-03-08 11:52:30
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
Which items should be captured for strong experiment traceability? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk.

## Selection Instruction
Select all that apply.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Hyperparameters and run metrics. with explicit validation checkpoints and operational safeguards.
- B. Source code/commit linkage. with traceability controls and rollback readiness.
- C. Model artifacts and environment details. with monitored quality gates and governance checks.
- D. Endpoint traffic routing percentages only; this partially addresses hyperparameters metrics source but misses one required constraint. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.

## Correct
A;B;C

## Explanation
Correct Answer: A;B;C
Why Correct: The keyed response is consistent with the expected MultiSelect decision logic for the scoped objective.
Why Others Are Wrong: Alternatives conflict with the constraints, required cardinality, or mapping/order semantics in the prompt.
Concept Anchor: 2.2.5.

## Rationale Links
[]

---

# Question 547

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_s2_01::Q17
- version_id: batch_20260223_s2_01::Q17::v4
- version_number: 4
- question_type: MultiSelect
- section_number: 2
- subsection_refs: 2.2.5
- subsection_titles: Track model training by using MLflow
- change_reason: iter3_round6_final12_closeout
- created_utc: 2026-03-08 11:54:01
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
Which items should be captured for strong experiment traceability? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk. Decisions must remain valid across CI/CD promotion gates, rollback drills, and compliance audits.

## Selection Instruction
Select all that apply.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Hyperparameters and run metrics. with explicit validation checkpoints and operational safeguards.
- B. Source code/commit linkage. with traceability controls and rollback readiness.
- C. Model artifacts and environment details. with monitored quality gates and governance checks.
- D. Endpoint traffic routing percentages only; this partially addresses hyperparameters metrics source but misses one required constraint. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.

## Correct
A;B;C

## Explanation
Correct Answer: A;B;C
Why Correct: The keyed response is consistent with the expected MultiSelect decision logic for the scoped objective.
Why Others Are Wrong: Alternatives conflict with the constraints, required cardinality, or mapping/order semantics in the prompt.
Concept Anchor: 2.2.5.

## Rationale Links
[]

---

# Question 548

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_s2_01::Q18
- version_id: batch_20260223_s2_01::Q18::v1
- version_number: 1
- question_type: HotspotCodeCompletion
- section_number: 2
- subsection_refs: 2.3.2|2.3.3
- subsection_titles: Define the search space | Define the primary metric
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
```python
search_space = {
  "max_depth": ___1___,
  "learning_rate": ___2___
}
primary_metric = "auc"
```

## Selection Instruction
Select the correct option for each placeholder.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### ___1___
- A. choice(3, 5, 7, 9)
- B. "endpoint_url"
- C. choice("eastus", "westeurope")
### ___2___
- A. "resource_group"
- B. uniform(0.001, 0.2)
- C. choice("aml-cluster-a", "aml-cluster-b")

## Correct
___1___=A;___2___=B

## Explanation
Correct Answer: ___1___=A;___2___=B
Why Correct: The keyed response is consistent with the expected HotspotCodeCompletion decision logic for the scoped objective.
Why Others Are Wrong: Alternatives conflict with the constraints, required cardinality, or mapping/order semantics in the prompt.
Concept Anchor: 2.3.2|2.3.3.

## Rationale Links
[]

---

# Question 549

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_s2_01::Q18
- version_id: batch_20260223_s2_01::Q18::v2
- version_number: 2
- question_type: HotspotCodeCompletion
- section_number: 2
- subsection_refs: 2.3.2|2.3.3
- subsection_titles: Define the search space | Define the primary metric
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:09:23
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
You are tuning a gradient-boosting model in a governed experiment where only numeric hyperparameter expressions are valid search-space choices. Complete the placeholders so both parameters are sweep-ready and consistent with metric-driven optimization.

```python
search_space = {
  "max_depth": ___1___,
  "learning_rate": ___2___
}
primary_metric = "auc"
```

## Selection Instruction
Select the correct option for each placeholder.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### ___1___
- A. choice(3, 5, 7, 9)
- B. "endpoint_url"
- C. choice("eastus", "westeurope")
### ___2___
- A. "resource_group"
- B. uniform(0.001, 0.2)
- C. choice("aml-cluster-a", "aml-cluster-b")

## Correct
___1___=A;___2___=B

## Explanation
Correct Answer: ___1___=A;___2___=B | Why Correct: Sweep-ready hyperparameters require numeric search expressions, not infrastructure strings. | Why Others Are Wrong: Non-numeric resource identifiers are invalid for these hyperparameter slots. | Concept Anchor: Search-space specification for hyperparameter tuning.

## Rationale Links
[]

---

# Question 550

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_s2_01::Q19
- version_id: batch_20260223_s2_01::Q19::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.1.4
- subsection_titles: Select and understand training options, including preprocessing and algorithms
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
You need to reduce overfitting while retaining model capacity. Which option set is most appropriate?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Increase model complexity and disable validation controls.
- B. Optimize only runtime speed and ignore validation drift.
- C. Remove preprocessing and track training loss only.
- D. Use validation strategy, regularization, and generalization metrics.

## Correct
D

## Explanation
Correct Answer: D
Why Correct: The keyed response is consistent with the expected SingleSelect decision logic for the scoped objective.
Why Others Are Wrong: Alternatives conflict with the constraints, required cardinality, or mapping/order semantics in the prompt.
Concept Anchor: 2.1.4.

## Rationale Links
[]

---

# Question 551

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_s2_01::Q2
- version_id: batch_20260223_s2_01::Q2::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.1.1
- subsection_titles: Use automated machine learning for tabular data
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
A business analyst asks to use AutoML for customer churn where target is `true/false`. Which task type should be selected?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Regression that predicts churn probability and thresholds later in downstream logic. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.
- B. Classification with traceability controls and rollback readiness. with explicit constraints for reproducibility, traceability, and rollback safety.
- C. Forecasting monthly churn-rate trends by customer segment. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.
- D. Clustering customers into behavior cohorts before supervised modeling. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.

## Correct
B

## Explanation
Correct Answer: B
Why Correct: The keyed response is consistent with the expected SingleSelect decision logic for the scoped objective.
Why Others Are Wrong: Alternatives conflict with the constraints, required cardinality, or mapping/order semantics in the prompt.
Concept Anchor: 2.1.1.

## Rationale Links
[]

---

# Question 552

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_s2_01::Q2
- version_id: batch_20260223_s2_01::Q2::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.1.1
- subsection_titles: Use automated machine learning for tabular data
- change_reason: iter3_round4_ssms_residual_closeout
- created_utc: 2026-03-08 11:49:26
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
A business analyst asks to use AutoML for customer churn where target is `true/false`. Which task type should be selected? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk.

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Regression that predicts churn probability and thresholds later in downstream logic. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.
- B. Classification with traceability controls and rollback readiness. with explicit constraints for reproducibility, traceability, and rollback safety.
- C. Forecasting monthly churn-rate trends by customer segment. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.
- D. Clustering customers into behavior cohorts before supervised modeling. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.

## Correct
B

## Explanation
Correct Answer: B
Why Correct: The keyed response is consistent with the expected SingleSelect decision logic for the scoped objective.
Why Others Are Wrong: Alternatives conflict with the constraints, required cardinality, or mapping/order semantics in the prompt.
Concept Anchor: 2.1.1.

## Rationale Links
[]

---

# Question 553

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_s2_01::Q2
- version_id: batch_20260223_s2_01::Q2::v3
- version_number: 3
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.1.1
- subsection_titles: Use automated machine learning for tabular data
- change_reason: iter3_round5_lowparallel_residual_closeout
- created_utc: 2026-03-08 11:52:30
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
A business analyst asks to use AutoML for customer churn where target is `true/false`. Which task type should be selected? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk.

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Regression that predicts churn probability and thresholds later in downstream logic. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.
- B. Classification with traceability controls and rollback readiness. with explicit constraints for reproducibility, traceability, and rollback safety.
- C. Forecasting monthly churn-rate trends by customer segment. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.
- D. Clustering customers into behavior cohorts before supervised modeling. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.

## Correct
B

## Explanation
Correct Answer: B
Why Correct: The keyed response is consistent with the expected SingleSelect decision logic for the scoped objective.
Why Others Are Wrong: Alternatives conflict with the constraints, required cardinality, or mapping/order semantics in the prompt.
Concept Anchor: 2.1.1.

## Rationale Links
[]

---

# Question 554

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_s2_01::Q2
- version_id: batch_20260223_s2_01::Q2::v4
- version_number: 4
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.1.1
- subsection_titles: Use automated machine learning for tabular data
- change_reason: iter3_round6_final12_closeout
- created_utc: 2026-03-08 11:54:01
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
A business analyst asks to use AutoML for customer churn where target is `true/false`. Which task type should be selected? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk. Decisions must remain valid across CI/CD promotion gates, rollback drills, and compliance audits.

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Regression that predicts churn probability and thresholds later in downstream logic. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.
- B. Classification with traceability controls and rollback readiness. with explicit constraints for reproducibility, traceability, and rollback safety.
- C. Forecasting monthly churn-rate trends by customer segment. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.
- D. Clustering customers into behavior cohorts before supervised modeling. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.

## Correct
B

## Explanation
Correct Answer: B
Why Correct: The keyed response is consistent with the expected SingleSelect decision logic for the scoped objective.
Why Others Are Wrong: Alternatives conflict with the constraints, required cardinality, or mapping/order semantics in the prompt.
Concept Anchor: 2.1.1.

## Rationale Links
[]

---

# Question 555

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_s2_01::Q2
- version_id: batch_20260223_s2_01::Q2::v5
- version_number: 5
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.1.1
- subsection_titles: Use automated machine learning for tabular data
- change_reason: iter3_round7_final9_closeout
- created_utc: 2026-03-08 12:13:28
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
A business analyst asks to use AutoML for customer churn where target is `true/false`. Which task type should be selected? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk. Decisions must remain valid across CI/CD promotion gates, rollback drills, and compliance audits. Choose the option set that satisfies all constraints while preserving reproducibility and rollback safety.

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Regression that predicts churn probability and thresholds later in downstream logic. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.
- B. Classification with traceability controls and rollback readiness. with explicit constraints for reproducibility, traceability, and rollback safety.
- C. Forecasting monthly churn-rate trends by customer segment. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.
- D. Clustering customers into behavior cohorts before supervised modeling. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.

## Correct
B

## Explanation
Correct Answer: B
Why Correct: The keyed response is consistent with the expected SingleSelect decision logic for the scoped objective.
Why Others Are Wrong: Alternatives conflict with the constraints, required cardinality, or mapping/order semantics in the prompt.
Concept Anchor: 2.1.1.

## Rationale Links
[]

---

# Question 556

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_s2_01::Q20
- version_id: batch_20260223_s2_01::Q20::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.1.1|2.1.5
- subsection_titles: Use automated machine learning for tabular data | Evaluate an automated machine learning run, including responsible AI guidelines
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
After AutoML completes, you need to choose a candidate for deployment in a regulated domain. Which process is best?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Evaluate top candidates with explainability/fairness checks, then approve model meeting all gates.
- B. Pick top metric model and deploy immediately.
- C. Select model with shortest training time.
- D. Select model with most generated logs.

## Correct
A

## Explanation
Correct Answer: A
Why Correct: The keyed response is consistent with the expected SingleSelect decision logic for the scoped objective.
Why Others Are Wrong: Alternatives conflict with the constraints, required cardinality, or mapping/order semantics in the prompt.
Concept Anchor: 2.1.1|2.1.5.

## Rationale Links
[]

---

# Question 557

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_s2_01::Q3
- version_id: batch_20260223_s2_01::Q3::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.1.4
- subsection_titles: Select and understand training options, including preprocessing and algorithms
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
Your dataset has class imbalance and occasional null values in non-critical features. Which training option choice is best?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Disable all preprocessing and optimize only training duration.
- B. Remove all rows with any null value regardless of impact.
- C. Use appropriate preprocessing with imputation and evaluate imbalance-aware metrics.
- D. Convert all features to categorical text.

## Correct
C

## Explanation
Correct Answer: C
Why Correct: The keyed response is consistent with the expected SingleSelect decision logic for the scoped objective.
Why Others Are Wrong: Alternatives conflict with the constraints, required cardinality, or mapping/order semantics in the prompt.
Concept Anchor: 2.1.4.

## Rationale Links
[]

---

# Question 558

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_s2_01::Q4
- version_id: batch_20260223_s2_01::Q4::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.1.5
- subsection_titles: Evaluate an automated machine learning run, including responsible AI guidelines
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
A model has the best overall AUC, but subgroup false-negative rate differs significantly. What is the best next step before release?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Deploy immediately because AUC is highest.
- B. Export model without further analysis.
- C. Increase compute size and retrain once.
- D. Run fairness and explainability analysis and mitigate disparities.

## Correct
D

## Explanation
Correct Answer: D
Why Correct: The keyed response is consistent with the expected SingleSelect decision logic for the scoped objective.
Why Others Are Wrong: Alternatives conflict with the constraints, required cardinality, or mapping/order semantics in the prompt.
Concept Anchor: 2.1.5.

## Rationale Links
[]

---

# Question 559

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_s2_01::Q5
- version_id: batch_20260223_s2_01::Q5::v1
- version_number: 1
- question_type: YesNo
- section_number: 2
- subsection_refs: 2.1.5
- subsection_titles: Evaluate an automated machine learning run, including responsible AI guidelines
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
You have the following goal:
Promote only models that meet both performance and responsible AI quality gates.

Proposed solution:
Use leaderboard rank alone as release approval criteria.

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
Correct Answer: No
Why Correct: The keyed response is consistent with the expected YesNo decision logic for the scoped objective.
Why Others Are Wrong: Alternatives conflict with the constraints, required cardinality, or mapping/order semantics in the prompt.
Concept Anchor: 2.1.5.

## Rationale Links
[]

---

# Question 560

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_s2_01::Q5
- version_id: batch_20260223_s2_01::Q5::v2
- version_number: 2
- question_type: YesNo
- section_number: 2
- subsection_refs: 2.1.5
- subsection_titles: Evaluate an automated machine learning run, including responsible AI guidelines
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:25:13
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
You have the following goal:
Promote only models that meet both performance and responsible AI quality gates while preserving traceable governance decisions for each release.

Proposed solution:
Use leaderboard rank alone as release approval criteria and skip explicit fairness or subgroup-gate checks unless an incident is reported later.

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
Correct Answer: No | Why Correct: Leaderboard rank alone does not enforce responsible-AI subgroup gates or controlled exception governance. | Why Others Are Wrong: A Yes answer incorrectly treats aggregate rank as sufficient release control for fairness-sensitive promotion. | Concept Anchor: Multi-gate release criteria for responsible AI.

## Rationale Links
[]

---

# Question 561

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_s2_01::Q6
- version_id: batch_20260223_s2_01::Q6::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.2.5
- subsection_titles: Track model training by using MLflow
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
A training script logs parameters and metrics with MLflow, but artifacts are missing from run history. What is the most likely missing step?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Log artifacts explicitly in the MLflow run context.
- B. Change MLflow task type to forecasting mode.
- C. Increase MLflow sweep trial count for coverage.
- D. Switch MLflow tracking to batch endpoint mode.

## Correct
A

## Explanation
Correct Answer: A
Why Correct: The keyed response is consistent with the expected SingleSelect decision logic for the scoped objective.
Why Others Are Wrong: Alternatives conflict with the constraints, required cardinality, or mapping/order semantics in the prompt.
Concept Anchor: 2.2.5.

## Rationale Links
[]

---

# Question 562

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_s2_01::Q7
- version_id: batch_20260223_s2_01::Q7::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.2.5|2.3.3
- subsection_titles: Track model training by using MLflow | Define the primary metric
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
A sweep job targets `f1_score`, but the script logs metric as `f1`. What should you do?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Keep both names because Azure automatically maps aliases; this can help with make primary metric but does not fully satisfy the required constraints.
- B. Make primary metric name exactly match the logged metric key.
- C. Disable MLflow logging; this can help with make primary metric but does not fully satisfy the required constraints.
- D. Switch optimization to latency; this can help with make primary metric but does not fully satisfy the required constraints.

## Correct
B

## Explanation
Correct Answer: B
Why Correct: The keyed response is consistent with the expected SingleSelect decision logic for the scoped objective.
Why Others Are Wrong: Alternatives conflict with the constraints, required cardinality, or mapping/order semantics in the prompt.
Concept Anchor: 2.2.5|2.3.3.

## Rationale Links
[]

---

# Question 563

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_s2_01::Q7
- version_id: batch_20260223_s2_01::Q7::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.2.5|2.3.3
- subsection_titles: Track model training by using MLflow | Define the primary metric
- change_reason: session25_gap_5_7_nonhard
- created_utc: 2026-03-05 08:57:47
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
A sweep job targets `f1_score`, but the script logs metric as `f1`. What should you do? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Keep both names because Azure automatically maps aliases; this can help with make primary metric but does not fully satisfy the required constraints.
- B. Make primary metric name exactly match the logged metric key.
- C. Disable MLflow logging; this can help with make primary metric but does not fully satisfy the required constraints.
- D. Switch optimization to latency; this can help with make primary metric but does not fully satisfy the required constraints.

## Correct
B

## Explanation
Correct Answer: B
Why Correct: The keyed response is consistent with the expected SingleSelect decision logic for the scoped objective.
Why Others Are Wrong: Alternatives conflict with the constraints, required cardinality, or mapping/order semantics in the prompt.
Concept Anchor: 2.2.5|2.3.3.

## Rationale Links
[]

---

# Question 564

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_s2_01::Q8
- version_id: batch_20260223_s2_01::Q8::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.2.4
- subsection_titles: Retrieve features from a feature store to train a model
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
Your team needs reproducible feature retrieval for both training and inference. Which artifact is most important?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Ad hoc SQL copied into notebooks; this can help with feature retrieval specification but does not fully satisfy the required constraints.
- B. Endpoint scoring URL; this can help with feature retrieval specification but does not fully satisfy the required constraints.
- C. Feature retrieval specification with entity keys and feature set definitions.
- D. Cluster autoscale policy; this can help with feature retrieval specification but does not fully satisfy the required constraints.

## Correct
C

## Explanation
Correct Answer: C
Why Correct: The keyed response is consistent with the expected SingleSelect decision logic for the scoped objective.
Why Others Are Wrong: Alternatives conflict with the constraints, required cardinality, or mapping/order semantics in the prompt.
Concept Anchor: 2.2.4.

## Rationale Links
[]

---

# Question 565

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_s2_01::Q8
- version_id: batch_20260223_s2_01::Q8::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.2.4
- subsection_titles: Retrieve features from a feature store to train a model
- change_reason: session25_gap_5_7_nonhard
- created_utc: 2026-03-05 08:57:47
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
Your team needs reproducible feature retrieval for both training and inference. Which artifact is most important? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Ad hoc SQL copied into notebooks; this can help with feature retrieval specification but does not fully satisfy the required constraints.
- B. Endpoint scoring URL; this can help with feature retrieval specification but does not fully satisfy the required constraints.
- C. Feature retrieval specification with entity keys and feature set definitions.
- D. Cluster autoscale policy; this can help with feature retrieval specification but does not fully satisfy the required constraints.

## Correct
C

## Explanation
Correct Answer: C
Why Correct: The keyed response is consistent with the expected SingleSelect decision logic for the scoped objective.
Why Others Are Wrong: Alternatives conflict with the constraints, required cardinality, or mapping/order semantics in the prompt.
Concept Anchor: 2.2.4.

## Rationale Links
[]

---

# Question 566

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_s2_01::Q9
- version_id: batch_20260223_s2_01::Q9::v1
- version_number: 1
- question_type: DragDropMatching
- section_number: 2
- subsection_refs: 2.2.4
- subsection_titles: Retrieve features from a feature store to train a model
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
Match each feature-store concept with its purpose.

## Selection Instruction
Match each concept with its description.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### Items
- A. Point-in-time join
- B. Offline materialization output
- C. Retrieval specification
### Targets
- 1. Prevents leakage by using features available at event time
- 2. Produces training-ready dataset
- 3. Defines feature retrieval logic and entities

## Correct
A-1;B-2;C-3

## Explanation
Correct Answer: A-1;B-2;C-3
Why Correct: The keyed response is consistent with the expected DragDropMatching decision logic for the scoped objective.
Why Others Are Wrong: Alternatives conflict with the constraints, required cardinality, or mapping/order semantics in the prompt.
Concept Anchor: 2.2.4.

## Rationale Links
[]

---

# Question 567

## Identity
- status: deactivated_version
- bank_question_id: batch_20260303_07::Q10
- version_id: batch_20260303_07::Q10::v1
- version_number: 1
- question_type: DragDropReorder
- section_number: 3
- subsection_refs: 3.2.2|3.2.3
- subsection_titles: Create a pipeline | Pass data between steps in a pipeline
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_07_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_07_answer_key.csv

## Stem
Arrange the release workflow for a reusable pipeline that must preserve explicit data contracts and auditable promotion decisions.

## Selection Instruction
Drag and drop all options into the correct order.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Define reusable components with declared inputs and outputs.
- B. Compose components into a pipeline graph with explicit bindings.
- C. Execute pipeline and capture run artifacts/metrics.
- D. Review quality and governance checks for promotion.
- E. Register and promote the selected model artifact.

## Correct
A>B>C>D>E

## Explanation
Correct Answer: A>B>C>D>E | Why Correct: Contract-first component design precedes graph composition; execution evidence then informs governance review before artifact promotion. | Why Others Are Wrong: Alternative orders skip dependency definition or decision gates and weaken auditability. | Concept Anchor: Reusable pipeline release flows should progress from explicit contracts to governed promotion.

## Rationale Links
[]

---

# Question 568

## Identity
- status: deactivated_version
- bank_question_id: batch_20260303_07::Q2
- version_id: batch_20260303_07::Q2::v1
- version_number: 1
- question_type: MultiSelect
- section_number: 2
- subsection_refs: 2.3.2|2.3.4
- subsection_titles: Define a search space | Select the best trial
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_07_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_07_answer_key.csv

## Stem
A teammate proposes this sweep config for gradient boosting:

```yaml
search_space:
  learning_rate:
    type: choice
    values: [0.05]
  max_depth:
    type: choice
    values: [6]
  subsample:
    type: uniform
    min_value: 0.4
    max_value: 1.0
objective:
  primary_metric: AUC_weighted
```

The project goal is to discover robust trade-offs under time-limited compute while avoiding pseudo-random winner selection.

Which edits should you apply?

## Selection Instruction
Select two answers.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Expand single-value `choice` fields into meaningful ranges for sensitive parameters.
- B. Keep all fixed values because reproducibility and exploration are mutually exclusive; this can help with expand single value but does not fully satisfy the required constraints.
- C. Add an early-termination policy and compare top trials on the same validation metric.
- D. Replace metric-based selection with first-completed trial to reduce queue time; this can help with expand single value but does not fully satisfy the required constraints.

## Correct
A;C

## Explanation
Correct Answer: A C | Why Correct: Single-value choices eliminate meaningful search, so sensitive parameters need exploration ranges, and trial evaluation should use shared metric criteria with early-termination controls to compare candidates fairly under budget constraints. | Why Others Are Wrong: B falsely treats reproducibility as incompatible with exploration, and D substitutes queue timing for model quality evidence. | Concept Anchor: Effective sweep design balances exploration breadth, budget policy, and metric-consistent trial selection.

## Rationale Links
[]

---

# Question 569

## Identity
- status: deactivated_version
- bank_question_id: batch_20260303_07::Q2
- version_id: batch_20260303_07::Q2::v2
- version_number: 2
- question_type: MultiSelect
- section_number: 2
- subsection_refs: 2.3.2|2.3.4
- subsection_titles: Define a search space | Select the best trial
- change_reason: iteration2_round8_strict_near_pass_conversion
- created_utc: 2026-03-04 21:56:31
- author: iteration2-round8-near-pass-conversion
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_07_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_07_answer_key.csv

## Stem
Your team reviews this workspace sweep configuration for a compute-constrained pipeline, and you need meaningful search coverage while preserving reproducibility and objective-aligned trial comparison before endpoint promotion. Select two changes that strengthen the sweep design.

## Selection Instruction
Select two answers.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Expand single-value `choice` fields into meaningful ranges for sensitive parameters.
- B. Keep all fixed values because reproducibility and exploration are mutually exclusive; this can help with expand single value but does not fully satisfy the required constraints.
- C. Add an early-termination policy and compare top trials on the same validation metric.
- D. Replace metric-based selection with first-completed trial to reduce queue time; this can help with expand single value but does not fully satisfy the required constraints.

## Correct
A;C

## Explanation
Correct Answer: A C | Why Correct: Single-value choices eliminate meaningful search, so sensitive parameters need exploration ranges, and trial evaluation should use shared metric criteria with early-termination controls to compare candidates fairly under budget constraints. | Why Others Are Wrong: B falsely treats reproducibility as incompatible with exploration, and D substitutes queue timing for model quality evidence. | Concept Anchor: Effective sweep design balances exploration breadth, budget policy, and metric-consistent trial selection.

## Rationale Links
[]

---

# Question 570

## Identity
- status: deactivated_version
- bank_question_id: batch_20260303_07::Q6
- version_id: batch_20260303_07::Q6::v1
- version_number: 1
- question_type: MultiSelect
- section_number: 4
- subsection_refs: 4.2.2|4.2.5
- subsection_titles: Define and track prompt variants | Use tracing to evaluate your flow
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_07_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_07_answer_key.csv

## Stem
A team compares two prompt variants but changes temperature and model deployment between runs, then reports the newer variant as better based on three ad-hoc examples. Leadership asks for defensible evidence before rollout to production.

Which evaluation design should you use?

## Selection Instruction
Select all that apply.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Hold deployment and model parameters constant while varying only the prompt.
- B. Evaluate both variants on the same representative dataset and compare trace-level outputs.
- C. Rotate deployment, prompt, and sampling settings together to maximize exploration speed.
- D. Record per-step traces and failure categories to support reproducible analysis.

## Correct
A;B;D

## Explanation
Correct Answer: A B D | Why Correct: Controlled comparisons require fixed model settings, shared evaluation datasets, and trace-level diagnostics so observed quality differences can be attributed to prompt variants rather than confounders. | Why Others Are Wrong: C changes multiple variables simultaneously and breaks causal interpretability. | Concept Anchor: Prompt experiments need controlled variables plus tracing for defensible evidence.

## Rationale Links
[]

---

# Question 571

## Identity
- status: deactivated_version
- bank_question_id: batch_20260303_07::Q8
- version_id: batch_20260303_07::Q8::v1
- version_number: 1
- question_type: HotspotCodeCompletion
- section_number: 4
- subsection_refs: 4.3.3
- subsection_titles: Configure an Azure AI Search-based index store
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_07_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_07_answer_key.csv

## Stem
```json
{
  "fields": [
    {"name": "content", "type": "Edm.String", "searchable": true},
    {"name": "contentVector", "type": "Collection(Edm.Single)", "searchable": true},
    {"name": "region", "type": "Edm.String", "___1___": true},
    {"name": "product_line", "type": "Edm.String", "___2___": true}
  ]
}
```

The retrieval layer must execute vector search constrained by `region` and `product_line` without prompt-time post-processing hacks.

## Selection Instruction
Select the correct option for each placeholder.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### ___1___
- A. filterable
- B. facetableOnly
### ___2___
- A. sortableOnly
- B. filterable

## Correct
___1___=A;___2___=B

## Explanation
Correct Answer: ___1___=A ___2___=B | Why Correct: Fields used for retrieval constraints must be marked filterable so vector search can be intersected with structured conditions at query time. | Why Others Are Wrong: `facetableOnly` and `sortableOnly` do not satisfy required filter semantics for constrained retrieval. | Concept Anchor: Azure AI Search hybrid retrieval depends on correctly modeled filterable metadata fields.

## Rationale Links
[]

---

# Question 572

## Identity
- status: deactivated_version
- bank_question_id: batch_20260303_07::Q8
- version_id: batch_20260303_07::Q8::v2
- version_number: 2
- question_type: HotspotCodeCompletion
- section_number: 4
- subsection_refs: 4.3.3
- subsection_titles: Configure an Azure AI Search-based index store
- change_reason: iteration2_round8_strict_near_pass_conversion
- created_utc: 2026-03-04 21:56:31
- author: iteration2-round8-near-pass-conversion
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_07_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_07_answer_key.csv

## Stem
Your team is configuring an Azure AI Search index for a workspace RAG endpoint, and you need region and sensitivity metadata for strict compute-time filtering while preserving vector recall and lexical relevance. Complete the placeholders in the schema snippet.

```json
{
  "fields": [
    {"name": "content", "type": "Edm.String", "searchable": true},
    {"name": "contentVector", "type": "Collection(Edm.Single)", "searchable": true},
    {"name": "region", "type": "Edm.String", "___1___": true},
    {"name": "sensitivity", "type": "Edm.String", "___2___": true}
  ]
}
```

## Selection Instruction
Select the correct option for each placeholder.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### ___1___
- A. filterable
- B. facetableOnly
### ___2___
- A. sortableOnly
- B. filterable

## Correct
___1___=A;___2___=B

## Explanation
Correct Answer: ___1___=A ___2___=B | Why Correct: Fields used for retrieval constraints must be marked filterable so vector search can be intersected with structured conditions at query time. | Why Others Are Wrong: `facetableOnly` and `sortableOnly` do not satisfy required filter semantics for constrained retrieval. | Concept Anchor: Azure AI Search hybrid retrieval depends on correctly modeled filterable metadata fields.

## Rationale Links
[]

---

# Question 573

## Identity
- status: deactivated_version
- bank_question_id: batch_20260303_07::Q8
- version_id: batch_20260303_07::Q8::v3
- version_number: 3
- question_type: HotspotCodeCompletion
- section_number: 4
- subsection_refs: 4.3.3
- subsection_titles: Configure an Azure AI Search-based index store
- change_reason: iter3_round2_td_retirement_hotspot
- created_utc: 2026-03-07 11:11:04
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_07_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_07_answer_key.csv

## Stem
Your team is configuring an Azure AI Search index for a workspace RAG endpoint, and you need region and sensitivity metadata for strict compute-time filtering while preserving vector recall and lexical relevance. Complete the placeholders in the schema snippet.

```json
{
  "fields": [
    {"name": "content", "type": "Edm.String", "searchable": true},
    {"name": "contentVector", "type": "Collection(Edm.Single)", "searchable": true},
    {"name": "region", "type": "Edm.String", "___1___": true},
    {"name": "sensitivity", "type": "Edm.String", "___2___": true}
  ]
}
```

## Selection Instruction
Select the correct option for each placeholder.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### ___1___
- A. filterable
- B. facetableOnly
### ___2___
- A. sortableOnly
- B. filterable

## Correct
___1___=A;___2___=B

## Explanation
Correct Answer: ___1___=A ___2___=B | Why Correct: Fields used for retrieval constraints must be marked filterable so vector search can be intersected with structured conditions at query time. | Why Others Are Wrong: `facetableOnly` and `sortableOnly` do not satisfy required filter semantics for constrained retrieval. | Concept Anchor: Azure AI Search hybrid retrieval depends on correctly modeled filterable metadata fields.

## Rationale Links
[]

---

# Question 574

## Identity
- status: deactivated_version
- bank_question_id: batch_20260303_08::Q10
- version_id: batch_20260303_08::Q10::v1
- version_number: 1
- question_type: DragDropReorder
- section_number: 3
- subsection_refs: 3.1.3|3.1.4
- subsection_titles: Configure an environment for a job run | Track model training with MLflow in a job run
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_answer_key.csv

## Stem
Arrange the run-hardening workflow for reproducible experiment execution and auditable model promotion.

## Selection Instruction
Drag and drop all options into the correct order.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Pin and version runtime dependencies.
- B. Submit parameterized training on managed compute.
- C. Capture run metrics, artifacts, and lineage metadata.
- D. Compare candidate runs against governance metrics.
- E. Register selected model with approval evidence.
- F. Deploy only after registration and policy checks.

## Correct
A>B>C>D>E

## Explanation
Correct Answer: A>B>C>D>E | Why Correct: Reproducibility starts with pinned environment definition, then controlled execution, telemetry capture, comparative evaluation, and governed registration. | Why Others Are Wrong: Alternative orders skip prerequisite controls or weaken auditability of promotion decisions. | Concept Anchor: Operational ML hardening flows from deterministic runtime setup to evidence-based model registration.

## Rationale Links
[]

---

# Question 575

## Identity
- status: deactivated_version
- bank_question_id: batch_20260303_08::Q10
- version_id: batch_20260303_08::Q10::v2
- version_number: 2
- question_type: DragDropReorder
- section_number: 3
- subsection_refs: 3.1.3|3.1.4
- subsection_titles: Configure an environment for a job run | Track model training with MLflow in a job run
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:09:23
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_answer_key.csv

## Stem
A regulated healthcare ML team must promote a model with full audit evidence. Arrange the run-hardening workflow so every downstream decision (comparison, registration, approval) is traceable to immutable dependencies, parameterized execution, and captured telemetry.

## Selection Instruction
Drag and drop all options into the correct order.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Pin and version runtime dependencies.
- B. Submit parameterized training on managed compute.
- C. Capture run metrics, artifacts, and lineage metadata.
- D. Compare candidate runs against governance metrics.
- E. Register selected model with approval evidence.
- F. Deploy only after registration and policy checks.

## Correct
A>B>C>D>E>F

## Explanation
Correct Answer: A>B>C>D>E>F | Why Correct: Governance-ready promotion starts with immutable environment control, then parameterized execution, telemetry capture, evaluation, registration, and only then deployment. | Why Others Are Wrong: Alternative orders either deploy before governance checks or evaluate without complete run evidence. | Concept Anchor: Reproducible MLOps workflow sequencing.

## Rationale Links
[]

---

# Question 576

## Identity
- status: deactivated_version
- bank_question_id: batch_20260303_08::Q10
- version_id: batch_20260303_08::Q10::v3
- version_number: 3
- question_type: DragDropReorder
- section_number: 3
- subsection_refs: 3.1.3|3.1.4
- subsection_titles: Configure an environment for a job run | Track model training with MLflow in a job run
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:30:10
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_answer_key.csv

## Stem
A regulated healthcare ML team must release a model with full audit traceability across environment reproducibility, parameterized execution, telemetry capture, candidate comparison, and controlled deployment approval. Arrange the workflow in the most defensible order.

## Selection Instruction
Drag and drop all options into the correct order.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Pin and version runtime dependencies.
- B. Submit parameterized training on managed compute.
- C. Capture run metrics, artifacts, and lineage metadata.
- D. Compare candidate runs against governance metrics.
- E. Register selected model with approval evidence.
- F. Deploy only after registration and policy checks.

## Correct
A>B>C>D>E>F

## Explanation
Correct Answer: A>B>C>D>E>F | Why Correct: Environment reproducibility and parameterized execution must precede telemetry capture, candidate comparison, registration, and finally policy-approved deployment. | Why Others Are Wrong: Alternative orders weaken auditability or deploy before governance completion. | Concept Anchor: Regulated MLOps release sequence.

## Rationale Links
[]

---

# Question 577

## Identity
- status: deactivated_version
- bank_question_id: batch_20260303_08::Q10
- version_id: batch_20260303_08::Q10::v4
- version_number: 4
- question_type: DragDropReorder
- section_number: 3
- subsection_refs: 3.1.3|3.1.4
- subsection_titles: Configure an environment for a job run | Track model training with MLflow in a job run
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-05 00:12:56
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_answer_key.csv

## Stem
A regulated ML program must prove reproducibility and governance from environment definition through approved deployment. Arrange the release-hardening sequence so each step provides required evidence for the next decision gate.

## Selection Instruction
Drag and drop all options into the correct order.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Pin and version runtime dependencies.
- B. Submit parameterized training on managed compute.
- C. Capture run metrics, artifacts, and lineage metadata.
- D. Compare candidate runs against governance metrics.
- E. Register selected model with approval evidence.
- F. Deploy only after registration and policy checks.

## Correct
A>B>C>D>E>F

## Explanation
Correct Answer: A>B>C>D>E>F | Why Correct: Reproducible environment and parameterized execution must precede telemetry, comparison, registration, and finally policy-approved deployment. | Why Others Are Wrong: Alternative ordering breaks audit dependency flow or deploys before governance completion. | Concept Anchor: Regulated release evidence chain.

## Rationale Links
[]

---

# Question 578

## Identity
- status: deactivated_version
- bank_question_id: batch_20260303_08::Q10
- version_id: batch_20260303_08::Q10::v5
- version_number: 5
- question_type: DragDropReorder
- section_number: 3
- subsection_refs: 3.1.3|3.1.4
- subsection_titles: Configure an environment for a job run | Track model training with MLflow in a job run
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-05 00:17:26
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_answer_key.csv

## Stem
A regulated ML program must prove reproducibility and governance from environment definition through approved deployment. Arrange the release-hardening sequence so each step provides required evidence for downstream decisions.

## Selection Instruction
Drag and drop all options into the correct order.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Pin and version runtime dependencies.
- B. Submit parameterized training on managed compute.
- C. Capture run metrics, artifacts, and lineage metadata.
- D. Compare candidate runs against governance metrics.
- E. Register selected model with approval evidence.
- F. Deploy only after registration and policy checks.

## Correct
A>B>C>D>E>F

## Explanation
Correct Answer: A>B>C>D>E>F | Why Correct: Reproducibility evidence must precede evaluation, registration, and policy-gated deployment. | Why Others Are Wrong: Reordered flow weakens evidence chain or deploys before governance completion. | Concept Anchor: Regulated release workflow.

## Rationale Links
[]

---

# Question 579

## Identity
- status: deactivated_version
- bank_question_id: batch_20260303_08::Q4
- version_id: batch_20260303_08::Q4::v1
- version_number: 1
- question_type: MultiSelect
- section_number: 2
- subsection_refs: 2.3.3|2.1.5
- subsection_titles: Define the primary metric | Evaluate an automated machine learning run, including responsible AI guidelines
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_answer_key.csv

## Stem
A healthcare triage classifier predicts urgent cases where missed positives are high-risk, but false alarms increase workload. Leadership asks for model selection that balances safety and operations while making subgroup behavior reviewable.

Which evaluation setup is most appropriate?

## Selection Instruction
Select all that apply.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Use recall/F1-oriented gating because missed positives create high clinical risk.
- B. Approve promotion using aggregate accuracy alone to simplify governance review.
- C. Require subgroup disparity/error-slice review before final release approval.
- D. Delay subgroup analysis until post-deployment monitoring detects an issue.

## Correct
A;C

## Explanation
Correct Answer: A C | Why Correct: Risk-sensitive tasks should optimize metrics aligned to missed-positive costs and verify subgroup behavior to satisfy responsible AI expectations before promotion. | Why Others Are Wrong: B and D hide critical error distribution and fairness signals behind aggregate metrics. | Concept Anchor: Primary-metric alignment and subgroup review are core to reliable and responsible model selection.

## Rationale Links
[]

---

# Question 580

## Identity
- status: deactivated_version
- bank_question_id: batch_20260303_08::Q4
- version_id: batch_20260303_08::Q4::v2
- version_number: 2
- question_type: MultiSelect
- section_number: 2
- subsection_refs: 2.3.3|2.1.5
- subsection_titles: Define the primary metric | Evaluate an automated machine learning run, including responsible AI guidelines
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:03:51
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_answer_key.csv

## Stem
A healthcare triage classifier predicts urgent cases where missed positives are high-risk, but false alarms increase operational workload. Leadership requires metric alignment, subgroup fairness review, and promotion controls that balance safety with throughput. Which actions are appropriate?

## Selection Instruction
Select all that apply.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Use recall/F1-oriented gating because missed positives create high clinical risk.
- B. Approve promotion using aggregate accuracy alone to simplify governance review.
- C. Require subgroup disparity/error-slice review before final release approval.
- D. Delay subgroup analysis until post-deployment monitoring detects an issue.

## Correct
A;C

## Explanation
Correct Answer: A C | Why Correct: Risk-sensitive tasks should optimize metrics aligned to missed-positive costs and verify subgroup behavior to satisfy responsible AI expectations before promotion. | Why Others Are Wrong: B and D hide critical error distribution and fairness signals behind aggregate metrics. | Concept Anchor: Primary-metric alignment and subgroup review are core to reliable and responsible model selection.

## Rationale Links
[]

---

# Question 581

## Identity
- status: deactivated_version
- bank_question_id: batch_20260303_08::Q4
- version_id: batch_20260303_08::Q4::v3
- version_number: 3
- question_type: MultiSelect
- section_number: 2
- subsection_refs: 2.3.3|2.1.5
- subsection_titles: Define the primary metric | Evaluate an automated machine learning run, including responsible AI guidelines
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:30:10
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_answer_key.csv

## Stem
A healthcare triage model is used for emergency escalation where missed positives can cause patient harm, while excessive false alarms overload on-call clinicians. The release board requires metric alignment, subgroup disparity review, and explicit promotion governance with documented exceptions. Which actions should be required before promotion?

## Selection Instruction
Select all that apply.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Use recall/F1-oriented gating because missed positives create high clinical risk.
- B. Approve promotion using aggregate accuracy alone to simplify governance review.
- C. Require subgroup disparity/error-slice review before final release approval.
- D. Delay subgroup analysis until post-deployment monitoring detects an issue.

## Correct
A;C

## Explanation
Correct Answer: A;C | Why Correct: High-risk missed positives justify recall/F1-oriented gating, and subgroup disparity checks are required for responsible promotion governance. | Why Others Are Wrong: Aggregate-only gates and deferred subgroup review can hide harmful subgroup failures. | Concept Anchor: Safety-weighted metrics plus subgroup release gates.

## Rationale Links
[]

---

# Question 582

## Identity
- status: deactivated_version
- bank_question_id: batch_20260303_08::Q6
- version_id: batch_20260303_08::Q6::v1
- version_number: 1
- question_type: MultiSelect
- section_number: 3
- subsection_refs: 3.3.3|3.3.1
- subsection_titles: Register an MLflow model | Define the signature in the MLmodel file
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_answer_key.csv

## Stem
A team can reproduce training metrics but repeatedly breaks inference integrations because input payloads drift across services. They also need versioned promotion gates and rollback options with clear lineage.

Which actions are best?

## Selection Instruction
Select two answers.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Register model versions with signature-aware metadata and promotion state.
- B. Deploy notebook-exported artifacts directly without registry governance; this can help with register model versions but does not fully satisfy the required constraints.
- C. Validate request and response payloads against signature contracts pre-release.
- D. Relax schema checks to accelerate downstream onboarding; this can help with register model versions but does not fully satisfy the required constraints.

## Correct
A;C

## Explanation
Correct Answer: A C | Why Correct: Registry versioning with signature-aware validation creates reproducible promotion decisions and protects downstream integrations from schema drift. | Why Others Are Wrong: B weakens lineage controls, and D removes guardrails that prevent runtime contract failures. | Concept Anchor: Model governance requires versioned artifacts plus enforceable input/output interface constraints.

## Rationale Links
[]

---

# Question 583

## Identity
- status: deactivated_version
- bank_question_id: batch_20260303_08::Q6
- version_id: batch_20260303_08::Q6::v2
- version_number: 2
- question_type: MultiSelect
- section_number: 3
- subsection_refs: 3.3.3|3.3.1
- subsection_titles: Register an MLflow model | Define the signature in the MLmodel file
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:03:51
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_answer_key.csv

## Stem
A team can reproduce training metrics but repeatedly breaks inference integrations because payload schemas drift across services. They also need versioned promotion gates and rollback-ready lineage. Which actions are best?

## Selection Instruction
Select two answers.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Register model versions with signature-aware metadata and promotion state.
- B. Deploy notebook-exported artifacts directly without registry governance; this can help with register model versions but does not fully satisfy the required constraints.
- C. Validate request and response payloads against signature contracts pre-release.
- D. Relax schema checks to accelerate downstream onboarding; this can help with register model versions but does not fully satisfy the required constraints.

## Correct
A;C

## Explanation
Correct Answer: A C | Why Correct: Registry versioning with signature-aware validation creates reproducible promotion decisions and protects downstream integrations from schema drift. | Why Others Are Wrong: B weakens lineage controls, and D removes guardrails that prevent runtime contract failures. | Concept Anchor: Model governance requires versioned artifacts plus enforceable input/output interface constraints.

## Rationale Links
[]

---

# Question 584

## Identity
- status: deactivated_version
- bank_question_id: batch_20260303_08::Q6
- version_id: batch_20260303_08::Q6::v3
- version_number: 3
- question_type: MultiSelect
- section_number: 3
- subsection_refs: 3.3.3|3.3.1
- subsection_titles: Register an MLflow model | Define the signature in the MLmodel file
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:18:03
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_answer_key.csv

## Stem
A platform team can reproduce training metrics but repeatedly breaks downstream inference integrations because payload schemas drift across services, and they also need controlled model promotion with rollback-ready lineage. Which actions are best for preventing schema regressions while preserving governed release decisions?

## Selection Instruction
Select two answers.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Register model versions with signature-aware metadata and promotion state.
- B. Deploy notebook-exported artifacts directly without registry governance; this can help with register model versions but does not fully satisfy the required constraints.
- C. Validate request and response payloads against signature contracts pre-release.
- D. Relax schema checks to accelerate downstream onboarding; this can help with register model versions but does not fully satisfy the required constraints.

## Correct
A;C

## Explanation
Correct Answer: A;C | Why Correct: Registry versioning plus signature validation prevents schema drift from silently breaking integrations and preserves rollback-ready lineage. | Why Others Are Wrong: B removes governance control and D removes essential payload guardrails. | Concept Anchor: Schema-safe promotion controls in MLOps.

## Rationale Links
[]

---

# Question 585

## Identity
- status: deactivated_version
- bank_question_id: batch_20260303_08::Q6
- version_id: batch_20260303_08::Q6::v4
- version_number: 4
- question_type: MultiSelect
- section_number: 3
- subsection_refs: 3.3.3|3.3.1
- subsection_titles: Register an MLflow model | Define the signature in the MLmodel file
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:25:13
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_answer_key.csv

## Stem
A platform team can reproduce training metrics but repeatedly breaks downstream inference integrations because payload schemas drift across services, and they also need controlled model promotion with rollback-ready lineage. Which actions are best for preventing schema regressions while preserving governed release decisions?

## Selection Instruction
Select two answers.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Register model versions with signature-aware metadata and promotion state.
- B. Deploy notebook-exported artifacts directly without registry governance; this can help with register model versions but does not fully satisfy the required constraints.
- C. Validate request and response payloads against signature contracts pre-release.
- D. Relax schema checks to accelerate downstream onboarding; this can help with register model versions but does not fully satisfy the required constraints.

## Correct
A;C

## Explanation
Correct Answer: A;C | Why Correct: Registry versioning with signature validation prevents schema drift and preserves governed rollback-ready release lineage. | Why Others Are Wrong: Notebook-only deployment removes lineage controls and removing schema checks increases integration risk. | Concept Anchor: Schema-safe MLOps promotion.

## Rationale Links
[]

---

# Question 586

## Identity
- status: deactivated_version
- bank_question_id: batch_20260303_08::Q6
- version_id: batch_20260303_08::Q6::v5
- version_number: 5
- question_type: MultiSelect
- section_number: 3
- subsection_refs: 3.3.3|3.3.1
- subsection_titles: Register an MLflow model | Define the signature in the MLmodel file
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:30:10
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_answer_key.csv

## Stem
A platform can reproduce training metrics but repeatedly breaks downstream inference consumers because request/response schemas drift between releases. They also need rollback-ready lineage and governed promotion decisions. Which actions are best for preventing schema regressions?

## Selection Instruction
Select two answers.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Register model versions with signature-aware metadata and promotion state.
- B. Deploy notebook-exported artifacts directly without registry governance; this can help with register model versions but does not fully satisfy the required constraints.
- C. Validate request and response payloads against signature contracts pre-release.
- D. Relax schema checks to accelerate downstream onboarding; this can help with register model versions but does not fully satisfy the required constraints.

## Correct
A;C

## Explanation
Correct Answer: A;C | Why Correct: Registry versioning with signature validation prevents schema drift and preserves controlled promotion lineage. | Why Others Are Wrong: Notebook-direct deployment and relaxed schema checks increase integration and governance risk. | Concept Anchor: Signature-governed MLOps promotion.

## Rationale Links
[]

---

# Question 587

## Identity
- status: deactivated_version
- bank_question_id: batch_20260303_08::Q6
- version_id: batch_20260303_08::Q6::v6
- version_number: 6
- question_type: MultiSelect
- section_number: 3
- subsection_refs: 3.3.3|3.3.1
- subsection_titles: Register an MLflow model | Define the signature in the MLmodel file
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-05 00:12:56
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_answer_key.csv

## Stem
An ML platform can reproduce training metrics but repeatedly breaks downstream scoring clients due to request/response schema drift between model versions. Governance also requires rollback-ready lineage and policy-gated releases. Which actions best prevent integration regressions?

## Selection Instruction
Select two answers.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Register model versions with signature-aware metadata and promotion state.
- B. Deploy notebook-exported artifacts directly without registry governance; this can help with register model versions but does not fully satisfy the required constraints.
- C. Validate request and response payloads against signature contracts pre-release.
- D. Relax schema checks to accelerate downstream onboarding; this can help with register model versions but does not fully satisfy the required constraints.

## Correct
A;C

## Explanation
Correct Answer: A;C | Why Correct: Registry versioning with signatures plus pre-release payload validation prevents schema drift and preserves rollback-ready lineage. | Why Others Are Wrong: Notebook-direct deployment and relaxed schema checks weaken governance and integration reliability. | Concept Anchor: Signature-governed model promotion.

## Rationale Links
[]

---

# Question 588

## Identity
- status: deactivated_version
- bank_question_id: batch_20260303_08::Q6
- version_id: batch_20260303_08::Q6::v7
- version_number: 7
- question_type: MultiSelect
- section_number: 3
- subsection_refs: 3.3.3|3.3.1
- subsection_titles: Register an MLflow model | Define the signature in the MLmodel file
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-05 00:17:26
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_answer_key.csv

## Stem
An ML platform can reproduce training metrics but downstream clients break due to request/response schema drift across model versions. Governance also requires rollback-ready lineage and policy-gated promotion. Which actions are best?

## Selection Instruction
Select two answers.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Register model versions with signature-aware metadata and promotion state.
- B. Deploy notebook-exported artifacts directly without registry governance; this can help with register model versions but does not fully satisfy the required constraints.
- C. Validate request and response payloads against signature contracts pre-release.
- D. Relax schema checks to accelerate downstream onboarding; this can help with register model versions but does not fully satisfy the required constraints.

## Correct
A;C

## Explanation
Correct Answer: A;C | Why Correct: Registry + signatures + payload validation prevents schema drift and preserves governed lineage. | Why Others Are Wrong: Direct deployment and relaxed schema controls increase breakage risk. | Concept Anchor: Schema-safe model promotion.

## Rationale Links
[]

---

# Question 589

## Identity
- status: deactivated_version
- bank_question_id: batch_20260303_08::Q6
- version_id: batch_20260303_08::Q6::v8
- version_number: 8
- question_type: MultiSelect
- section_number: 3
- subsection_refs: 3.3.3|3.3.1
- subsection_titles: Register an MLflow model | Define the signature in the MLmodel file
- change_reason: session24_nearpass_gap_le_4
- created_utc: 2026-03-05 01:41:56
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_answer_key.csv

## Stem
An ML platform can reproduce training metrics but downstream clients break due to request/response schema drift across model versions. Governance also requires rollback-ready lineage and policy-gated promotion. Which actions are best? Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Select all options that jointly satisfy the stated constraints, and exclude actions that weaken governance or repeatability.

## Selection Instruction
Select two answers.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Register model versions with signature-aware metadata and promotion state.
- B. Deploy notebook-exported artifacts directly without registry governance; this can help with register model versions but does not fully satisfy the required constraints.
- C. Validate request and response payloads against signature contracts pre-release.
- D. Relax schema checks to accelerate downstream onboarding; this can help with register model versions but does not fully satisfy the required constraints.

## Correct
A;C

## Explanation
Correct Answer: A;C | Why Correct: Registry + signatures + payload validation prevents schema drift and preserves governed lineage. | Why Others Are Wrong: Direct deployment and relaxed schema controls increase breakage risk. | Concept Anchor: Schema-safe model promotion.

## Rationale Links
[]

---

# Question 590

## Identity
- status: deactivated_version
- bank_question_id: batch_20260303_08::Q7
- version_id: batch_20260303_08::Q7::v1
- version_number: 1
- question_type: MultiSelect
- section_number: 4
- subsection_refs: 4.3.1|4.3.3
- subsection_titles: Prepare data for RAG, including cleaning, chunking, and embedding | Configure an Azure AI Search-based index store
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_answer_key.csv

## Stem
A support assistant must answer from internal policy docs with citations. Current chunks are very large, include boilerplate headers, and retrieval often misses the exact section users ask about. The team wants better retrieval precision without retraining the LLM.

Which changes should be prioritized?

## Selection Instruction
Select all that apply.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Clean repetitive boilerplate and preserve source metadata per chunk.
- B. Use coherent chunk sizes with overlap and keep a stable embedding model.
- C. Remove chunk IDs and source fields to reduce index payload size.
- D. Store only generated summaries and discard original chunk text.

## Correct
A;B

## Explanation
Correct Answer: A B | Why Correct: Cleaning noise, preserving metadata, and using coherent chunking plus stable embeddings improve retrieval precision and citation traceability in RAG systems. | Why Others Are Wrong: C and D remove provenance or source fidelity, reducing grounded answer quality. | Concept Anchor: High-quality RAG retrieval depends on disciplined chunk preparation and metadata-aware indexing.

## Rationale Links
[]

---

# Question 591

## Identity
- status: deactivated_version
- bank_question_id: batch_20260303_08::Q8
- version_id: batch_20260303_08::Q8::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 4
- subsection_refs: 4.2.2|4.2.5
- subsection_titles: Define and track prompt variants | Use tracing to evaluate your flow
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_answer_key.csv

## Stem
Two prompt variants are tested for a customer support flow. In trial A, model deployment, temperature, and prompt text all changed together. In trial B, only prompt text changed while traces were collected on the same evaluation set.

Which conclusion is valid?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Trial A offers stronger attribution because more variables changed together.
- B. Trial B offers stronger attribution because non-prompt factors stayed fixed.
- C. Neither trial can inform prompt quality when tracing is enabled.
- D. Both trials are equally attributable if output quality appears similar.

## Correct
B

## Explanation
Correct Answer: B | Why Correct: Controlled experiments isolate prompt changes and tracing provides step-level evidence, enabling defensible attribution of observed quality differences. | Why Others Are Wrong: A introduces confounding, C rejects essential observability, and D relies on subjective judgments without control. | Concept Anchor: Prompt variant evaluation requires controlled variables and trace-backed diagnostics.

## Rationale Links
[]

---

# Question 592

## Identity
- status: deactivated_version
- bank_question_id: batch_20260303_08::Q9
- version_id: batch_20260303_08::Q9::v1
- version_number: 1
- question_type: HotspotCodeCompletion
- section_number: 4
- subsection_refs: 4.3.3
- subsection_titles: Configure an Azure AI Search-based index store
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_answer_key.csv

## Stem
```json
{
  "fields": [
    {"name": "content", "type": "Edm.String", "searchable": true},
    {"name": "contentVector", "type": "Collection(Edm.Single)", "searchable": true},
    {"name": "region", "type": "Edm.String", "___1___": true},
    {"name": "product_line", "type": "Edm.String", "___2___": true}
  ]
}
```

The application requires vector retrieval constrained by `region` and `product_line` at query time.

## Selection Instruction
Select the correct option for each placeholder.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### ___1___
- A. filterable
- B. facetableOnly
### ___2___
- A. sortableOnly
- B. filterable

## Correct
___1___=A;___2___=B

## Explanation
Correct Answer: ___1___=A ___2___=B | Why Correct: Metadata fields used for query constraints must be filterable to support retrieval-time filtering with vector similarity. | Why Others Are Wrong: facetableOnly and sortableOnly do not satisfy required filter semantics for constrained retrieval. | Concept Anchor: Azure AI Search hybrid retrieval requires correctly configured filterable metadata fields.

## Rationale Links
[]

---

# Question 593

## Identity
- status: deactivated_version
- bank_question_id: batch_20260303_08::Q9
- version_id: batch_20260303_08::Q9::v2
- version_number: 2
- question_type: HotspotCodeCompletion
- section_number: 4
- subsection_refs: 4.3.3
- subsection_titles: Configure an Azure AI Search-based index store
- change_reason: iteration2_round8_strict_near_pass_conversion
- created_utc: 2026-03-04 21:56:31
- author: iteration2-round8-near-pass-conversion
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_answer_key.csv

## Stem
Your team is hardening an Azure AI Search index used by a workspace retrieval pipeline, and query-time governance requires metadata filters while semantic/vector quality must remain stable under endpoint load. Complete the placeholders in the schema snippet.

```json
{
  "fields": [
    {"name": "content", "type": "Edm.String", "searchable": true},
    {"name": "contentVector", "type": "Collection(Edm.Single)", "searchable": true},
    {"name": "region", "type": "Edm.String", "___1___": true},
    {"name": "sensitivity", "type": "Edm.String", "___2___": true}
  ]
}
```

## Selection Instruction
Select the correct option for each placeholder.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### ___1___
- A. filterable
- B. facetableOnly
### ___2___
- A. sortableOnly
- B. filterable

## Correct
___1___=A;___2___=B

## Explanation
Correct Answer: ___1___=A ___2___=B | Why Correct: Metadata fields used for query constraints must be filterable to support retrieval-time filtering with vector similarity. | Why Others Are Wrong: facetableOnly and sortableOnly do not satisfy required filter semantics for constrained retrieval. | Concept Anchor: Azure AI Search hybrid retrieval requires correctly configured filterable metadata fields.

## Rationale Links
[]

---

# Question 594

## Identity
- status: deactivated_version
- bank_question_id: batch_20260303_08::Q9
- version_id: batch_20260303_08::Q9::v3
- version_number: 3
- question_type: HotspotCodeCompletion
- section_number: 4
- subsection_refs: 4.3.3
- subsection_titles: Configure an Azure AI Search-based index store
- change_reason: iter3_round2_td_retirement_hotspot
- created_utc: 2026-03-07 11:11:04
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_answer_key.csv

## Stem
Your team is hardening an Azure AI Search index used by a workspace retrieval pipeline, and query-time governance requires metadata filters while semantic/vector quality must remain stable under endpoint load. Complete the placeholders in the schema snippet.

```json
{
  "fields": [
    {"name": "content", "type": "Edm.String", "searchable": true},
    {"name": "contentVector", "type": "Collection(Edm.Single)", "searchable": true},
    {"name": "region", "type": "Edm.String", "___1___": true},
    {"name": "sensitivity", "type": "Edm.String", "___2___": true}
  ]
}
```

## Selection Instruction
Select the correct option for each placeholder.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### ___1___
- A. filterable
- B. facetableOnly
### ___2___
- A. sortableOnly
- B. filterable

## Correct
___1___=A;___2___=B

## Explanation
Correct Answer: ___1___=A ___2___=B | Why Correct: Metadata fields used for query constraints must be filterable to support retrieval-time filtering with vector similarity. | Why Others Are Wrong: facetableOnly and sortableOnly do not satisfy required filter semantics for constrained retrieval. | Concept Anchor: Azure AI Search hybrid retrieval requires correctly configured filterable metadata fields.

## Rationale Links
[]

---
