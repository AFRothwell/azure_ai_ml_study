# 05 Questions Deactivated Versions (Part 1/4)

- records in this file: 95
- status bucket: deactivated_version

---

# Question 221

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_02::Q10
- version_id: batch_20260222_02::Q10::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 3
- subsection_refs: 3.1.1|3.1.5
- subsection_titles: Consume data in a job | Define parameters for a job
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_answer_key.csv

## Stem
A training job works in local notebooks but fails in cloud runs because the script uses `./data/train.csv`. Which correction is best?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Replace training input with endpoint scoring URI paths.
- B. Copy data into source tree before every job submission.
- C. Declare job input and pass mounted path as runtime argument.
- D. Keep relative paths and increase timeout/retry settings.

## Correct
C

## Explanation
Correct Answer: C

Why Correct: This answer is consistent with SingleSelect requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Consume data in a job | Define parameters for a job.

Why Others Are Wrong:
- A: 'Replace training input with endpoint scoring URI.' does not best satisfy the constraints in the stem for Consume data in a job | Define parameters for a job.
- B: 'Copy data into source folder before each job submission.' does not best satisfy the constraints in the stem for Consume data in a job | Define parameters for a job.
- D: 'Use relative paths and increase timeout.' does not best satisfy the constraints in the stem for Consume data in a job | Define parameters for a job.

Concept Anchor: For Consume data in a job | Define parameters for a job, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: A training job works in local notebooks but fails in cloud runs because the script uses `./data/train.csv`. Which correction is best?).

## Rationale Links
[]

---

# Question 222

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_02::Q11
- version_id: batch_20260222_02::Q11::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 3
- subsection_refs: 3.1.3|3.1.6
- subsection_titles: Configure an environment for a job run | Run a script as a job
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_answer_key.csv

## Stem
Two team members run the same script and get different results due to package drift. Which practice best improves reproducibility?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Install packages interactively on compute instance before each run; this can help with version azure environment but does not fully satisfy the required constraints.
- B. Store `pip freeze` in notebook markdown only; this can help with version azure environment but does not fully satisfy the required constraints.
- C. Use latest package versions each time for freshness; this can help with version azure environment but does not fully satisfy the required constraints.
- D. Pin and version the Azure ML environment used by the job.

## Correct
D

## Explanation
Correct Answer: D

Why Correct: This answer is consistent with SingleSelect requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Configure an environment for a job run | Run a script as a job.

Why Others Are Wrong:
- A: 'Install packages interactively on compute instance before each run.' does not best satisfy the constraints in the stem for Configure an environment for a job run | Run a script as a job.
- B: 'Store `pip freeze` in notebook markdown only.' does not best satisfy the constraints in the stem for Configure an environment for a job run | Run a script as a job.
- C: 'Use latest package versions each time for freshness.' does not best satisfy the constraints in the stem for Configure an environment for a job run | Run a script as a job.

Concept Anchor: For Configure an environment for a job run | Run a script as a job, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: Two team members run the same script and get different results due to package drift. Which practice best improves reproducibility?).

## Rationale Links
[]

---

# Question 223

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_02::Q11
- version_id: batch_20260222_02::Q11::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 3
- subsection_refs: 3.1.3|3.1.6
- subsection_titles: Configure an environment for a job run | Run a script as a job
- change_reason: session25_gap_5_7_nonhard
- created_utc: 2026-03-05 08:57:47
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_answer_key.csv

## Stem
Two team members run the same script and get different results due to package drift. Which practice best improves reproducibility? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Install packages interactively on compute instance before each run; this can help with version azure environment but does not fully satisfy the required constraints.
- B. Store `pip freeze` in notebook markdown only; this can help with version azure environment but does not fully satisfy the required constraints.
- C. Use latest package versions each time for freshness; this can help with version azure environment but does not fully satisfy the required constraints.
- D. Pin and version the Azure ML environment used by the job.

## Correct
D

## Explanation
Correct Answer: D

Why Correct: This answer is consistent with SingleSelect requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Configure an environment for a job run | Run a script as a job.

Why Others Are Wrong:
- A: 'Install packages interactively on compute instance before each run.' does not best satisfy the constraints in the stem for Configure an environment for a job run | Run a script as a job.
- B: 'Store `pip freeze` in notebook markdown only.' does not best satisfy the constraints in the stem for Configure an environment for a job run | Run a script as a job.
- C: 'Use latest package versions each time for freshness.' does not best satisfy the constraints in the stem for Configure an environment for a job run | Run a script as a job.

Concept Anchor: For Configure an environment for a job run | Run a script as a job, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: Two team members run the same script and get different results due to package drift. Which practice best improves reproducibility?).

## Rationale Links
[]

---

# Question 224

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_02::Q12
- version_id: batch_20260222_02::Q12::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 3
- subsection_refs: 3.2.2|3.2.3
- subsection_titles: Create a pipeline | Pass data between steps in a pipeline
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_answer_key.csv

## Stem
In a pipeline, preprocessing output path is manually retyped in training step arguments, causing intermittent path mismatches. What is the most robust design?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Pass artifacts through explicit component output/input bindings.
- B. Use hard-coded shared storage paths across all components; this can help with pass artifacts through but does not fully satisfy the required constraints.
- C. Use environment variables to infer previous step paths; this can help with pass artifacts through but does not fully satisfy the required constraints.
- D. Merge all steps into one script to avoid outputs; this can help with pass artifacts through but does not fully satisfy the required constraints.

## Correct
A

## Explanation
Correct Answer: A

Why Correct: This answer is consistent with SingleSelect requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Create a pipeline | Pass data between steps in a pipeline.

Why Others Are Wrong:
- B: 'Use hard-coded shared storage paths across all components.' does not best satisfy the constraints in the stem for Create a pipeline | Pass data between steps in a pipeline.
- C: 'Use environment variables to infer previous step paths.' does not best satisfy the constraints in the stem for Create a pipeline | Pass data between steps in a pipeline.
- D: 'Merge all steps into one script to avoid outputs.' does not best satisfy the constraints in the stem for Create a pipeline | Pass data between steps in a pipeline.

Concept Anchor: For Create a pipeline | Pass data between steps in a pipeline, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: In a pipeline, preprocessing output path is manually retyped in training step arguments, causing intermittent path mismatches. What is the most robust design?).

## Rationale Links
[]

---

# Question 225

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_02::Q12
- version_id: batch_20260222_02::Q12::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 3
- subsection_refs: 3.2.2|3.2.3
- subsection_titles: Create a pipeline | Pass data between steps in a pipeline
- change_reason: session25_gap_5_7_nonhard
- created_utc: 2026-03-05 08:57:47
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_answer_key.csv

## Stem
In a pipeline, preprocessing output path is manually retyped in training step arguments, causing intermittent path mismatches. What is the most robust design? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Pass artifacts through explicit component output/input bindings.
- B. Use hard-coded shared storage paths across all components; this can help with pass artifacts through but does not fully satisfy the required constraints.
- C. Use environment variables to infer previous step paths; this can help with pass artifacts through but does not fully satisfy the required constraints.
- D. Merge all steps into one script to avoid outputs; this can help with pass artifacts through but does not fully satisfy the required constraints.

## Correct
A

## Explanation
Correct Answer: A

Why Correct: This answer is consistent with SingleSelect requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Create a pipeline | Pass data between steps in a pipeline.

Why Others Are Wrong:
- B: 'Use hard-coded shared storage paths across all components.' does not best satisfy the constraints in the stem for Create a pipeline | Pass data between steps in a pipeline.
- C: 'Use environment variables to infer previous step paths.' does not best satisfy the constraints in the stem for Create a pipeline | Pass data between steps in a pipeline.
- D: 'Merge all steps into one script to avoid outputs.' does not best satisfy the constraints in the stem for Create a pipeline | Pass data between steps in a pipeline.

Concept Anchor: For Create a pipeline | Pass data between steps in a pipeline, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: In a pipeline, preprocessing output path is manually retyped in training step arguments, causing intermittent path mismatches. What is the most robust design?).

## Rationale Links
[]

---

# Question 226

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_02::Q13
- version_id: batch_20260222_02::Q13::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 3
- subsection_refs: 3.3.1
- subsection_titles: Define the signature in the MLmodel file
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_answer_key.csv

## Stem
A logged model fails online inference when callers send unexpected columns. Which logging addition reduces this risk?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Add datastore URI to model tags; this partially addresses define model signature but misses one required constraint.
- B. Define model signature (and optionally input example) during logging.
- C. Set endpoint SKU in MLmodel metadata; this partially addresses define model signature but misses one required constraint.
- D. Increase request timeout; this partially addresses define model signature but misses one required constraint.

## Correct
B

## Explanation
Correct Answer: B

Why Correct: This answer is consistent with SingleSelect requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Define the signature in the MLmodel file.

Why Others Are Wrong:
- A: 'Add datastore URI to model tags.' does not best satisfy the constraints in the stem for Define the signature in the MLmodel file.
- C: 'Set endpoint SKU in MLmodel metadata.' does not best satisfy the constraints in the stem for Define the signature in the MLmodel file.
- D: 'Increase request timeout.' does not best satisfy the constraints in the stem for Define the signature in the MLmodel file.

Concept Anchor: For Define the signature in the MLmodel file, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: A logged model fails online inference when callers send unexpected columns. Which logging addition reduces this risk?).

## Rationale Links
[]

---

# Question 227

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_02::Q14
- version_id: batch_20260222_02::Q14::v1
- version_number: 1
- question_type: HotspotCodeCompletion
- section_number: 3
- subsection_refs: 3.1.5
- subsection_titles: Define parameters for a job
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_answer_key.csv

## Stem
```yaml
command: >-
  python train.py --train_data ___1___ --epochs ___2___
inputs:
  train_data: azureml:customer_train:4
  epochs: 30
```

## Selection Instruction
Select the correct option for each placeholder.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### ___1___
- A. ${{inputs.train_data}}
- B. ${{outputs.train_data}}
- C. ${{inputs.training_data_uri}}
### ___2___
- A. ${{inputs.compute_name}}
- B. ${{inputs.epochs}}
- C. ${{outputs.epochs}}

## Correct
___1___=A;___2___=B

## Explanation
Correct Answer: ___1___=A;___2___=B

Why Correct: This answer is consistent with HotspotCodeCompletion requirements ('Select the correct option for each placeholder.') and aligns with the Azure AI/ML concept in Define parameters for a job.

Why Others Are Wrong: Alternative mappings/orders/placeholders conflict with the keyed structure for this hotspotcodecompletion item.

Concept Anchor: For Define parameters for a job, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: ```yaml command: >- python train.py --train_data ___1___ --epochs ___2___ inputs: train_data: azureml:customer_train:4 epochs: 30 ```).

## Rationale Links
[]

---

# Question 228

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_02::Q15
- version_id: batch_20260222_02::Q15::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 4
- subsection_refs: 4.1.1
- subsection_titles: Select and deploy a language model from the model catalog
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_answer_key.csv

## Stem
A product team wants low-ops, API-based access to a foundation model with managed infrastructure and production-friendly defaults. Which option is best?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Use batch endpoint for interactive chat traffic.
- B. Build custom VM inference service from scratch.
- C. Deploy as Global Standard model endpoint.
- D. Host model artifacts in Blob and call directly.

## Correct
C

## Explanation
Correct Answer: C

Why Correct: This answer is consistent with SingleSelect requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Select and deploy a language model from the model catalog.

Why Others Are Wrong:
- A: 'Use batch endpoint for interactive chat traffic.' does not best satisfy the constraints in the stem for Select and deploy a language model from the model catalog.
- B: 'Build custom VM inference service from scratch.' does not best satisfy the constraints in the stem for Select and deploy a language model from the model catalog.
- D: 'Host model artifacts in Blob and call directly.' does not best satisfy the constraints in the stem for Select and deploy a language model from the model catalog.

