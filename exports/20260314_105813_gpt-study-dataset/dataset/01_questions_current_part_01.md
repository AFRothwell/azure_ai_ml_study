# 01 Questions Current (Part 1/4)

- records in this file: 55
- status bucket: current

---

# Question 1

## Identity
- status: current
- bank_question_id: batch_20260222_02::Q1
- version_id: batch_20260222_02::Q1::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 1
- subsection_refs: 1.1.1
- subsection_titles: Identify the structure and format for datasets
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_answer_key.csv

## Stem
You receive CSV exports from multiple business units with different date formats and missing target labels in some rows. You need a training dataset that is reproducible and safe for scheduled retraining. Which approach is best?

## Selection Instruction
Select one answer.

## Options
- A. Standardize schema and types with MLTable transformations, then enforce non-null label rows.
- B. Drop all rows that contain null values in any column.
- C. Train directly from raw files and let the model infer date formats.
- D. Convert every field to string to avoid schema conflicts.

## Correct
A

## Explanation
Correct Answer: A

Why Correct: This answer is consistent with SingleSelect requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Identify the structure and format for datasets.

Why Others Are Wrong:
- B: 'Drop all rows that contain null values in any column.' does not best satisfy the constraints in the stem for Identify the structure and format for datasets.
- C: 'Train directly from raw files and let the model infer date formats.' does not best satisfy the constraints in the stem for Identify the structure and format for datasets.
- D: 'Convert every field to string to avoid schema conflicts.' does not best satisfy the constraints in the stem for Identify the structure and format for datasets.

Concept Anchor: For Identify the structure and format for datasets, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: You receive CSV exports from multiple business units with different date formats and missing target labels in some rows. You need a training dataset that is reproducible and safe f).

## Rationale Links
[]

---

# Question 2

## Identity
- status: current
- bank_question_id: batch_20260222_02::Q2
- version_id: batch_20260222_02::Q2::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 1
- subsection_refs: 1.1.2
- subsection_titles: Determine the compute specifications for machine learning workloads
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 21:32:15
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_answer_key.csv

## Stem
A team runs unpredictable burst training jobs and wants cost control without manual cluster resize operations. They also need separate interactive compute for notebook debugging. Which setup best fits while ensuring reproducibility across reruns and auditable configuration changes?

## Selection Instruction
Select one answer.

## Options
- A. Single typically-on compute instance for all workloads.
- B. Autoscaling compute cluster for jobs plus a separate compute instance for notebooks.
- C. Managed online endpoint for both training and development. and requires separate batch compute for retraining jobs.
- D. One attached AKS cluster dedicated to experimentation.

## Correct
B

## Explanation
Correct Answer: B

Why Correct: This answer is consistent with SingleSelect requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Determine the compute specifications for machine learning workloads.

Why Others Are Wrong:
- A: 'Single always-on compute instance for all workloads.' does not best satisfy the constraints in the stem for Determine the compute specifications for machine learning workloads.
- C: 'Managed online endpoint for both training and development.' does not best satisfy the constraints in the stem for Determine the compute specifications for machine learning workloads.
- D: 'One attached AKS cluster dedicated to experimentation.' does not best satisfy the constraints in the stem for Determine the compute specifications for machine learning workloads.

Concept Anchor: For Determine the compute specifications for machine learning workloads, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: A team runs unpredictable burst training jobs and wants cost control without manual cluster resize operations. They also need separate interactive compute for notebook debugging. W). Governance note: selected approach supports reproducibility and reviewable change control.

## Rationale Links
[]

---

# Question 3

## Identity
- status: current
- bank_question_id: batch_20260222_02::Q3
- version_id: batch_20260222_02::Q3::v3
- version_number: 3
- question_type: SingleSelect
- section_number: 1
- subsection_refs: 1.2.2
- subsection_titles: Create and manage datastores
- change_reason: iter3_round5_lowparallel_residual_closeout
- created_utc: 2026-03-08 11:52:30
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_answer_key.csv

## Stem
Security policy forbids long-lived secrets in code or YAML files. Jobs must still access Blob storage reliably. Which datastore strategy should you use? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk.

## Selection Instruction
Select one answer.

## Options
- A. Account key stored in environment variables in each script; this partially addresses identity based datastore but misses one required constraint.
- B. SAS token hard-coded in pipeline component definitions; this partially addresses identity based datastore but misses one required constraint.
- C. Identity-based datastore access with role assignments. with monitored quality gates and governance checks.
- D. Public read container with private naming conventions; this partially addresses identity based datastore but misses one required constraint.

## Correct
C

## Explanation
Correct Answer: C

Why Correct: This answer is consistent with SingleSelect requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Create and manage datastores.

Why Others Are Wrong:
- A: 'Account key stored in environment variables in each script.' does not best satisfy the constraints in the stem for Create and manage datastores.
- B: 'SAS token hard-coded in pipeline component definitions.' does not best satisfy the constraints in the stem for Create and manage datastores.
- D: 'Public read container with private naming conventions.' does not best satisfy the constraints in the stem for Create and manage datastores.

Concept Anchor: For Create and manage datastores, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: Security policy forbids long-lived secrets in code or YAML files. Jobs must still access Blob storage reliably. Which datastore strategy should you use?).

## Rationale Links
[]

---

# Question 4

## Identity
- status: current
- bank_question_id: batch_20260222_02::Q4
- version_id: batch_20260222_02::Q4::v5
- version_number: 5
- question_type: YesNo
- section_number: 1
- subsection_refs: 1.2.4
- subsection_titles: Set up Git integration for source control
- change_reason: session24_nearpass_gap_le_4
- created_utc: 2026-03-05 01:41:56
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_answer_key.csv

## Stem
You have the following goal: Guarantee that each production model can be reconstructed from exact training code state for reproducibility and audit response. Proposed solution: Store immutable commit SHA and release tag with training runs and model registrations, and require reviewed merges before production training triggers. Does the solution meet the goal? Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Answer based on whether the proposal satisfies the technical and governance constraints in this scenario.

## Selection Instruction
Select one answer.

## Options
- Yes
- No

## Correct
Yes

## Explanation
Correct Answer: Yes | Why Correct: Immutable commit lineage with reviewed merge control satisfies reproducibility and audit requirements. | Why Others Are Wrong: A No response ignores explicit provenance controls in the proposed solution. | Concept Anchor: Code lineage governance.

## Rationale Links
[]

---

# Question 5

## Identity
- status: current
- bank_question_id: batch_20260222_03::Q1
- version_id: batch_20260222_03::Q1::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 1
- subsection_refs: 1.1.1
- subsection_titles: Identify the structure and format for datasets
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:30:10
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_answer_key.csv

## Stem
Training data arrives as partitioned Parquet where one partition uses an alternate target-column name and another introduces nullable numeric drift. You need deterministic, scheduled ingestion with reproducible schema behavior across runs. Which approach is best?

## Selection Instruction
Select one answer.

## Options
- A. Convert Parquet partitions to images and train a vision model.
- B. Merge partitions unchanged and reconcile schema only after training.
- C. Define MLTable schema mapping and normalize target columns before training.
- D. Drop inconsistent partitions to keep pipeline steps simple.

## Correct
C

## Explanation
Correct Answer: C | Why Correct: MLTable schema mapping with target normalization creates deterministic ingestion behavior across partition drift. | Why Others Are Wrong: Ignoring or deferring schema issues breaks reproducibility and training consistency. | Concept Anchor: Deterministic data ingestion contracts.

## Rationale Links
[]

---

# Question 6

## Identity
- status: current
- bank_question_id: batch_20260222_03::Q2
- version_id: batch_20260222_03::Q2::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 1
- subsection_refs: 1.1.2
- subsection_titles: Determine the compute specifications for machine learning workloads
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 21:32:15
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_answer_key.csv

## Stem
A team needs low-latency notebook startup for exploration and separate elastic compute for heavy nightly training. Which setup best satisfies both goals while ensuring reproducibility across reruns and auditable configuration changes?

## Selection Instruction
Select one answer.

## Options
- A. One CPU compute instance for daytime exploration only, not scheduled training.
- B. Managed online endpoint for both exploration and training. and requires separate batch compute for retraining jobs.
- C. One autoscaling compute cluster for daytime exploration only, not scheduled training.
- D. Dedicated compute instance for notebooks plus autoscaling cluster for jobs.

## Correct
D

## Explanation
Correct Answer: D

Why Correct: This answer is consistent with SingleSelect requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Determine the compute specifications for machine learning workloads.

Why Others Are Wrong:
- A: 'One CPU compute instance for everything.' does not best satisfy the constraints in the stem for Determine the compute specifications for machine learning workloads.
- B: 'Managed online endpoint for both exploration and training.' does not best satisfy the constraints in the stem for Determine the compute specifications for machine learning workloads.
- C: 'One autoscaling compute cluster for everything.' does not best satisfy the constraints in the stem for Determine the compute specifications for machine learning workloads.

Concept Anchor: For Determine the compute specifications for machine learning workloads, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: A team needs low-latency notebook startup for exploration and separate elastic compute for heavy nightly training. Which setup best satisfies both goals?). Governance note: selected approach supports reproducibility and reviewable change control.

## Rationale Links
[]

---

# Question 7

