# 01 Questions Current (Part 3/4)

- records in this file: 55
- status bucket: current

---

# Question 111

## Identity
- status: current
- bank_question_id: batch_20260222_02::Q13
- version_id: batch_20260222_02::Q13::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 3
- subsection_refs: 3.3.1
- subsection_titles: Define the signature in the MLmodel file
- change_reason: iter3_round4_ssms_residual_closeout
- created_utc: 2026-03-08 11:49:26
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_answer_key.csv

## Stem
A logged model fails online inference when callers send unexpected columns. Which logging addition reduces this risk? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk.

## Selection Instruction
Select one answer.

## Options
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

# Question 112

## Identity
- status: current
- bank_question_id: batch_20260222_02::Q14
- version_id: batch_20260222_02::Q14::v2
- version_number: 2
- question_type: HotspotCodeCompletion
- section_number: 3
- subsection_refs: 3.1.5
- subsection_titles: Define parameters for a job
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:18:03
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_answer_key.csv

## Stem
A reproducible command job must bind runtime parameters from declared inputs so reviewers can validate configuration lineage before promotion. Complete both placeholders so training data and epoch controls are wired through the correct input references.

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
Correct Answer: ___1___=A;___2___=B | Why Correct: Declared job inputs must be bound through `${{inputs.*}}` references to preserve reproducible runtime parameter wiring. | Why Others Are Wrong: Output references or unrelated inputs do not bind required command parameters. | Concept Anchor: YAML command-input binding semantics.

## Rationale Links
[]

---

# Question 113

## Identity
- status: current
- bank_question_id: batch_20260222_03::Q10
- version_id: batch_20260222_03::Q10::v3
- version_number: 3
- question_type: SingleSelect
- section_number: 3
- subsection_refs: 3.1.1|3.1.5
- subsection_titles: Consume data in a job | Define parameters for a job
- change_reason: iter3_round1_td_retirement
- created_utc: 2026-03-07 11:05:18
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_answer_key.csv

## Stem
A command job fails because the script ignores passed inputs and reads a local absolute path. What is the best correction? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.

## Selection Instruction
Select one answer.

## Options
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

# Question 114

## Identity
- status: current
- bank_question_id: batch_20260222_03::Q11
- version_id: batch_20260222_03::Q11::v3
- version_number: 3
- question_type: SingleSelect
- section_number: 3
- subsection_refs: 3.1.3|3.1.6
- subsection_titles: Configure an environment for a job run | Run a script as a job
- change_reason: iter3_round1_td_retirement
- created_utc: 2026-03-07 11:05:18
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_answer_key.csv

## Stem
Your team must reproduce a training run six months later. Which environment practice is most reliable? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.

## Selection Instruction
Select one answer.

## Options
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

# Question 115

## Identity
- status: current
- bank_question_id: batch_20260222_03::Q12
- version_id: batch_20260222_03::Q12::v3
- version_number: 3
- question_type: SingleSelect
- section_number: 3
- subsection_refs: 3.2.2|3.2.3
- subsection_titles: Create a pipeline | Pass data between steps in a pipeline
- change_reason: iter3_round1_td_retirement
- created_utc: 2026-03-07 11:05:18
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_answer_key.csv

## Stem
A pipeline uses implicit folder conventions between components and breaks after a refactor. Which redesign is best? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.

## Selection Instruction
Select one answer.

## Options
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

# Question 116

## Identity
- status: current
- bank_question_id: batch_20260222_03::Q13
- version_id: batch_20260222_03::Q13::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 3
- subsection_refs: 3.3.1
- subsection_titles: Define the signature in the MLmodel file
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:03:51
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_answer_key.csv

## Stem
A model team is promoting an MLflow package to a governed workspace endpoint, and integration consumers submit tabular payloads from multiple services. You must catch schema drift before runtime failures, preserve reproducibility across model versions, and document expected field types for contract testing. Which model artifact helps detect this earlier?

## Selection Instruction
Select one answer.

## Options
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

# Question 117

## Identity
- status: current
- bank_question_id: batch_20260222_03::Q14
- version_id: batch_20260222_03::Q14::v2
- version_number: 2
- question_type: HotspotCodeCompletion
- section_number: 3
- subsection_refs: 3.1.5
- subsection_titles: Define parameters for a job
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:18:03
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_answer_key.csv

## Stem
A governed training workflow must bind batch and learning-rate parameters from declared inputs to avoid schema drift and hidden defaults during scheduled reruns. Complete both placeholders so command arguments are mapped to the correct runtime inputs.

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
Correct Answer: ___1___=A;___2___=B | Why Correct: Batch size and learning rate are runtime input parameters and must resolve through matching `${{inputs.*}}` placeholders. | Why Others Are Wrong: Output or unrelated placeholders break parameter lineage and command correctness. | Concept Anchor: Reproducible parameter binding in command jobs.

## Rationale Links
[]

---

# Question 118

## Identity
- status: current
- bank_question_id: batch_20260223_01::Q11
- version_id: batch_20260223_01::Q11::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 3
- subsection_refs: 3.1.1|3.1.5
- subsection_titles: Consume data in a job | Define parameters for a job
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:09:23
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_answer_key.csv

## Stem
A command job reads training data provided at submission time by different teams and environments. The command must remain reusable, avoid hard-coded paths, and bind the runtime input artifact correctly. Which command pattern is correct?

## Selection Instruction
Select one answer.

## Options
- A. `python train.py --data ./.azureml`
- B. `python train.py --data ${{inputs.training_data}}`
- C. `python train.py --data azureml://datastores/default`
- D. `python train.py --data /tmp/static/path`

## Correct
B

## Explanation
Correct Answer: B | Why Correct: `${{inputs.training_data}}` binds the runtime input artifact into the command consistently across submissions. | Why Others Are Wrong: Static/local paths or raw datastore URIs do not provide the same parameterized runtime binding. | Concept Anchor: Command-job input parameterization.

## Rationale Links
[]

---

# Question 119

## Identity
- status: current
- bank_question_id: batch_20260223_01::Q12
- version_id: batch_20260223_01::Q12::v5
- version_number: 5
- question_type: MultiSelect
- section_number: 3
- subsection_refs: 3.1.3
- subsection_titles: Configure an environment for a job run
- change_reason: iter3_round7_final9_closeout
- created_utc: 2026-03-08 12:13:28
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_answer_key.csv

## Stem
What is the best way to improve reproducibility of Azure ML jobs? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk. Decisions must remain valid across CI/CD promotion gates, rollback drills, and compliance audits. Choose the option set that satisfies all constraints while preserving reproducibility and rollback safety.

## Selection Instruction
Select all that apply.

## Options
- A. Install latest packages interactively before each run; this partially addresses version environment reference but misses one required constraint. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.
- B. Version the environment and reference that version in jobs. with traceability controls and rollback readiness.
- C. Store environment YAML in source control. with monitored quality gates and governance checks.
- D. Pin package versions in the environment definition. with explicit validation checkpoints and operational safeguards.

## Correct
B;C;D

## Explanation
Correct Answer: B, C, D

Why Correct: B, C, and D are the reproducibility controls that eliminate environment drift in Azure ML jobs. B is correct because versioned environment references create immutable runtime anchors for retraining and rollback. C is correct because source-controlled environment YAML gives a reviewable history of environment intent and change approvals. D is correct because package pinning removes resolver variability, which otherwise causes different dependency graphs across runs.