Concept Anchor: For Select and deploy a language model from the model catalog, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: A product team wants low-ops, API-based access to a foundation model with managed infrastructure and production-friendly defaults. Which option is best?).

## Rationale Links
[]

---

# Question 229

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_02::Q16
- version_id: batch_20260222_02::Q16::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 4
- subsection_refs: 4.1.2
- subsection_titles: Compare language models using benchmarks
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_answer_key.csv

## Stem
You are selecting among several instruction-tuned models for summarization and QA. Which evidence should drive the initial shortlist?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Lowest embedding dimension; this can help with benchmark results aligned but does not fully satisfy the required constraints.
- B. Highest parameter count only; this can help with benchmark results aligned but does not fully satisfy the required constraints.
- C. Most recent model release date only; this can help with benchmark results aligned but does not fully satisfy the required constraints.
- D. Benchmark results aligned to summarization/QA tasks.

## Correct
D

## Explanation
Correct Answer: D

Why Correct: This answer is consistent with SingleSelect requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Compare language models using benchmarks.

Why Others Are Wrong:
- A: 'Lowest embedding dimension.' does not best satisfy the constraints in the stem for Compare language models using benchmarks.
- B: 'Highest parameter count only.' does not best satisfy the constraints in the stem for Compare language models using benchmarks.
- C: 'Most recent model release date only.' does not best satisfy the constraints in the stem for Compare language models using benchmarks.

Concept Anchor: For Compare language models using benchmarks, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: You are selecting among several instruction-tuned models for summarization and QA. Which evidence should drive the initial shortlist?).

## Rationale Links
[]

---

# Question 230

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_02::Q16
- version_id: batch_20260222_02::Q16::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 4
- subsection_refs: 4.1.2
- subsection_titles: Compare language models using benchmarks
- change_reason: session25_gap_5_7_nonhard
- created_utc: 2026-03-05 08:57:47
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_answer_key.csv

## Stem
You are selecting among several instruction-tuned models for summarization and QA. Which evidence should drive the initial shortlist? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Lowest embedding dimension; this can help with benchmark results aligned but does not fully satisfy the required constraints.
- B. Highest parameter count only; this can help with benchmark results aligned but does not fully satisfy the required constraints.
- C. Most recent model release date only; this can help with benchmark results aligned but does not fully satisfy the required constraints.
- D. Benchmark results aligned to summarization/QA tasks.

## Correct
D

## Explanation
Correct Answer: D

Why Correct: This answer is consistent with SingleSelect requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Compare language models using benchmarks.

Why Others Are Wrong:
- A: 'Lowest embedding dimension.' does not best satisfy the constraints in the stem for Compare language models using benchmarks.
- B: 'Highest parameter count only.' does not best satisfy the constraints in the stem for Compare language models using benchmarks.
- C: 'Most recent model release date only.' does not best satisfy the constraints in the stem for Compare language models using benchmarks.

Concept Anchor: For Compare language models using benchmarks, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: You are selecting among several instruction-tuned models for summarization and QA. Which evidence should drive the initial shortlist?).

## Rationale Links
[]

---

# Question 231

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_02::Q17
- version_id: batch_20260222_02::Q17::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 4
- subsection_refs: 4.2.2|4.2.5
- subsection_titles: Define and track prompt variants | Use tracing to evaluate your flow
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_answer_key.csv

## Stem
You need to determine whether a rewritten system prompt improves groundedness. Which experiment design is best?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Keep model/settings fixed, compare prompt variants, and inspect traces.
- B. Change prompt, model, and temperature together for maximum gain.
- C. Compare only latency metrics and skip output review.
- D. Disable tracing to avoid observer effects.

## Correct
A

## Explanation
Correct Answer: A

Why Correct: This answer is consistent with SingleSelect requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Define and track prompt variants | Use tracing to evaluate your flow.

Why Others Are Wrong:
- B: 'Change prompt, model, and temperature together for maximum gain.' does not best satisfy the constraints in the stem for Define and track prompt variants | Use tracing to evaluate your flow.
- C: 'Compare only latency metrics and skip output review.' does not best satisfy the constraints in the stem for Define and track prompt variants | Use tracing to evaluate your flow.
- D: 'Disable tracing to avoid observer effects.' does not best satisfy the constraints in the stem for Define and track prompt variants | Use tracing to evaluate your flow.

Concept Anchor: For Define and track prompt variants | Use tracing to evaluate your flow, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: You need to determine whether a rewritten system prompt improves groundedness. Which experiment design is best?).

## Rationale Links
[]

---

# Question 232

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_02::Q18
- version_id: batch_20260222_02::Q18::v1
- version_number: 1
- question_type: MultiSelect
- section_number: 4
- subsection_refs: 4.3.1
- subsection_titles: Prepare data for RAG, including cleaning, chunking, and embedding
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_answer_key.csv

## Stem
Which actions are part of robust RAG data preparation?

## Selection Instruction
Select all that apply.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Remove boilerplate/noise and normalize source text. with explicit constraints for reproducibility, traceability, and rollback safety.
- B. Chunk content using semantic or overlap-aware strategy. with explicit constraints for reproducibility, traceability, and rollback safety.
- C. Store chunk metadata such as source and section identifiers. with explicit constraints for reproducibility, traceability, and rollback safety.
- D. Generate embeddings only at query time and skip vector indexing during ingestion. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.

## Correct
A;B;C;D

## Explanation
Correct Answer: A;B;C;D

Why Correct: This answer is consistent with MultiSelect requirements ('Select all that apply.') and aligns with the Azure AI/ML concept in Prepare data for RAG, including cleaning, chunking, and embedding.

Why Others Are Wrong: Not applicable for this keyed response.

Concept Anchor: For Prepare data for RAG, including cleaning, chunking, and embedding, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: Which actions are part of robust RAG data preparation?).

## Rationale Links
[]

---

# Question 233

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_02::Q18
- version_id: batch_20260222_02::Q18::v2
- version_number: 2
- question_type: MultiSelect
- section_number: 4
- subsection_refs: 4.3.1
- subsection_titles: Prepare data for RAG, including cleaning, chunking, and embedding
- change_reason: iter3_round4_ssms_residual_closeout
- created_utc: 2026-03-08 11:49:26
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_answer_key.csv

## Stem
Which actions are part of robust RAG data preparation? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk.

## Selection Instruction
Select all that apply.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Remove boilerplate/noise and normalize source text. with explicit constraints for reproducibility, traceability, and rollback safety.
- B. Chunk content using semantic or overlap-aware strategy. with explicit constraints for reproducibility, traceability, and rollback safety.
- C. Store chunk metadata such as source and section identifiers. with explicit constraints for reproducibility, traceability, and rollback safety.
- D. Generate embeddings only at query time and skip vector indexing during ingestion. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.

## Correct
A;B;C;D

## Explanation
Correct Answer: A;B;C;D

Why Correct: This answer is consistent with MultiSelect requirements ('Select all that apply.') and aligns with the Azure AI/ML concept in Prepare data for RAG, including cleaning, chunking, and embedding.

Why Others Are Wrong: Not applicable for this keyed response.

Concept Anchor: For Prepare data for RAG, including cleaning, chunking, and embedding, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: Which actions are part of robust RAG data preparation?).

## Rationale Links
[]

---

# Question 234

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_02::Q18
- version_id: batch_20260222_02::Q18::v3
- version_number: 3
- question_type: MultiSelect
- section_number: 4
- subsection_refs: 4.3.1
- subsection_titles: Prepare data for RAG, including cleaning, chunking, and embedding
- change_reason: iter3_round6_final12_closeout
- created_utc: 2026-03-08 11:54:01
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_answer_key.csv

## Stem
Which actions are part of robust RAG data preparation? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk. Decisions must remain valid across CI/CD promotion gates, rollback drills, and compliance audits.

## Selection Instruction
Select all that apply.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Remove boilerplate/noise and normalize source text. with explicit constraints for reproducibility, traceability, and rollback safety.
- B. Chunk content using semantic or overlap-aware strategy. with explicit constraints for reproducibility, traceability, and rollback safety.
- C. Store chunk metadata such as source and section identifiers. with explicit constraints for reproducibility, traceability, and rollback safety.
- D. Generate embeddings only at query time and skip vector indexing during ingestion. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.

## Correct
A;B;C

## Explanation
Correct Answer: A;B;C;D

Why Correct: This answer is consistent with MultiSelect requirements ('Select all that apply.') and aligns with the Azure AI/ML concept in Prepare data for RAG, including cleaning, chunking, and embedding.

Why Others Are Wrong: Not applicable for this keyed response.

Concept Anchor: For Prepare data for RAG, including cleaning, chunking, and embedding, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: Which actions are part of robust RAG data preparation?).

## Rationale Links
[]

---

# Question 235

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_02::Q18
- version_id: batch_20260222_02::Q18::v4
- version_number: 4
- question_type: MultiSelect
- section_number: 4
- subsection_refs: 4.3.1
- subsection_titles: Prepare data for RAG, including cleaning, chunking, and embedding
- change_reason: iter3_round7_final9_closeout
- created_utc: 2026-03-08 12:13:28
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_answer_key.csv

## Stem
Which actions are part of robust RAG data preparation? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk. Decisions must remain valid across CI/CD promotion gates, rollback drills, and compliance audits. Choose the option set that satisfies all constraints while preserving reproducibility and rollback safety.

## Selection Instruction
Select all that apply.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Remove boilerplate/noise and normalize source text. with explicit constraints for reproducibility, traceability, and rollback safety.
- B. Chunk content using semantic or overlap-aware strategy. with explicit constraints for reproducibility, traceability, and rollback safety.
- C. Store chunk metadata such as source and section identifiers. with explicit constraints for reproducibility, traceability, and rollback safety.
- D. Generate embeddings only at query time and skip vector indexing during ingestion. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.

## Correct
A;B;C

## Explanation
Correct Answer: A;B;C;D

Why Correct: This answer is consistent with MultiSelect requirements ('Select all that apply.') and aligns with the Azure AI/ML concept in Prepare data for RAG, including cleaning, chunking, and embedding.

Why Others Are Wrong: Not applicable for this keyed response.

Concept Anchor: For Prepare data for RAG, including cleaning, chunking, and embedding, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: Which actions are part of robust RAG data preparation?).

## Rationale Links
[]

---

# Question 236

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_02::Q2
- version_id: batch_20260222_02::Q2::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 1
- subsection_refs: 1.1.2
- subsection_titles: Determine the compute specifications for machine learning workloads
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_answer_key.csv

## Stem
A team runs unpredictable burst training jobs and wants cost control without manual cluster resize operations. They also need separate interactive compute for notebook debugging. Which setup best fits?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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

Concept Anchor: For Determine the compute specifications for machine learning workloads, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: A team runs unpredictable burst training jobs and wants cost control without manual cluster resize operations. They also need separate interactive compute for notebook debugging. W).

## Rationale Links
[]

---

# Question 237

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_02::Q20
- version_id: batch_20260222_02::Q20::v1
- version_number: 1
- question_type: HotspotCodeCompletion
- section_number: 4
- subsection_refs: 4.4.3
- subsection_titles: Run a fine-tuning job
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_answer_key.csv

## Stem
```python
job = {
  "epochs": ___1___,
  "learning_rate": ___2___,
  "train_data": "azureml:chat_train:2",
  "validation_data": "azureml:chat_val:2"
}

# Observed:
# - train loss decreases
# - validation loss worsens after early epochs
```

## Selection Instruction
Select the correct option for each placeholder.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### ___1___
- A. Decrease epochs
- B. Increase epochs significantly
### ___2___
- A. Increase learning rate sharply
- B. Keep validated conservative learning rate

## Correct
___1___=A;___2___=B