## Identity
- status: current
- bank_question_id: batch_20260222_03::Q3
- version_id: batch_20260222_03::Q3::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 1
- subsection_refs: 1.2.2
- subsection_titles: Create and manage datastores
- change_reason: session25_gap_5_7_nonhard
- created_utc: 2026-03-05 08:57:47
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_answer_key.csv

## Stem
Your organization requires centralized secret rotation with minimal YAML changes across projects. Jobs must read from ADLS Gen2 securely. Which datastore authentication model is best? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.

## Selection Instruction
Select one answer.

## Options
- A. Use identity-based access and RBAC assignments.
- B. Generate per-run SAS tokens manually in notebooks.
- C. Embed account keys in job definitions.
- D. Enable anonymous access and mask container names.

## Correct
A

## Explanation
Correct Answer: A

Why Correct: This answer is consistent with SingleSelect requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Create and manage datastores.

Why Others Are Wrong:
- B: 'Generate per-run SAS tokens manually in notebooks.' does not best satisfy the constraints in the stem for Create and manage datastores.
- C: 'Embed account keys in job definitions.' does not best satisfy the constraints in the stem for Create and manage datastores.
- D: 'Enable anonymous access and mask container names.' does not best satisfy the constraints in the stem for Create and manage datastores.

Concept Anchor: For Create and manage datastores, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: Your organization requires centralized secret rotation with minimal YAML changes across projects. Jobs must read from ADLS Gen2 securely. Which datastore authentication model is be).

## Rationale Links
[]

---

# Question 8

## Identity
- status: current
- bank_question_id: batch_20260222_03::Q4
- version_id: batch_20260222_03::Q4::v3
- version_number: 3
- question_type: YesNo
- section_number: 1
- subsection_refs: 1.2.4
- subsection_titles: Set up Git integration for source control
- change_reason: session24_nearpass_gap_le_4
- created_utc: 2026-03-05 01:41:56
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_answer_key.csv

## Stem
You have the following goal: Track exactly which code revision produced each registered model so investigations, rollback decisions, and compliance reviews can reconstruct training context without ambiguity. Proposed solution: Store the repository commit hash with run metadata and require pull-request merges for training code before release branches trigger production training. Does the solution meet the goal? Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Answer based on whether the proposal satisfies the technical and governance constraints in this scenario.

## Selection Instruction
Select one answer.

## Options
- Yes
- No

## Correct
Yes

## Explanation
Correct Answer: Yes | Why Correct: Recording commit hash metadata and requiring reviewed merges creates reproducible, auditable run-to-code lineage for registered models. | Why Others Are Wrong: A No answer misses that both traceability and governance controls are explicitly included. | Concept Anchor: Git-based lineage in AML operations.

## Rationale Links
[]

---

# Question 9

## Identity
- status: current
- bank_question_id: batch_20260222_s1_01::Q1
- version_id: batch_20260222_s1_01::Q1::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 1
- subsection_refs: 1.1.1
- subsection_titles: Identify the structure and format for datasets
- change_reason: iteration2_round8_strict_near_pass_conversion
- created_utc: 2026-03-04 21:56:31
- author: iteration2-round8-near-pass-conversion
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_answer_key.csv

## Stem
Your team is standardizing workspace ingestion for regulated training pipelines, and you need repeatable schema handling while preserving optional-column semantics and stable downstream compute jobs. You must avoid endpoint-time parsing drift and maintain reproducible feature contracts. Which approach best ensures repeatable ingestion for training jobs?

## Selection Instruction
Select one answer.

## Options
- A. Normalize schema with MLTable transformations and enforce a stable label column.
- B. Convert every column to free text and parse later during scoring.
- C. Train directly from raw files and let model runtime infer missing columns.
- D. Exclude all rows with any optional field populated.

## Correct
A

## Explanation
Correct Answer: A

Why Correct: This answer is consistent with SingleSelect requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Identify the structure and format for datasets.

Why Others Are Wrong:
- B: 'Convert every column to free text and parse later during scoring.' does not best satisfy the constraints in the stem for Identify the structure and format for datasets.
- C: 'Train directly from raw files and let model runtime infer missing columns.' does not best satisfy the constraints in the stem for Identify the structure and format for datasets.
- D: 'Exclude all rows with any optional field populated.' does not best satisfy the constraints in the stem for Identify the structure and format for datasets.

Concept Anchor: For Identify the structure and format for datasets, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: You are preparing data for supervised training, but incoming files contain mixed date formats and optional columns that vary by source. Which approach best ensures repeatable inges).

## Rationale Links
[]

---

# Question 10

## Identity
- status: current
- bank_question_id: batch_20260222_s1_01::Q10
- version_id: batch_20260222_s1_01::Q10::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 1
- subsection_refs: 1.1.2
- subsection_titles: Determine the compute specifications for machine learning workloads
- change_reason: session25_gap_5_7_nonhard
- created_utc: 2026-03-05 08:57:47
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_answer_key.csv

## Stem
A team picks an undersized VM SKU and jobs keep failing due to out-of-memory errors. What is the best correction? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.

## Selection Instruction
Select one answer.

## Options
- A. Increase retry count and keep the same SKU.
- B. Disable metrics collection.
- C. Move all features to string type.
- D. Select a compute SKU with sufficient memory and profile usage.

## Correct
D

## Explanation
Correct Answer: D

Why Correct: This answer is consistent with SingleSelect requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Determine the compute specifications for machine learning workloads.

Why Others Are Wrong:
- A: 'Increase retry count and keep the same SKU.' does not best satisfy the constraints in the stem for Determine the compute specifications for machine learning workloads.
- B: 'Disable metrics collection.' does not best satisfy the constraints in the stem for Determine the compute specifications for machine learning workloads.
- C: 'Move all features to string type.' does not best satisfy the constraints in the stem for Determine the compute specifications for machine learning workloads.

Concept Anchor: For Determine the compute specifications for machine learning workloads, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: A team picks an undersized VM SKU and jobs keep failing due to out-of-memory errors. What is the best correction?).

## Rationale Links
[]

---

# Question 11

## Identity
- status: current
- bank_question_id: batch_20260222_s1_01::Q11
- version_id: batch_20260222_s1_01::Q11::v4
- version_number: 4
- question_type: SingleSelect
- section_number: 1
- subsection_refs: 1.2.2
- subsection_titles: Create and manage datastores
- change_reason: iter3_round1_td_retirement
- created_utc: 2026-03-07 11:05:18
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_answer_key.csv

## Stem
You need scheduled jobs to access storage without embedding secrets in code or YAML. Which datastore authentication pattern is preferred? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.

## Selection Instruction
Select one answer.

## Options
- A. Use identity-based authentication with least-privilege RBAC.
- B. Store account keys directly in YAML for scheduled runs; this can help with identity based authentication but does not fully satisfy the required constraints.
- C. Embed SAS tokens in notebooks used by training scripts; this can help with identity based authentication but does not fully satisfy the required constraints.
- D. Enable anonymous blob access for lower operational friction; this can help with identity based authentication but does not fully satisfy the required constraints.

## Correct
A

## Explanation
Correct Answer: A | Why Correct: Identity-based access with RBAC avoids embedded secrets and supports secure scheduled operations. | Why Others Are Wrong: Keys/SAS/anonymous access increase exposure and governance risk. | Concept Anchor: Secretless datastore authentication.

## Rationale Links
[]

---

# Question 12

## Identity
- status: current
- bank_question_id: batch_20260222_s1_01::Q12
- version_id: batch_20260222_s1_01::Q12::v3
- version_number: 3
- question_type: SingleSelect
- section_number: 1
- subsection_refs: 1.2.2
- subsection_titles: Create and manage datastores
- change_reason: iter3_round1_td_retirement
- created_utc: 2026-03-07 11:05:18
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_answer_key.csv

## Stem
A security review mandates centralized key rotation with minimal pipeline changes. Which approach best satisfies this requirement? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.

## Selection Instruction
Select one answer.

## Options
- A. Rotate keys in every script and commit updates weekly; this can help with workload identity role but does not fully satisfy the required constraints.
- B. Use workload identity and role assignments for datastore access.
- C. Store credentials in command-line arguments; this can help with workload identity role but does not fully satisfy the required constraints.
- D. Move data into endpoint request payloads; this can help with workload identity role but does not fully satisfy the required constraints.

## Correct
B

## Explanation
Correct Answer: B

Why Correct: This answer is consistent with SingleSelect requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Create and manage datastores.

Why Others Are Wrong:
- A: 'Rotate keys in every script and commit updates weekly.' does not best satisfy the constraints in the stem for Create and manage datastores.
- C: 'Store credentials in command-line arguments.' does not best satisfy the constraints in the stem for Create and manage datastores.
- D: 'Move data into endpoint request payloads.' does not best satisfy the constraints in the stem for Create and manage datastores.

Concept Anchor: For Create and manage datastores, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: A security review mandates centralized key rotation with minimal pipeline changes. Which approach best satisfies this requirement?).

## Rationale Links
[]

---

# Question 13

## Identity
- status: current
- bank_question_id: batch_20260222_s1_01::Q13
- version_id: batch_20260222_s1_01::Q13::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 1
- subsection_refs: 1.2.2
- subsection_titles: Create and manage datastores
- change_reason: session25_gap_5_7_nonhard
- created_utc: 2026-03-05 08:57:47
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_answer_key.csv

## Stem
Which action most directly improves least-privilege access for training jobs reading data? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.

## Selection Instruction
Select one answer.