Together, these controls satisfy technical and governance requirements: deterministic builds, traceable change history, and repeatable promotion decisions. Without all three, teams often discover that a past run cannot be reproduced exactly, making incident analysis and compliance evidence weak. For CI/CD promotions, the winning pattern is pinned dependencies + versioned environment artifacts + source-controlled definitions.

Why Others Are Wrong: A: Installing latest packages interactively before each run introduces mutable, human-dependent state and breaks deterministic execution. Even when changes are minor, transitive dependency updates can alter behavior, metrics, and latency in ways that are difficult to attribute later. Interactive install flows also bypass normal pull-request review and promotion controls, which weakens auditability and rollback confidence. Security patching should still happen, but through controlled rebuilds of versioned environment definitions that are reviewed, tested, and promoted with traceable evidence, not through ad hoc pre-run mutation.

Concept Anchor: Environment reproducibility requires three locked controls: pinned dependencies, immutable environment versions, and source-controlled environment definitions. Use that trio as a deployment gate. If one is missing, treat the run as non-deterministic and block promotion until the environment lineage is complete.

## Rationale Links
[]

---

# Question 120

## Identity
- status: current
- bank_question_id: batch_20260223_01::Q13
- version_id: batch_20260223_01::Q13::v3
- version_number: 3
- question_type: SingleSelect
- section_number: 3
- subsection_refs: 3.2.2|3.2.3
- subsection_titles: Create a pipeline | Pass data between steps in a pipeline
- change_reason: iter3_round1_td_retirement
- created_utc: 2026-03-07 11:05:18
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_answer_key.csv

## Stem
A pipeline breaks after component refactoring because paths are implicitly shared. What should you do? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.

## Selection Instruction
Select one answer.

## Options
- A. Depend on current working directory naming conventions; this can help with explicit component outputs but does not fully satisfy the required constraints.
- B. Write intermediate data to local notebook temp directories; this can help with explicit component outputs but does not fully satisfy the required constraints.
- C. Use explicit component outputs and downstream input bindings.
- D. Merge all steps into one script to avoid data passing; this can help with explicit component outputs but does not fully satisfy the required constraints.

## Correct
C

## Explanation
Correct Answer: C | Why Correct: Explicit output to input wiring is robust across refactors and component isolation. | Why Others Are Wrong: B and C rely on fragile conventions and D sacrifices pipeline benefits. | Concept Anchor: Stable pipeline data contracts.

## Rationale Links
[]

---

# Question 121

## Identity
- status: current
- bank_question_id: batch_20260223_01::Q14
- version_id: batch_20260223_01::Q14::v3
- version_number: 3
- question_type: SingleSelect
- section_number: 3
- subsection_refs: 3.3.1
- subsection_titles: Define the signature in the MLmodel file
- change_reason: iter3_round1_td_retirement
- created_utc: 2026-03-07 11:05:18
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_answer_key.csv

## Stem
Consumers often send wrong column types to your endpoint. Which artifact helps catch this mismatch earlier? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.

## Selection Instruction
Select one answer.

## Options
- A. Endpoint scaling policy; this can help with mlflow model signature but does not fully satisfy the required constraints.
- B. Compute cluster minimum nodes setting; this can help with mlflow model signature but does not fully satisfy the required constraints.
- C. Datastore path metadata; this can help with mlflow model signature but does not fully satisfy the required constraints.
- D. MLflow model signature with expected schema.

## Correct
D

## Explanation
Correct Answer: D | Why Correct: Model signature declares expected schema and catches invalid request payload structure early. | Why Others Are Wrong: B C and D do not validate feature schema at scoring interface. | Concept Anchor: MLmodel signature for inference safety.

## Rationale Links
[]

---

# Question 122

## Identity
- status: current
- bank_question_id: batch_20260223_01::Q15
- version_id: batch_20260223_01::Q15::v5
- version_number: 5
- question_type: HotspotCodeCompletion
- section_number: 3
- subsection_refs: 3.1.5
- subsection_titles: Define parameters for a job
- change_reason: iter3_round2b_hotspot_rollback
- created_utc: 2026-03-07 11:12:02
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_answer_key.csv

## Stem
```yaml command: >- python train.py --epochs ___1___ --lr ___2___ inputs: epochs: 10 learning_rate: 0.001 ```. Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Pick the completion that enforces required behavior in pipeline and endpoint execution without unintended side effects.

## Selection Instruction
Select the correct option for each placeholder.

## Options
### ___1___
- A. ${{inputs.epochs}}
- B. ${{outputs.model_path}}
### ___2___
- A. ${{outputs.model_path}}
- B. ${{inputs.learning_rate}}

## Correct
___1___=A;___2___=B

## Explanation
Correct Answer: ___1___=A ___2___=B | Why Correct: Job command placeholders must reference input parameters through `${{inputs.*}}`. | Why Others Are Wrong: Output placeholders and unrelated inputs do not map to provided values. | Concept Anchor: Correct YAML parameter substitution.

## Rationale Links
[]

---

# Question 123

## Identity
- status: current
- bank_question_id: batch_20260223_02::Q11
- version_id: batch_20260223_02::Q11::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 3
- subsection_refs: 3.1.1
- subsection_titles: Consume data in a job
- change_reason: session25_gap_5_7_nonhard
- created_utc: 2026-03-05 08:57:47
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_answer_key.csv

## Stem
A command job must read tabular input from a registered data asset path provided at submission time. Which approach is correct? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.

## Selection Instruction
Select one answer.

## Options
- A. Hard-code local absolute file paths in the script.
- B. Pass data path via `${{inputs.training_data}}` and parse as CLI argument.
- C. Copy data manually into the container image before every run.
- D. Use endpoint URL directly as filesystem path.

## Correct
B

## Explanation
Correct Answer: B | Why Correct: Runtime data paths should be passed through declared inputs and consumed by script arguments. | Why Others Are Wrong: A and C are brittle and D is not a file path mechanism. | Concept Anchor: Input binding for job data consumption.

## Rationale Links
[]

---

# Question 124

## Identity
- status: current
- bank_question_id: batch_20260223_02::Q12
- version_id: batch_20260223_02::Q12::v3
- version_number: 3
- question_type: MultiSelect
- section_number: 3
- subsection_refs: 3.1.3|3.1.6
- subsection_titles: Configure an environment for a job run | Run a script as a job
- change_reason: session25_gap_5_7_nonhard
- created_utc: 2026-03-05 08:57:47
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_answer_key.csv

## Stem
Which practices improve reproducibility for scheduled training jobs? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Select all options that are jointly necessary under the constraints and exclude actions that weaken governance controls.

## Selection Instruction
Select two answers.

## Options
- A. Pin package versions and base image digests in the training environment definition.
- B. Reference a versioned environment asset in the scheduled job instead of latest aliases.
- C. Use floating dependency constraints and rely on auto-updated base images.
- D. Rebuild the runtime from ad-hoc notebook state before each schedule trigger.

## Correct
A;B

## Explanation
Correct Answer: A B | Why Correct: Pinned dependencies and versioned environment references are core reproducibility controls. | Why Others Are Wrong: C and D increase drift and non-repeatability. | Concept Anchor: Reproducible job environments.