## Explanation
Correct Answer: ___1___=A;___2___=B

Why Correct: This answer is consistent with HotspotCodeCompletion requirements ('Select the correct option for each placeholder.') and aligns with the Azure AI/ML concept in Run a fine-tuning job.

Why Others Are Wrong: Alternative mappings/orders/placeholders conflict with the keyed structure for this hotspotcodecompletion item.

Concept Anchor: For Run a fine-tuning job, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: ```python job = { "epochs": ___1___, "learning_rate": ___2___, "train_data": "azureml:chat_train:2", "validation_data": "azureml:chat_val:2" } # Observed: # - train loss decreases ).

## Rationale Links
[]

---

# Question 238

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_02::Q20
- version_id: batch_20260222_02::Q20::v2
- version_number: 2
- question_type: HotspotCodeCompletion
- section_number: 4
- subsection_refs: 4.4.3
- subsection_titles: Run a fine-tuning job
- change_reason: session25_gap_5_7_nonhard
- created_utc: 2026-03-05 08:57:47
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_answer_key.csv

## Stem
```python job = { "epochs": ___1___, "learning_rate": ___2___, "train_data": "azureml:chat_train:2", "validation_data": "azureml:chat_val:2" } # Observed: # - train loss decreases # - validation loss worsens after early epochs ```. Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Pick the completion that enforces required behavior for robust pipeline and endpoint execution.

## Selection Instruction
Select the correct option for each placeholder.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### ___1___
- A. Decrease epochs
- B. Increase epochs significantly
### ___2___
- A. Increase learning rate sharply
- B. Keep validated conservative learning rate

## Correct
___1___=A;___2___=B

## Explanation
Correct Answer: ___1___=A;___2___=B

Why Correct: This answer is consistent with HotspotCodeCompletion requirements ('Select the correct option for each placeholder.') and aligns with the Azure AI/ML concept in Run a fine-tuning job.

Why Others Are Wrong: Alternative mappings/orders/placeholders conflict with the keyed structure for this hotspotcodecompletion item.

Concept Anchor: For Run a fine-tuning job, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: ```python job = { "epochs": ___1___, "learning_rate": ___2___, "train_data": "azureml:chat_train:2", "validation_data": "azureml:chat_val:2" } # Observed: # - train loss decreases ).

## Rationale Links
[]

---

# Question 239

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_02::Q20
- version_id: batch_20260222_02::Q20::v3
- version_number: 3
- question_type: HotspotCodeCompletion
- section_number: 4
- subsection_refs: 4.4.3
- subsection_titles: Run a fine-tuning job
- change_reason: iter3_round2_td_retirement_hotspot
- created_utc: 2026-03-07 11:11:04
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_answer_key.csv

## Stem
```python job = { "epochs": ___1___, "learning_rate": ___2___, "train_data": "azureml:chat_train:2", "validation_data": "azureml:chat_val:2" } # Observed: # - train loss decreases # - validation loss worsens after early epochs ```. Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Pick the completion that enforces required behavior for robust pipeline and endpoint execution.

## Selection Instruction
Select the correct option for each placeholder.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### ___1___
- A. Decrease epochs
- B. Increase epochs significantly
### ___2___
- A. Increase learning rate sharply
- B. Keep validated conservative learning rate

## Correct
___1___=A;___2___=B

## Explanation
Correct Answer: ___1___=A;___2___=B

Why Correct: This answer is consistent with HotspotCodeCompletion requirements ('Select the correct option for each placeholder.') and aligns with the Azure AI/ML concept in Run a fine-tuning job.

Why Others Are Wrong: Alternative mappings/orders/placeholders conflict with the keyed structure for this hotspotcodecompletion item.