## Options
- A. Grant Storage Blob Data Owner to all contributors.
- B. Share one workspace-wide admin key with all teams.
- C. Assign only required data-reader roles to job identity on specific storage scope.
- D. Disable audit logging to reduce overhead.

## Correct
C

## Explanation
Correct Answer: C

Why Correct: This answer is consistent with SingleSelect requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Create and manage datastores.

Why Others Are Wrong:
- A: 'Grant Storage Blob Data Owner to all contributors.' does not best satisfy the constraints in the stem for Create and manage datastores.
- B: 'Share one workspace-wide admin key with all teams.' does not best satisfy the constraints in the stem for Create and manage datastores.
- D: 'Disable audit logging to reduce overhead.' does not best satisfy the constraints in the stem for Create and manage datastores.

Concept Anchor: For Create and manage datastores, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: Which action most directly improves least-privilege access for training jobs reading data?).

## Rationale Links
[]

---

# Question 14

## Identity
- status: current
- bank_question_id: batch_20260222_s1_01::Q14
- version_id: batch_20260222_s1_01::Q14::v2
- version_number: 2
- question_type: HotspotCodeCompletion
- section_number: 1
- subsection_refs: 1.2.2
- subsection_titles: Create and manage datastores
- change_reason: iter3_round3_weak_struct_gap4
- created_utc: 2026-03-08 11:48:26
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_answer_key.csv

## Stem
```yaml inputs: raw_data: type: uri_folder path: azureml://datastores/workspaceblobstore/paths/churn/ command: >- python prep.py --input_path ___1___ ```. Your team is operating this in an Azure ML workspace with strict reproducibility, governance, and deployment safety constraints. Choose the answer that satisfies dependency order, minimizes rollback risk, and preserves traceability across pipeline runs.

## Selection Instruction
Select the correct option for each placeholder.

## Options
### ___1___
- A. ${{inputs.raw_data}}
- B. ${{outputs.raw_data}}

## Correct
___1___=A

## Explanation
Correct Answer: ___1___=A

Why Correct: This answer is consistent with HotspotCodeCompletion requirements ('Select the correct option for each placeholder.') and aligns with the Azure AI/ML concept in Create and manage datastores.

Why Others Are Wrong: Alternative mappings/orders/placeholders conflict with the keyed structure for this hotspotcodecompletion item.

Concept Anchor: For Create and manage datastores, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: ```yaml inputs: raw_data: type: uri_folder path: azureml://datastores/workspaceblobstore/paths/churn/ command: >- python prep.py --input_path ___1___ ```).

## Rationale Links
[]

---

# Question 15

## Identity
- status: current
- bank_question_id: batch_20260222_s1_01::Q15
- version_id: batch_20260222_s1_01::Q15::v3
- version_number: 3
- question_type: SingleSelect
- section_number: 1
- subsection_refs: 1.2.2
- subsection_titles: Create and manage datastores
- change_reason: iter3_round1_td_retirement
- created_utc: 2026-03-07 11:05:18
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_answer_key.csv

## Stem
A dataset path changed and jobs now fail with "path not found" errors. What should you verify first? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.

## Selection Instruction
Select one answer.

## Options
- A. Endpoint traffic split; this can help with datastore path permissions but does not fully satisfy the required constraints.
- B. Model benchmark score; this can help with datastore path permissions but does not fully satisfy the required constraints.
- C. Prompt flow trace IDs; this can help with datastore path permissions but does not fully satisfy the required constraints.
- D. Datastore path and permissions for the job identity.

## Correct
D

## Explanation
Correct Answer: D

Why Correct: This answer is consistent with SingleSelect requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Create and manage datastores.

Why Others Are Wrong:
- A: 'Endpoint traffic split.' does not best satisfy the constraints in the stem for Create and manage datastores.
- B: 'Model benchmark score.' does not best satisfy the constraints in the stem for Create and manage datastores.
- C: 'Prompt flow trace IDs.' does not best satisfy the constraints in the stem for Create and manage datastores.

Concept Anchor: For Create and manage datastores, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: A dataset path changed and jobs now fail with "path not found" errors. What should you verify first?).

## Rationale Links
[]

---

# Question 16

## Identity
- status: current
- bank_question_id: batch_20260222_s1_01::Q16
- version_id: batch_20260222_s1_01::Q16::v4
- version_number: 4
- question_type: YesNo
- section_number: 1
- subsection_refs: 1.2.4
- subsection_titles: Set up Git integration for source control
- change_reason: session24_nearpass_gap_le_4
- created_utc: 2026-03-05 01:41:56
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_answer_key.csv

## Stem
You have the following goal: Reproduce any registered artifact with exact source-code lineage while enforcing team governance for review and controlled release workflows. Proposed solution: Run training only from committed Git branches, store commit SHA with run metadata, and link registration events to those run records. Does the solution meet the goal? Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Answer based on whether the proposal satisfies the technical and governance constraints in this scenario.

## Selection Instruction
Select one answer.

## Options
- Yes
- No

## Correct
Yes

## Explanation
Correct Answer: Yes | Why Correct: Training from committed branches with stored commit SHA and linked registration metadata enables artifact-level reproducibility and controlled release lineage. | Why Others Are Wrong: A No response overlooks that both reproducibility and governance criteria are explicitly met. | Concept Anchor: Git lineage in model lifecycle control.

## Rationale Links
[]

---

# Question 17

## Identity
- status: current
- bank_question_id: batch_20260222_s1_01::Q17
- version_id: batch_20260222_s1_01::Q17::v3
- version_number: 3
- question_type: SingleSelect
- section_number: 1
- subsection_refs: 1.2.4
- subsection_titles: Set up Git integration for source control
- change_reason: iter3_round1_td_retirement
- created_utc: 2026-03-07 11:05:18
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_answer_key.csv

## Stem
A team edits notebooks directly on shared compute without commits, then cannot explain model drift. Which policy best fixes this? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.

## Selection Instruction
Select one answer.

## Options
- A. Enforce Git commits/PRs before production training runs.
- B. Continue notebook-only edits but store screenshots; this can help with enforce commits before but does not fully satisfy the required constraints.
- C. Disable model registry entries; this can help with enforce commits before but does not fully satisfy the required constraints.
- D. Increase endpoint timeout; this can help with enforce commits before but does not fully satisfy the required constraints.

## Correct
A

## Explanation
Correct Answer: A

Why Correct: This answer is consistent with SingleSelect requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Set up Git integration for source control.

Why Others Are Wrong:
- B: 'Continue notebook-only edits but store screenshots.' does not best satisfy the constraints in the stem for Set up Git integration for source control.
- C: 'Disable model registry entries.' does not best satisfy the constraints in the stem for Set up Git integration for source control.
- D: 'Increase endpoint timeout.' does not best satisfy the constraints in the stem for Set up Git integration for source control.

Concept Anchor: For Set up Git integration for source control, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: A team edits notebooks directly on shared compute without commits, then cannot explain model drift. Which policy best fixes this?).

## Rationale Links
[]

---

# Question 18

## Identity
- status: current
- bank_question_id: batch_20260222_s1_01::Q18
- version_id: batch_20260222_s1_01::Q18::v2
- version_number: 2
- question_type: MultiSelect
- section_number: 1
- subsection_refs: 1.2.4
- subsection_titles: Set up Git integration for source control
- change_reason: session25_gap_5_7_nonhard
- created_utc: 2026-03-05 08:57:47
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_answer_key.csv

## Stem
Which actions improve source-control traceability for ML jobs? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Select all options that are jointly necessary under the constraints and exclude actions that weaken governance controls.

## Selection Instruction
Select all that apply.

## Options
- A. Tag releases used for training and persist tag/commit in run metadata.
- B. Keep local untracked edits for faster experimentation in production runs.
- C. Use pull requests with required reviews for training pipeline changes.
- D. Store key training scripts in version control.

## Correct
A;C;D

## Explanation
Correct Answer: A;C;D

Why Correct: This answer is consistent with MultiSelect requirements ('Select all that apply.') and aligns with the Azure AI/ML concept in Set up Git integration for source control.

Why Others Are Wrong:
- B: 'Keep local untracked edits for faster experimentation in production runs.' does not best satisfy the constraints in the stem for Set up Git integration for source control.

Concept Anchor: For Set up Git integration for source control, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: Which actions improve source-control traceability for ML jobs?).

## Rationale Links
[]

---

# Question 19

## Identity
- status: current
- bank_question_id: batch_20260222_s1_01::Q19
- version_id: batch_20260222_s1_01::Q19::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 1
- subsection_refs: 1.2.4
- subsection_titles: Set up Git integration for source control
- change_reason: iter3_round4_ssms_residual_closeout
- created_utc: 2026-03-08 11:49:26
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_answer_key.csv

## Stem
A release manager wants to identify exactly which code version produced a registered model. Which metadata field is most useful? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk.

## Selection Instruction
Select one answer.

## Options
- A. Endpoint authentication mode; this partially addresses repository commit hash but misses one required constraint.
- B. Repository commit hash (or immutable tag) tied to the run.
- C. Compute cluster idle timeout; this partially addresses repository commit hash but misses one required constraint.
- D. VM OS patch level; this partially addresses repository commit hash but misses one required constraint.

## Correct
B

## Explanation
Correct Answer: B

Why Correct: This answer is consistent with SingleSelect requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Set up Git integration for source control.