## Rationale Links
[]

---

# Question 125

## Identity
- status: current
- bank_question_id: batch_20260223_02::Q13
- version_id: batch_20260223_02::Q13::v3
- version_number: 3
- question_type: SingleSelect
- section_number: 3
- subsection_refs: 3.2.2|3.2.3
- subsection_titles: Create a pipeline | Pass data between steps in a pipeline
- change_reason: iter3_round1_td_retirement
- created_utc: 2026-03-07 11:05:18
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_answer_key.csv

## Stem
Pipeline step B intermittently fails because it assumes step A output folder naming convention. What is the best fix? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.

## Selection Instruction
Select one answer.

## Options
- A. Disable component isolation; this can help with replace assumptions with but does not fully satisfy the required constraints.
- B. Add retry logic without changing data wiring; this can help with replace assumptions with but does not fully satisfy the required constraints.
- C. Replace assumptions with explicit output-to-input bindings.
- D. Merge all steps into one component; this can help with replace assumptions with but does not fully satisfy the required constraints.

## Correct
C

## Explanation
Correct Answer: C | Why Correct: Explicit pipeline contracts decouple components from fragile path assumptions. | Why Others Are Wrong: B and C hide the root cause and D removes modularity benefits. | Concept Anchor: Pipeline data contract robustness.

## Rationale Links
[]

---

# Question 126

## Identity
- status: current
- bank_question_id: batch_20260223_02::Q14
- version_id: batch_20260223_02::Q14::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 3
- subsection_refs: 3.3.1
- subsection_titles: Define the signature in the MLmodel file
- change_reason: session24_nearpass_gap_le_4
- created_utc: 2026-03-05 01:41:56
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_answer_key.csv

## Stem
What is the primary benefit of a model signature in MLflow when deploying inference services? Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Choose the single best option that satisfies all constraints and avoids creating downstream operational risk.

## Selection Instruction
Select one answer.

## Options
- A. It creates a datastore connection.
- B. It increases endpoint throughput automatically.
- C. It manages autoscaling rules.
- D. It validates expected input/output schema at scoring time.

## Correct
D

## Explanation
Correct Answer: D

Why Correct: D is correct because an MLflow model signature formalizes the scoring contract by defining expected input and output schema, and then enforcing that contract during inference requests. That control prevents malformed payloads from silently flowing through production pipelines, where they can cause inconsistent outputs, hidden data quality regressions, and noisy incident timelines. In practice, signature validation works as an early guardrail that blocks invalid requests before downstream business logic is affected.

In deployment governance, signatures also improve reproducibility and rollback confidence. Teams can verify that a promoted model version is still compatible with expected request structures, and they can quickly diagnose incompatibility when clients drift. This reduces ambiguity in root-cause analysis and keeps release decisions evidence-based. For shared Azure ML environments, signature enforcement is a low-cost, high-impact reliability control that directly protects scoring correctness.

Why Others Are Wrong: A: Creating a datastore connection is unrelated to model signature behavior. Datastore configuration handles storage access and authentication, not runtime schema enforcement for scoring payloads.

B: Throughput gains do not come automatically from signatures. Throughput is influenced by hardware sizing, concurrency settings, model complexity, and serving architecture. A schema contract can improve reliability, but it is not a performance auto-tuner.

C: Autoscaling rules are deployment/platform controls, not model-signature features. Signature metadata defines interface expectations, while autoscaling policy is configured separately in endpoint or infrastructure settings.

These options describe useful platform capabilities, but they do not represent the primary functional value of model signatures.

Concept Anchor: Treat model signatures as contract-first inference safety. Before promotion, confirm that signature definitions are explicit, versioned, and validated against real request samples. During incidents, use signature mismatch checks early in triage. Contract validation does not replace performance tuning or autoscaling policy, but it prevents an entire class of avoidable scoring failures.

## Rationale Links
[]

---

# Question 127

## Identity
- status: current
- bank_question_id: batch_20260223_02::Q15
- version_id: batch_20260223_02::Q15::v2
- version_number: 2
- question_type: HotspotCodeCompletion
- section_number: 3
- subsection_refs: 3.1.5
- subsection_titles: Define parameters for a job
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:18:03
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_answer_key.csv

## Stem
A model-validation team needs deterministic parameter wiring for tree-depth controls in YAML command jobs so review gates can verify exact run configuration and reproduce outcomes. Complete both placeholders using the proper input bindings.

```yaml
command: >-
  python train.py --max_depth ___1___ --min_samples_leaf ___2___
inputs:
  max_depth: 8
  min_samples_leaf: 16
```

## Selection Instruction
Select the correct option for each placeholder.

## Options
### ___1___
- A. ${{inputs.max_depth}}
- B. ${{outputs.max_depth}}
- C. ${{inputs.depth_max}}
### ___2___
- A. ${{inputs.compute_name}}
- B. ${{inputs.min_samples_leaf}}
- C. ${{outputs.min_samples_leaf}}

## Correct
___1___=A;___2___=B

## Explanation
Correct Answer: ___1___=A;___2___=B | Why Correct: Tree-depth controls are explicit job inputs and must map directly to the corresponding `${{inputs.*}}` references. | Why Others Are Wrong: Output aliases or unrelated names do not satisfy command argument binding. | Concept Anchor: Deterministic hyperparameter wiring in AML jobs.

## Rationale Links
[]

---

# Question 128

## Identity
- status: current
- bank_question_id: batch_20260223_03::Q1
- version_id: batch_20260223_03::Q1::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 3
- subsection_refs: 3.1.1|3.1.5
- subsection_titles: Consume data in a job | Define parameters for a job
- change_reason: session25_gap_5_7_nonhard
- created_utc: 2026-03-05 08:57:47
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
A scheduled command job fails because the script reads `C:\\data\\train.csv` directly. What should you change? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.

## Selection Instruction
Select one answer.

## Options
- A. Use endpoint URI as a local file path.
- B. Bake training data into the container image.
- C. Run only on a compute instance terminal.
- D. Pass runtime data via `${{inputs.training_data}}` and read from CLI args.

## Correct
D

## Explanation
Correct Answer: D | Why Correct: Runtime data should flow through declared job inputs and script arguments for portability. | Why Others Are Wrong: B is brittle C and D do not solve structured data input binding. | Concept Anchor: Job input parameterization for data consumption.

## Rationale Links
[]

---

# Question 129

## Identity
- status: current
- bank_question_id: batch_20260223_03::Q10
- version_id: batch_20260223_03::Q10::v3
- version_number: 3
- question_type: SingleSelect
- section_number: 3
- subsection_refs: 3.1.3
- subsection_titles: Configure an environment for a job run
- change_reason: session24_nearpass_gap_le_4
- created_utc: 2026-03-05 01:41:56
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
A model governance reviewer compares two training pipelines that differ only in environment reference strategy. Why should jobs reference immutable environment versions instead of floating tags when reproducibility evidence is required for promotion? Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Choose the single best option that satisfies all constraints and avoids creating downstream operational risk.

## Selection Instruction
Select one answer.

## Options
- A. They avoid dependency drift by binding reruns to identical resolved environments.
- B. They automatically optimize endpoint throughput without profiling.
- C. They disable the need for datastore versioning in training.
- D. They remove the need to track model lineage metadata.