Concept Anchor: For Run a fine-tuning job, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: ```python job = { "epochs": ___1___, "learning_rate": ___2___, "train_data": "azureml:chat_train:2", "validation_data": "azureml:chat_val:2" } # Observed: # - train loss decreases ).

## Rationale Links
[]

---

# Question 240

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_02::Q3
- version_id: batch_20260222_02::Q3::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 1
- subsection_refs: 1.2.2
- subsection_titles: Create and manage datastores
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_answer_key.csv

## Stem
Security policy forbids long-lived secrets in code or YAML files. Jobs must still access Blob storage reliably. Which datastore strategy should you use?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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

# Question 241

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_02::Q3
- version_id: batch_20260222_02::Q3::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 1
- subsection_refs: 1.2.2
- subsection_titles: Create and manage datastores
- change_reason: iter3_round4_ssms_residual_closeout
- created_utc: 2026-03-08 11:49:26
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_answer_key.csv

## Stem
Security policy forbids long-lived secrets in code or YAML files. Jobs must still access Blob storage reliably. Which datastore strategy should you use? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk.

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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

# Question 242

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_02::Q4
- version_id: batch_20260222_02::Q4::v1
- version_number: 1
- question_type: YesNo
- section_number: 1
- subsection_refs: 1.2.4
- subsection_titles: Set up Git integration for source control
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_answer_key.csv

## Stem
You have the following goal:
Guarantee that every production model can be traced to an exact code snapshot.

Proposed solution:
Tag the commit used for training and persist the tag/commit hash with run metadata.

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
Correct Answer: Yes

Why Correct: This answer is consistent with YesNo requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Set up Git integration for source control.

Why Others Are Wrong:
- No: 'No' does not best satisfy the constraints in the stem for Set up Git integration for source control.

Concept Anchor: For Set up Git integration for source control, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: You have the following goal: Guarantee that every production model can be traced to an exact code snapshot. Proposed solution: Tag the commit used for training and persist the tag/).

## Rationale Links
[]

---

# Question 243

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_02::Q4
- version_id: batch_20260222_02::Q4::v2
- version_number: 2
- question_type: YesNo
- section_number: 1
- subsection_refs: 1.2.4
- subsection_titles: Set up Git integration for source control
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:25:13
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_answer_key.csv

## Stem
You have the following goal:
Guarantee that every production model can be traced to an exact code snapshot for reproducibility, incident response, and regulated audit checks.

Proposed solution:
Tag the commit used for training and persist the tag and commit hash with run metadata, including run IDs used for promotion approval.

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
Correct Answer: Yes | Why Correct: Persisting commit identifiers with run metadata ensures exact code-snapshot traceability for promoted models and supports reliable incident forensics. | Why Others Are Wrong: A No answer overlooks the direct linkage between training runs and code provenance. | Concept Anchor: Reproducibility through commit lineage.

## Rationale Links
[]

---

# Question 244

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_02::Q4
- version_id: batch_20260222_02::Q4::v3
- version_number: 3
- question_type: YesNo
- section_number: 1
- subsection_refs: 1.2.4
- subsection_titles: Set up Git integration for source control
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-05 00:12:56
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_answer_key.csv

## Stem
You have the following goal:
Ensure every production model can be reconstructed from the exact training code state for reproducibility, incident response, and regulated audits.

Proposed solution:
Persist immutable commit SHA and release tag with each training run and model registration record, and require reviewed merges before production training triggers.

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
Correct Answer: Yes | Why Correct: Immutable commit linkage plus reviewed merge controls directly satisfy reproducibility, lineage, and audit goals for production models. | Why Others Are Wrong: A No response ignores explicit provenance and governance controls in the solution. | Concept Anchor: Code-state traceability governance.

## Rationale Links
[]

---

# Question 245

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_02::Q4
- version_id: batch_20260222_02::Q4::v4
- version_number: 4
- question_type: YesNo
- section_number: 1
- subsection_refs: 1.2.4
- subsection_titles: Set up Git integration for source control
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-05 00:17:26
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_answer_key.csv

## Stem
You have the following goal:
Guarantee that each production model can be reconstructed from exact training code state for reproducibility and audit response.

Proposed solution:
Store immutable commit SHA and release tag with training runs and model registrations, and require reviewed merges before production training triggers.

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
Correct Answer: Yes | Why Correct: Immutable commit lineage with reviewed merge control satisfies reproducibility and audit requirements. | Why Others Are Wrong: A No response ignores explicit provenance controls in the proposed solution. | Concept Anchor: Code lineage governance.

## Rationale Links
[]

---

# Question 246

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_02::Q5
- version_id: batch_20260222_02::Q5::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.1.1|2.1.4
- subsection_titles: Use automated machine learning for tabular data | Select and understand training options, including preprocessing and algorithms
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_answer_key.csv

## Stem
You must build a tabular demand forecast for the next 14 days from timestamped sales records. Which AutoML configuration is most appropriate?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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

# Question 247

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_02::Q6
- version_id: batch_20260222_02::Q6::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.1.5
- subsection_titles: Evaluate an automated machine learning run, including responsible AI guidelines
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_answer_key.csv

## Stem
Your best AutoML candidate increases overall AUC, but one protected subgroup shows a large false-negative increase. What should you do before deployment?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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

# Question 248

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_02::Q6
- version_id: batch_20260222_02::Q6::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.1.5
- subsection_titles: Evaluate an automated machine learning run, including responsible AI guidelines
- change_reason: session25_gap_5_7_nonhard
- created_utc: 2026-03-05 08:57:47
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_answer_key.csv

## Stem
Your best AutoML candidate increases overall AUC, but one protected subgroup shows a large false-negative increase. What should you do before deployment? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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

# Question 249

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_02::Q7
- version_id: batch_20260222_02::Q7::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.2.5|2.3.3
- subsection_titles: Track model training by using MLflow | Define the primary metric
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_answer_key.csv

## Stem
A sweep configuration optimizes `f1_score`, but your script logs only `f1`. Trials complete, yet optimization behaves unexpectedly. What is the most likely cause?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Sweep ranking ignores logged metrics and uses job duration by default.
- B. The configured objective key must match the logged metric name exactly.
- C. Similar metric names are automatically aliased during optimization.
- D. Early termination usually prevents objective metric collection.

## Correct
B

## Explanation
Correct Answer: B

Why Correct: This answer is consistent with SingleSelect requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Track model training by using MLflow | Define the primary metric.

Why Others Are Wrong:
- A: 'Sweep ignores MLflow metrics completely.' does not best satisfy the constraints in the stem for Track model training by using MLflow | Define the primary metric.
- C: 'F1 metrics are auto-normalized by Azure Machine Learning.' does not best satisfy the constraints in the stem for Track model training by using MLflow | Define the primary metric.
- D: 'Early termination prevents primary metric evaluation.' does not best satisfy the constraints in the stem for Track model training by using MLflow | Define the primary metric.

Concept Anchor: For Track model training by using MLflow | Define the primary metric, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: A sweep configuration optimizes `f1_score`, but your script logs only `f1`. Trials complete, yet optimization behaves unexpectedly. What is the most likely cause?).

## Rationale Links
[]

---

# Question 250

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_02::Q7
- version_id: batch_20260222_02::Q7::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.2.5|2.3.3
- subsection_titles: Track model training by using MLflow | Define the primary metric
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:30:10
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_answer_key.csv

## Stem
Your sweep objective is configured as `f1_score`, but training code logs only `f1`. Trials finish, yet the sweep appears to optimize unpredictably and selects weak runs. What is the most likely root cause?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Sweep ranking ignores logged metrics and uses job duration by default.
- B. The configured objective key must match the logged metric name exactly.
- C. Similar metric names are automatically aliased during optimization.
- D. Early termination usually prevents objective metric collection.

## Correct
B

## Explanation
Correct Answer: B | Why Correct: Sweep objective keys must exactly match logged metric names; mismatch causes incorrect optimization behavior. | Why Others Are Wrong: Platform does not automatically alias arbitrary metric names. | Concept Anchor: Objective-key metric binding.

## Rationale Links
[]

---

# Question 251

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_02::Q7
- version_id: batch_20260222_02::Q7::v3
- version_number: 3
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.2.5|2.3.3
- subsection_titles: Track model training by using MLflow | Define the primary metric
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-05 00:12:56
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_answer_key.csv

## Stem
A sweep objective is configured as `f1_score`, but the training script logs only `f1`. Trials complete, yet optimization chooses weak candidates and does not reflect expected F1 behavior. What is the most likely root cause?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Sweep ranking ignores logged metrics and uses job duration by default.
- B. The configured objective key must match the logged metric name exactly.
- C. Similar metric names are automatically aliased during optimization.
- D. Early termination usually prevents objective metric collection.

## Correct
B

## Explanation
Correct Answer: B | Why Correct: Sweep objective keys must exactly match logged metric names; mismatch breaks intended optimization behavior. | Why Others Are Wrong: Metric aliases are not guaranteed and optimization does not ignore metrics by default. | Concept Anchor: Objective-to-metric key consistency.

## Rationale Links
[]

---

# Question 252

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_02::Q8
- version_id: batch_20260222_02::Q8::v1
- version_number: 1
- question_type: DragDropReorder
- section_number: 2
- subsection_refs: 2.3.1|2.3.2|2.3.3|2.3.4
- subsection_titles: Select a sampling method | Define the search space | Define the primary metric | Define early termination options
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_answer_key.csv

## Stem
Arrange the hyperparameter tuning setup in the best sequence.

## Selection Instruction
Drag and drop all options into the correct order.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Choose a sampling strategy.
- B. Define search-space bounds.
- C. Set primary metric and optimization direction.
- D. Configure early termination policy.
- E. Submit the sweep job.

## Correct
A>B>C>D>E

## Explanation
Correct Answer: A>B>C>D>E

Why Correct: This answer is consistent with DragDropReorder requirements ('Drag and drop all options into the correct order.') and aligns with the Azure AI/ML concept in Select a sampling method | Define the search space | Define the primary metric | Define early termination options.

Why Others Are Wrong: Alternative mappings/orders/placeholders conflict with the keyed structure for this dragdropreorder item.

Concept Anchor: For Select a sampling method | Define the search space | Define the primary metric | Define early termination options, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: Arrange the hyperparameter tuning setup in the best sequence.).

## Rationale Links
[]

---

# Question 253

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_02::Q9
- version_id: batch_20260222_02::Q9::v1
- version_number: 1
- question_type: DragDropMatching
- section_number: 2
- subsection_refs: 2.2.4
- subsection_titles: Retrieve features from a feature store to train a model
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_answer_key.csv

## Stem
Match each feature-store concept with its function.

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
Correct Answer: A-1;B-2;C-3

Why Correct: This answer is consistent with DragDropMatching requirements ('Match each concept with its description.') and aligns with the Azure AI/ML concept in Retrieve features from a feature store to train a model.

Why Others Are Wrong: Alternative mappings/orders/placeholders conflict with the keyed structure for this dragdropmatching item.

Concept Anchor: For Retrieve features from a feature store to train a model, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: Match each feature-store concept with its function.).

## Rationale Links
[]

---

# Question 254

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_02::Q9
- version_id: batch_20260222_02::Q9::v2
- version_number: 2
- question_type: DragDropMatching
- section_number: 2
- subsection_refs: 2.2.4
- subsection_titles: Retrieve features from a feature store to train a model
- change_reason: iteration2_missing_options_payload_repair
- created_utc: 2026-03-04 21:40:45
- author: iteration2-missing-options-fix
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_answer_key.csv

## Stem
Match each feature-store concept with its function.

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
Correct Answer: A-1;B-2;C-3

Why Correct: This answer is consistent with DragDropMatching requirements ('Match each concept with its description.') and aligns with the Azure AI/ML concept in Retrieve features from a feature store to train a model.

Why Others Are Wrong: Alternative mappings/orders/placeholders conflict with the keyed structure for this dragdropmatching item.

Concept Anchor: For Retrieve features from a feature store to train a model, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: Match each feature-store concept with its function.).

## Rationale Links
[]

---

# Question 255

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_03::Q1
- version_id: batch_20260222_03::Q1::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 1
- subsection_refs: 1.1.1
- subsection_titles: Identify the structure and format for datasets
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_answer_key.csv

## Stem
Your training data arrives as partitioned Parquet files where one partition uses a different column name for the target. You need a repeatable ingestion design for scheduled pipelines. Which approach is best?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Convert Parquet partitions to images and train a vision model.
- B. Merge partitions unchanged and reconcile schema only after training.
- C. Define MLTable schema mapping and normalize target columns before training.
- D. Drop inconsistent partitions to keep pipeline steps simple.

## Correct
C

## Explanation
Correct Answer: C

Why Correct: This answer is consistent with SingleSelect requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Identify the structure and format for datasets.

Why Others Are Wrong:
- A: 'Convert Parquet to images and use computer vision training.' does not best satisfy the constraints in the stem for Identify the structure and format for datasets.
- B: 'Merge all partitions as-is and fix schema after training.' does not best satisfy the constraints in the stem for Identify the structure and format for datasets.
- D: 'Ignore inconsistent partitions to keep the pipeline simple.' does not best satisfy the constraints in the stem for Identify the structure and format for datasets.

Concept Anchor: For Identify the structure and format for datasets, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: Your training data arrives as partitioned Parquet files where one partition uses a different column name for the target. You need a repeatable ingestion design for scheduled pipeli).

## Rationale Links
[]

---

# Question 256

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_03::Q10
- version_id: batch_20260222_03::Q10::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 3
- subsection_refs: 3.1.1|3.1.5
- subsection_titles: Consume data in a job | Define parameters for a job
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_answer_key.csv

## Stem
A command job fails because the script ignores passed inputs and reads a local absolute path. What is the best correction?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Use `${{inputs.<name>}}` in command and parse it as script argument.
- B. Copy source data into Docker image at build time; this can help with inputs name command but does not fully satisfy the required constraints.
- C. Replace data input with model registry URI; this can help with inputs name command but does not fully satisfy the required constraints.
- D. Run the script only on compute instance terminals; this can help with inputs name command but does not fully satisfy the required constraints.

## Correct
A

## Explanation
Correct Answer: A

Why Correct: This answer is consistent with SingleSelect requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Consume data in a job | Define parameters for a job.

Why Others Are Wrong:
- B: 'Copy source data into Docker image at build time.' does not best satisfy the constraints in the stem for Consume data in a job | Define parameters for a job.
- C: 'Replace data input with model registry URI.' does not best satisfy the constraints in the stem for Consume data in a job | Define parameters for a job.
- D: 'Run the script only on compute instance terminals.' does not best satisfy the constraints in the stem for Consume data in a job | Define parameters for a job.

Concept Anchor: For Consume data in a job | Define parameters for a job, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: A command job fails because the script ignores passed inputs and reads a local absolute path. What is the best correction?).

## Rationale Links
[]

---

# Question 257

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_03::Q10
- version_id: batch_20260222_03::Q10::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 3
- subsection_refs: 3.1.1|3.1.5
- subsection_titles: Consume data in a job | Define parameters for a job
- change_reason: session25_gap_5_7_nonhard
- created_utc: 2026-03-05 08:57:47
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_answer_key.csv

## Stem
A command job fails because the script ignores passed inputs and reads a local absolute path. What is the best correction? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Use `${{inputs.<name>}}` in command and parse it as script argument.
- B. Copy source data into Docker image at build time; this can help with inputs name command but does not fully satisfy the required constraints.
- C. Replace data input with model registry URI; this can help with inputs name command but does not fully satisfy the required constraints.
- D. Run the script only on compute instance terminals; this can help with inputs name command but does not fully satisfy the required constraints.

## Correct
A

## Explanation
Correct Answer: A

Why Correct: This answer is consistent with SingleSelect requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Consume data in a job | Define parameters for a job.

Why Others Are Wrong:
- B: 'Copy source data into Docker image at build time.' does not best satisfy the constraints in the stem for Consume data in a job | Define parameters for a job.
- C: 'Replace data input with model registry URI.' does not best satisfy the constraints in the stem for Consume data in a job | Define parameters for a job.
- D: 'Run the script only on compute instance terminals.' does not best satisfy the constraints in the stem for Consume data in a job | Define parameters for a job.

Concept Anchor: For Consume data in a job | Define parameters for a job, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: A command job fails because the script ignores passed inputs and reads a local absolute path. What is the best correction?).

## Rationale Links
[]

---

# Question 258

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_03::Q11
- version_id: batch_20260222_03::Q11::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 3
- subsection_refs: 3.1.3|3.1.6
- subsection_titles: Configure an environment for a job run | Run a script as a job
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_answer_key.csv

## Stem
Your team must reproduce a training run six months later. Which environment practice is most reliable?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Use unpinned `latest` package versions; this can help with version azure environment but does not fully satisfy the required constraints.
- B. Version and pin the Azure ML environment in the job spec.
- C. Keep package notes in a wiki page only; this can help with version azure environment but does not fully satisfy the required constraints.
- D. Install dependencies interactively before each run; this can help with version azure environment but does not fully satisfy the required constraints.

## Correct
B

## Explanation
Correct Answer: B

Why Correct: This answer is consistent with SingleSelect requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Configure an environment for a job run | Run a script as a job.

Why Others Are Wrong:
- A: 'Use unpinned `latest` package versions.' does not best satisfy the constraints in the stem for Configure an environment for a job run | Run a script as a job.
- C: 'Keep package notes in a wiki page only.' does not best satisfy the constraints in the stem for Configure an environment for a job run | Run a script as a job.
- D: 'Install dependencies interactively before each run.' does not best satisfy the constraints in the stem for Configure an environment for a job run | Run a script as a job.

Concept Anchor: For Configure an environment for a job run | Run a script as a job, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: Your team must reproduce a training run six months later. Which environment practice is most reliable?).

## Rationale Links
[]

---

# Question 259

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_03::Q11
- version_id: batch_20260222_03::Q11::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 3
- subsection_refs: 3.1.3|3.1.6
- subsection_titles: Configure an environment for a job run | Run a script as a job
- change_reason: session25_gap_5_7_nonhard
- created_utc: 2026-03-05 08:57:47
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_answer_key.csv

## Stem
Your team must reproduce a training run six months later. Which environment practice is most reliable? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Use unpinned `latest` package versions; this can help with version azure environment but does not fully satisfy the required constraints.
- B. Version and pin the Azure ML environment in the job spec.
- C. Keep package notes in a wiki page only; this can help with version azure environment but does not fully satisfy the required constraints.
- D. Install dependencies interactively before each run; this can help with version azure environment but does not fully satisfy the required constraints.

## Correct
B

## Explanation
Correct Answer: B

Why Correct: This answer is consistent with SingleSelect requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Configure an environment for a job run | Run a script as a job.

Why Others Are Wrong:
- A: 'Use unpinned `latest` package versions.' does not best satisfy the constraints in the stem for Configure an environment for a job run | Run a script as a job.
- C: 'Keep package notes in a wiki page only.' does not best satisfy the constraints in the stem for Configure an environment for a job run | Run a script as a job.
- D: 'Install dependencies interactively before each run.' does not best satisfy the constraints in the stem for Configure an environment for a job run | Run a script as a job.

Concept Anchor: For Configure an environment for a job run | Run a script as a job, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: Your team must reproduce a training run six months later. Which environment practice is most reliable?).

## Rationale Links
[]

---

# Question 260

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_03::Q12
- version_id: batch_20260222_03::Q12::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 3
- subsection_refs: 3.2.2|3.2.3
- subsection_titles: Create a pipeline | Pass data between steps in a pipeline
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_answer_key.csv

## Stem
A pipeline uses implicit folder conventions between components and breaks after a refactor. Which redesign is best?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Write all intermediate files to notebook temp paths; this can help with explicit component output but does not fully satisfy the required constraints.
- B. Depend on shared current working directory; this can help with explicit component output but does not fully satisfy the required constraints.
- C. Use explicit component output-input bindings in the pipeline graph.
- D. Disable component isolation; this can help with explicit component output but does not fully satisfy the required constraints.

## Correct
C

## Explanation
Correct Answer: C

Why Correct: This answer is consistent with SingleSelect requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Create a pipeline | Pass data between steps in a pipeline.

Why Others Are Wrong:
- A: 'Write all intermediate files to notebook temp paths.' does not best satisfy the constraints in the stem for Create a pipeline | Pass data between steps in a pipeline.
- B: 'Depend on shared current working directory.' does not best satisfy the constraints in the stem for Create a pipeline | Pass data between steps in a pipeline.
- D: 'Disable component isolation.' does not best satisfy the constraints in the stem for Create a pipeline | Pass data between steps in a pipeline.

Concept Anchor: For Create a pipeline | Pass data between steps in a pipeline, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: A pipeline uses implicit folder conventions between components and breaks after a refactor. Which redesign is best?).

## Rationale Links
[]

---

# Question 261

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_03::Q12
- version_id: batch_20260222_03::Q12::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 3
- subsection_refs: 3.2.2|3.2.3
- subsection_titles: Create a pipeline | Pass data between steps in a pipeline
- change_reason: session25_gap_5_7_nonhard
- created_utc: 2026-03-05 08:57:47
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_answer_key.csv

## Stem
A pipeline uses implicit folder conventions between components and breaks after a refactor. Which redesign is best? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Write all intermediate files to notebook temp paths; this can help with explicit component output but does not fully satisfy the required constraints.
- B. Depend on shared current working directory; this can help with explicit component output but does not fully satisfy the required constraints.
- C. Use explicit component output-input bindings in the pipeline graph.
- D. Disable component isolation; this can help with explicit component output but does not fully satisfy the required constraints.

## Correct
C

## Explanation
Correct Answer: C

Why Correct: This answer is consistent with SingleSelect requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Create a pipeline | Pass data between steps in a pipeline.

Why Others Are Wrong:
- A: 'Write all intermediate files to notebook temp paths.' does not best satisfy the constraints in the stem for Create a pipeline | Pass data between steps in a pipeline.
- B: 'Depend on shared current working directory.' does not best satisfy the constraints in the stem for Create a pipeline | Pass data between steps in a pipeline.
- D: 'Disable component isolation.' does not best satisfy the constraints in the stem for Create a pipeline | Pass data between steps in a pipeline.

Concept Anchor: For Create a pipeline | Pass data between steps in a pipeline, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: A pipeline uses implicit folder conventions between components and breaks after a refactor. Which redesign is best?).

## Rationale Links
[]

---

# Question 262

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_03::Q13
- version_id: batch_20260222_03::Q13::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 3
- subsection_refs: 3.3.1
- subsection_titles: Define the signature in the MLmodel file
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_answer_key.csv

## Stem
An MLflow model is promoted to endpoint, but callers send a column with wrong type and get runtime errors. Which model artifact helps detect this earlier?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. MLmodel flavor metadata for runtime packaging only.
- B. Model registry tags for ownership and approval only.
- C. Model artifact path references for storage location only.
- D. Model signature with expected input column names and types.

## Correct
D

## Explanation
Correct Answer: D

Why Correct: This answer is consistent with SingleSelect requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Define the signature in the MLmodel file.

Why Others Are Wrong:
- A: 'Endpoint traffic split config.' does not best satisfy the constraints in the stem for Define the signature in the MLmodel file.
- B: 'Workspace location metadata.' does not best satisfy the constraints in the stem for Define the signature in the MLmodel file.
- C: 'Datastore mount path.' does not best satisfy the constraints in the stem for Define the signature in the MLmodel file.

Concept Anchor: For Define the signature in the MLmodel file, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: An MLflow model is promoted to endpoint, but callers send a column with wrong type and get runtime errors. Which model artifact helps detect this earlier?).

## Rationale Links
[]

---

# Question 263

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_03::Q14
- version_id: batch_20260222_03::Q14::v1
- version_number: 1
- question_type: HotspotCodeCompletion
- section_number: 3
- subsection_refs: 3.1.5
- subsection_titles: Define parameters for a job
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_answer_key.csv

## Stem
```yaml
command: >-
  python train.py --batch_size ___1___ --learning_rate ___2___