Why Others Are Wrong:
- A: 'Endpoint authentication mode.' does not best satisfy the constraints in the stem for Set up Git integration for source control.
- C: 'Compute cluster idle timeout.' does not best satisfy the constraints in the stem for Set up Git integration for source control.
- D: 'VM OS patch level.' does not best satisfy the constraints in the stem for Set up Git integration for source control.

Concept Anchor: For Set up Git integration for source control, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: A release manager wants to identify exactly which code version produced a registered model. Which metadata field is most useful?).

## Rationale Links
[]

---

# Question 20

## Identity
- status: current
- bank_question_id: batch_20260222_s1_01::Q2
- version_id: batch_20260222_s1_01::Q2::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 1
- subsection_refs: 1.1.1
- subsection_titles: Identify the structure and format for datasets
- change_reason: session25_gap_5_7_nonhard
- created_utc: 2026-03-05 08:57:47
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_answer_key.csv

## Stem
A team stores target labels in different column names (`y`, `label`, `target`) across monthly files. What is the best data preparation decision before training? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.

## Selection Instruction
Select one answer.

## Options
- A. Keep all names as-is to preserve source fidelity.
- B. Rename all target variants to one canonical label field before building the training table.
- C. Remove target columns and train unsupervised models.
- D. Add a model feature that indicates which column held the label.

## Correct
B

## Explanation
Correct Answer: B

Why Correct: This answer is consistent with SingleSelect requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Identify the structure and format for datasets.

Why Others Are Wrong:
- A: 'Keep all names as-is to preserve source fidelity.' does not best satisfy the constraints in the stem for Identify the structure and format for datasets.
- C: 'Remove target columns and train unsupervised models.' does not best satisfy the constraints in the stem for Identify the structure and format for datasets.
- D: 'Add a model feature that indicates which column held the label.' does not best satisfy the constraints in the stem for Identify the structure and format for datasets.

Concept Anchor: For Identify the structure and format for datasets, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: A team stores target labels in different column names (`y`, `label`, `target`) across monthly files. What is the best data preparation decision before training?).

## Rationale Links
[]

---

# Question 21

## Identity
- status: current
- bank_question_id: batch_20260222_s1_01::Q20
- version_id: batch_20260222_s1_01::Q20::v4
- version_number: 4
- question_type: HotspotCodeCompletion
- section_number: 1
- subsection_refs: 1.2.4
- subsection_titles: Set up Git integration for source control
- change_reason: iter3_round2b_hotspot_rollback
- created_utc: 2026-03-07 11:12:02
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_answer_key.csv

## Stem
```text Release checklist ```. Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Pick the completion that enforces required behavior for robust pipeline and endpoint execution.

## Selection Instruction
Select the correct option for each placeholder.

## Options
### ___1___
- A. only notebook filename
- B. commit SHA and tag

## Correct
___1___=B

## Explanation
Correct Answer: ___1___=B

Why Correct: This answer is consistent with HotspotCodeCompletion requirements ('Select the correct option for the placeholder.') and aligns with the Azure AI/ML concept in Set up Git integration for source control.

Why Others Are Wrong: Alternative mappings/orders/placeholders conflict with the keyed structure for this hotspotcodecompletion item.

Concept Anchor: For Set up Git integration for source control, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: ```text Release checklist ```).

## Rationale Links
[]

---

# Question 22

## Identity
- status: current
- bank_question_id: batch_20260222_s1_01::Q3
- version_id: batch_20260222_s1_01::Q3::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 1
- subsection_refs: 1.1.1
- subsection_titles: Identify the structure and format for datasets
- change_reason: iteration2_round8_strict_near_pass_conversion
- created_utc: 2026-03-04 21:56:31
- author: iteration2-round8-near-pass-conversion
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_answer_key.csv

## Stem
Your team is joining transaction tables and customer features in a workspace pipeline, and nested JSON attributes must be transformed while preserving compute efficiency and deterministic model inputs. You need a tabular contract that supports reproducible training and robust validation checks. Which step is most appropriate before model training?

## Selection Instruction
Select one answer.

## Options
- A. Replace nested fields with random hashes.
- B. Keep JSON raw and run endpoint-time extraction only.
- C. Flatten nested attributes to consistent tabular columns.
- D. Store nested fields in image format for faster parsing.

## Correct
C

## Explanation
Correct Answer: C

Why Correct: This answer is consistent with SingleSelect requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Identify the structure and format for datasets.

Why Others Are Wrong:
- A: 'Replace nested fields with random hashes.' does not best satisfy the constraints in the stem for Identify the structure and format for datasets.
- B: 'Keep JSON raw and run endpoint-time extraction only.' does not best satisfy the constraints in the stem for Identify the structure and format for datasets.
- D: 'Store nested fields in image format for faster parsing.' does not best satisfy the constraints in the stem for Identify the structure and format for datasets.

Concept Anchor: For Identify the structure and format for datasets, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: You need to join transaction data and customer features where one table has nested JSON attributes. Which step is most appropriate before model training?).

## Rationale Links
[]

---

# Question 23

## Identity
- status: current
- bank_question_id: batch_20260222_s1_01::Q4
- version_id: batch_20260222_s1_01::Q4::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 1
- subsection_refs: 1.1.1
- subsection_titles: Identify the structure and format for datasets
- change_reason: session25_gap_5_7_nonhard
- created_utc: 2026-03-05 08:57:47
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_answer_key.csv

## Stem
You have a reproducibility requirement: the same training query should yield the same logical dataset definition over time. Which approach best supports this? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.

## Selection Instruction
Select one answer.

## Options
- A. Use ad hoc notebook cells with manual path edits for each run.
- B. Depend on endpoint payload schema to standardize training data.
- C. Copy data into local folders and train from local paths only.
- D. Encode data loading and transformation rules in MLTable definitions under source control.

## Correct
D

## Explanation
Correct Answer: D

Why Correct: This answer is consistent with SingleSelect requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Identify the structure and format for datasets.

Why Others Are Wrong:
- A: 'Use ad hoc notebook cells with manual path edits for each run.' does not best satisfy the constraints in the stem for Identify the structure and format for datasets.
- B: 'Depend on endpoint payload schema to standardize training data.' does not best satisfy the constraints in the stem for Identify the structure and format for datasets.
- C: 'Copy data into local folders and train from local paths only.' does not best satisfy the constraints in the stem for Identify the structure and format for datasets.

Concept Anchor: For Identify the structure and format for datasets, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: You have a reproducibility requirement: the same training query should yield the same logical dataset definition over time. Which approach best supports this?).

## Rationale Links
[]

---

# Question 24

## Identity
- status: current
- bank_question_id: batch_20260222_s1_01::Q5
- version_id: batch_20260222_s1_01::Q5::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 1
- subsection_refs: 1.1.1
- subsection_titles: Identify the structure and format for datasets
- change_reason: iter3_round4_ssms_residual_closeout
- created_utc: 2026-03-08 11:49:26
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_answer_key.csv

## Stem
Which dataset-design choice most directly reduces training failures caused by unexpected type drift? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk.

## Selection Instruction
Select one answer.

## Options
- A. Enforce stable data types and null handling during dataset preparation.
- B. Leave schema untyped and cast at model deployment; this partially addresses enforce stable data but misses one required constraint.
- C. Remove all numeric features from training; this partially addresses enforce stable data but misses one required constraint.
- D. Combine all fields into one text blob; this partially addresses enforce stable data but misses one required constraint.

## Correct
A

## Explanation
Correct Answer: A

Why Correct: This answer is consistent with SingleSelect requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Identify the structure and format for datasets.

Why Others Are Wrong:
- B: 'Leave schema untyped and cast at model deployment.' does not best satisfy the constraints in the stem for Identify the structure and format for datasets.
- C: 'Remove all numeric features from training.' does not best satisfy the constraints in the stem for Identify the structure and format for datasets.
- D: 'Combine all fields into one text blob.' does not best satisfy the constraints in the stem for Identify the structure and format for datasets.

Concept Anchor: For Identify the structure and format for datasets, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: Which dataset-design choice most directly reduces training failures caused by unexpected type drift?).

## Rationale Links
[]

---

# Question 25

## Identity
- status: current
- bank_question_id: batch_20260222_s1_01::Q6
- version_id: batch_20260222_s1_01::Q6::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 1
- subsection_refs: 1.1.2
- subsection_titles: Determine the compute specifications for machine learning workloads
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 21:32:15
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_answer_key.csv

## Stem
Your jobs run once per night, require GPU acceleration, and should minimize idle cost. Analysts also need daytime notebook sessions. Which setup is best while ensuring reproducibility across reruns and auditable configuration changes?

## Selection Instruction
Select one answer.

## Options
- A. One typically-on GPU compute instance for both notebooks and jobs.
- B. Autoscaling GPU cluster for jobs plus separate compute instance for notebooks.
- C. Managed online endpoint for training and exploration.
- D. Attached AKS cluster for ad hoc notebook work.

## Correct
B

## Explanation
Correct Answer: B

Why Correct: This answer is consistent with SingleSelect requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Determine the compute specifications for machine learning workloads.

Why Others Are Wrong:
- A: 'One always-on GPU compute instance for both notebooks and jobs.' does not best satisfy the constraints in the stem for Determine the compute specifications for machine learning workloads.
- C: 'Managed online endpoint for training and exploration.' does not best satisfy the constraints in the stem for Determine the compute specifications for machine learning workloads.
- D: 'Attached AKS cluster for ad hoc notebook work.' does not best satisfy the constraints in the stem for Determine the compute specifications for machine learning workloads.