## Correct
A

## Explanation
Correct Answer: A | Why Correct: Immutable environment versions prevent dependency drift and make reruns auditable. | Why Others Are Wrong: Throughput, datastore elimination, and lineage removal are unrelated or incorrect claims. | Concept Anchor: Reproducibility controls via environment versioning.

## Rationale Links
[]

---

# Question 130

## Identity
- status: current
- bank_question_id: batch_20260223_03::Q2
- version_id: batch_20260223_03::Q2::v3
- version_number: 3
- question_type: MultiSelect
- section_number: 3
- subsection_refs: 3.1.3
- subsection_titles: Configure an environment for a job run
- change_reason: iter3_round1_td_retirement
- created_utc: 2026-03-07 11:05:18
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
Your team trains a fraud model nightly on a compute cluster and also reruns older experiments during incident reviews. The current setup references a floating base image tag, installs one dependency interactively before each run, and keeps environment YAML only on one engineer's laptop. Auditors require that two reruns six weeks apart produce dependency-identical environments and that environment changes are reviewable.

Which practices should you implement to satisfy both reproducibility and governance requirements while ensuring reproducibility across reruns and auditable configuration changes?

## Selection Instruction
Select all that apply.

## Options
- A. Pin package versions in environment definitions.
- B. Version environments and reference specific versions in jobs.
- C. typically use `latest` tags for base images; this can help with package versions environment but does not fully satisfy the required constraints.
- D. Store environment specs in source control.

## Correct
A;B;D

## Explanation
Correct Answer: A B D | Why Correct: Versioning, pinning, and source-controlled environment specs create reproducible runs. | Why Others Are Wrong: C introduces drift and weakens reproducibility. | Concept Anchor: Environment reproducibility controls. Governance note: selected approach supports reproducibility and reviewable change control.

## Rationale Links
[]

---

# Question 131

## Identity
- status: current
- bank_question_id: batch_20260223_03::Q3
- version_id: batch_20260223_03::Q3::v5
- version_number: 5
- question_type: HotspotCodeCompletion
- section_number: 3
- subsection_refs: 3.1.5
- subsection_titles: Define parameters for a job
- change_reason: iter3_round2b_hotspot_rollback
- created_utc: 2026-03-07 11:12:02
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
```yaml command: >- python train.py --epochs ___1___ --lr ___2___ inputs: epochs: 12 learning_rate: 0.0005 ```. Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Pick the completion that enforces required behavior in pipeline and endpoint execution without unintended side effects.

## Selection Instruction
Select the correct option for each placeholder.

## Options
### ___1___
- A. ${{inputs.epochs}}
- B. ${{outputs.model_path}}
### ___2___
- A. ${{outputs.model_path}}
- B. ${{inputs.learning_rate}}

## Correct
___1___=A;___2___=B

## Explanation
Correct Answer: ___1___=A ___2___=B | Why Correct: Declared job inputs are referenced through `${{inputs.*}}` placeholders in commands. | Why Others Are Wrong: Output references and unrelated placeholders break parameter binding. | Concept Anchor: Azure ML command parameter mapping.

## Rationale Links
[]

---

# Question 132

## Identity
- status: current
- bank_question_id: batch_20260223_03::Q4
- version_id: batch_20260223_03::Q4::v2
- version_number: 2
- question_type: YesNo
- section_number: 3
- subsection_refs: 3.2.2
- subsection_titles: Create a pipeline
- change_reason: iteration2_round8_strict_near_pass_conversion
- created_utc: 2026-03-04 21:56:31
- author: iteration2-round8-near-pass-conversion
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
You have the following goal:
Enable a reusable workspace pipeline with parameterized components, explicit data contracts, and auditable promotion decisions across compute environments.

Proposed solution:
Create one monolithic script job without pipeline components to reduce complexity and rely on ad-hoc endpoint reruns for reuse.

Does the solution meet the goal?

## Selection Instruction
Select one answer.

## Options
- Yes
- No

## Correct
No

## Explanation
Correct Answer: No | Why Correct: Monolithic scripts reduce pipeline reusability and explicit component orchestration. | Why Others Are Wrong: Yes would conflict with the stated reusable pipeline goal. | Concept Anchor: Pipeline modularity and reusability.

## Rationale Links
[]

---

# Question 133

## Identity
- status: current
- bank_question_id: batch_20260223_03::Q5
- version_id: batch_20260223_03::Q5::v5
- version_number: 5
- question_type: DragDropReorder
- section_number: 3
- subsection_refs: 3.2.2|3.2.3
- subsection_titles: Create a pipeline | Pass data between steps in a pipeline
- change_reason: session24_nearpass_gap_le_4
- created_utc: 2026-03-05 01:41:56
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
A platform team is standardizing pipeline authoring for reusable components, explicit dependency wiring, and auditable release governance. Arrange the workflow in best-practice order. Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Order the steps by dependency so prerequisites are completed before downstream actions, and verify observability before production exposure.

## Selection Instruction
Drag and drop all options into the correct order.

## Options
- A. Define reusable components with explicit interfaces.
- B. Compose components into a pipeline graph.
- C. Bind upstream outputs to downstream inputs explicitly.
- D. Submit and monitor the pipeline run with telemetry capture.
- E. Register/promote model artifact after evaluation.

## Correct
A>B>C>D>E

## Explanation
Correct Answer: A>B>C>D>E | Why Correct: Define and compose pipeline components before wiring dependencies, then execute/monitor before model promotion. | Why Others Are Wrong: Alternative orders break dependency traceability or governance flow. | Concept Anchor: Auditable pipeline sequencing.

## Rationale Links
[]

---

# Question 134

## Identity
- status: current
- bank_question_id: batch_20260223_03::Q6
- version_id: batch_20260223_03::Q6::v7
- version_number: 7
- question_type: DragDropMatching
- section_number: 3
- subsection_refs: 3.3.1
- subsection_titles: Define the signature in the MLmodel file
- change_reason: session24_nearpass_gap_le_4
- created_utc: 2026-03-05 01:41:56
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
A deployment board investigates incidents from input-schema mismatches, output-contract drift, and weak pre-release interface checks. Match each concern to the model-signature capability that most directly mitigates it. Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Match each item to the target that preserves end-to-end correctness and traceability across the workflow.

## Selection Instruction
Match each concept with its description.

## Options
### Items
- A. Input schema mismatch at serving time
- B. Output contract drift for clients
- C. Pre-release API compatibility validation
### Targets
- 1. Signature enforces expected input feature names/types
- 2. Signature defines stable output structure for consumers
- 3. Signature supports compatibility checks before release

## Correct
A-1;B-2;C-3

## Explanation
Correct Answer: A-1;B-2;C-3 | Why Correct: Signatures stabilize inputs, outputs, and pre-release interface validation. | Why Others Are Wrong: Incorrect mappings fail to address the specific deployment failure mode. | Concept Anchor: Signature-based deployment contracts.

## Rationale Links
[]

---

# Question 135

## Identity
- status: current
- bank_question_id: batch_20260223_03::Q7
- version_id: batch_20260223_03::Q7::v3
- version_number: 3
- question_type: SingleSelect
- section_number: 3
- subsection_refs: 3.1.6
- subsection_titles: Run a script as a job
- change_reason: iter3_round1_td_retirement
- created_utc: 2026-03-07 11:05:18
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
A data scientist runs training only from notebooks and cannot reproduce results in CI. Which change is best? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.