inputs:
  batch_size: 64
  learning_rate: 0.001
```

## Selection Instruction
Select the correct option for each placeholder.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### ___1___
- A. ${{inputs.batch_size}}
- B. ${{outputs.batch_size}}
- C. ${{inputs.batch}}
### ___2___
- A. ${{inputs.compute_cluster}}
- B. ${{inputs.learning_rate}}
- C. ${{outputs.learning_rate}}

## Correct
___1___=A;___2___=B

## Explanation
Correct Answer: ___1___=A;___2___=B

Why Correct: This answer is consistent with HotspotCodeCompletion requirements ('Select the correct option for each placeholder.') and aligns with the Azure AI/ML concept in Define parameters for a job.

Why Others Are Wrong: Alternative mappings/orders/placeholders conflict with the keyed structure for this hotspotcodecompletion item.

Concept Anchor: For Define parameters for a job, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: ```yaml command: >- python train.py --batch_size ___1___ --learning_rate ___2___ inputs: batch_size: 64 learning_rate: 0.001 ```).

## Rationale Links
[]

---

# Question 264

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_03::Q15
- version_id: batch_20260222_03::Q15::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 4
- subsection_refs: 4.1.1
- subsection_titles: Select and deploy a language model from the model catalog
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_answer_key.csv

## Stem
You need managed deployment for a generative model with enterprise-ready API access and reduced ops burden. Which choice is best?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Global Standard model-catalog deployment with managed scaling.
- B. Manual VM deployment with custom app-managed scaling.
- C. Static blob hosting with app-layer request handling.
- D. Batch endpoint deployment for interactive chat traffic.

## Correct
A

## Explanation
Correct Answer: A

Why Correct: This answer is consistent with SingleSelect requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Select and deploy a language model from the model catalog.

Why Others Are Wrong:
- B: 'Manual VM hosting with custom Flask app only.' does not best satisfy the constraints in the stem for Select and deploy a language model from the model catalog.
- C: 'Blob storage static hosting.' does not best satisfy the constraints in the stem for Select and deploy a language model from the model catalog.
- D: 'Batch endpoint for chat requests.' does not best satisfy the constraints in the stem for Select and deploy a language model from the model catalog.

Concept Anchor: For Select and deploy a language model from the model catalog, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: You need managed deployment for a generative model with enterprise-ready API access and reduced ops burden. Which choice is best?).

## Rationale Links
[]

---

# Question 265

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_03::Q16
- version_id: batch_20260222_03::Q16::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 4
- subsection_refs: 4.1.2
- subsection_titles: Compare language models using benchmarks
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_answer_key.csv

## Stem
You must shortlist models for multilingual customer support. Which evidence should be prioritized first?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Number of training GPUs reported; this partially addresses relevant benchmark leaderboard but misses one required constraint.
- B. Relevant benchmark/leaderboard performance for multilingual tasks.
- C. Newest release timestamp only; this partially addresses relevant benchmark leaderboard but misses one required constraint.
- D. Highest context window only; this partially addresses relevant benchmark leaderboard but misses one required constraint.

## Correct
B

## Explanation
Correct Answer: B

Why Correct: This answer is consistent with SingleSelect requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Compare language models using benchmarks.

Why Others Are Wrong:
- A: 'Number of training GPUs reported.' does not best satisfy the constraints in the stem for Compare language models using benchmarks.
- C: 'Newest release timestamp only.' does not best satisfy the constraints in the stem for Compare language models using benchmarks.
- D: 'Highest context window only.' does not best satisfy the constraints in the stem for Compare language models using benchmarks.

Concept Anchor: For Compare language models using benchmarks, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: You must shortlist models for multilingual customer support. Which evidence should be prioritized first?).

## Rationale Links
[]

---

# Question 266

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_03::Q17
- version_id: batch_20260222_03::Q17::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 4
- subsection_refs: 4.2.2|4.2.5
- subsection_titles: Define and track prompt variants | Use tracing to evaluate your flow
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_answer_key.csv

## Stem
You want to compare two system prompts for grounded answers while keeping the experiment fair. What should you do?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Evaluate only with one anecdotal example.
- B. Change model deployment and prompt together.
- C. Keep model and parameters fixed, vary prompt, and compare traces.
- D. Turn off tracing to reduce latency.

## Correct
C

## Explanation
Correct Answer: C

Why Correct: This answer is consistent with SingleSelect requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Define and track prompt variants | Use tracing to evaluate your flow.

Why Others Are Wrong:
- A: 'Evaluate only with one anecdotal example.' does not best satisfy the constraints in the stem for Define and track prompt variants | Use tracing to evaluate your flow.
- B: 'Change model deployment and prompt together.' does not best satisfy the constraints in the stem for Define and track prompt variants | Use tracing to evaluate your flow.
- D: 'Turn off tracing to reduce latency.' does not best satisfy the constraints in the stem for Define and track prompt variants | Use tracing to evaluate your flow.

Concept Anchor: For Define and track prompt variants | Use tracing to evaluate your flow, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: You want to compare two system prompts for grounded answers while keeping the experiment fair. What should you do?).

## Rationale Links
[]

---

# Question 267

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_03::Q18
- version_id: batch_20260222_03::Q18::v1
- version_number: 1
- question_type: MultiSelect
- section_number: 4
- subsection_refs: 4.3.1
- subsection_titles: Prepare data for RAG, including cleaning, chunking, and embedding
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_answer_key.csv

## Stem
For a RAG pipeline, which steps should be completed before retrieval evaluation?

## Selection Instruction
Select two answers.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Normalize source text and remove irrelevant boilerplate.
- B. Chunk content and preserve metadata per chunk.
- C. Disable embeddings and use lexical search only; this can help with normalize source text but does not fully satisfy the required constraints.
- D. Skip document-level identifiers; this can help with normalize source text but does not fully satisfy the required constraints.

## Correct
A;B

## Explanation
Correct Answer: A;B

Why Correct: This answer is consistent with MultiSelect requirements ('Select two answers.') and aligns with the Azure AI/ML concept in Prepare data for RAG, including cleaning, chunking, and embedding.

Why Others Are Wrong:
- C: 'Disable embeddings and use lexical search only.' does not best satisfy the constraints in the stem for Prepare data for RAG, including cleaning, chunking, and embedding.
- D: 'Skip document-level identifiers.' does not best satisfy the constraints in the stem for Prepare data for RAG, including cleaning, chunking, and embedding.

Concept Anchor: For Prepare data for RAG, including cleaning, chunking, and embedding, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: For a RAG pipeline, which steps should be completed before retrieval evaluation?).

## Rationale Links
[]

---

# Question 268

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_03::Q18
- version_id: batch_20260222_03::Q18::v2
- version_number: 2
- question_type: MultiSelect
- section_number: 4
- subsection_refs: 4.3.1
- subsection_titles: Prepare data for RAG, including cleaning, chunking, and embedding
- change_reason: session25_gap_5_7_nonhard
- created_utc: 2026-03-05 08:57:47
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_answer_key.csv

## Stem
For a RAG pipeline, which steps should be completed before retrieval evaluation? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Select all options that are jointly necessary under the constraints and exclude actions that weaken governance controls.

## Selection Instruction
Select two answers.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Normalize source text and remove irrelevant boilerplate.
- B. Chunk content and preserve metadata per chunk.
- C. Disable embeddings and use lexical search only; this can help with normalize source text but does not fully satisfy the required constraints.
- D. Skip document-level identifiers; this can help with normalize source text but does not fully satisfy the required constraints.

## Correct
A;B

## Explanation
Correct Answer: A;B

Why Correct: This answer is consistent with MultiSelect requirements ('Select two answers.') and aligns with the Azure AI/ML concept in Prepare data for RAG, including cleaning, chunking, and embedding.

Why Others Are Wrong:
- C: 'Disable embeddings and use lexical search only.' does not best satisfy the constraints in the stem for Prepare data for RAG, including cleaning, chunking, and embedding.
- D: 'Skip document-level identifiers.' does not best satisfy the constraints in the stem for Prepare data for RAG, including cleaning, chunking, and embedding.

Concept Anchor: For Prepare data for RAG, including cleaning, chunking, and embedding, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: For a RAG pipeline, which steps should be completed before retrieval evaluation?).

## Rationale Links
[]

---

# Question 269

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_03::Q19
- version_id: batch_20260222_03::Q19::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 4
- subsection_refs: 4.3.3
- subsection_titles: Configure an Azure AI Search-based index store
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_answer_key.csv

## Stem
Your solution needs vector search plus metadata filtering by `product_line`. Which index design is correct?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Use vector field only and perform filtering in prompts.
- B. Avoid schema definitions to keep ingestion fast.
- C. Store metadata exclusively in external files.
- D. Configure vector field and mark `product_line` as filterable.

## Correct
D

## Explanation
Correct Answer: D

Why Correct: This answer is consistent with SingleSelect requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Configure an Azure AI Search-based index store.

Why Others Are Wrong:
- A: 'Use vector field only and perform filtering in prompts.' does not best satisfy the constraints in the stem for Configure an Azure AI Search-based index store.
- B: 'Avoid schema definitions to keep ingestion fast.' does not best satisfy the constraints in the stem for Configure an Azure AI Search-based index store.
- C: 'Store metadata exclusively in external files.' does not best satisfy the constraints in the stem for Configure an Azure AI Search-based index store.

Concept Anchor: For Configure an Azure AI Search-based index store, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: Your solution needs vector search plus metadata filtering by `product_line`. Which index design is correct?).

## Rationale Links
[]

---

# Question 270

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_03::Q2
- version_id: batch_20260222_03::Q2::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 1
- subsection_refs: 1.1.2
- subsection_titles: Determine the compute specifications for machine learning workloads
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_answer_key.csv

## Stem
A team needs low-latency notebook startup for exploration and separate elastic compute for heavy nightly training. Which setup best satisfies both goals?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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

Concept Anchor: For Determine the compute specifications for machine learning workloads, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: A team needs low-latency notebook startup for exploration and separate elastic compute for heavy nightly training. Which setup best satisfies both goals?).

## Rationale Links
[]

---

# Question 271

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_03::Q20
- version_id: batch_20260222_03::Q20::v1
- version_number: 1
- question_type: HotspotCodeCompletion
- section_number: 4
- subsection_refs: 4.4.3
- subsection_titles: Run a fine-tuning job
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_answer_key.csv

## Stem
```python
config = {
  "epochs": ___1___,
  "learning_rate": ___2___,
  "train_data": "azureml:dialog_train:5",
  "validation_data": "azureml:dialog_val:5"
}