Concept Anchor: For Determine the compute specifications for machine learning workloads, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: Your jobs run once per night, require GPU acceleration, and should minimize idle cost. Analysts also need daytime notebook sessions. Which setup is best?). Governance note: selected approach supports reproducibility and reviewable change control.

## Rationale Links
[]

---

# Question 26

## Identity
- status: current
- bank_question_id: batch_20260222_s1_01::Q7
- version_id: batch_20260222_s1_01::Q7::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 1
- subsection_refs: 1.1.2
- subsection_titles: Determine the compute specifications for machine learning workloads
- change_reason: iteration2_round8_strict_near_pass_conversion
- created_utc: 2026-03-04 21:56:31
- author: iteration2-round8-near-pass-conversion
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_answer_key.csv

## Stem
Your team needs isolated workspace workflows for interactive debugging and scheduled compute training, while maintaining governance boundaries and reproducible pipeline execution. You must keep developer iteration fast but avoid production job contention. Which design aligns best?

## Selection Instruction
Select one answer.

## Options
- A. Use one shared compute instance to simplify access control.
- B. Use batch endpoint as development machine.
- C. Use compute instance for interactive work and compute cluster for submitted jobs.
- D. Use serverless language endpoint for tabular model training.

## Correct
C

## Explanation
Correct Answer: C

Why Correct: This answer is consistent with SingleSelect requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Determine the compute specifications for machine learning workloads.

Why Others Are Wrong:
- A: 'Use one shared compute instance to simplify access control.' does not best satisfy the constraints in the stem for Determine the compute specifications for machine learning workloads.
- B: 'Use batch endpoint as development machine.' does not best satisfy the constraints in the stem for Determine the compute specifications for machine learning workloads.
- D: 'Use serverless language endpoint for tabular model training.' does not best satisfy the constraints in the stem for Determine the compute specifications for machine learning workloads.

Concept Anchor: For Determine the compute specifications for machine learning workloads, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: A model team needs isolated environments for interactive debugging and production training execution. Which design aligns best?).

## Rationale Links
[]

---

# Question 27

## Identity
- status: current
- bank_question_id: batch_20260222_s1_01::Q8
- version_id: batch_20260222_s1_01::Q8::v2
- version_number: 2
- question_type: DragDropReorder
- section_number: 1
- subsection_refs: 1.1.2
- subsection_titles: Determine the compute specifications for machine learning workloads
- change_reason: session25_gap_5_7_nonhard
- created_utc: 2026-03-05 08:57:47
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_answer_key.csv

## Stem
Arrange the compute planning steps for a new workload in a practical sequence. Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Order steps by true dependency so each prerequisite is established before downstream actions and production exposure.

## Selection Instruction
Drag and drop all options into the correct order.

## Options
- A. Estimate workload profile (CPU/GPU, memory, runtime).
- B. Choose compute type (instance vs cluster).
- C. Configure autoscale and limits for job compute.
- D. Validate quotas and region availability.
- E. Submit pilot job and monitor utilization.

## Correct
A>B>C>D>E

## Explanation
Correct Answer: A>B>C>D>E

Why Correct: This answer is consistent with DragDropReorder requirements ('Drag and drop all options into the correct order.') and aligns with the Azure AI/ML concept in Determine the compute specifications for machine learning workloads.

Why Others Are Wrong: Alternative mappings/orders/placeholders conflict with the keyed structure for this dragdropreorder item.

Concept Anchor: For Determine the compute specifications for machine learning workloads, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: Arrange the compute planning steps for a new workload in a practical sequence.).

## Rationale Links
[]

---

# Question 28

## Identity
- status: current
- bank_question_id: batch_20260222_s1_01::Q9
- version_id: batch_20260222_s1_01::Q9::v3
- version_number: 3
- question_type: DragDropMatching
- section_number: 1
- subsection_refs: 1.1.2
- subsection_titles: Determine the compute specifications for machine learning workloads
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:18:03
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_answer_key.csv

## Stem
Your team must design Azure ML compute operations for notebook development, scheduled retraining, burst-demand scaling, and strict cost control while preserving auditability for governance reviews. Match each compute concept to the most accurate operational role so workload fit, scaling behavior, and spend controls are all handled together in one workspace strategy.

## Selection Instruction
Match each concept with its description.

## Options
### Items
- A. Compute instance
- B. Compute cluster
- C. Autoscale settings
- D. Dedicated GPU node pool
- E. Minimum node setting
### Targets
- 1. Interactive notebooks and development-time experimentation
- 2. Elastic execution target for submitted batch training jobs
- 3. Controls scaling boundaries and scale-out behavior
- 4. Accelerates deep-learning workloads requiring CUDA resources
- 5. Defines baseline warm capacity and idle-cost trade-off

## Correct
A-1;B-2;C-3;D-4;E-5

## Explanation
Correct Answer: A-1;B-2;C-3;D-4;E-5 | Why Correct: Each compute concept maps to a distinct operational role spanning interactive work, elastic training, scaling policy, GPU acceleration, and baseline capacity control. | Why Others Are Wrong: Alternative mappings blur workload boundaries and weaken governance of cost/performance trade-offs. | Concept Anchor: Compute architecture decisions for Azure ML workloads.

## Rationale Links
[]

---

# Question 29

## Identity
- status: current
- bank_question_id: batch_20260223_01::Q1
- version_id: batch_20260223_01::Q1::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 1
- subsection_refs: 1.1.1
- subsection_titles: Identify the structure and format for datasets
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_answer_key.csv

## Stem
A training table includes `customer_id`, `event_time`, and `churn_label`. Some rows miss `churn_label` and some columns are inferred as string in one partition and integer in another. What should you do first?

## Selection Instruction
Select one answer.

## Options
- A. Convert all columns to string to avoid schema mismatch.
- B. Train immediately and let the algorithm infer target semantics.
- C. Standardize schema and handle missing target values before training.
- D. Drop `event_time` and keep all other rows unchanged.

## Correct
C

## Explanation
Correct Answer: C | Why Correct: Schema normalization and target cleanup are required before reliable training. | Why Others Are Wrong: A and D keep corrupted labels and C destroys numeric meaning. | Concept Anchor: Dataset structure and format readiness before training.

## Rationale Links
[]

---

# Question 30

## Identity
- status: current
- bank_question_id: batch_20260223_01::Q2
- version_id: batch_20260223_01::Q2::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 1
- subsection_refs: 1.1.2
- subsection_titles: Determine the compute specifications for machine learning workloads
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 21:32:15
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_answer_key.csv

## Stem
Data scientists need interactive notebooks during work hours and autoscaling GPU training at night. Which design is best while ensuring reproducibility across reruns and auditable configuration changes?

## Selection Instruction
Select one answer.

## Options
- A. A single typically-on GPU compute instance for every workload.
- B. A managed online endpoint for notebook execution.
- C. One autoscaling cluster for notebooks and training together.
- D. A compute instance for development plus a separate autoscaling cluster for jobs.

## Correct
D

## Explanation
Correct Answer: D

Why Correct: D is correct because it separates interactive development from scalable job execution, which is the core requirement in this scenario. A compute instance is appropriate for notebooks and ad hoc exploration during work hours, while a dedicated autoscaling cluster is the right target for scheduled GPU training jobs at night. This split gives better cost control, cleaner resource isolation, and clearer run governance than forcing both workloads onto one compute pattern.

It also improves reproducibility and auditability: training runs can be submitted through controlled job definitions on cluster infrastructure, while development remains flexible without polluting production execution surfaces. Operationally, this architecture avoids both chronic overprovisioning and underpowered batch execution.

Why Others Are Wrong: A: One always-on GPU compute instance for all workloads is expensive and does not scale well for parallel scheduled training. It also mixes interactive and batch behavior in a way that weakens operational control.

B: Managed online endpoints are for model serving, not notebook authoring or training job orchestration, so this is a service-type mismatch.

C: A single autoscaling cluster for notebooks and training can create resource contention and poorer interactive experience, while reducing separation between exploratory and production-style execution paths.

Concept Anchor: Map compute to workload intent: interactive authoring on compute instances, repeatable scalable training on autoscaling clusters, and online endpoints for inference serving. That separation improves cost efficiency, reproducibility, and change-control clarity across the ML lifecycle.

## Rationale Links
[]

---

# Question 31

## Identity
- status: current
- bank_question_id: batch_20260223_01::Q3
- version_id: batch_20260223_01::Q3::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 1
- subsection_refs: 1.2.2
- subsection_titles: Create and manage datastores
- change_reason: session25_gap_5_7_nonhard
- created_utc: 2026-03-05 08:57:47
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_answer_key.csv

## Stem
Security policy disallows embedded credentials in YAML files. Jobs must access ADLS Gen2 from Azure ML. Which datastore approach is preferred? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.

## Selection Instruction
Select one answer.

## Options
- A. Use identity-based access with RBAC.
- B. Upload data to local notebook folders before each run.
- C. Hard-code storage account keys in each job.
- D. Use anonymous blob access for non-production.

## Correct
A

## Explanation
Correct Answer: A | Why Correct: Identity based datastore access avoids embedded secrets and supports centralized governance. | Why Others Are Wrong: A embeds secrets C is manual and brittle and D is insecure. | Concept Anchor: Secure datastore authentication with RBAC.