## Selection Instruction
Select one answer.

## Options
- A. Package training as a script and submit as command job.
- B. Increase notebook compute size; this can help with package training script but does not fully satisfy the required constraints.
- C. Copy notebook cells into wiki documentation; this can help with package training script but does not fully satisfy the required constraints.
- D. Use interactive terminal sessions only; this can help with package training script but does not fully satisfy the required constraints.

## Correct
A

## Explanation
Correct Answer: A | Why Correct: Script-based jobs make training repeatable and automatable in CI/CD workflows. | Why Others Are Wrong: B C and D do not provide operational reproducibility. | Concept Anchor: Operationalizing training runs.

## Rationale Links
[]

---

# Question 136

## Identity
- status: current
- bank_question_id: batch_20260223_03::Q8
- version_id: batch_20260223_03::Q8::v3
- version_number: 3
- question_type: SingleSelect
- section_number: 3
- subsection_refs: 3.2.3
- subsection_titles: Pass data between steps in a pipeline
- change_reason: iter3_round5_lowparallel_residual_closeout
- created_utc: 2026-03-08 11:52:30
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
Step B intermittently fails to locate features produced by step A due to hard-coded folders. What is the best fix? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk.

## Selection Instruction
Select one answer.

## Options
- A. Disable component isolation; this partially addresses explicit output input but misses one required constraint.
- B. Use explicit output-to-input wiring between components. with traceability controls and rollback readiness.
- C. Add retries while keeping hard-coded paths; this partially addresses explicit output input but misses one required constraint.
- D. Merge both steps into one component permanently; this partially addresses explicit output input but misses one required constraint.

## Correct
B

## Explanation
Correct Answer: B | Why Correct: Explicit output-input contracts remove fragile path assumptions between pipeline steps. | Why Others Are Wrong: B and D avoid root-cause data contract design and C harms isolation. | Concept Anchor: Robust inter-step data passing.

## Rationale Links
[]

---

# Question 137

## Identity
- status: current
- bank_question_id: batch_20260223_03::Q9
- version_id: batch_20260223_03::Q9::v2
- version_number: 2
- question_type: MultiSelect
- section_number: 3
- subsection_refs: 3.3.1
- subsection_titles: Define the signature in the MLmodel file
- change_reason: session25_gap_5_7_nonhard
- created_utc: 2026-03-05 08:57:47
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
Which actions help reduce runtime scoring errors caused by malformed payloads? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Select all options that are jointly necessary under the constraints and exclude actions that weaken governance controls.

## Selection Instruction
Select two answers.

## Options
- A. Remove all input validation for latency.
- B. Let clients discover schema through trial and error.
- C. Define and validate model signature in MLmodel.
- D. Add request-schema checks in pre-deployment testing.

## Correct
C;D

## Explanation
Correct Answer: C D | Why Correct: Model signature plus pre-deployment schema validation reduces runtime payload failures. | Why Others Are Wrong: C and D increase production error risk. | Concept Anchor: Inference interface validation.

## Rationale Links
[]

---

# Question 138

## Identity
- status: current
- bank_question_id: batch_20260223_04::Q1
- version_id: batch_20260223_04::Q1::v5
- version_number: 5
- question_type: MultiSelect
- section_number: 3
- subsection_refs: 3.1.3|3.1.6
- subsection_titles: Configure an environment for a job run | Run a script as a job
- change_reason: iter3_round7_final9_closeout
- created_utc: 2026-03-08 12:13:28
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
Which practices improve reproducibility for scheduled training jobs? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk. Decisions must remain valid across CI/CD promotion gates, rollback drills, and compliance audits. Choose the option set that satisfies all constraints while preserving reproducibility and rollback safety.

## Selection Instruction
Select all that apply.

## Options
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

# Question 139

## Identity
- status: current
- bank_question_id: batch_20260223_04::Q10
- version_id: batch_20260223_04::Q10::v3
- version_number: 3
- question_type: DragDropMatching
- section_number: 3
- subsection_refs: 3.2.3
- subsection_titles: Pass data between steps in a pipeline
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:18:03
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
A platform engineering team is standardizing ML pipeline reliability across projects while preparing for refactors, incident reviews, and compliance audits. Match each data-contract pattern to the operational consequence it most directly creates so handoff safety, schema governance, and reproducibility controls stay explicit.

## Selection Instruction
Match each concept with its description.

## Options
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
Correct Answer: A-1;B-2;C-3;D-4;E-5 | Why Correct: Explicit contracts and immutable assets improve refactor safety and audit reproducibility, while implicit/undocumented paths increase fragility and incident risk. | Why Others Are Wrong: Incorrect pairings invert robust and brittle data-contract patterns. | Concept Anchor: Pipeline data-contract reliability and governance.

## Rationale Links
[]

---

# Question 140

## Identity
- status: current
- bank_question_id: batch_20260223_04::Q2
- version_id: batch_20260223_04::Q2::v2
- version_number: 2
- question_type: HotspotCodeCompletion
- section_number: 3
- subsection_refs: 3.1.5
- subsection_titles: Define parameters for a job
- change_reason: iter3_round3_weak_struct_gap4
- created_utc: 2026-03-08 11:48:26
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
```yaml command: >- python train.py --batch_size ___1___ inputs: batch_size: 64 ```. Your team is operating this in an Azure ML workspace with strict reproducibility, governance, and deployment safety constraints. Choose the answer that satisfies dependency order, minimizes rollback risk, and preserves traceability across pipeline runs.

## Selection Instruction
Select the correct option for each placeholder.

## Options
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

# Question 141

## Identity
- status: current
- bank_question_id: batch_20260223_04::Q3
- version_id: batch_20260223_04::Q3::v2
- version_number: 2
- question_type: DragDropReorder
- section_number: 3
- subsection_refs: 3.2.2|3.2.3
- subsection_titles: Create a pipeline | Pass data between steps in a pipeline
- change_reason: session25_gap_5_7_nonhard
- created_utc: 2026-03-05 08:57:47
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
Arrange the pipeline implementation flow. Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Order steps by true dependency so each prerequisite is established before downstream actions and production exposure.

## Selection Instruction
Drag and drop all options into the correct order.

## Options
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

# Question 142

## Identity
- status: current
- bank_question_id: batch_20260223_04::Q4
- version_id: batch_20260223_04::Q4::v2
- version_number: 2
- question_type: DragDropMatching
- section_number: 3
- subsection_refs: 3.3.1
- subsection_titles: Define the signature in the MLmodel file
- change_reason: iter3_round3_weak_struct_gap4
- created_utc: 2026-03-08 11:48:26
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
Match each issue with the relevant signature outcome. Your team is operating this in an Azure ML workspace with strict reproducibility, governance, and deployment safety constraints. Choose the answer that satisfies dependency order, minimizes rollback risk, and preserves traceability across pipeline runs.

## Selection Instruction
Match each concept with its description.

## Options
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

# Question 143