# Observation:
# validation loss starts increasing while training loss keeps decreasing
```

## Selection Instruction
Select the correct option for each placeholder.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### ___1___
- A. Reduce epochs to limit overfitting drift
- B. Increase epochs to force memorization
### ___2___
- A. Increase learning rate aggressively
- B. Keep conservative validated learning rate

## Correct
___1___=A;___2___=B

## Explanation
Correct Answer: ___1___=A;___2___=B

Why Correct: This answer is consistent with HotspotCodeCompletion requirements ('Select the correct option for each placeholder.') and aligns with the Azure AI/ML concept in Run a fine-tuning job.

Why Others Are Wrong: Alternative mappings/orders/placeholders conflict with the keyed structure for this hotspotcodecompletion item.

Concept Anchor: For Run a fine-tuning job, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: ```python config = { "epochs": ___1___, "learning_rate": ___2___, "train_data": "azureml:dialog_train:5", "validation_data": "azureml:dialog_val:5" } # Observation: # validation lo).

## Rationale Links
[]

---

# Question 272

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_03::Q20
- version_id: batch_20260222_03::Q20::v2
- version_number: 2
- question_type: HotspotCodeCompletion
- section_number: 4
- subsection_refs: 4.4.3
- subsection_titles: Run a fine-tuning job
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:03:51
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_answer_key.csv

## Stem
You are fine-tuning a model where validation loss rises while training loss keeps falling, and release governance requires controlling overfitting before promotion. Complete the placeholders to choose a conservative stabilization strategy.

```python
config = {
  "epochs": ___1___,
  "learning_rate": ___2___,
  "train_data": "azureml:dialog_train:5",
  "validation_data": "azureml:dialog_val:5"
}
# Observation:
# validation loss starts increasing while training loss keeps decreasing
```

## Selection Instruction
Select the correct option for each placeholder.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### ___1___
- A. Reduce epochs to limit overfitting drift
- B. Increase epochs to force memorization
### ___2___
- A. Increase learning rate aggressively
- B. Keep conservative validated learning rate

## Correct
___1___=A;___2___=B

## Explanation
Correct Answer: ___1___=A;___2___=B

Why Correct: This answer is consistent with HotspotCodeCompletion requirements ('Select the correct option for each placeholder.') and aligns with the Azure AI/ML concept in Run a fine-tuning job.

Why Others Are Wrong: Alternative mappings/orders/placeholders conflict with the keyed structure for this hotspotcodecompletion item.

Concept Anchor: For Run a fine-tuning job, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: ```python config = { "epochs": ___1___, "learning_rate": ___2___, "train_data": "azureml:dialog_train:5", "validation_data": "azureml:dialog_val:5" } # Observation: # validation lo).

## Rationale Links
[]

---

# Question 273

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_03::Q20
- version_id: batch_20260222_03::Q20::v3
- version_number: 3
- question_type: HotspotCodeCompletion
- section_number: 4
- subsection_refs: 4.4.3
- subsection_titles: Run a fine-tuning job
- change_reason: iter3_round2_td_retirement_hotspot
- created_utc: 2026-03-07 11:11:04
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_answer_key.csv

## Stem
You are fine-tuning a model where validation loss rises while training loss keeps falling, and release governance requires controlling overfitting before promotion. Complete the placeholders to choose a conservative stabilization strategy.

```python
config = {
  "epochs": ___1___,
  "learning_rate": ___2___,
  "train_data": "azureml:dialog_train:5",
  "validation_data": "azureml:dialog_val:5"
}
# Observation:
# validation loss starts increasing while training loss keeps decreasing
```

## Selection Instruction
Select the correct option for each placeholder.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### ___1___
- A. Reduce epochs to limit overfitting drift
- B. Increase epochs to force memorization
### ___2___
- A. Increase learning rate aggressively
- B. Keep conservative validated learning rate

## Correct
___1___=A;___2___=B

## Explanation
Correct Answer: ___1___=A;___2___=B

Why Correct: This answer is consistent with HotspotCodeCompletion requirements ('Select the correct option for each placeholder.') and aligns with the Azure AI/ML concept in Run a fine-tuning job.

Why Others Are Wrong: Alternative mappings/orders/placeholders conflict with the keyed structure for this hotspotcodecompletion item.

Concept Anchor: For Run a fine-tuning job, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: ```python config = { "epochs": ___1___, "learning_rate": ___2___, "train_data": "azureml:dialog_train:5", "validation_data": "azureml:dialog_val:5" } # Observation: # validation lo).

## Rationale Links
[]

---

# Question 274

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_03::Q3
- version_id: batch_20260222_03::Q3::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 1
- subsection_refs: 1.2.2
- subsection_titles: Create and manage datastores
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_answer_key.csv

## Stem
Your organization requires centralized secret rotation with minimal YAML changes across projects. Jobs must read from ADLS Gen2 securely. Which datastore authentication model is best?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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

# Question 275

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_03::Q4
- version_id: batch_20260222_03::Q4::v1
- version_number: 1
- question_type: YesNo
- section_number: 1
- subsection_refs: 1.2.4
- subsection_titles: Set up Git integration for source control
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_answer_key.csv

## Stem
You have the following goal:
Track exactly which code revision produced each registered model.

Proposed solution:
Store the repository commit hash with run metadata and require pull-request merges for training code.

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
Correct Answer: Yes

Why Correct: This answer is consistent with YesNo requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Set up Git integration for source control.

Why Others Are Wrong:
- No: 'No' does not best satisfy the constraints in the stem for Set up Git integration for source control.

Concept Anchor: For Set up Git integration for source control, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: You have the following goal: Track exactly which code revision produced each registered model. Proposed solution: Store the repository commit hash with run metadata and require pul).

## Rationale Links
[]

---

# Question 276

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_03::Q4
- version_id: batch_20260222_03::Q4::v2
- version_number: 2
- question_type: YesNo
- section_number: 1
- subsection_refs: 1.2.4
- subsection_titles: Set up Git integration for source control
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:25:13
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_answer_key.csv

## Stem
You have the following goal:
Track exactly which code revision produced each registered model so investigations, rollback decisions, and compliance reviews can reconstruct training context without ambiguity.

Proposed solution:
Store the repository commit hash with run metadata and require pull-request merges for training code before release branches trigger production training.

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
Correct Answer: Yes | Why Correct: Recording commit hash metadata and requiring reviewed merges creates reproducible, auditable run-to-code lineage for registered models. | Why Others Are Wrong: A No answer misses that both traceability and governance controls are explicitly included. | Concept Anchor: Git-based lineage in AML operations.

## Rationale Links
[]

---

# Question 277

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_03::Q5
- version_id: batch_20260222_03::Q5::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.1.1|2.1.4
- subsection_titles: Use automated machine learning for tabular data | Select and understand training options, including preprocessing and algorithms
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_answer_key.csv

## Stem
You are configuring AutoML for binary churn prediction with highly imbalanced classes. Which setup is most appropriate?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Forecasting task with horizon 7.
- B. Classification task with suitable primary metric for imbalance (for example AUC or F1).
- C. Regression task with RMSE as primary metric.
- D. NLP task using prompt flow.

## Correct
B

## Explanation
Correct Answer: B

Why Correct: This answer is consistent with SingleSelect requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Use automated machine learning for tabular data | Select and understand training options, including preprocessing and algorithms.

Why Others Are Wrong:
- A: 'Forecasting task with horizon 7.' does not best satisfy the constraints in the stem for Use automated machine learning for tabular data | Select and understand training options, including preprocessing and algorithms.
- C: 'Regression task with RMSE as primary metric.' does not best satisfy the constraints in the stem for Use automated machine learning for tabular data | Select and understand training options, including preprocessing and algorithms.
- D: 'NLP task using prompt flow.' does not best satisfy the constraints in the stem for Use automated machine learning for tabular data | Select and understand training options, including preprocessing and algorithms.

Concept Anchor: For Use automated machine learning for tabular data | Select and understand training options, including preprocessing and algorithms, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: You are configuring AutoML for binary churn prediction with highly imbalanced classes. Which setup is most appropriate?).

## Rationale Links
[]

---

# Question 278

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_03::Q6
- version_id: batch_20260222_03::Q6::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.1.5
- subsection_titles: Evaluate an automated machine learning run, including responsible AI guidelines
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_answer_key.csv

## Stem
A candidate model improves average precision but increases false positives in one customer segment. What is the best next action?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Disable model explanations to reduce complexity; this can help with perform subgroup analysis but does not fully satisfy the required constraints.
- B. Approve deployment because average precision improved; this can help with perform subgroup analysis but does not fully satisfy the required constraints.
- C. Perform subgroup analysis and fairness review before promotion.
- D. Retrain only with more epochs and no diagnostics; this can help with perform subgroup analysis but does not fully satisfy the required constraints.

## Correct
C

## Explanation
Correct Answer: C