## Rationale Links
[]

---

# Question 32

## Identity
- status: current
- bank_question_id: batch_20260223_01::Q4
- version_id: batch_20260223_01::Q4::v2
- version_number: 2
- question_type: YesNo
- section_number: 1
- subsection_refs: 1.2.4
- subsection_titles: Set up Git integration for source control
- change_reason: session24_nearpass_gap_le_4
- created_utc: 2026-03-05 01:41:56
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_answer_key.csv

## Stem
You have the following goal: Ensure every production model can be traced to an exact reviewed code version. Proposed solution: Require pull requests for training code and log the commit SHA in run metadata. Does the solution meet the goal? Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Answer based on whether the proposal satisfies the technical and governance constraints in this scenario.

## Selection Instruction
Select one answer.

## Options
- Yes
- No

## Correct
Yes

## Explanation
Correct Answer: Yes | Why Correct: PR review plus commit SHA logging provides traceable code lineage for model runs. | Why Others Are Wrong: No is incorrect because the proposal directly satisfies traceability requirements. | Concept Anchor: Source control traceability for ML assets.

## Rationale Links
[]

---

# Question 33

## Identity
- status: current
- bank_question_id: batch_20260223_02::Q1
- version_id: batch_20260223_02::Q1::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 1
- subsection_refs: 1.1.1
- subsection_titles: Identify the structure and format for datasets
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_answer_key.csv

## Stem
Your team receives daily CSV drops where label values are `yes/no` in one file and `1/0` in another. You need a robust training dataset for repeatable runs. What should you do?

## Selection Instruction
Select one answer.

## Options
- A. Convert every feature to text to avoid type mismatch.
- B. Keep both formats and let training infer equivalence.
- C. Remove all rows where labels are `yes/no`.
- D. Normalize label encoding and schema during ingestion before training.

## Correct
D

## Explanation
Correct Answer: D | Why Correct: Normalizing labels and schema before training prevents inconsistent target interpretation and runtime issues. | Why Others Are Wrong: A leaves ambiguity C discards useful data and D destroys feature typing. | Concept Anchor: Dataset standardization before model training.

## Rationale Links
[]

---

# Question 34

## Identity
- status: current
- bank_question_id: batch_20260223_02::Q2
- version_id: batch_20260223_02::Q2::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 1
- subsection_refs: 1.1.2
- subsection_titles: Determine the compute specifications for machine learning workloads
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 21:32:15
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_answer_key.csv

## Stem
You need cheap ad-hoc experimentation and separately scheduled, parallel model training jobs. Which setup is most appropriate while ensuring reproducibility across reruns and auditable configuration changes?

## Selection Instruction
Select one answer.

## Options
- A. Dedicated compute instance for interactive work plus autoscaling cluster for training.
- B. One typically-running large GPU instance for everything.
- C. Online endpoint for notebooks and training.
- D. Local laptop execution only.

## Correct
A

## Explanation
Correct Answer: A

Why Correct: A is correct because it separates interactive experimentation from scheduled scalable training, which is exactly what the scenario requires. A compute instance gives data scientists a responsive environment for ad hoc notebook work, debugging, and iterative feature exploration without forcing them onto batch infrastructure. An autoscaling cluster, in contrast, is purpose-built for queued and parallelized training jobs, allowing resources to expand at execution time and contract when idle.

This separation improves cost discipline, operational clarity, and reproducibility. Interactive work remains flexible, while production-style training can run through controlled job definitions with traceable configuration and repeatable execution contexts. That is important for auditability and rerun consistency: teams can reproduce training runs from submitted job metadata rather than depending on informal local state.

Why Others Are Wrong: B: A single always-on large GPU instance is expensive and operationally rigid. It may handle some workloads, but it does not scale well for scheduled parallel training bursts and mixes interactive and batch patterns in a way that weakens control boundaries.

C: An online endpoint is a serving surface for inference, not a general environment for notebook development and training orchestration. Using it for authoring and training is a service-model mismatch and introduces unnecessary architectural confusion.

D: Local-laptop-only execution fails team-scale reproducibility, governance, and operational reliability requirements. It creates environment drift risk, weak lineage capture, and limited capacity for controlled retraining.

Concept Anchor: Use a workload-to-compute mapping rule in design reviews: interactive authoring on compute instances, repeatable batch training on autoscaling clusters, and online endpoints only for inference serving. This simple separation prevents cost waste, reduces contention, and strengthens reproducibility and auditability across the ML lifecycle.

## Rationale Links
[]

---

# Question 35

## Identity
- status: current
- bank_question_id: batch_20260223_02::Q3
- version_id: batch_20260223_02::Q3::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 1
- subsection_refs: 1.2.2
- subsection_titles: Create and manage datastores
- change_reason: session24_nearpass_gap_le_4
- created_utc: 2026-03-05 01:41:56
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_answer_key.csv

## Stem
A security audit requires that no storage secrets are embedded in pipeline YAML. Jobs still need storage access. Which option best meets this requirement? Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Choose the single best option that satisfies all constraints and avoids creating downstream operational risk.

## Selection Instruction
Select one answer.

## Options
- A. Rotate SAS tokens manually before each run.
- B. Use workspace managed identity and RBAC-based datastore access.
- C. Put access keys in environment variables in each pipeline step.
- D. Mount storage anonymously for read-only access.

## Correct
B

## Explanation
Correct Answer: B | Why Correct: Managed identity with RBAC removes embedded secrets and supports governance. | Why Others Are Wrong: B and C reintroduce secret handling burden and D is insecure. | Concept Anchor: Secure datastore authentication design.

## Rationale Links
[]

---

# Question 36

## Identity
- status: current
- bank_question_id: batch_20260223_02::Q4
- version_id: batch_20260223_02::Q4::v2
- version_number: 2
- question_type: YesNo
- section_number: 1
- subsection_refs: 1.2.4
- subsection_titles: Set up Git integration for source control
- change_reason: session24_nearpass_gap_le_4
- created_utc: 2026-03-05 01:41:56
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_answer_key.csv

## Stem
You have the following goal: Reproduce exactly which source code version created a model artifact. Proposed solution: Tag releases but do not record commit IDs in run metadata. Does the solution meet the goal? Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Answer based on whether the proposal satisfies the technical and governance constraints in this scenario.

## Selection Instruction
Select one answer.

## Options
- Yes
- No

## Correct
No

## Explanation
Correct Answer: No | Why Correct: Without recording commit IDs in run metadata, exact reproducibility to source revision is incomplete. | Why Others Are Wrong: Yes would only be true if commit linkage were persisted per run. | Concept Anchor: Git traceability requirements for ML runs.

## Rationale Links
[]

---

# Question 37

## Identity
- status: current
- bank_question_id: batch_20260223_05::Q1
- version_id: batch_20260223_05::Q1::v2
- version_number: 2
- question_type: MultiSelect
- section_number: 1
- subsection_refs: 1.1.1
- subsection_titles: Identify the structure and format for datasets
- change_reason: iter3_round4_ssms_residual_closeout
- created_utc: 2026-03-08 11:49:26
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
Which steps are appropriate when preparing a tabular dataset with mixed data types and inconsistent labels? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk.

## Selection Instruction
Select all that apply.

## Options
- A. Normalize label encoding before training.
- B. Randomly drop columns with inferred type conflicts; this partially addresses normalize label encoding but misses one required constraint.
- C. Validate null handling for required target fields.
- D. Enforce a stable schema definition at ingestion.

## Correct
A;C;D

## Explanation
Correct Answer: A, C, D

Why Correct: A, C, and D together establish a reliable data-readiness baseline before model training starts. A is correct because normalizing label encoding prevents class ambiguity and avoids subtle train/serve mismatches in downstream scoring. C is correct because target-field null validation protects metric integrity: if required targets are missing or malformed, model quality signals become unreliable and governance review is undermined. D is correct because enforcing a stable ingestion schema prevents silent column drift, which is a common root cause of non-reproducible pipelines.

Operationally, these controls work as a bundle: schema discipline, target integrity checks, and consistent label representation. That bundle supports repeatable reruns, safer rollback behavior, and cleaner forensic analysis when a run fails. In Azure ML workflows, this is the difference between a one-off successful run and an auditable, production-safe data preparation process.

Why Others Are Wrong: B: Randomly dropping columns when type conflicts are detected is destructive and non-governed. It can remove high-signal features, create unstable feature sets between runs, and hide true data-quality defects instead of fixing them. Because the drop is ad hoc, future reruns may keep different columns, making results hard to compare and difficult to defend in review. A reproducible approach resolves type conflicts through explicit schema rules, deterministic transformations, and versioned preprocessing logic. Column removal can be valid only when it is policy-driven, documented, and consistently applied, not as a random conflict workaround.

Concept Anchor: Before training, enforce a deterministic data-readiness gate: standardize label representation, validate required target completeness, and lock ingestion schema behavior. If these three controls are explicit and versioned, reruns stay comparable and failures remain diagnosable. If any are ad hoc, model performance and governance confidence will drift over time.

## Rationale Links
[]

---

# Question 38