## Identity
- status: current
- bank_question_id: batch_20260223_04::Q5
- version_id: batch_20260223_04::Q5::v3
- version_number: 3
- question_type: YesNo
- section_number: 3
- subsection_refs: 3.2.2
- subsection_titles: Create a pipeline
- change_reason: session24_nearpass_gap_le_4
- created_utc: 2026-03-05 01:41:56
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
You have the following goal: Create modular training orchestration with reusable components that can be versioned, tested independently, and composed across teams. Proposed solution: Place all preprocessing, training, and evaluation logic in one script job with no component boundaries and rely on comments to document reuse intent. Does the solution meet the goal? Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Answer based on whether the proposal satisfies the technical and governance constraints in this scenario.

## Selection Instruction
Select one answer.

## Options
- Yes
- No

## Correct
No

## Explanation
Correct Answer: No | Why Correct: A monolithic script without component boundaries conflicts with reusable, testable, versioned orchestration design goals. | Why Others Are Wrong: A Yes answer ignores modularity and independent-step governance requirements. | Concept Anchor: Componentized pipeline architecture.

## Rationale Links
[]

---

# Question 144

## Identity
- status: current
- bank_question_id: batch_20260223_04::Q6
- version_id: batch_20260223_04::Q6::v2
- version_number: 2
- question_type: MultiSelect
- section_number: 3
- subsection_refs: 3.1.1|3.1.5
- subsection_titles: Consume data in a job | Define parameters for a job
- change_reason: session25_gap_5_7_nonhard
- created_utc: 2026-03-05 08:57:47
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
A job must consume training data that varies per run. Which approaches are correct? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Select all options that are jointly necessary under the constraints and exclude actions that weaken governance controls.

## Selection Instruction
Select two answers.

## Options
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

# Question 145

## Identity
- status: current
- bank_question_id: batch_20260223_04::Q7
- version_id: batch_20260223_04::Q7::v2
- version_number: 2
- question_type: HotspotCodeCompletion
- section_number: 3
- subsection_refs: 3.1.5
- subsection_titles: Define parameters for a job
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:25:13
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
A reproducible YAML command job must bind learning-rate and epoch parameters from declared inputs so reviewers can validate run configuration lineage before promotion. Complete both placeholders with the correct input bindings.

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
Correct Answer: ___1___=A;___2___=B | Why Correct: Runtime command parameters must bind to declared `${{inputs.*}}` references for deterministic configuration lineage. | Why Others Are Wrong: Output references or unrelated placeholders do not provide valid runtime input bindings. | Concept Anchor: YAML command parameter wiring.

## Rationale Links
[]

---

# Question 146

## Identity
- status: current
- bank_question_id: batch_20260223_04::Q8
- version_id: batch_20260223_04::Q8::v3
- version_number: 3
- question_type: DragDropReorder
- section_number: 3
- subsection_refs: 3.1.3|3.1.6
- subsection_titles: Configure an environment for a job run | Run a script as a job
- change_reason: iter3_round6_final12_closeout
- created_utc: 2026-03-08 11:54:01
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
Arrange the environment lifecycle for repeatable training. Assume production controls require validation gates, observability, and rollback readiness at each step. Decisions must remain valid across CI/CD promotion gates, rollback drills, and compliance audits.

## Selection Instruction
Drag and drop all options into the correct order.

## Options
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

# Question 147

## Identity
- status: current
- bank_question_id: batch_20260223_04::Q9
- version_id: batch_20260223_04::Q9::v2
- version_number: 2
- question_type: MultiSelect
- section_number: 3
- subsection_refs: 3.3.1
- subsection_titles: Define the signature in the MLmodel file
- change_reason: session25_gap_5_7_nonhard
- created_utc: 2026-03-05 08:57:47
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
Which controls reduce runtime payload errors after deployment? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Select all options that are jointly necessary under the constraints and exclude actions that weaken governance controls.

## Selection Instruction
Select all that apply.

## Options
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

# Question 148

## Identity
- status: current
- bank_question_id: batch_20260223_05::Q12
- version_id: batch_20260223_05::Q12::v5
- version_number: 5
- question_type: MultiSelect
- section_number: 3
- subsection_refs: 3.1.3|3.1.6
- subsection_titles: Configure an environment for a job run | Run a script as a job
- change_reason: iter3_round7_final9_closeout
- created_utc: 2026-03-08 12:13:28
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
Which practices improve reproducibility of job runs? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk. Decisions must remain valid across CI/CD promotion gates, rollback drills, and compliance audits. Choose the option set that satisfies all constraints while preserving reproducibility and rollback safety.

## Selection Instruction
Select all that apply.

## Options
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

# Question 149

## Identity
- status: current
- bank_question_id: batch_20260223_05::Q13
- version_id: batch_20260223_05::Q13::v2
- version_number: 2
- question_type: HotspotCodeCompletion
- section_number: 3
- subsection_refs: 3.1.5
- subsection_titles: Define parameters for a job
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:09:23
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
A reproducible command job must bind training hyperparameters from declared inputs so reviewers can trace run configuration directly from the YAML definition. Complete the placeholders with the correct input references.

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
Correct Answer: ___1___=B;___2___=A | Why Correct: Command placeholders must resolve from declared inputs to preserve reproducible run binding. | Why Others Are Wrong: Output or unrelated fields do not satisfy input parameter injection. | Concept Anchor: YAML input binding semantics.

## Rationale Links
[]

---

# Question 150

## Identity
- status: current
- bank_question_id: batch_20260223_05::Q14
- version_id: batch_20260223_05::Q14::v2
- version_number: 2
- question_type: DragDropMatching
- section_number: 3
- subsection_refs: 3.3.1
- subsection_titles: Define the signature in the MLmodel file
- change_reason: iter3_round3_weak_struct_gap4
- created_utc: 2026-03-08 11:48:26
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
Match each deployment risk to the signature-related mitigation. Your team is operating this in an Azure ML workspace with strict reproducibility, governance, and deployment safety constraints. Choose the answer that satisfies dependency order, minimizes rollback risk, and preserves traceability across pipeline runs.

## Selection Instruction
Match each concept with its description.

## Options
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

# Question 151

## Identity
- status: current
- bank_question_id: batch_20260223_05::Q15
- version_id: batch_20260223_05::Q15::v2
- version_number: 2
- question_type: DragDropReorder
- section_number: 3
- subsection_refs: 3.2.2|3.2.3
- subsection_titles: Create a pipeline | Pass data between steps in a pipeline
- change_reason: session25_gap_5_7_nonhard
- created_utc: 2026-03-05 08:57:47
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
Arrange the pipeline orchestration flow. Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Order steps by true dependency so each prerequisite is established before downstream actions and production exposure.

## Selection Instruction
Drag and drop all options into the correct order.

## Options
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

# Question 152

## Identity
- status: current
- bank_question_id: batch_20260223_05::Q16
- version_id: batch_20260223_05::Q16::v6
- version_number: 6
- question_type: MultiSelect
- section_number: 3
- subsection_refs: 3.1.1|3.1.5
- subsection_titles: Consume data in a job | Define parameters for a job
- change_reason: iter3_round8_final4_closeout
- created_utc: 2026-03-08 12:14:04
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
Which actions are correct for runtime data input handling? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk. Decisions must remain valid across CI/CD promotion gates, rollback drills, and compliance audits. Choose the option set that satisfies all constraints while preserving reproducibility and rollback safety.