Why Correct: This answer is consistent with SingleSelect requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Evaluate an automated machine learning run, including responsible AI guidelines.

Why Others Are Wrong:
- A: 'Disable model explanations to reduce complexity.' does not best satisfy the constraints in the stem for Evaluate an automated machine learning run, including responsible AI guidelines.
- B: 'Approve deployment because average precision improved.' does not best satisfy the constraints in the stem for Evaluate an automated machine learning run, including responsible AI guidelines.
- D: 'Retrain only with more epochs and no diagnostics.' does not best satisfy the constraints in the stem for Evaluate an automated machine learning run, including responsible AI guidelines.

Concept Anchor: For Evaluate an automated machine learning run, including responsible AI guidelines, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: A candidate model improves average precision but increases false positives in one customer segment. What is the best next action?).

## Rationale Links
[]

---

# Question 279

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_03::Q6
- version_id: batch_20260222_03::Q6::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.1.5
- subsection_titles: Evaluate an automated machine learning run, including responsible AI guidelines
- change_reason: session25_gap_5_7_nonhard
- created_utc: 2026-03-05 08:57:47
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_answer_key.csv

## Stem
A candidate model improves average precision but increases false positives in one customer segment. What is the best next action? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Disable model explanations to reduce complexity; this can help with perform subgroup analysis but does not fully satisfy the required constraints.
- B. Approve deployment because average precision improved; this can help with perform subgroup analysis but does not fully satisfy the required constraints.
- C. Perform subgroup analysis and fairness review before promotion.
- D. Retrain only with more epochs and no diagnostics; this can help with perform subgroup analysis but does not fully satisfy the required constraints.

## Correct
C

## Explanation
Correct Answer: C

Why Correct: This answer is consistent with SingleSelect requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Evaluate an automated machine learning run, including responsible AI guidelines.

Why Others Are Wrong:
- A: 'Disable model explanations to reduce complexity.' does not best satisfy the constraints in the stem for Evaluate an automated machine learning run, including responsible AI guidelines.
- B: 'Approve deployment because average precision improved.' does not best satisfy the constraints in the stem for Evaluate an automated machine learning run, including responsible AI guidelines.
- D: 'Retrain only with more epochs and no diagnostics.' does not best satisfy the constraints in the stem for Evaluate an automated machine learning run, including responsible AI guidelines.

Concept Anchor: For Evaluate an automated machine learning run, including responsible AI guidelines, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: A candidate model improves average precision but increases false positives in one customer segment. What is the best next action?).

## Rationale Links
[]

---

# Question 280

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_03::Q7
- version_id: batch_20260222_03::Q7::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.2.5|2.3.3
- subsection_titles: Track model training by using MLflow | Define the primary metric
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_answer_key.csv

## Stem
A sweep job specifies `primary_metric="val_loss"`, but your script logs `validation_loss`. How should you fix optimization behavior?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Keep names unchanged because alias mapping resolves metric differences.
- B. Convert the sweep into a pipeline job to avoid objective key matching.
- C. Stop logging metrics and rank runs by final artifact quality.
- D. Rename logged metric or configured objective so the keys align.

## Correct
D

## Explanation
Correct Answer: D

Why Correct: This answer is consistent with SingleSelect requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Track model training by using MLflow | Define the primary metric.

Why Others Are Wrong:
- A: 'Change nothing because metric aliases are resolved automatically.' does not best satisfy the constraints in the stem for Track model training by using MLflow | Define the primary metric.
- B: 'Convert the sweep job to a pipeline job.' does not best satisfy the constraints in the stem for Track model training by using MLflow | Define the primary metric.
- C: 'Stop logging metrics to MLflow.' does not best satisfy the constraints in the stem for Track model training by using MLflow | Define the primary metric.

Concept Anchor: For Track model training by using MLflow | Define the primary metric, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: A sweep job specifies `primary_metric="val_loss"`, but your script logs `validation_loss`. How should you fix optimization behavior?).

## Rationale Links
[]

---

# Question 281

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_03::Q7
- version_id: batch_20260222_03::Q7::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.2.5|2.3.3
- subsection_titles: Track model training by using MLflow | Define the primary metric
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-05 00:12:56
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_answer_key.csv

## Stem
A sweep job sets `primary_metric="val_loss"`, while the script logs `validation_loss`. Trials run successfully, but ranking and selection do not follow actual loss trends. How should you fix optimization behavior?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Keep names unchanged because alias mapping resolves metric differences.
- B. Convert the sweep into a pipeline job to avoid objective key matching.
- C. Stop logging metrics and rank runs by final artifact quality.
- D. Rename logged metric or configured objective so the keys align.

## Correct
D

## Explanation
Correct Answer: D | Why Correct: Metric keys must align exactly between sweep configuration and logged values for correct trial ranking. | Why Others Are Wrong: Changing job type or suppressing metrics does not solve objective-key mismatch. | Concept Anchor: Sweep metric name alignment.

## Rationale Links
[]

---

# Question 282

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_03::Q7
- version_id: batch_20260222_03::Q7::v3
- version_number: 3
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.2.5|2.3.3
- subsection_titles: Track model training by using MLflow | Define the primary metric
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-05 00:17:26
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_answer_key.csv

## Stem
A sweep sets `primary_metric="val_loss"`, but the script logs `validation_loss`. Jobs complete, yet ranking does not track true loss behavior. What change fixes optimization selection?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Keep names unchanged because alias mapping resolves metric differences.
- B. Convert the sweep into a pipeline job to avoid objective key matching.
- C. Stop logging metrics and rank runs by final artifact quality.
- D. Rename logged metric or configured objective so the keys align.

## Correct
D

## Explanation
Correct Answer: D | Why Correct: Objective and logged metric names must align exactly for correct sweep optimization behavior. | Why Others Are Wrong: Job-type changes or suppressing metrics does not solve key mismatch. | Concept Anchor: Sweep objective consistency.

## Rationale Links
[]

---

# Question 283

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_03::Q8
- version_id: batch_20260222_03::Q8::v1
- version_number: 1
- question_type: DragDropReorder
- section_number: 2
- subsection_refs: 2.3.1|2.3.2|2.3.3|2.3.4
- subsection_titles: Select a sampling method | Define the search space | Define the primary metric | Define early termination options
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_answer_key.csv

## Stem
Arrange the sweep design steps in the best order.

## Selection Instruction
Drag and drop all options into the correct order.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Choose sampling strategy.
- B. Define search space bounds.
- C. Set primary metric and objective direction.
- D. Configure early termination policy.
- E. Submit run configuration.

## Correct
A>B>C>D>E

## Explanation
Correct Answer: A>B>C>D>E

Why Correct: This answer is consistent with DragDropReorder requirements ('Drag and drop all options into the correct order.') and aligns with the Azure AI/ML concept in Select a sampling method | Define the search space | Define the primary metric | Define early termination options.

Why Others Are Wrong: Alternative mappings/orders/placeholders conflict with the keyed structure for this dragdropreorder item.

Concept Anchor: For Select a sampling method | Define the search space | Define the primary metric | Define early termination options, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: Arrange the sweep design steps in the best order.).

## Rationale Links
[]

---

# Question 284

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_03::Q9
- version_id: batch_20260222_03::Q9::v1
- version_number: 1
- question_type: DragDropMatching
- section_number: 2
- subsection_refs: 2.2.4
- subsection_titles: Retrieve features from a feature store to train a model
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_answer_key.csv

## Stem
Match each feature-store concept with its description.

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
Correct Answer: A-1;B-2;C-3

Why Correct: This answer is consistent with DragDropMatching requirements ('Match each concept with its description.') and aligns with the Azure AI/ML concept in Retrieve features from a feature store to train a model.

Why Others Are Wrong: Alternative mappings/orders/placeholders conflict with the keyed structure for this dragdropmatching item.

Concept Anchor: For Retrieve features from a feature store to train a model, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: Match each feature-store concept with its description.).

## Rationale Links
[]

---

# Question 285

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_03::Q9
- version_id: batch_20260222_03::Q9::v2
- version_number: 2
- question_type: DragDropMatching
- section_number: 2
- subsection_refs: 2.2.4
- subsection_titles: Retrieve features from a feature store to train a model
- change_reason: iteration2_missing_options_payload_repair
- created_utc: 2026-03-04 21:40:45
- author: iteration2-missing-options-fix
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_answer_key.csv

## Stem
Match each feature-store concept with its description.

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
Correct Answer: A-1;B-2;C-3

Why Correct: This answer is consistent with DragDropMatching requirements ('Match each concept with its description.') and aligns with the Azure AI/ML concept in Retrieve features from a feature store to train a model.

Why Others Are Wrong: Alternative mappings/orders/placeholders conflict with the keyed structure for this dragdropmatching item.

Concept Anchor: For Retrieve features from a feature store to train a model, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: Match each feature-store concept with its description.).

## Rationale Links
[]

---

# Question 286

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_s1_01::Q1
- version_id: batch_20260222_s1_01::Q1::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 1
- subsection_refs: 1.1.1
- subsection_titles: Identify the structure and format for datasets
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_answer_key.csv

## Stem
You are preparing data for supervised training, but incoming files contain mixed date formats and optional columns that vary by source. Which approach best ensures repeatable ingestion for training jobs?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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

# Question 287

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_s1_01::Q10
- version_id: batch_20260222_s1_01::Q10::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 1
- subsection_refs: 1.1.2
- subsection_titles: Determine the compute specifications for machine learning workloads
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_answer_key.csv

## Stem
A team picks an undersized VM SKU and jobs keep failing due to out-of-memory errors. What is the best correction?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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

# Question 288

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_s1_01::Q11
- version_id: batch_20260222_s1_01::Q11::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 1
- subsection_refs: 1.2.2
- subsection_titles: Create and manage datastores
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_answer_key.csv

## Stem
You want to avoid embedding storage secrets in scripts while keeping scheduled jobs authorized. Which datastore method is preferred?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Use identity-based authentication with least-privilege RBAC.
- B. Store account keys directly in YAML for scheduled runs; this can help with identity based authentication but does not fully satisfy the required constraints.
- C. Embed SAS tokens in notebooks used by training scripts; this can help with identity based authentication but does not fully satisfy the required constraints.
- D. Enable anonymous blob access for lower operational friction; this can help with identity based authentication but does not fully satisfy the required constraints.

## Correct
A

## Explanation
Correct Answer: A

Why Correct: This answer is consistent with SingleSelect requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Create and manage datastores.

Why Others Are Wrong:
- B: 'Put account keys in plain text YAML.' does not best satisfy the constraints in the stem for Create and manage datastores.
- C: 'Embed SAS tokens in notebook cells.' does not best satisfy the constraints in the stem for Create and manage datastores.
- D: 'Use anonymous blob access for convenience.' does not best satisfy the constraints in the stem for Create and manage datastores.

Concept Anchor: For Create and manage datastores, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: You want to avoid embedding storage secrets in scripts while keeping scheduled jobs authorized. Which datastore method is preferred?).

## Rationale Links
[]

---

# Question 289

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_s1_01::Q11
- version_id: batch_20260222_s1_01::Q11::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 1
- subsection_refs: 1.2.2
- subsection_titles: Create and manage datastores
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-05 00:17:26
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_answer_key.csv

## Stem
You need scheduled jobs to access storage without embedding secrets in code or YAML. Which datastore authentication pattern is preferred?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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

# Question 290

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_s1_01::Q11
- version_id: batch_20260222_s1_01::Q11::v3
- version_number: 3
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
You need scheduled jobs to access storage without embedding secrets in code or YAML. Which datastore authentication pattern is preferred? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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

# Question 291

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_s1_01::Q12
- version_id: batch_20260222_s1_01::Q12::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 1
- subsection_refs: 1.2.2
- subsection_titles: Create and manage datastores
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_answer_key.csv