## Identity
- status: current
- bank_question_id: batch_20260223_05::Q2
- version_id: batch_20260223_05::Q2::v4
- version_number: 4
- question_type: HotspotCodeCompletion
- section_number: 1
- subsection_refs: 1.1.2
- subsection_titles: Determine the compute specifications for machine learning workloads
- change_reason: iter3_round2b_hotspot_rollback
- created_utc: 2026-03-07 11:12:02
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
```yaml compute: notebook: ___1___ training: ___2___ ```. Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Pick the completion that enforces required behavior for robust pipeline and endpoint execution.

## Selection Instruction
Select the correct option for each placeholder.

## Options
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

# Question 39

## Identity
- status: current
- bank_question_id: batch_20260223_05::Q3
- version_id: batch_20260223_05::Q3::v2
- version_number: 2
- question_type: DragDropMatching
- section_number: 1
- subsection_refs: 1.2.2
- subsection_titles: Create and manage datastores
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:18:03
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
Your team must harden datastore access for regulated workloads where secret sprawl, rotation burden, and brittle token practices increase operational risk during pipeline runs. Match each datastore security approach to the characteristic it most strongly introduces so governance and reliability trade-offs are explicit.

## Selection Instruction
Match each concept with its description.

## Options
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
Correct Answer: A-1;B-2;C-3 | Why Correct: Managed identity reduces secret sprawl, embedded keys increase leakage/rotation burden, and per-run SAS workflows are operationally fragile. | Why Others Are Wrong: Alternative mappings misstate governance and reliability characteristics. | Concept Anchor: Datastore authentication trade-offs in regulated ML operations.

## Rationale Links
[]

---

# Question 40

## Identity
- status: current
- bank_question_id: batch_20260223_05::Q4
- version_id: batch_20260223_05::Q4::v2
- version_number: 2
- question_type: YesNo
- section_number: 1
- subsection_refs: 1.2.4
- subsection_titles: Set up Git integration for source control
- change_reason: session24_nearpass_gap_le_4
- created_utc: 2026-03-05 01:41:56
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
You have the following goal: Trace each trained model to an exact reviewed source revision. Proposed solution: Use pull requests and store the commit SHA in run metadata. Does the solution meet the goal? Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Answer based on whether the proposal satisfies the technical and governance constraints in this scenario.

## Selection Instruction
Select one answer.

## Options
- Yes
- No

## Correct
Yes

## Explanation
Correct Answer: Yes | Why Correct: PR controls plus commit SHA logging directly support code-to-model traceability. | Why Others Are Wrong: No ignores explicit lineage capture. | Concept Anchor: Source control traceability.

## Rationale Links
[]

---

# Question 41

## Identity
- status: current
- bank_question_id: batch_20260223_05::Q5
- version_id: batch_20260223_05::Q5::v3
- version_number: 3
- question_type: DragDropReorder
- section_number: 1
- subsection_refs: 1.1.1|1.2.2
- subsection_titles: Identify the structure and format for datasets | Create and manage datastores
- change_reason: iteration2_round8_strict_near_pass_conversion
- created_utc: 2026-03-04 21:56:31
- author: iteration2-round8-near-pass-conversion
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
Before launching training jobs, your team must guarantee secure datastore access in the workspace, detect quality issues while preventing leakage, and preserve reproducibility through versioned assets and compute-stable splits. Arrange the data-readiness flow.

## Selection Instruction
Drag and drop all options into the correct order.

## Options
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

# Question 42

## Identity
- status: current
- bank_question_id: batch_20260223_05::Q6
- version_id: batch_20260223_05::Q6::v2
- version_number: 2
- question_type: MultiSelect
- section_number: 1
- subsection_refs: 1.2.2|1.2.4
- subsection_titles: Create and manage datastores | Set up Git integration for source control
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:09:23
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
Your team is preparing a cross-project data-access baseline for regulated ML workloads. You need controls that strengthen governance, reduce secret-handling risk, and keep pipeline definitions reproducible across environments. Which two actions are best?

## Selection Instruction
Select two answers.

## Options
- A. Store long-lived account keys directly in notebooks for convenience.
- B. Use RBAC-based datastore authentication for least-privilege access.
- C. Version datastore and pipeline definitions in source control.
- D. Copy secrets manually into each script to avoid shared configs.

## Correct
B;C

## Explanation
Correct Answer: B;C | Why Correct: RBAC authentication and source-controlled definitions strengthen governance and reproducibility. | Why Others Are Wrong: Notebook-embedded keys and manual secret propagation increase risk and drift. | Concept Anchor: Governed datastore access patterns.

## Rationale Links
[]

---

# Question 43

## Identity
- status: current
- bank_question_id: batch_20260223_06::Q1
- version_id: batch_20260223_06::Q1::v2
- version_number: 2
- question_type: MultiSelect
- section_number: 1
- subsection_refs: 1.1.1
- subsection_titles: Identify the structure and format for datasets
- change_reason: session25_gap_5_7_nonhard
- created_utc: 2026-03-05 08:57:47
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_answer_key.csv

## Stem
Which steps improve supervised tabular data readiness before training? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Select all options that are jointly necessary under the constraints and exclude actions that weaken governance controls.

## Selection Instruction
Select all that apply.

## Options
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

# Question 44

## Identity
- status: current
- bank_question_id: batch_20260223_06::Q2
- version_id: batch_20260223_06::Q2::v4
- version_number: 4
- question_type: HotspotCodeCompletion
- section_number: 1
- subsection_refs: 1.1.2
- subsection_titles: Determine the compute specifications for machine learning workloads
- change_reason: iter3_round2b_hotspot_rollback
- created_utc: 2026-03-07 11:12:02
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_answer_key.csv

## Stem
```yaml compute: dev: ___1___ train: ___2___ ```. Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Pick the completion that enforces required behavior for robust pipeline and endpoint execution.

## Selection Instruction
Select the correct option for each placeholder.

## Options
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

# Question 45

## Identity
- status: current
- bank_question_id: batch_20260223_06::Q3
- version_id: batch_20260223_06::Q3::v2
- version_number: 2
- question_type: DragDropMatching
- section_number: 1
- subsection_refs: 1.2.2
- subsection_titles: Create and manage datastores
- change_reason: iter3_round3_weak_struct_gap4
- created_utc: 2026-03-08 11:48:26
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_answer_key.csv

## Stem
Match each datastore approach with its operational characteristic. Your team is operating this in an Azure ML workspace with strict reproducibility, governance, and deployment safety constraints. Choose the answer that satisfies dependency order, minimizes rollback risk, and preserves traceability across pipeline runs.

## Selection Instruction
Match each concept with its description.

## Options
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

# Question 46

## Identity
- status: current
- bank_question_id: batch_20260223_06::Q4
- version_id: batch_20260223_06::Q4::v2
- version_number: 2
- question_type: YesNo
- section_number: 1
- subsection_refs: 1.2.4
- subsection_titles: Set up Git integration for source control
- change_reason: session24_nearpass_gap_le_4
- created_utc: 2026-03-05 01:41:56
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_answer_key.csv

## Stem
You have the following goal: Reproduce exactly which reviewed code produced a model. Proposed solution: Require PR merges and log commit SHA in run metadata. Does the solution meet the goal? Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Answer based on whether the proposal satisfies the technical and governance constraints in this scenario.

## Selection Instruction
Select one answer.

## Options
- Yes
- No

## Correct
Yes

## Explanation
Correct Answer: Yes | Why Correct: PR controls plus commit SHA metadata provide direct code-to-model traceability. | Why Others Are Wrong: No ignores explicit lineage mechanisms in the proposal. | Concept Anchor: Git-based model lineage.

## Rationale Links
[]

---

# Question 47

## Identity
- status: current
- bank_question_id: batch_20260223_06::Q5
- version_id: batch_20260223_06::Q5::v2
- version_number: 2
- question_type: DragDropReorder
- section_number: 1
- subsection_refs: 1.1.1|1.2.2
- subsection_titles: Identify the structure and format for datasets | Create and manage datastores
- change_reason: iter3_round3_weak_struct_gap4
- created_utc: 2026-03-08 11:48:26
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_answer_key.csv

## Stem
Arrange the data onboarding sequence before model training. Your team is operating this in an Azure ML workspace with strict reproducibility, governance, and deployment safety constraints. Choose the answer that satisfies dependency order, minimizes rollback risk, and preserves traceability across pipeline runs.

## Selection Instruction
Drag and drop all options into the correct order.

## Options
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

# Question 48

## Identity
- status: current
- bank_question_id: batch_20260223_06::Q6
- version_id: batch_20260223_06::Q6::v3
- version_number: 3
- question_type: MultiSelect
- section_number: 1
- subsection_refs: 1.1.2
- subsection_titles: Determine the compute specifications for machine learning workloads
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:30:10
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_answer_key.csv

## Stem
A platform team supports weekly scheduled retraining and daily analyst-driven feature exploration. They must balance cost, scalability during bursts, and workload-appropriate compute controls. Which two architecture choices best match this operating model?

## Selection Instruction
Select two answers.

## Options
- A. Use an autoscaling cluster for scheduled retraining jobs.
- B. Use a compute instance for interactive exploration and debugging.
- C. Consolidate all workloads onto a single fixed VM to reduce variance.
- D. Use online endpoint serving infrastructure as the primary training runtime.

## Correct
A;B

## Explanation
Correct Answer: A;B | Why Correct: Autoscaling clusters fit scheduled retraining bursts, and compute instances fit interactive exploration workflows. | Why Others Are Wrong: Single fixed VMs reduce elasticity, and serving endpoints are not primary training runtimes. | Concept Anchor: Workload-aligned compute architecture.