## Selection Instruction
Select two answers.

## Options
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

# Question 153

## Identity
- status: current
- bank_question_id: batch_20260223_06::Q13
- version_id: batch_20260223_06::Q13::v5
- version_number: 5
- question_type: MultiSelect
- section_number: 3
- subsection_refs: 3.1.3|3.1.6
- subsection_titles: Configure an environment for a job run | Run a script as a job
- change_reason: iter3_round7_final9_closeout
- created_utc: 2026-03-08 12:13:28
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_answer_key.csv

## Stem
Your Azure ML team is preparing a production promotion and must satisfy three constraints at the same time: deterministic reruns, reliable rollback drills, and audit-grade traceability.

A prior incident review showed the release could not be reproduced because dependency resolution changed at runtime and environment changes were made outside source control. The new release policy requires every deployment decision to remain defensible across CI/CD gates, post-incident forensics, and compliance review.

Which actions improve run reproducibility while preserving rollback safety?

## Selection Instruction
Select all that apply.

## Options
- A. Pin package versions with lockfiles and enforce dependency validation before promotion so runtime resolution cannot drift between runs.
- B. Use immutable, versioned environment artifacts (for example, environment version + image digest) and promote only approved versions.
- C. Store environment definitions in source control and link each run and deployment to commit SHA plus run ID for end-to-end traceability.
- D. Install dependencies manually on each run so engineers can pick the latest compatible patches without rebuilding registered artifacts.

## Correct
A;B;C

## Explanation
Correct Answer: A, B, C

Why Correct: **A, B, and C work together** because they lock down the three things that usually break reproducibility in production ML: dependency resolution, runtime environment identity, and change traceability.

- **Option A:** Pinning package versions and validating them before promotion prevents dependency drift between runs. That matters because even small transitive package changes can alter behavior, metrics, or latency in ways that are hard to diagnose later.
- **Option B:** Using immutable, versioned environment artifacts preserves rollback safety. During a rollback drill, the goal is not to rebuild something similar. The goal is to redeploy the exact known-good runtime.
- **Option C:** Storing environment definitions in source control and linking runs to commit SHA plus run ID closes the auditability gap. It gives reviewers a defensible line from deployment outcome back to code, environment intent, and submission evidence.

Together, these controls satisfy CI/CD promotion requirements, improve incident investigation quality, and reduce operational risk without depending on ad hoc operator memory.

Why Others Are Wrong: **Option D is attractive operationally, but it weakens the exact controls this question is testing.**

- **Option D:** Manual dependency installation on each run introduces mutable state and human variability. Two runs can end up with different dependency graphs even when the code and data are unchanged.
- It also undermines audit confidence, because investigators cannot reliably prove which runtime state generated a specific artifact if the environment was changed informally at execution time.
- Fast patching is still possible, but the safe way to do it is through controlled rebuilds of versioned, reviewable environment artifacts rather than per-run manual mutation.

Concept Anchor: Use this production reproducibility checklist:

- **Pin dependencies** so package resolution is deterministic.
- **Use immutable environment versions** so rollback means exact rollback.
- **Store environment definitions in source control** so changes are reviewable.
- **Link runs to commits and run IDs** so audits and incident reviews can reconstruct what happened.

If one of those controls is missing, reproducibility and rollback confidence both degrade quickly.

## Rationale Links
[]

---

# Question 154

## Identity
- status: current
- bank_question_id: batch_20260223_06::Q14
- version_id: batch_20260223_06::Q14::v5
- version_number: 5
- question_type: HotspotCodeCompletion
- section_number: 3
- subsection_refs: 3.1.5
- subsection_titles: Define parameters for a job
- change_reason: iter3_round2b_hotspot_rollback
- created_utc: 2026-03-07 11:12:02
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_answer_key.csv

## Stem
```yaml command: >- python train.py --epochs ___1___ --lr ___2___ inputs: epochs: 16 learning_rate: 0.001 ```. Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Pick the completion that enforces required behavior in pipeline and endpoint execution without unintended side effects.

## Selection Instruction
Select the correct option for each placeholder.

## Options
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

# Question 155

## Identity
- status: current
- bank_question_id: batch_20260223_06::Q15
- version_id: batch_20260223_06::Q15::v2
- version_number: 2
- question_type: DragDropReorder
- section_number: 3
- subsection_refs: 3.2.2|3.2.3
- subsection_titles: Create a pipeline | Pass data between steps in a pipeline
- change_reason: session25_gap_5_7_nonhard
- created_utc: 2026-03-05 08:57:47
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_answer_key.csv

## Stem
Arrange the component pipeline flow. Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Order steps by true dependency so each prerequisite is established before downstream actions and production exposure.

## Selection Instruction
Drag and drop all options into the correct order.

## Options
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

# Question 156

## Identity
- status: current
- bank_question_id: batch_20260223_06::Q16
- version_id: batch_20260223_06::Q16::v2
- version_number: 2
- question_type: DragDropMatching
- section_number: 3
- subsection_refs: 3.3.1
- subsection_titles: Define the signature in the MLmodel file
- change_reason: iter3_round3_weak_struct_gap4
- created_utc: 2026-03-08 11:48:26
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_answer_key.csv

## Stem
Match each inference concern to the signature benefit. Your team is operating this in an Azure ML workspace with strict reproducibility, governance, and deployment safety constraints. Choose the answer that satisfies dependency order, minimizes rollback risk, and preserves traceability across pipeline runs.

## Selection Instruction
Match each concept with its description.

## Options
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

# Question 157

## Identity
- status: current
- bank_question_id: batch_20260303_07::Q10
- version_id: batch_20260303_07::Q10::v2
- version_number: 2
- question_type: DragDropReorder
- section_number: 3
- subsection_refs: 3.2.2|3.2.3
- subsection_titles: Create a pipeline | Pass data between steps in a pipeline
- change_reason: iteration2_round8_strict_near_pass_conversion
- created_utc: 2026-03-04 21:56:31
- author: iteration2-round8-near-pass-conversion
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_07_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_07_answer_key.csv

## Stem
Arrange the release workflow for a reusable workspace pipeline that must preserve explicit data contracts, auditable promotion decisions, and compute-governance evidence before endpoint rollout.

## Selection Instruction
Drag and drop all options into the correct order.

## Options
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

# Question 158

## Identity
- status: current
- bank_question_id: batch_20260303_07::Q3
- version_id: batch_20260303_07::Q3::v1
- version_number: 1
- question_type: MultiSelect
- section_number: 3
- subsection_refs: 3.1.3|3.1.6
- subsection_titles: Configure an environment for a job run | Run a script as a job
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_07_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_07_answer_key.csv

## Stem
A model retraining job succeeds on Monday but fails on Thursday after a base image update; another team also cannot reproduce Monday results for incident review. Current job definition references a floating image tag and installs dependencies interactively before submission. You need deterministic reruns and auditable change history without blocking normal release cadence.

Which practices should be adopted?

## Selection Instruction
Select all that apply.

## Options
- A. Pin package versions and capture the environment definition in source control.
- B. Reference immutable environment versions in job definitions.
- C. Keep using floating tags and rely on notebook output screenshots as evidence.
- D. Require environment updates through reviewed pull requests.

## Correct
A;B;D