## Stem
A security review mandates centralized key rotation with minimal pipeline changes. Which approach best satisfies this requirement?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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

# Question 292

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_s1_01::Q12
- version_id: batch_20260222_s1_01::Q12::v2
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
A security review mandates centralized key rotation with minimal pipeline changes. Which approach best satisfies this requirement? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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

# Question 293

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_s1_01::Q13
- version_id: batch_20260222_s1_01::Q13::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 1
- subsection_refs: 1.2.2
- subsection_titles: Create and manage datastores
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_answer_key.csv

## Stem
Which action most directly improves least-privilege access for training jobs reading data?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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

# Question 294

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_s1_01::Q14
- version_id: batch_20260222_s1_01::Q14::v1
- version_number: 1
- question_type: HotspotCodeCompletion
- section_number: 1
- subsection_refs: 1.2.2
- subsection_titles: Create and manage datastores
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_answer_key.csv

## Stem
```yaml
inputs:
  raw_data:
    type: uri_folder
    path: azureml://datastores/workspaceblobstore/paths/churn/
command: >-
  python prep.py --input_path ___1___
```

## Selection Instruction
Select the correct option for each placeholder.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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

# Question 295

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_s1_01::Q15
- version_id: batch_20260222_s1_01::Q15::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 1
- subsection_refs: 1.2.2
- subsection_titles: Create and manage datastores
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_answer_key.csv

## Stem
A dataset path changed and jobs now fail with "path not found" errors. What should you verify first?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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

# Question 296

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_s1_01::Q15
- version_id: batch_20260222_s1_01::Q15::v2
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
A dataset path changed and jobs now fail with "path not found" errors. What should you verify first? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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

# Question 297

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_s1_01::Q16
- version_id: batch_20260222_s1_01::Q16::v1
- version_number: 1
- question_type: YesNo
- section_number: 1
- subsection_refs: 1.2.4
- subsection_titles: Set up Git integration for source control
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_answer_key.csv

## Stem
You have the following goal:
Reproduce any model artifact with exact training code context.

Proposed solution:
Require code in Git, run training from committed branches, and record commit SHA with each run.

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
Correct Answer: Yes

Why Correct: This answer is consistent with YesNo requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Set up Git integration for source control.

Why Others Are Wrong:
- No: 'No' does not best satisfy the constraints in the stem for Set up Git integration for source control.

Concept Anchor: For Set up Git integration for source control, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: You have the following goal: Reproduce any model artifact with exact training code context. Proposed solution: Require code in Git, run training from committed branches, and record).

## Rationale Links
[]

---

# Question 298

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_s1_01::Q16
- version_id: batch_20260222_s1_01::Q16::v2
- version_number: 2
- question_type: YesNo
- section_number: 1
- subsection_refs: 1.2.4
- subsection_titles: Set up Git integration for source control
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:25:13
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_answer_key.csv

## Stem
You have the following goal:
Reproduce any model artifact with exact training code context while preserving team-level governance controls for code review and release approvals.

Proposed solution:
Require code in Git, run training from committed branches, and record commit SHA with each run and model-registration event.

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
Correct Answer: Yes | Why Correct: Git-governed training with recorded commit SHA provides deterministic code context for artifact reproduction and release governance. | Why Others Are Wrong: A No answer ignores that the solution directly addresses both reproducibility and control requirements. | Concept Anchor: Code-context traceability for model artifacts.

## Rationale Links
[]

---

# Question 299

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_s1_01::Q16
- version_id: batch_20260222_s1_01::Q16::v3
- version_number: 3
- question_type: YesNo
- section_number: 1
- subsection_refs: 1.2.4
- subsection_titles: Set up Git integration for source control
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-05 00:12:56
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_answer_key.csv

## Stem
You have the following goal:
Reproduce any registered artifact with exact source-code lineage while enforcing team governance for review and controlled release workflows.

Proposed solution:
Run training only from committed Git branches, store commit SHA with run metadata, and link registration events to those run records.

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
Correct Answer: Yes | Why Correct: Training from committed branches with stored commit SHA and linked registration metadata enables artifact-level reproducibility and controlled release lineage. | Why Others Are Wrong: A No response overlooks that both reproducibility and governance criteria are explicitly met. | Concept Anchor: Git lineage in model lifecycle control.

## Rationale Links
[]

---

# Question 300

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_s1_01::Q17
- version_id: batch_20260222_s1_01::Q17::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 1
- subsection_refs: 1.2.4
- subsection_titles: Set up Git integration for source control
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_answer_key.csv

## Stem
A team edits notebooks directly on shared compute without commits, then cannot explain model drift. Which policy best fixes this?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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

# Question 301

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_s1_01::Q17
- version_id: batch_20260222_s1_01::Q17::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 1
- subsection_refs: 1.2.4
- subsection_titles: Set up Git integration for source control
- change_reason: session25_gap_5_7_nonhard
- created_utc: 2026-03-05 08:57:47
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_answer_key.csv

## Stem
A team edits notebooks directly on shared compute without commits, then cannot explain model drift. Which policy best fixes this? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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

# Question 302

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_s1_01::Q18
- version_id: batch_20260222_s1_01::Q18::v1
- version_number: 1
- question_type: MultiSelect
- section_number: 1
- subsection_refs: 1.2.4
- subsection_titles: Set up Git integration for source control
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_answer_key.csv

## Stem
Which actions improve source-control traceability for ML jobs?

## Selection Instruction
Select all that apply.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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

# Question 303

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_s1_01::Q19
- version_id: batch_20260222_s1_01::Q19::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 1
- subsection_refs: 1.2.4
- subsection_titles: Set up Git integration for source control
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_answer_key.csv

## Stem
A release manager wants to identify exactly which code version produced a registered model. Which metadata field is most useful?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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

# Question 304

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_s1_01::Q2
- version_id: batch_20260222_s1_01::Q2::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 1
- subsection_refs: 1.1.1
- subsection_titles: Identify the structure and format for datasets
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_answer_key.csv

## Stem
A team stores target labels in different column names (`y`, `label`, `target`) across monthly files. What is the best data preparation decision before training?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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

# Question 305

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_s1_01::Q20
- version_id: batch_20260222_s1_01::Q20::v1
- version_number: 1
- question_type: HotspotCodeCompletion
- section_number: 1
- subsection_refs: 1.2.4
- subsection_titles: Set up Git integration for source control
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_answer_key.csv

## Stem
```text
Release checklist
```

## Selection Instruction
Select the correct option for the placeholder.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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

# Question 306

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_s1_01::Q20
- version_id: batch_20260222_s1_01::Q20::v2
- version_number: 2
- question_type: HotspotCodeCompletion
- section_number: 1
- subsection_refs: 1.2.4
- subsection_titles: Set up Git integration for source control
- change_reason: session25_gap_5_7_nonhard
- created_utc: 2026-03-05 08:57:47
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_answer_key.csv

## Stem
```text Release checklist ```. Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Pick the completion that enforces required behavior for robust pipeline and endpoint execution.

## Selection Instruction
Select the correct option for the placeholder.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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

# Question 307

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_s1_01::Q20
- version_id: batch_20260222_s1_01::Q20::v3
- version_number: 3
- question_type: HotspotCodeCompletion
- section_number: 1
- subsection_refs: 1.2.4
- subsection_titles: Set up Git integration for source control
- change_reason: iter3_round2_td_retirement_hotspot
- created_utc: 2026-03-07 11:11:04
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_answer_key.csv

## Stem
```text Release checklist ```. Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Pick the completion that enforces required behavior for robust pipeline and endpoint execution.

## Selection Instruction
Select the correct option for the placeholder.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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

# Question 308

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_s1_01::Q3
- version_id: batch_20260222_s1_01::Q3::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 1
- subsection_refs: 1.1.1
- subsection_titles: Identify the structure and format for datasets
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_answer_key.csv

## Stem
You need to join transaction data and customer features where one table has nested JSON attributes. Which step is most appropriate before model training?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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

# Question 309

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_s1_01::Q4
- version_id: batch_20260222_s1_01::Q4::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 1
- subsection_refs: 1.1.1
- subsection_titles: Identify the structure and format for datasets
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_answer_key.csv

## Stem
You have a reproducibility requirement: the same training query should yield the same logical dataset definition over time. Which approach best supports this?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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

# Question 310

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_s1_01::Q5
- version_id: batch_20260222_s1_01::Q5::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 1
- subsection_refs: 1.1.1
- subsection_titles: Identify the structure and format for datasets
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_answer_key.csv

## Stem
Which dataset-design choice most directly reduces training failures caused by unexpected type drift?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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

# Question 311

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_s1_01::Q6
- version_id: batch_20260222_s1_01::Q6::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 1
- subsection_refs: 1.1.2
- subsection_titles: Determine the compute specifications for machine learning workloads
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_answer_key.csv

## Stem
Your jobs run once per night, require GPU acceleration, and should minimize idle cost. Analysts also need daytime notebook sessions. Which setup is best?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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

Concept Anchor: For Determine the compute specifications for machine learning workloads, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: Your jobs run once per night, require GPU acceleration, and should minimize idle cost. Analysts also need daytime notebook sessions. Which setup is best?).

## Rationale Links
[]

---

# Question 312

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_s1_01::Q7
- version_id: batch_20260222_s1_01::Q7::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 1
- subsection_refs: 1.1.2
- subsection_titles: Determine the compute specifications for machine learning workloads
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_answer_key.csv

## Stem
A model team needs isolated environments for interactive debugging and production training execution. Which design aligns best?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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

# Question 313

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_s1_01::Q8
- version_id: batch_20260222_s1_01::Q8::v1
- version_number: 1
- question_type: DragDropReorder
- section_number: 1
- subsection_refs: 1.1.2
- subsection_titles: Determine the compute specifications for machine learning workloads
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_answer_key.csv

## Stem
Arrange the compute planning steps for a new workload in a practical sequence.

## Selection Instruction
Drag and drop all options into the correct order.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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

# Question 314

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_s1_01::Q9
- version_id: batch_20260222_s1_01::Q9::v1
- version_number: 1
- question_type: DragDropMatching
- section_number: 1
- subsection_refs: 1.1.2
- subsection_titles: Determine the compute specifications for machine learning workloads
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_answer_key.csv

## Stem
Match each compute concept with its primary purpose.

## Selection Instruction
Match each concept with its description.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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
A-1;B-2;C-3

## Explanation
Correct Answer: A-1;B-2;C-3

Why Correct: This answer is consistent with DragDropMatching requirements ('Match each concept with its description.') and aligns with the Azure AI/ML concept in Determine the compute specifications for machine learning workloads.

Why Others Are Wrong: Alternative mappings/orders/placeholders conflict with the keyed structure for this dragdropmatching item.

Concept Anchor: For Determine the compute specifications for machine learning workloads, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: Match each compute concept with its primary purpose.).

## Rationale Links
[]

---

# Question 315

## Identity
- status: deactivated_version
- bank_question_id: batch_20260222_s1_01::Q9
- version_id: batch_20260222_s1_01::Q9::v2
- version_number: 2
- question_type: DragDropMatching
- section_number: 1
- subsection_refs: 1.1.2
- subsection_titles: Determine the compute specifications for machine learning workloads
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:09:23
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_s1_01_answer_key.csv

## Stem
An Azure ML operations team must choose compute architecture for mixed workloads: notebook development, scheduled retraining, burst demand, and budget limits. Match each compute concept to the most accurate operational role in this environment.

## Selection Instruction
Match each concept with its description.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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
Correct Answer: A-1;B-2;C-3;D-4;E-5 | Why Correct: Each compute concept maps to a distinct operational role in cost, scalability, and workload fit. | Why Others Are Wrong: Alternative mappings confuse development, batch execution, and scaling controls. | Concept Anchor: Compute architecture design in Azure ML.

## Rationale Links
[]

---