## Rationale Links
[]

---

# Question 49

## Identity
- status: current
- bank_question_id: batch_20260223_06::Q7
- version_id: batch_20260223_06::Q7::v3
- version_number: 3
- question_type: DragDropMatching
- section_number: 1
- subsection_refs: 1.2.1
- subsection_titles: Create and manage a workspace
- change_reason: iteration2_round8_strict_near_pass_conversion
- created_utc: 2026-03-04 21:56:31
- author: iteration2-round8-near-pass-conversion
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_answer_key.csv

## Stem
An enterprise Azure ML workspace needs governed experimentation, secure secret handling, least-privilege resource access, and clear authorization for who can submit jobs or manage compute and endpoint assets. Match each workspace element with its role.

## Selection Instruction
Match each concept with its description.

## Options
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

# Question 50

## Identity
- status: current
- bank_question_id: batch_20260223_06::Q8
- version_id: batch_20260223_06::Q8::v3
- version_number: 3
- question_type: HotspotCodeCompletion
- section_number: 1
- subsection_refs: 1.2.3
- subsection_titles: Create and manage data assets
- change_reason: iter3_round3_weak_struct_gap4
- created_utc: 2026-03-08 11:48:26
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_answer_key.csv

## Stem
```yaml compute: type: ___1___ min_instances: ___2___ max_instances: ___3___ ```. Your team is operating this in an Azure ML workspace with strict reproducibility, governance, and deployment safety constraints. Choose the answer that satisfies dependency order, minimizes rollback risk, and preserves traceability across pipeline runs.

## Selection Instruction
Select the correct option for each placeholder.

## Options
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

# Question 51

## Identity
- status: current
- bank_question_id: batch_20260303_08::Q1
- version_id: batch_20260303_08::Q1::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 1
- subsection_refs: 1.2.2|3.1.1
- subsection_titles: Create and manage datastores | Consume data in a job
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_answer_key.csv

## Stem
A training job failed after migration from a shared key to managed identity. The datastore points to ADLS Gen2 and interactive notebook access still works for one engineer, but scheduled command jobs on the cluster now fail with authorization errors. Security policy requires removing embedded secrets while preserving reproducible non-interactive runs.

Which remediation is best?

## Selection Instruction
Select one answer.

## Options
- A. Revert to account keys in the datastore so cluster jobs can run immediately.
- B. Grant the workspace or compute managed identity data-plane access on the storage path and keep identity-based datastore auth.
- C. Store a SAS token in notebook source code and load it dynamically at runtime.
- D. Copy all training data into local compute instance disks before every run.

## Correct
B

## Explanation
Correct Answer: B | Why Correct: Identity-based datastores require the workspace or compute identity to have storage data-plane permissions so scheduled jobs can access data without embedding secrets. | Why Others Are Wrong: A and C reintroduce secret sprawl, and D breaks scalable reproducible data access patterns. | Concept Anchor: Datastore authentication and job data access should be identity-governed and automation-safe.

## Rationale Links
[]

---

# Question 52

## Identity
- status: current
- bank_question_id: batch_20260303_08::Q2
- version_id: batch_20260303_08::Q2::v1
- version_number: 1
- question_type: MultiSelect
- section_number: 1
- subsection_refs: 1.1.2|3.1.2
- subsection_titles: Determine the compute specifications for machine learning workloads | Configure compute for a job run
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_answer_key.csv

## Stem
You need nightly distributed training with predictable completion time for SLA reporting. The team also runs occasional ad-hoc experiments and wants to minimize idle spend. Recent failures show queued jobs when all nodes are busy, and startup delays are acceptable up to a few minutes.

Which configuration choices are most appropriate?

## Selection Instruction
Select two answers.

## Options
- A. Use a compute cluster with autoscaling and set minimum nodes to zero.
- B. Run all workloads on a single long-lived compute instance.
- C. Set an appropriate cluster max node count aligned with expected parallel demand.
- D. Disable autoscaling and keep fixed high node count at all times.

## Correct
A;C

## Explanation
Correct Answer: A C | Why Correct: Autoscaling clusters with min=0 reduce idle costs, while a right-sized max node cap supports predictable parallel throughput for scheduled training. | Why Others Are Wrong: B centralizes unrelated workloads on non-elastic compute, and D wastes cost by disabling elasticity. | Concept Anchor: Compute strategy balances throughput SLAs with autoscaling cost controls.

## Rationale Links
[]

---

# Question 53

## Identity
- status: current
- bank_question_id: batch_20260222_02::Q5
- version_id: batch_20260222_02::Q5::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.1.1|2.1.4
- subsection_titles: Use automated machine learning for tabular data | Select and understand training options, including preprocessing and algorithms
- change_reason: session24_nearpass_gap_le_4
- created_utc: 2026-03-05 01:41:56
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_answer_key.csv

## Stem
You must build a tabular demand forecast for the next 14 days from timestamped sales records. Which AutoML configuration is most appropriate? Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Choose the single best option that satisfies all constraints and avoids creating downstream operational risk.

## Selection Instruction
Select one answer.

## Options
- A. Classification with random split and accuracy as primary metric.
- B. Regression with no time column and no forecast horizon.
- C. NLP with text featurization on item descriptions only.
- D. Forecasting with time column configured and horizon set to 14.

## Correct
D

## Explanation
Correct Answer: D

Why Correct: This answer is consistent with SingleSelect requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Use automated machine learning for tabular data | Select and understand training options, including preprocessing and algorithms.

Why Others Are Wrong:
- A: 'Classification with random split and accuracy as primary metric.' does not best satisfy the constraints in the stem for Use automated machine learning for tabular data | Select and understand training options, including preprocessing and algorithms.
- B: 'Regression with no time column and no forecast horizon.' does not best satisfy the constraints in the stem for Use automated machine learning for tabular data | Select and understand training options, including preprocessing and algorithms.
- C: 'NLP with text featurization on item descriptions only.' does not best satisfy the constraints in the stem for Use automated machine learning for tabular data | Select and understand training options, including preprocessing and algorithms.

Concept Anchor: For Use automated machine learning for tabular data | Select and understand training options, including preprocessing and algorithms, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: You must build a tabular demand forecast for the next 14 days from timestamped sales records. Which AutoML configuration is most appropriate?).

## Rationale Links
[]

---

# Question 54

## Identity
- status: current
- bank_question_id: batch_20260222_02::Q6
- version_id: batch_20260222_02::Q6::v3
- version_number: 3
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.1.5
- subsection_titles: Evaluate an automated machine learning run, including responsible AI guidelines
- change_reason: iter3_round1_td_retirement
- created_utc: 2026-03-07 11:05:18
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_answer_key.csv

## Stem
Your best AutoML candidate increases overall AUC, but one protected subgroup shows a large false-negative increase. What should you do before deployment? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.

## Selection Instruction
Select one answer.

## Options
- A. Review fairness metrics and subgroup behavior, then mitigate before release.
- B. Deploy because aggregate AUC improved; this can help with review fairness metrics but does not fully satisfy the required constraints.
- C. Ignore subgroup drift if confidence intervals overlap; this can help with review fairness metrics but does not fully satisfy the required constraints.
- D. Re-run AutoML with more iterations only; this can help with review fairness metrics but does not fully satisfy the required constraints.

## Correct
A

## Explanation
Correct Answer: A

Why Correct: This answer is consistent with SingleSelect requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Evaluate an automated machine learning run, including responsible AI guidelines.

Why Others Are Wrong:
- B: 'Deploy because aggregate AUC improved.' does not best satisfy the constraints in the stem for Evaluate an automated machine learning run, including responsible AI guidelines.
- C: 'Ignore subgroup drift if confidence intervals overlap.' does not best satisfy the constraints in the stem for Evaluate an automated machine learning run, including responsible AI guidelines.
- D: 'Re-run AutoML with more iterations only.' does not best satisfy the constraints in the stem for Evaluate an automated machine learning run, including responsible AI guidelines.

Concept Anchor: For Evaluate an automated machine learning run, including responsible AI guidelines, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: Your best AutoML candidate increases overall AUC, but one protected subgroup shows a large false-negative increase. What should you do before deployment?).

## Rationale Links
[]

---

# Question 55

## Identity
- status: current
- bank_question_id: batch_20260222_02::Q7
- version_id: batch_20260222_02::Q7::v4
- version_number: 4
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.2.5|2.3.3
- subsection_titles: Track model training by using MLflow | Define the primary metric
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-05 00:17:26
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_answer_key.csv

## Stem
A hyperparameter sweep sets objective metric `f1_score`, but the training script logs only `f1`. Trials run and complete, yet ranking chooses weak candidates and does not reflect intended optimization behavior. What is the most likely root cause?

## Selection Instruction
Select one answer.

## Options
- A. Sweep ranking ignores logged metrics and uses job duration by default.
- B. The configured objective key must match the logged metric name exactly.
- C. Similar metric names are automatically aliased during optimization.
- D. Early termination usually prevents objective metric collection.

## Correct
B

## Explanation
Correct Answer: B | Why Correct: Sweep objective names must match logged metric keys exactly for valid trial ranking and selection. | Why Others Are Wrong: The platform does not reliably alias metric names and does not rank by duration. | Concept Anchor: Objective-metric key alignment.

## Rationale Links
[]

---