## Explanation
Correct Answer: A B D | Why Correct: Version-pinned, source-controlled, and immutable environment references make reruns deterministic while pull-request governance creates explicit change history for auditability. | Why Others Are Wrong: C preserves dependency drift and does not create a reproducible or reviewable operating model. | Concept Anchor: Environment reproducibility requires immutable references plus governance over definition changes.

## Rationale Links
[]

---

# Question 159

## Identity
- status: current
- bank_question_id: batch_20260303_07::Q4
- version_id: batch_20260303_07::Q4::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 3
- subsection_refs: 3.2.2|3.2.3
- subsection_titles: Create a pipeline | Pass data between steps in a pipeline
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_07_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_07_answer_key.csv

## Stem
A three-step training pipeline intermittently fails because feature engineering writes to a hard-coded folder and downstream steps infer paths from naming conventions. At the same time, the platform team must support component reuse across projects and enforce explicit data lineage for audits. You need a design that improves reliability without collapsing into a monolithic script.

Which approach is best?

## Selection Instruction
Select one answer.

## Options
- A. Merge all steps into one script so path assumptions no longer cross boundaries.
- B. Keep separate components, declare explicit outputs, and bind upstream outputs to downstream inputs in the pipeline graph.
- C. Keep hard-coded folders but add retries and longer timeouts to absorb transient issues.
- D. Run each step manually from notebooks so engineers can adjust paths per run.

## Correct
B

## Explanation
Correct Answer: B | Why Correct: Explicit component outputs and pipeline bindings remove fragile path inference while preserving modularity, reuse, and data lineage across projects. | Why Others Are Wrong: A sacrifices reuse and governance boundaries, C treats symptoms without fixing contracts, and D replaces automation with manual variance. | Concept Anchor: Reliable pipelines depend on explicit inter-step contracts instead of inferred filesystem conventions.

## Rationale Links
[]

---

# Question 160

## Identity
- status: current
- bank_question_id: batch_20260303_07::Q5
- version_id: batch_20260303_07::Q5::v1
- version_number: 1
- question_type: MultiSelect
- section_number: 3
- subsection_refs: 3.3.1
- subsection_titles: Define the signature in the MLmodel file
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_07_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_07_answer_key.csv

## Stem
A scoring endpoint receives payloads from two internal services and one partner integration. Recent incidents show malformed requests, swapped feature names, and incompatible output parsing in downstream systems. The team wants to reduce runtime failures while keeping pre-production checks lightweight and repeatable.

Which controls should be implemented?

## Selection Instruction
Select two answers.

## Options
- A. Define a model signature for expected input/output schema and validate sample payloads before deployment.
- B. Remove schema checks to reduce latency and let clients infer required fields from error responses.
- C. Add contract tests that fail release if payload fields/types diverge from the declared signature.
- D. Accept any JSON body and normalize fields at runtime with silent fallbacks.

## Correct
A;C

## Explanation
Correct Answer: A C | Why Correct: Declaring signature contracts and enforcing them through pre-deployment contract tests prevents malformed requests and downstream schema drift from reaching production. | Why Others Are Wrong: B and D increase runtime ambiguity and defer correctness to production failure paths. | Concept Anchor: MLmodel signatures are operational contracts that should be validated before release.

## Rationale Links
[]

---

# Question 161

## Identity
- status: current
- bank_question_id: batch_20260303_08::Q10
- version_id: batch_20260303_08::Q10::v6
- version_number: 6
- question_type: DragDropReorder
- section_number: 3
- subsection_refs: 3.1.3|3.1.4
- subsection_titles: Configure an environment for a job run | Track model training with MLflow in a job run
- change_reason: session24_nearpass_gap_le_4
- created_utc: 2026-03-05 01:41:56
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_answer_key.csv

## Stem
A regulated ML program must prove reproducibility and governance from environment definition through approved deployment. Arrange the release-hardening sequence so each step provides required evidence for downstream decisions. Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Order the steps by dependency so prerequisites are completed before downstream actions, and verify observability before production exposure.

## Selection Instruction
Drag and drop all options into the correct order.

## Options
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

# Question 162

## Identity
- status: current
- bank_question_id: batch_20260303_08::Q5
- version_id: batch_20260303_08::Q5::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 3
- subsection_refs: 3.2.2|3.2.3
- subsection_titles: Create a pipeline | Pass data between steps in a pipeline
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_answer_key.csv

## Stem
A pipeline currently writes feature files to hard-coded folders and downstream steps infer paths by naming conventions. The team needs reproducible runs across environments, explicit lineage, and easy component reuse in future projects.

Which design should replace the current approach?

## Selection Instruction
Select one answer.

## Options
- A. Keep hard-coded paths and add retries for intermittent failures.
- B. Merge all steps into one script to avoid inter-step contracts.
- C. Declare typed component outputs and bind them explicitly to downstream inputs.
- D. Run each stage manually from notebooks and copy outputs between folders.

## Correct
C

## Explanation
Correct Answer: C | Why Correct: Explicit typed outputs and bindings create deterministic inter-step contracts, improving lineage, portability, and component reuse across environments. | Why Others Are Wrong: A preserves fragile coupling, B removes modularity, and D replaces governed automation with manual variability. | Concept Anchor: Pipeline reliability depends on explicit data contracts rather than implicit path conventions.

## Rationale Links
[]

---

# Question 163

## Identity
- status: current
- bank_question_id: batch_20260303_08::Q6
- version_id: batch_20260303_08::Q6::v9
- version_number: 9
- question_type: MultiSelect
- section_number: 3
- subsection_refs: 3.3.3|3.3.1
- subsection_titles: Register an MLflow model | Define the signature in the MLmodel file
- change_reason: iter3_round1_td_retirement
- created_utc: 2026-03-07 11:05:18
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_answer_key.csv

## Stem
An ML platform can reproduce training metrics but downstream clients break due to request/response schema drift across model versions. Governance also requires rollback-ready lineage and policy-gated promotion. Which actions are best? Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Select all options that jointly satisfy the stated constraints, and exclude actions that weaken governance or repeatability.

## Selection Instruction
Select two answers.

## Options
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

# Question 164

## Identity
- status: current
- bank_question_id: batch_20260222_02::Q15
- version_id: batch_20260222_02::Q15::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 4
- subsection_refs: 4.1.1
- subsection_titles: Select and deploy a language model from the model catalog
- change_reason: session24_nearpass_gap_le_4
- created_utc: 2026-03-05 01:41:56
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_answer_key.csv

## Stem
A product team wants low-ops, API-based access to a foundation model with managed infrastructure and production-friendly defaults. Which option is best? Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Choose the single best option that satisfies all constraints and avoids creating downstream operational risk.

## Selection Instruction
Select one answer.

## Options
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

# Question 165

## Identity
- status: current
- bank_question_id: batch_20260222_02::Q16
- version_id: batch_20260222_02::Q16::v3
- version_number: 3
- question_type: SingleSelect
- section_number: 4
- subsection_refs: 4.1.2
- subsection_titles: Compare language models using benchmarks
- change_reason: iter3_round1_td_retirement
- created_utc: 2026-03-07 11:05:18
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_answer_key.csv

## Stem
You are selecting among several instruction-tuned models for summarization and QA. Which evidence should drive the initial shortlist? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.

## Selection Instruction
Select one answer.

## Options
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
