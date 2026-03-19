# 05 Questions Deactivated Versions (Part 2/4)

- records in this file: 95
- status bucket: deactivated_version

---

# Question 316

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_01::Q10
- version_id: batch_20260223_01::Q10::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.3.2
- subsection_titles: Define the search space
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_answer_key.csv

## Stem
You are tuning a gradient-boosted model under a strict compute budget. Validation AUC has high variance across data slices, and prior runs show that learning-rate sensitivity strongly affects generalization. A teammate proposes this sweep config for learning rate:

`{choice: [0.001]}`

What is the main issue with this design?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. It removes search diversity and behaves like fixed training.
- B. It typically causes overfitting.
- C. It is invalid because learning rate must be integer.
- D. It forces Bayesian sampling only.

## Correct
A

## Explanation
Correct Answer: A | Why Correct: A one value choice collapses search and removes tuning value. | Why Others Are Wrong: A is false C is not guaranteed and D is unrelated. | Concept Anchor: Search space quality drives sweep effectiveness.

## Rationale Links
[]

---

# Question 317

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_01::Q11
- version_id: batch_20260223_01::Q11::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 3
- subsection_refs: 3.1.1|3.1.5
- subsection_titles: Consume data in a job | Define parameters for a job
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_answer_key.csv

## Stem
A command job must read an input folder supplied at runtime. Which command pattern is correct?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. `python train.py --data ./.azureml`
- B. `python train.py --data ${{inputs.training_data}}`
- C. `python train.py --data azureml://datastores/default`
- D. `python train.py --data /tmp/static/path`

## Correct
B

## Explanation
Correct Answer: B | Why Correct: Using `${{inputs.name}}` passes runtime data inputs into job commands correctly. | Why Others Are Wrong: B is static C is not a consumable local path and D is irrelevant. | Concept Anchor: Parameterized data consumption in command jobs.

## Rationale Links
[]

---

# Question 318

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_01::Q12
- version_id: batch_20260223_01::Q12::v1
- version_number: 1
- question_type: MultiSelect
- section_number: 3
- subsection_refs: 3.1.3
- subsection_titles: Configure an environment for a job run
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_answer_key.csv

## Stem
What is the best way to improve reproducibility of Azure ML jobs?

## Selection Instruction
Select all that apply.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Install latest packages interactively before each run; this partially addresses version environment reference but misses one required constraint. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.
- B. Version the environment and reference that version in jobs. with traceability controls and rollback readiness.
- C. Store environment YAML in source control. with monitored quality gates and governance checks.
- D. Pin package versions in the environment definition. with explicit validation checkpoints and operational safeguards.

## Correct
B;C;D

## Explanation
Correct Answer: B C D | Why Correct: Pinning versioning and source control together create reproducible environments. | Why Others Are Wrong: C is non repeatable and bypasses governed environment definitions. | Concept Anchor: Environment reproducibility practices.

## Rationale Links
[]

---

# Question 319

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_01::Q12
- version_id: batch_20260223_01::Q12::v2
- version_number: 2
- question_type: MultiSelect
- section_number: 3
- subsection_refs: 3.1.3
- subsection_titles: Configure an environment for a job run
- change_reason: iter3_round4_ssms_residual_closeout
- created_utc: 2026-03-08 11:49:26
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_answer_key.csv

## Stem
What is the best way to improve reproducibility of Azure ML jobs? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk.

## Selection Instruction
Select all that apply.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Install latest packages interactively before each run; this partially addresses version environment reference but misses one required constraint. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.
- B. Version the environment and reference that version in jobs. with traceability controls and rollback readiness.
- C. Store environment YAML in source control. with monitored quality gates and governance checks.
- D. Pin package versions in the environment definition. with explicit validation checkpoints and operational safeguards.

## Correct
B;C;D

## Explanation
Correct Answer: B C D | Why Correct: Pinning versioning and source control together create reproducible environments. | Why Others Are Wrong: C is non repeatable and bypasses governed environment definitions. | Concept Anchor: Environment reproducibility practices.

## Rationale Links
[]

---

# Question 320

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_01::Q12
- version_id: batch_20260223_01::Q12::v3
- version_number: 3
- question_type: MultiSelect
- section_number: 3
- subsection_refs: 3.1.3
- subsection_titles: Configure an environment for a job run
- change_reason: iter3_round5_lowparallel_residual_closeout
- created_utc: 2026-03-08 11:52:30
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_answer_key.csv

## Stem
What is the best way to improve reproducibility of Azure ML jobs? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk.

## Selection Instruction
Select all that apply.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Install latest packages interactively before each run; this partially addresses version environment reference but misses one required constraint. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.
- B. Version the environment and reference that version in jobs. with traceability controls and rollback readiness.
- C. Store environment YAML in source control. with monitored quality gates and governance checks.
- D. Pin package versions in the environment definition. with explicit validation checkpoints and operational safeguards.

## Correct
B;C;D

## Explanation
Correct Answer: B C D | Why Correct: Pinning versioning and source control together create reproducible environments. | Why Others Are Wrong: C is non repeatable and bypasses governed environment definitions. | Concept Anchor: Environment reproducibility practices.

## Rationale Links
[]

---

# Question 321

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_01::Q12
- version_id: batch_20260223_01::Q12::v4
- version_number: 4
- question_type: MultiSelect
- section_number: 3
- subsection_refs: 3.1.3
- subsection_titles: Configure an environment for a job run
- change_reason: iter3_round6_final12_closeout
- created_utc: 2026-03-08 11:54:01
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_answer_key.csv

## Stem
What is the best way to improve reproducibility of Azure ML jobs? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk. Decisions must remain valid across CI/CD promotion gates, rollback drills, and compliance audits.

## Selection Instruction
Select all that apply.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Install latest packages interactively before each run; this partially addresses version environment reference but misses one required constraint. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.
- B. Version the environment and reference that version in jobs. with traceability controls and rollback readiness.
- C. Store environment YAML in source control. with monitored quality gates and governance checks.
- D. Pin package versions in the environment definition. with explicit validation checkpoints and operational safeguards.

## Correct
B;C;D

## Explanation
Correct Answer: B C D | Why Correct: Pinning versioning and source control together create reproducible environments. | Why Others Are Wrong: C is non repeatable and bypasses governed environment definitions. | Concept Anchor: Environment reproducibility practices.

## Rationale Links
[]

---

# Question 322

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_01::Q13
- version_id: batch_20260223_01::Q13::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 3
- subsection_refs: 3.2.2|3.2.3
- subsection_titles: Create a pipeline | Pass data between steps in a pipeline
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_answer_key.csv

## Stem
A pipeline breaks after component refactoring because paths are implicitly shared. What should you do?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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

# Question 323

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_01::Q13
- version_id: batch_20260223_01::Q13::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 3
- subsection_refs: 3.2.2|3.2.3
- subsection_titles: Create a pipeline | Pass data between steps in a pipeline
- change_reason: session25_gap_5_7_nonhard
- created_utc: 2026-03-05 08:57:47
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_answer_key.csv

## Stem
A pipeline breaks after component refactoring because paths are implicitly shared. What should you do? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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

# Question 324

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_01::Q14
- version_id: batch_20260223_01::Q14::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 3
- subsection_refs: 3.3.1
- subsection_titles: Define the signature in the MLmodel file
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_answer_key.csv

## Stem
Consumers often send wrong column types to your endpoint. Which artifact helps catch this mismatch earlier?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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

# Question 325

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_01::Q14
- version_id: batch_20260223_01::Q14::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 3
- subsection_refs: 3.3.1
- subsection_titles: Define the signature in the MLmodel file
- change_reason: session25_gap_5_7_nonhard
- created_utc: 2026-03-05 08:57:47
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_answer_key.csv

## Stem
Consumers often send wrong column types to your endpoint. Which artifact helps catch this mismatch earlier? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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

# Question 326

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_01::Q15
- version_id: batch_20260223_01::Q15::v1
- version_number: 1
- question_type: HotspotCodeCompletion
- section_number: 3
- subsection_refs: 3.1.5
- subsection_titles: Define parameters for a job
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_answer_key.csv

## Stem
```yaml
command: >-
  python train.py --epochs ___1___ --lr ___2___
inputs:
  epochs: 10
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
Correct Answer: ___1___=A ___2___=B | Why Correct: Job command placeholders must reference input parameters through `${{inputs.*}}`. | Why Others Are Wrong: Output placeholders and unrelated inputs do not map to provided values. | Concept Anchor: Correct YAML parameter substitution.

## Rationale Links
[]

---

# Question 327

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_01::Q15
- version_id: batch_20260223_01::Q15::v2
- version_number: 2
- question_type: HotspotCodeCompletion
- section_number: 3
- subsection_refs: 3.1.5
- subsection_titles: Define parameters for a job
- change_reason: iteration2_missing_options_payload_repair
- created_utc: 2026-03-04 21:40:45
- author: iteration2-missing-options-fix
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_answer_key.csv

## Stem
```yaml
command: >-
  python train.py --epochs ___1___ --lr ___2___
inputs:
  epochs: 10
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
Correct Answer: ___1___=A ___2___=B | Why Correct: Job command placeholders must reference input parameters through `${{inputs.*}}`. | Why Others Are Wrong: Output placeholders and unrelated inputs do not map to provided values. | Concept Anchor: Correct YAML parameter substitution.

## Rationale Links
[]

---

# Question 328

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_01::Q15
- version_id: batch_20260223_01::Q15::v3
- version_number: 3
- question_type: HotspotCodeCompletion
- section_number: 3
- subsection_refs: 3.1.5
- subsection_titles: Define parameters for a job
- change_reason: session24_nearpass_gap_le_4
- created_utc: 2026-03-05 01:41:56
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_answer_key.csv

## Stem
```yaml command: >- python train.py --epochs ___1___ --lr ___2___ inputs: epochs: 10 learning_rate: 0.001 ```. Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Pick the completion that enforces required behavior in pipeline and endpoint execution without unintended side effects.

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
Correct Answer: ___1___=A ___2___=B | Why Correct: Job command placeholders must reference input parameters through `${{inputs.*}}`. | Why Others Are Wrong: Output placeholders and unrelated inputs do not map to provided values. | Concept Anchor: Correct YAML parameter substitution.

## Rationale Links
[]

---

# Question 329

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_01::Q15
- version_id: batch_20260223_01::Q15::v4
- version_number: 4
- question_type: HotspotCodeCompletion
- section_number: 3
- subsection_refs: 3.1.5
- subsection_titles: Define parameters for a job
- change_reason: iter3_round2_td_retirement_hotspot
- created_utc: 2026-03-07 11:11:04
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_answer_key.csv

## Stem
```yaml command: >- python train.py --epochs ___1___ --lr ___2___ inputs: epochs: 10 learning_rate: 0.001 ```. Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Pick the completion that enforces required behavior in pipeline and endpoint execution without unintended side effects.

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
Correct Answer: ___1___=A ___2___=B | Why Correct: Job command placeholders must reference input parameters through `${{inputs.*}}`. | Why Others Are Wrong: Output placeholders and unrelated inputs do not map to provided values. | Concept Anchor: Correct YAML parameter substitution.

## Rationale Links
[]

---

# Question 330

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_01::Q16
- version_id: batch_20260223_01::Q16::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 4
- subsection_refs: 4.1.1
- subsection_titles: Select and deploy a language model from the model catalog
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_answer_key.csv

## Stem
You want managed hosting for a chat model with enterprise controls and minimal infrastructure management. Which option is best?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Deploy from model catalog to a managed online endpoint with governance controls.
- B. Host only on self-managed VMs and control scaling manually.
- C. Use a batch endpoint as the primary runtime for interactive chat traffic.
- D. Store prompts externally and skip formal model-serving deployment.

## Correct
A

## Explanation
Correct Answer: A | Why Correct: Managed model catalog deployment provides enterprise controls with reduced ops burden. | Why Others Are Wrong: B increases operational toil and C and D do not satisfy interactive serving goals. | Concept Anchor: Managed language model deployment choices.

## Rationale Links
[]

---

# Question 331

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_01::Q16
- version_id: batch_20260223_01::Q16::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 4
- subsection_refs: 4.1.1
- subsection_titles: Select and deploy a language model from the model catalog
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:30:10
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_answer_key.csv

## Stem
A team needs production hosting for a chat model with enterprise authentication, managed scaling, traffic controls, and minimal infrastructure maintenance. They also need versioned model governance for controlled upgrades. Which option best fits this requirement?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Deploy from model catalog to a managed online endpoint with governance controls.
- B. Host only on self-managed VMs and control scaling manually.
- C. Use a batch endpoint as the primary runtime for interactive chat traffic.
- D. Store prompts externally and skip formal model-serving deployment.

## Correct
A

## Explanation
Correct Answer: A | Why Correct: Managed online endpoint deployment from catalog models provides enterprise controls with minimal infrastructure overhead and version governance. | Why Others Are Wrong: VM-only or batch-first alternatives do not match interactive managed hosting requirements. | Concept Anchor: Managed model hosting in Azure ML.

## Rationale Links
[]

---

# Question 332

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_01::Q17
- version_id: batch_20260223_01::Q17::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 4
- subsection_refs: 4.2.2|4.2.5
- subsection_titles: Define and track prompt variants | Use tracing to evaluate your flow
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_answer_key.csv

## Stem
You are comparing two prompt variants and need a fair experiment. Which setup is best?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Change model deployment and prompts at the same time.
- B. Keep model settings fixed and compare prompt traces on the same test set.
- C. Use one anecdotal example per prompt.
- D. Disable tracing to simplify logs.

## Correct
B

## Explanation
Correct Answer: B | Why Correct: Holding model settings constant isolates prompt effects and tracing supports fair comparison. | Why Others Are Wrong: A introduces confounding changes and C and D weaken evaluation evidence. | Concept Anchor: Prompt variant experiment design.

## Rationale Links
[]

---

# Question 333

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_01::Q18
- version_id: batch_20260223_01::Q18::v1
- version_number: 1
- question_type: MultiSelect
- section_number: 4
- subsection_refs: 4.3.1
- subsection_titles: Prepare data for RAG, including cleaning, chunking, and embedding
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_answer_key.csv

## Stem
Which preparation tasks should be completed before retrieval testing?

## Selection Instruction
Select two answers.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Clean text and remove boilerplate noise.
- B. Chunk documents and preserve metadata per chunk.
- C. Skip embeddings and rely only on random sampling.
- D. Remove all source identifiers.

## Correct
A;B

## Explanation
Correct Answer: A B | Why Correct: Cleaning and chunking with metadata are prerequisite RAG preparation steps. | Why Others Are Wrong: C and D degrade retrieval quality and traceability. | Concept Anchor: RAG data preparation pipeline.

## Rationale Links
[]

---

# Question 334

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_01::Q19
- version_id: batch_20260223_01::Q19::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 4
- subsection_refs: 4.3.3
- subsection_titles: Configure an Azure AI Search-based index store
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_answer_key.csv

## Stem
You need vector similarity plus filtering by `region`. Which index design is correct?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Store metadata externally and keep index schema minimal.
- B. Use vector search only and apply filters in prompt text.
- C. Create vector fields and mark `region` as filterable.
- D. Disable schema fields to improve ingestion speed.

## Correct
C

## Explanation
Correct Answer: C | Why Correct: Vector field plus filterable metadata enables similarity retrieval with structured constraints. | Why Others Are Wrong: B pushes filtering to prompts C fragments metadata and D removes needed schema. | Concept Anchor: Azure AI Search vector index design.

## Rationale Links
[]

---

# Question 335

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_01::Q2
- version_id: batch_20260223_01::Q2::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 1
- subsection_refs: 1.1.2
- subsection_titles: Determine the compute specifications for machine learning workloads
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_answer_key.csv

## Stem
Data scientists need interactive notebooks during work hours and autoscaling GPU training at night. Which design is best?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. A single typically-on GPU compute instance for every workload.
- B. A managed online endpoint for notebook execution.
- C. One autoscaling cluster for notebooks and training together.
- D. A compute instance for development plus a separate autoscaling cluster for jobs.

## Correct
D

## Explanation
Correct Answer: D | Why Correct: Separate interactive and batch compute matches latency and cost goals. | Why Others Are Wrong: A overpays and under-scales B hurts notebook UX and D is not for notebook compute. | Concept Anchor: Fit compute type to workload behavior.

## Rationale Links
[]

---

# Question 336

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_01::Q20
- version_id: batch_20260223_01::Q20::v1
- version_number: 1
- question_type: MultiSelect
- section_number: 4
- subsection_refs: 4.4.3
- subsection_titles: Run a fine-tuning job
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_answer_key.csv

## Stem
Which actions are most appropriate when validation loss increases while training loss keeps decreasing?

## Selection Instruction
Select all that apply.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Increase regularization and monitor validation metrics.
- B. Ignore validation loss and optimize only training loss.
- C. Reduce epochs or add early stopping.
- D. Evaluate checkpoint quality and stop when generalization degrades.

## Correct
A;C;D

## Explanation
Correct Answer: A C D | Why Correct: Overfitting response includes regularization validation monitoring and stopping criteria. | Why Others Are Wrong: C ignores generalization and risks poor deployment quality. | Concept Anchor: Fine tuning diagnostics and mitigation.

## Rationale Links
[]

---

# Question 337

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_01::Q3
- version_id: batch_20260223_01::Q3::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 1
- subsection_refs: 1.2.2
- subsection_titles: Create and manage datastores
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_answer_key.csv

## Stem
Security policy disallows embedded credentials in YAML files. Jobs must access ADLS Gen2 from Azure ML. Which datastore approach is preferred?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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

# Question 338

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_01::Q4
- version_id: batch_20260223_01::Q4::v1
- version_number: 1
- question_type: YesNo
- section_number: 1
- subsection_refs: 1.2.4
- subsection_titles: Set up Git integration for source control
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_answer_key.csv

## Stem
You have the following goal:
Ensure every production model can be traced to an exact reviewed code version.

Proposed solution:
Require pull requests for training code and log the commit SHA in run metadata.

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
Correct Answer: Yes | Why Correct: PR review plus commit SHA logging provides traceable code lineage for model runs. | Why Others Are Wrong: No is incorrect because the proposal directly satisfies traceability requirements. | Concept Anchor: Source control traceability for ML assets.

## Rationale Links
[]

---

# Question 339

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_01::Q6
- version_id: batch_20260223_01::Q6::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.1.5
- subsection_titles: Evaluate an automated machine learning run, including responsible AI guidelines
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_answer_key.csv

## Stem
A model raises overall accuracy but worsens false negative rate for one demographic group. What is the best next step?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Remove subgroup identifiers and skip subgroup fairness review.
- B. Promote immediately because aggregate accuracy improved.
- C. Run subgroup fairness evaluation and gate promotion on subgroup outcomes.
- D. Increase training epochs and approve release without subgroup checks.

## Correct
C

## Explanation
Correct Answer: C | Why Correct: Responsible AI requires subgroup performance review before promotion decisions. | Why Others Are Wrong: A skips fairness checks and C and D do not address group disparity risk. | Concept Anchor: Responsible evaluation beyond global metrics.

## Rationale Links
[]

---

# Question 340

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_01::Q6
- version_id: batch_20260223_01::Q6::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.1.5
- subsection_titles: Evaluate an automated machine learning run, including responsible AI guidelines
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:03:51
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_answer_key.csv

## Stem
A model raises aggregate accuracy but increases false negatives for one demographic subgroup. You must satisfy promotion governance, evaluate fairness risk, and avoid deploying a model that harms subgroup outcomes despite headline gains. What is the best next step?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Remove subgroup identifiers and skip subgroup fairness review.
- B. Promote immediately because aggregate accuracy improved.
- C. Run subgroup fairness evaluation and gate promotion on subgroup outcomes.
- D. Increase training epochs and approve release without subgroup checks.

## Correct
C

## Explanation
Correct Answer: C | Why Correct: Responsible AI requires subgroup performance review before promotion decisions. | Why Others Are Wrong: A skips fairness checks and C and D do not address group disparity risk. | Concept Anchor: Responsible evaluation beyond global metrics.

## Rationale Links
[]

---

# Question 341

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_01::Q8
- version_id: batch_20260223_01::Q8::v1
- version_number: 1
- question_type: DragDropReorder
- section_number: 2
- subsection_refs: 2.3.1|2.3.2|2.3.3|2.3.4
- subsection_titles: Select a sampling method | Define the search space | Define the primary metric | Define early termination options
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_answer_key.csv

## Stem
Arrange the hyperparameter sweep design sequence.

## Selection Instruction
Drag and drop all options into the correct order.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Select sampling strategy. with explicit validation, observability evidence, and rollback checkpoints.
- B. Define parameter search space. with explicit validation, observability evidence, and rollback checkpoints.
- C. Set optimization metric and objective direction. with explicit validation, observability evidence, and rollback checkpoints.
- D. Configure early termination policy. with explicit validation, observability evidence, and rollback checkpoints.
- E. Submit sweep run. with explicit validation, observability evidence, and rollback checkpoints.

## Correct
A>B>C>D>E

## Explanation
Correct Answer: A>B>C>D>E | Why Correct: Define sampling then search space then objective then termination before running sweep. | Why Others Are Wrong: Other orders can misconfigure optimization intent or policy timing. | Concept Anchor: Hyperparameter sweep design sequence.

## Rationale Links
[]

---

# Question 342

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_01::Q8
- version_id: batch_20260223_01::Q8::v2
- version_number: 2
- question_type: DragDropReorder
- section_number: 2
- subsection_refs: 2.3.1|2.3.2|2.3.3|2.3.4
- subsection_titles: Select a sampling method | Define the search space | Define the primary metric | Define early termination options
- change_reason: iter3_round5_lowparallel_residual_closeout
- created_utc: 2026-03-08 11:52:30
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_answer_key.csv

## Stem
Arrange the hyperparameter sweep design sequence. Assume production controls require validation gates, observability, and rollback readiness at each step.

## Selection Instruction
Drag and drop all options into the correct order.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Select sampling strategy. with explicit validation, observability evidence, and rollback checkpoints.
- B. Define parameter search space. with explicit validation, observability evidence, and rollback checkpoints.
- C. Set optimization metric and objective direction. with explicit validation, observability evidence, and rollback checkpoints.
- D. Configure early termination policy. with explicit validation, observability evidence, and rollback checkpoints.
- E. Submit sweep run. with explicit validation, observability evidence, and rollback checkpoints.

## Correct
A>B>C>D>E

## Explanation
Correct Answer: A>B>C>D>E | Why Correct: Define sampling then search space then objective then termination before running sweep. | Why Others Are Wrong: Other orders can misconfigure optimization intent or policy timing. | Concept Anchor: Hyperparameter sweep design sequence.

## Rationale Links
[]

---

# Question 343

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_01::Q9
- version_id: batch_20260223_01::Q9::v1
- version_number: 1
- question_type: DragDropMatching
- section_number: 2
- subsection_refs: 2.2.4
- subsection_titles: Retrieve features from a feature store to train a model
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_answer_key.csv

## Stem
Match each feature-store concept with its description.

## Selection Instruction
Match each concept with its description.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### Items
- A. Feature retrieval specification
- B. Point-in-time join
- C. Offline feature dataset
### Targets
- 1. Defines entities, keys, and lookup rules for feature retrieval
- 2. Uses event-time aligned values to prevent temporal leakage
- 3. Materializes reproducible training data for offline model development

## Correct
A-1;B-2;C-3

## Explanation
Correct Answer: A-1 B-2 C-3 | Why Correct: Retrieval spec defines lookup rules point in time join prevents leakage and offline set supports training. | Why Others Are Wrong: Swapped mappings break feature semantics and temporal correctness. | Concept Anchor: Feature store retrieval concepts.

## Rationale Links
[]

---

# Question 344

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_01::Q9
- version_id: batch_20260223_01::Q9::v2
- version_number: 2
- question_type: DragDropMatching
- section_number: 2
- subsection_refs: 2.2.4
- subsection_titles: Retrieve features from a feature store to train a model
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:18:03
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_answer_key.csv

## Stem
A feature-store rollout must preserve point-in-time correctness, reproducible training datasets, and explicit lookup rules across evolving entities and event timestamps. Match each feature-store concept to the description that best captures its role in preventing leakage and maintaining training consistency.

## Selection Instruction
Match each concept with its description.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### Items
- A. Feature retrieval specification
- B. Point-in-time join
- C. Offline feature dataset
### Targets
- 1. Defines entities, keys, and lookup rules for feature retrieval
- 2. Uses event-time aligned values to prevent temporal leakage
- 3. Materializes reproducible training data for offline model development

## Correct
A-1;B-2;C-3

## Explanation
Correct Answer: A-1;B-2;C-3 | Why Correct: Retrieval specifications define lookup logic, point-in-time joins prevent temporal leakage, and offline feature datasets provide reproducible training inputs. | Why Others Are Wrong: Swapped mappings break temporal correctness and feature-lineage semantics. | Concept Anchor: Feature-store retrieval integrity for model training.

## Rationale Links
[]

---

# Question 345

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_01::Q9
- version_id: batch_20260223_01::Q9::v3
- version_number: 3
- question_type: DragDropMatching
- section_number: 2
- subsection_refs: 2.2.4
- subsection_titles: Retrieve features from a feature store to train a model
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:25:13
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_answer_key.csv

## Stem
A feature-store rollout must preserve point-in-time correctness, reproducible training datasets, and explicit lookup rules across evolving entities and event timestamps while keeping lineage review-ready. Match each feature-store concept to the description that best captures its role in preventing leakage and maintaining training consistency.

## Selection Instruction
Match each concept with its description.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### Items
- A. Feature retrieval specification
- B. Point-in-time join
- C. Offline feature dataset
### Targets
- 1. Defines entities, keys, and lookup rules for feature retrieval
- 2. Uses event-time aligned values to prevent temporal leakage
- 3. Materializes reproducible training data for offline model development

## Correct
A-1;B-2;C-3

## Explanation
Correct Answer: A-1;B-2;C-3 | Why Correct: Retrieval specs define lookup logic, point-in-time joins preserve temporal correctness, and offline feature datasets support reproducible training inputs. | Why Others Are Wrong: Swapped mappings break leakage control and feature-lineage semantics. | Concept Anchor: Feature-store retrieval integrity.

## Rationale Links
[]

---

# Question 346

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_01::Q9
- version_id: batch_20260223_01::Q9::v4
- version_number: 4
- question_type: DragDropMatching
- section_number: 2
- subsection_refs: 2.2.4
- subsection_titles: Retrieve features from a feature store to train a model
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:30:10
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_answer_key.csv

## Stem
A feature-store rollout must prevent leakage, preserve event-time correctness, and keep training datasets reproducible for audits. Match each feature-store concept to the description that best captures its primary governance and correctness role.

## Selection Instruction
Match each concept with its description.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### Items
- A. Feature retrieval specification
- B. Point-in-time join
- C. Offline feature dataset
### Targets
- 1. Defines entities, keys, and lookup rules for feature retrieval
- 2. Uses event-time aligned values to prevent temporal leakage
- 3. Materializes reproducible training data for offline model development

## Correct
A-1;B-2;C-3

## Explanation
Correct Answer: A-1;B-2;C-3 | Why Correct: Retrieval spec defines lookup semantics, point-in-time joins prevent leakage, and offline datasets preserve reproducible training context. | Why Others Are Wrong: Incorrect pairings break governance and temporal correctness intent. | Concept Anchor: Feature-store leakage prevention.

## Rationale Links
[]

---

# Question 347

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_02::Q10
- version_id: batch_20260223_02::Q10::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.3.3
- subsection_titles: Define the primary metric
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_answer_key.csv

## Stem
You are selecting the primary metric for an AutoML fraud classifier where positives are 0.8% of transactions. Compliance requires minimizing missed fraud cases, and operations can tolerate a moderate increase in manual reviews. If you optimize only for `accuracy`, what is the main risk?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Accuracy can hide poor minority-class detection.
- B. Accuracy is unsupported for classification.
- C. Accuracy typically causes overfitting.
- D. Accuracy can only be used with regression.

## Correct
A

## Explanation
Correct Answer: A | Why Correct: Accuracy may look high while minority fraud cases are still missed in imbalanced data. | Why Others Are Wrong: B C and D are factually incorrect statements about accuracy. | Concept Anchor: Metric choice under class imbalance.

## Rationale Links
[]

---

# Question 348

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_02::Q11
- version_id: batch_20260223_02::Q11::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 3
- subsection_refs: 3.1.1
- subsection_titles: Consume data in a job
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_answer_key.csv

## Stem
A command job must read tabular input from a registered data asset path provided at submission time. Which approach is correct?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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

# Question 349

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_02::Q12
- version_id: batch_20260223_02::Q12::v1
- version_number: 1
- question_type: MultiSelect
- section_number: 3
- subsection_refs: 3.1.3|3.1.6
- subsection_titles: Configure an environment for a job run | Run a script as a job
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_answer_key.csv

## Stem
Which practices improve reproducibility for scheduled training jobs?

## Selection Instruction
Select two answers.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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

# Question 350

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_02::Q12
- version_id: batch_20260223_02::Q12::v2
- version_number: 2
- question_type: MultiSelect
- section_number: 3
- subsection_refs: 3.1.3|3.1.6
- subsection_titles: Configure an environment for a job run | Run a script as a job
- change_reason: iteration2_missing_options_payload_repair
- created_utc: 2026-03-04 21:40:45
- author: iteration2-missing-options-fix
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_answer_key.csv

## Stem
Which practices improve reproducibility for scheduled training jobs?

## Selection Instruction
Select two answers.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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

# Question 351

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_02::Q13
- version_id: batch_20260223_02::Q13::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 3
- subsection_refs: 3.2.2|3.2.3
- subsection_titles: Create a pipeline | Pass data between steps in a pipeline
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_answer_key.csv

## Stem
Pipeline step B intermittently fails because it assumes step A output folder naming convention. What is the best fix?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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

# Question 352

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_02::Q13
- version_id: batch_20260223_02::Q13::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 3
- subsection_refs: 3.2.2|3.2.3
- subsection_titles: Create a pipeline | Pass data between steps in a pipeline
- change_reason: session25_gap_5_7_nonhard
- created_utc: 2026-03-05 08:57:47
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_answer_key.csv

## Stem
Pipeline step B intermittently fails because it assumes step A output folder naming convention. What is the best fix? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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

# Question 353

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_02::Q14
- version_id: batch_20260223_02::Q14::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 3
- subsection_refs: 3.3.1
- subsection_titles: Define the signature in the MLmodel file
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_answer_key.csv

## Stem
What is the primary benefit of a model signature in MLflow when deploying inference services?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. It creates a datastore connection.
- B. It increases endpoint throughput automatically.
- C. It manages autoscaling rules.
- D. It validates expected input/output schema at scoring time.

## Correct
D

## Explanation
Correct Answer: D | Why Correct: Signatures define expected schema and can reject malformed scoring requests early. | Why Others Are Wrong: B C and D are unrelated to I/O schema validation. | Concept Anchor: MLflow model signature value.

## Rationale Links
[]

---

# Question 354

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_02::Q15
- version_id: batch_20260223_02::Q15::v1
- version_number: 1
- question_type: HotspotCodeCompletion
- section_number: 3
- subsection_refs: 3.1.5
- subsection_titles: Define parameters for a job
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_answer_key.csv

## Stem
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
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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
Correct Answer: ___1___=A ___2___=B | Why Correct: Input placeholders must map to declared `${{inputs.*}}` values in job command definitions. | Why Others Are Wrong: Output references and unrelated inputs do not bind the required parameters. | Concept Anchor: Parameter substitution in Azure ML job YAML.

## Rationale Links
[]

---

# Question 355

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_02::Q16
- version_id: batch_20260223_02::Q16::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 4
- subsection_refs: 4.1.1
- subsection_titles: Select and deploy a language model from the model catalog
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_answer_key.csv

## Stem
You need enterprise-managed API serving for a foundation model with minimal infrastructure work. Which path is best?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Deploy a supported catalog model to a managed endpoint.
- B. Build custom GPU VM serving stack for every team; this can help with deploy supported catalog but does not fully satisfy the required constraints.
- C. Use batch endpoints for conversational real-time use; this can help with deploy supported catalog but does not fully satisfy the required constraints.
- D. Skip deployment and call local files; this can help with deploy supported catalog but does not fully satisfy the required constraints.

## Correct
A

## Explanation
Correct Answer: A | Why Correct: Managed catalog deployment provides production-ready serving with lower operations overhead. | Why Others Are Wrong: B adds heavy ops burden and C and D do not fit real-time managed serving needs. | Concept Anchor: Model catalog deployment strategy.

## Rationale Links
[]

---

# Question 356

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_02::Q16
- version_id: batch_20260223_02::Q16::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 4
- subsection_refs: 4.1.1
- subsection_titles: Select and deploy a language model from the model catalog
- change_reason: session25_gap_5_7_nonhard
- created_utc: 2026-03-05 08:57:47
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_answer_key.csv

## Stem
You need enterprise-managed API serving for a foundation model with minimal infrastructure work. Which path is best? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Deploy a supported catalog model to a managed endpoint.
- B. Build custom GPU VM serving stack for every team; this can help with deploy supported catalog but does not fully satisfy the required constraints.
- C. Use batch endpoints for conversational real-time use; this can help with deploy supported catalog but does not fully satisfy the required constraints.
- D. Skip deployment and call local files; this can help with deploy supported catalog but does not fully satisfy the required constraints.

## Correct
A

## Explanation
Correct Answer: A | Why Correct: Managed catalog deployment provides production-ready serving with lower operations overhead. | Why Others Are Wrong: B adds heavy ops burden and C and D do not fit real-time managed serving needs. | Concept Anchor: Model catalog deployment strategy.

## Rationale Links
[]

---

# Question 357

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_02::Q17
- version_id: batch_20260223_02::Q17::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 4
- subsection_refs: 4.2.2|4.2.5
- subsection_titles: Define and track prompt variants | Use tracing to evaluate your flow
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_answer_key.csv

## Stem
You are testing two prompt templates. Which setup produces the fairest comparison?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Evaluate with a single hand-picked prompt input.
- B. Keep model and generation parameters fixed, then compare trace outcomes.
- C. Change model and prompt together for each run.
- D. Disable trace capture to reduce cost.

## Correct
B

## Explanation
Correct Answer: B | Why Correct: Fixing model parameters isolates prompt impact and tracing enables evidence-based comparison. | Why Others Are Wrong: B introduces confounds and C and D weaken evaluation quality. | Concept Anchor: Prompt variant experimentation discipline.

## Rationale Links
[]

---

# Question 358

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_02::Q18
- version_id: batch_20260223_02::Q18::v1
- version_number: 1
- question_type: MultiSelect
- section_number: 4
- subsection_refs: 4.3.1
- subsection_titles: Prepare data for RAG, including cleaning, chunking, and embedding
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_answer_key.csv

## Stem
Which tasks are required before building retrieval evaluation sets?

## Selection Instruction
Select all that apply.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Chunk content with metadata retained. with explicit validation checkpoints and operational safeguards.
- B. Remove document provenance identifiers; this partially addresses chunk content with but misses one required constraint.
- C. Clean and normalize source text. with monitored quality gates and governance checks.
- D. Generate embeddings for indexed chunks. with explicit validation checkpoints and operational safeguards.

## Correct
A;C;D

## Explanation
Correct Answer: A C D | Why Correct: RAG prep needs cleaned text, chunk metadata, and embeddings for effective retrieval tests. | Why Others Are Wrong: C harms provenance and downstream analysis. | Concept Anchor: RAG preparation prerequisites.

## Rationale Links
[]

---

# Question 359

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_02::Q18
- version_id: batch_20260223_02::Q18::v2
- version_number: 2
- question_type: MultiSelect
- section_number: 4
- subsection_refs: 4.3.1
- subsection_titles: Prepare data for RAG, including cleaning, chunking, and embedding
- change_reason: iter3_round4_ssms_residual_closeout
- created_utc: 2026-03-08 11:49:26
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_answer_key.csv

## Stem
Which tasks are required before building retrieval evaluation sets? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk.

## Selection Instruction
Select all that apply.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Chunk content with metadata retained. with explicit validation checkpoints and operational safeguards.
- B. Remove document provenance identifiers; this partially addresses chunk content with but misses one required constraint.
- C. Clean and normalize source text. with monitored quality gates and governance checks.
- D. Generate embeddings for indexed chunks. with explicit validation checkpoints and operational safeguards.

## Correct
A;C;D

## Explanation
Correct Answer: A C D | Why Correct: RAG prep needs cleaned text, chunk metadata, and embeddings for effective retrieval tests. | Why Others Are Wrong: C harms provenance and downstream analysis. | Concept Anchor: RAG preparation prerequisites.

## Rationale Links
[]

---

# Question 360

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_02::Q2
- version_id: batch_20260223_02::Q2::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 1
- subsection_refs: 1.1.2
- subsection_titles: Determine the compute specifications for machine learning workloads
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_answer_key.csv

## Stem
You need cheap ad-hoc experimentation and separately scheduled, parallel model training jobs. Which setup is most appropriate?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Dedicated compute instance for interactive work plus autoscaling cluster for training.
- B. One typically-running large GPU instance for everything.
- C. Online endpoint for notebooks and training.
- D. Local laptop execution only.

## Correct
A

## Explanation
Correct Answer: A | Why Correct: Separate interactive and batch compute aligns cost, elasticity, and user experience needs. | Why Others Are Wrong: A is costly and inflexible C is wrong service type and D is not scalable. | Concept Anchor: Compute selection by workload pattern.

## Rationale Links
[]

---

# Question 361

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_02::Q3
- version_id: batch_20260223_02::Q3::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 1
- subsection_refs: 1.2.2
- subsection_titles: Create and manage datastores
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_answer_key.csv

## Stem
A security audit requires that no storage secrets are embedded in pipeline YAML. Jobs still need storage access. Which option best meets this requirement?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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

# Question 362

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_02::Q4
- version_id: batch_20260223_02::Q4::v1
- version_number: 1
- question_type: YesNo
- section_number: 1
- subsection_refs: 1.2.4
- subsection_titles: Set up Git integration for source control
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_answer_key.csv

## Stem
You have the following goal:
Reproduce exactly which source code version created a model artifact.

Proposed solution:
Tag releases but do not record commit IDs in run metadata.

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
Correct Answer: No | Why Correct: Without recording commit IDs in run metadata, exact reproducibility to source revision is incomplete. | Why Others Are Wrong: Yes would only be true if commit linkage were persisted per run. | Concept Anchor: Git traceability requirements for ML runs.

## Rationale Links
[]

---

# Question 363

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_02::Q5
- version_id: batch_20260223_02::Q5::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.1.1|2.1.4
- subsection_titles: Use automated machine learning for tabular data | Select and understand training options, including preprocessing and algorithms
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_answer_key.csv

## Stem
A binary classification project has 2% positive samples. Which AutoML setup is best?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Regression with R2 objective.
- B. Clustering with no labels.
- C. Classification with imbalance-sensitive metric and proper validation.
- D. Forecasting with seasonal decomposition.

## Correct
C

## Explanation
Correct Answer: C | Why Correct: Imbalanced binary labels require classification setup with appropriate metrics and validation. | Why Others Are Wrong: A C and D use wrong problem formulations. | Concept Anchor: AutoML task and metric alignment.

## Rationale Links
[]

---

# Question 364

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_02::Q6
- version_id: batch_20260223_02::Q6::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.1.5
- subsection_titles: Evaluate an automated machine learning run, including responsible AI guidelines
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_answer_key.csv

## Stem
Two models have similar aggregate scores, but one has significantly worse recall for a protected subgroup. What should you do?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Disable explainability and re-evaluate later.
- B. Deploy the one with the highest aggregate score.
- C. Ignore subgroup metrics because they are noisy.
- D. Run subgroup fairness analysis and mitigate before release.

## Correct
D

## Explanation
Correct Answer: D | Why Correct: Responsible AI requires subgroup-level assessment and mitigation before deployment. | Why Others Are Wrong: A C and D avoid the actual fairness risk decision point. | Concept Anchor: Fairness-aware model evaluation.

## Rationale Links
[]

---

# Question 365

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_02::Q7
- version_id: batch_20260223_02::Q7::v1
- version_number: 1
- question_type: MultiSelect
- section_number: 2
- subsection_refs: 2.2.5
- subsection_titles: Track model training by using MLflow
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_answer_key.csv

## Stem
What is the best way to improve experiment comparability in MLflow?

## Selection Instruction
Select all that apply.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Rename metrics each run for flexibility; this can help with capture hyperparameters dataset but does not fully satisfy the required constraints.
- B. Capture key hyperparameters and dataset version.
- C. Store important tags such as model family.
- D. Log standardized metric names across runs.

## Correct
B;C;D

## Explanation
Correct Answer: B C D | Why Correct: Standardized metrics, key parameters, and tags make experiment comparisons meaningful and auditable. | Why Others Are Wrong: C reduces comparability across runs. | Concept Anchor: MLflow experiment hygiene.

## Rationale Links
[]

---

# Question 366

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_02::Q7
- version_id: batch_20260223_02::Q7::v2
- version_number: 2
- question_type: MultiSelect
- section_number: 2
- subsection_refs: 2.2.5
- subsection_titles: Track model training by using MLflow
- change_reason: session25_gap_5_7_nonhard
- created_utc: 2026-03-05 08:57:47
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_answer_key.csv

## Stem
What is the best way to improve experiment comparability in MLflow? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Select all options that are jointly necessary under the constraints and exclude actions that weaken governance controls.

## Selection Instruction
Select all that apply.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Rename metrics each run for flexibility; this can help with capture hyperparameters dataset but does not fully satisfy the required constraints.
- B. Capture key hyperparameters and dataset version.
- C. Store important tags such as model family.
- D. Log standardized metric names across runs.

## Correct
B;C;D

## Explanation
Correct Answer: B C D | Why Correct: Standardized metrics, key parameters, and tags make experiment comparisons meaningful and auditable. | Why Others Are Wrong: C reduces comparability across runs. | Concept Anchor: MLflow experiment hygiene.

## Rationale Links
[]

---

# Question 367

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_02::Q8
- version_id: batch_20260223_02::Q8::v1
- version_number: 1
- question_type: DragDropReorder
- section_number: 2
- subsection_refs: 2.3.1|2.3.2|2.3.3|2.3.4
- subsection_titles: Select a sampling method | Define the search space | Define the primary metric | Define early termination options
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_answer_key.csv

## Stem
Arrange the recommended sweep setup sequence.

## Selection Instruction
Drag and drop all options into the correct order.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Choose sampling strategy. with explicit validation, observability evidence, and rollback checkpoints.
- B. Define hyperparameter search space. with explicit validation, observability evidence, and rollback checkpoints.
- C. Set optimization metric and objective direction. with explicit validation, observability evidence, and rollback checkpoints.
- D. Configure early termination. with explicit validation, observability evidence, and rollback checkpoints.
- E. Launch sweep. with explicit validation, observability evidence, and rollback checkpoints.

## Correct
A>B>C>D>E

## Explanation
Correct Answer: A>B>C>D>E | Why Correct: Sweep planning proceeds from strategy to space to objective to stopping, then execution. | Why Others Are Wrong: Alternative ordering risks misconfigured optimization and termination behavior. | Concept Anchor: Hyperparameter sweep workflow.

## Rationale Links
[]

---

# Question 368

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_02::Q8
- version_id: batch_20260223_02::Q8::v2
- version_number: 2
- question_type: DragDropReorder
- section_number: 2
- subsection_refs: 2.3.1|2.3.2|2.3.3|2.3.4
- subsection_titles: Select a sampling method | Define the search space | Define the primary metric | Define early termination options
- change_reason: iter3_round5_lowparallel_residual_closeout
- created_utc: 2026-03-08 11:52:30
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_answer_key.csv

## Stem
Arrange the recommended sweep setup sequence. Assume production controls require validation gates, observability, and rollback readiness at each step.

## Selection Instruction
Drag and drop all options into the correct order.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Choose sampling strategy. with explicit validation, observability evidence, and rollback checkpoints.
- B. Define hyperparameter search space. with explicit validation, observability evidence, and rollback checkpoints.
- C. Set optimization metric and objective direction. with explicit validation, observability evidence, and rollback checkpoints.
- D. Configure early termination. with explicit validation, observability evidence, and rollback checkpoints.
- E. Launch sweep. with explicit validation, observability evidence, and rollback checkpoints.

## Correct
A>B>C>D>E

## Explanation
Correct Answer: A>B>C>D>E | Why Correct: Sweep planning proceeds from strategy to space to objective to stopping, then execution. | Why Others Are Wrong: Alternative ordering risks misconfigured optimization and termination behavior. | Concept Anchor: Hyperparameter sweep workflow.

## Rationale Links
[]

---

# Question 369

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_02::Q9
- version_id: batch_20260223_02::Q9::v1
- version_number: 1
- question_type: DragDropMatching
- section_number: 2
- subsection_refs: 2.2.4
- subsection_titles: Retrieve features from a feature store to train a model
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_answer_key.csv

## Stem
Match each concept with the correct description.

## Selection Instruction
Match each concept with its description.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### Items
- A. Feature set specification
- B. Point-in-time retrieval
- C. Offline feature materialization
### Targets
- 1. Defines feature entities and retrieval logic
- 2. Aligns feature values to event timestamps to avoid leakage
- 3. Produces a training-ready dataset snapshot

## Correct
A-1;B-2;C-3

## Explanation
Correct Answer: A-1 B-2 C-3 | Why Correct: These mappings align retrieval specification, leakage-safe temporal joins, and offline dataset generation. | Why Others Are Wrong: Mismatched pairs break feature correctness or temporal validity. | Concept Anchor: Feature store retrieval semantics.

## Rationale Links
[]

---

# Question 370

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_03::Q1
- version_id: batch_20260223_03::Q1::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 3
- subsection_refs: 3.1.1|3.1.5
- subsection_titles: Consume data in a job | Define parameters for a job
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
A scheduled command job fails because the script reads `C:\\data\\train.csv` directly. What should you change?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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

# Question 371

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_03::Q10
- version_id: batch_20260223_03::Q10::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 3
- subsection_refs: 3.1.3
- subsection_titles: Configure an environment for a job run
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
Why should training jobs reference immutable environment versions rather than floating tags?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. They avoid dependency drift by binding reruns to identical resolved environments.
- B. They automatically optimize endpoint throughput without profiling.
- C. They disable the need for datastore versioning in training.
- D. They remove the need to track model lineage metadata.

## Correct
C

## Explanation
Correct Answer: C | Why Correct: Immutable environment references prevent dependency drift across reruns. | Why Others Are Wrong: B C and D are unrelated to reproducibility drift. | Concept Anchor: Version-locked environments.

## Rationale Links
[]

---

# Question 372

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_03::Q10
- version_id: batch_20260223_03::Q10::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 3
- subsection_refs: 3.1.3
- subsection_titles: Configure an environment for a job run
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:09:23
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
A model governance reviewer compares two training pipelines that differ only in environment reference strategy. Why should jobs reference immutable environment versions instead of floating tags when reproducibility evidence is required for promotion?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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

# Question 373

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_03::Q11
- version_id: batch_20260223_03::Q11::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 4
- subsection_refs: 4.1.1
- subsection_titles: Select and deploy a language model from the model catalog
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
Which approach best supports managed enterprise deployment of a foundation model?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Keep model local with no endpoint.
- B. Build custom VM serving from scratch for every team.
- C. Use only batch inference for interactive chat.
- D. Deploy a supported model from the model catalog to a managed endpoint.

## Correct
D

## Explanation
Correct Answer: D | Why Correct: Managed catalog deployment meets enterprise hosting needs with lower ops burden. | Why Others Are Wrong: B is operationally heavy and C and D do not support managed real-time serving. | Concept Anchor: Managed LLM deployment path.

## Rationale Links
[]

---

# Question 374

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_03::Q12
- version_id: batch_20260223_03::Q12::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 4
- subsection_refs: 4.1.2
- subsection_titles: Compare language models using benchmarks
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
When shortlisting models for multilingual support scenarios, what evidence should carry most weight first?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Relevant benchmark performance for multilingual tasks. with explicit validation checkpoints and operational safeguards.
- B. Newest release date only; this partially addresses relevant benchmark performance but misses one required constraint.
- C. Highest parameter count only; this partially addresses relevant benchmark performance but misses one required constraint.
- D. Longest context window only; this partially addresses relevant benchmark performance but misses one required constraint.

## Correct
A

## Explanation
Correct Answer: A | Why Correct: Task-relevant multilingual benchmark evidence is strongest for model selection. | Why Others Are Wrong: B C and D are weak single-factor proxies. | Concept Anchor: Benchmark-driven model comparison.

## Rationale Links
[]

---

# Question 375

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_03::Q12
- version_id: batch_20260223_03::Q12::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 4
- subsection_refs: 4.1.2
- subsection_titles: Compare language models using benchmarks
- change_reason: iter3_round4_ssms_residual_closeout
- created_utc: 2026-03-08 11:49:26
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
When shortlisting models for multilingual support scenarios, what evidence should carry most weight first? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk.

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Relevant benchmark performance for multilingual tasks. with explicit validation checkpoints and operational safeguards.
- B. Newest release date only; this partially addresses relevant benchmark performance but misses one required constraint.
- C. Highest parameter count only; this partially addresses relevant benchmark performance but misses one required constraint.
- D. Longest context window only; this partially addresses relevant benchmark performance but misses one required constraint.

## Correct
A

## Explanation
Correct Answer: A | Why Correct: Task-relevant multilingual benchmark evidence is strongest for model selection. | Why Others Are Wrong: B C and D are weak single-factor proxies. | Concept Anchor: Benchmark-driven model comparison.

## Rationale Links
[]

---

# Question 376

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_03::Q13
- version_id: batch_20260223_03::Q13::v1
- version_number: 1
- question_type: MultiSelect
- section_number: 4
- subsection_refs: 4.2.2|4.2.5
- subsection_titles: Define and track prompt variants | Use tracing to evaluate your flow
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
Which steps are appropriate for fair prompt-variant evaluation?

## Selection Instruction
Select two answers.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Keep model deployment and parameters fixed.
- B. Compare traces over the same evaluation dataset.
- C. Change model and prompt together each run.
- D. Use only one anecdotal test query.

## Correct
A;B

## Explanation
Correct Answer: A B | Why Correct: Controlled variables and shared eval sets are required for fair prompt comparisons. | Why Others Are Wrong: C introduces confounding and D lacks sufficient evidence. | Concept Anchor: Prompt variant experimental rigor.

## Rationale Links
[]

---

# Question 377

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_03::Q14
- version_id: batch_20260223_03::Q14::v1
- version_number: 1
- question_type: HotspotCodeCompletion
- section_number: 4
- subsection_refs: 4.3.3
- subsection_titles: Configure an Azure AI Search-based index store
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
```json
{
  "fields": [
    {"name": "contentVector", "type": "Collection(Edm.Single)", "searchable": true},
    {"name": "product", "type": "Edm.String", "___1___": true},
    {"name": "content", "type": "Edm.String", "searchable": true}
  ]
}
```

## Selection Instruction
Select the correct option for each placeholder.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### ___1___
- A. filterable
- B. searchableOnly
- C. retrievableOnly

## Correct
___1___=A

## Explanation
Correct Answer: ___1___=A | Why Correct: Metadata fields must be filterable for structured filter queries in index retrieval. | Why Others Are Wrong: B is not the required index capability for metadata filtering. | Concept Anchor: Azure AI Search filterable metadata fields.

## Rationale Links
[]

---

# Question 378

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_03::Q14
- version_id: batch_20260223_03::Q14::v2
- version_number: 2
- question_type: HotspotCodeCompletion
- section_number: 4
- subsection_refs: 4.3.3
- subsection_titles: Configure an Azure AI Search-based index store
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:18:03
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
You are designing an Azure AI Search index for RAG where retrieval must support vector similarity and deterministic metadata filtering by product and region while preserving lexical quality. Complete the placeholder so metadata fields can participate in governance filters at query time.

```json
{
  "fields": [
    {"name": "contentVector", "type": "Collection(Edm.Single)", "searchable": true},
    {"name": "product", "type": "Edm.String", "___1___": true},
    {"name": "content", "type": "Edm.String", "searchable": true}
  ]
}
```

## Selection Instruction
Select the correct option for each placeholder.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### ___1___
- A. filterable
- B. searchableOnly
- C. retrievableOnly

## Correct
___1___=A

## Explanation
Correct Answer: ___1___=A | Why Correct: Metadata fields must be marked filterable to support deterministic query-time filtering policies. | Why Others Are Wrong: Searchable/retrievable settings do not substitute for filter semantics. | Concept Anchor: Azure AI Search index field capabilities.

## Rationale Links
[]

---

# Question 379

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_03::Q14
- version_id: batch_20260223_03::Q14::v3
- version_number: 3
- question_type: HotspotCodeCompletion
- section_number: 4
- subsection_refs: 4.3.3
- subsection_titles: Configure an Azure AI Search-based index store
- change_reason: iter3_round2_td_retirement_hotspot
- created_utc: 2026-03-07 11:11:04
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
You are designing an Azure AI Search index for RAG where retrieval must support vector similarity and deterministic metadata filtering by product and region while preserving lexical quality. Complete the placeholder so metadata fields can participate in governance filters at query time.

```json
{
  "fields": [
    {"name": "contentVector", "type": "Collection(Edm.Single)", "searchable": true},
    {"name": "product", "type": "Edm.String", "___1___": true},
    {"name": "content", "type": "Edm.String", "searchable": true}
  ]
}
```

## Selection Instruction
Select the correct option for each placeholder.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### ___1___
- A. filterable
- B. searchableOnly
- C. retrievableOnly

## Correct
___1___=A

## Explanation
Correct Answer: ___1___=A | Why Correct: Metadata fields must be marked filterable to support deterministic query-time filtering policies. | Why Others Are Wrong: Searchable/retrievable settings do not substitute for filter semantics. | Concept Anchor: Azure AI Search index field capabilities.

## Rationale Links
[]

---

# Question 380

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_03::Q15
- version_id: batch_20260223_03::Q15::v1
- version_number: 1
- question_type: DragDropMatching
- section_number: 4
- subsection_refs: 4.3.1
- subsection_titles: Prepare data for RAG, including cleaning, chunking, and embedding
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
Match each RAG preparation step to its primary purpose.

## Selection Instruction
Match each concept with its description.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
### Items
- A. Cleaning and normalization
- B. Chunking with metadata
- C. Embedding generation
### Targets
- 1. Remove noisy boilerplate and harmonize text
- 2. Preserve retrievable context boundaries and provenance
- 3. Represent chunk semantics for vector retrieval

## Correct
A-1;B-2;C-3

## Explanation
Correct Answer: A-1 B-2 C-3 | Why Correct: Cleaning removes noise, chunk metadata preserves context, embeddings power vector similarity. | Why Others Are Wrong: Incorrect mapping breaks retrieval quality foundations. | Concept Anchor: RAG data preparation roles.

## Rationale Links
[]

---

# Question 381

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_03::Q16
- version_id: batch_20260223_03::Q16::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 4
- subsection_refs: 4.3.3
- subsection_titles: Configure an Azure AI Search-based index store
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
Your system requires vector retrieval with filtering by `region` and `product_line`. Which design is best?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Use external metadata files and keep index schema minimal.
- B. Define vector field and mark metadata fields as filterable.
- C. Use vector retrieval only and apply metadata rules in prompts.
- D. Disable schema metadata fields to optimize ingestion only.

## Correct
B

## Explanation
Correct Answer: B | Why Correct: Vector field with filterable metadata is required for hybrid semantic + structured retrieval. | Why Others Are Wrong: B C and D undermine index query capability or maintainability. | Concept Anchor: Index schema for vector + filters.

## Rationale Links
[]

---

# Question 382

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_03::Q17
- version_id: batch_20260223_03::Q17::v1
- version_number: 1
- question_type: YesNo
- section_number: 4
- subsection_refs: 4.2.5
- subsection_titles: Use tracing to evaluate your flow
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
You have the following goal:
Diagnose where answer quality drops in a multi-step prompt flow.

Proposed solution:
Enable tracing and inspect per-step inputs/outputs and latency.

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
Correct Answer: Yes | Why Correct: Tracing surfaces per-step behavior and latency needed for root-cause analysis in flows. | Why Others Are Wrong: No contradicts the direct diagnostic value of traces. | Concept Anchor: Trace-based flow evaluation.

## Rationale Links
[]

---

# Question 383

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_03::Q18
- version_id: batch_20260223_03::Q18::v1
- version_number: 1
- question_type: MultiSelect
- section_number: 4
- subsection_refs: 4.4.3
- subsection_titles: Run a fine-tuning job
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
Validation loss rises while training loss falls after epoch 4. Which actions are appropriate?

## Selection Instruction
Select all that apply.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Increase regularization and apply early stopping based on validation metrics.
- B. Continue training unchanged because training loss is still decreasing; this can help with increase regularization apply but does not fully satisfy the required constraints.
- C. Augment data or adjust sampling to improve generalization.
- D. Reduce model capacity or tune dropout to limit overfitting.

## Correct
A;C;D

## Explanation
Correct Answer: A C D | Why Correct: These actions address overfitting signals and support better generalization outcomes. | Why Others Are Wrong: C ignores the key validation signal and increases risk. | Concept Anchor: Fine-tuning overfitting response.

## Rationale Links
[]

---

# Question 384

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_03::Q18
- version_id: batch_20260223_03::Q18::v2
- version_number: 2
- question_type: MultiSelect
- section_number: 4
- subsection_refs: 4.4.3
- subsection_titles: Run a fine-tuning job
- change_reason: iteration2_missing_options_payload_repair
- created_utc: 2026-03-04 21:40:45
- author: iteration2-missing-options-fix
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
Validation loss rises while training loss falls after epoch 4. Which actions are appropriate?

## Selection Instruction
Select all that apply.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Increase regularization and apply early stopping based on validation metrics.
- B. Continue training unchanged because training loss is still decreasing; this can help with increase regularization apply but does not fully satisfy the required constraints.
- C. Augment data or adjust sampling to improve generalization.
- D. Reduce model capacity or tune dropout to limit overfitting.

## Correct
A;C;D

## Explanation
Correct Answer: A C D | Why Correct: These actions address overfitting signals and support better generalization outcomes. | Why Others Are Wrong: C ignores the key validation signal and increases risk. | Concept Anchor: Fine-tuning overfitting response.

## Rationale Links
[]

---

# Question 385

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_03::Q18
- version_id: batch_20260223_03::Q18::v3
- version_number: 3
- question_type: MultiSelect
- section_number: 4
- subsection_refs: 4.4.3
- subsection_titles: Run a fine-tuning job
- change_reason: session25_gap_5_7_nonhard
- created_utc: 2026-03-05 08:57:47
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
Validation loss rises while training loss falls after epoch 4. Which actions are appropriate? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Select all options that are jointly necessary under the constraints and exclude actions that weaken governance controls.

## Selection Instruction
Select all that apply.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Increase regularization and apply early stopping based on validation metrics.
- B. Continue training unchanged because training loss is still decreasing; this can help with increase regularization apply but does not fully satisfy the required constraints.
- C. Augment data or adjust sampling to improve generalization.
- D. Reduce model capacity or tune dropout to limit overfitting.

## Correct
A;C;D

## Explanation
Correct Answer: A C D | Why Correct: These actions address overfitting signals and support better generalization outcomes. | Why Others Are Wrong: C ignores the key validation signal and increases risk. | Concept Anchor: Fine-tuning overfitting response.

## Rationale Links
[]

---

# Question 386

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_03::Q19
- version_id: batch_20260223_03::Q19::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 4
- subsection_refs: 4.3.1
- subsection_titles: Prepare data for RAG, including cleaning, chunking, and embedding
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
What is the strongest reason to keep document/source IDs attached to chunks in RAG data?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. It guarantees perfect model answers.
- B. It speeds GPU provisioning.
- C. It supports citation, traceability, and targeted updates.
- D. It removes the need for embeddings.

## Correct
C

## Explanation
Correct Answer: C | Why Correct: Source IDs enable citation, auditability, and efficient update propagation in RAG systems. | Why Others Are Wrong: B C and D are incorrect or exaggerated claims. | Concept Anchor: Provenance in RAG pipelines.

## Rationale Links
[]

---

# Question 387

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_03::Q2
- version_id: batch_20260223_03::Q2::v1
- version_number: 1
- question_type: MultiSelect
- section_number: 3
- subsection_refs: 3.1.3
- subsection_titles: Configure an environment for a job run
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
Your team trains a fraud model nightly on a compute cluster and also reruns older experiments during incident reviews. The current setup references a floating base image tag, installs one dependency interactively before each run, and keeps environment YAML only on one engineer's laptop. Auditors require that two reruns six weeks apart produce dependency-identical environments and that environment changes are reviewable.

Which practices should you implement to satisfy both reproducibility and governance requirements?

## Selection Instruction
Select all that apply.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Pin package versions in environment definitions.
- B. Version environments and reference specific versions in jobs.
- C. typically use `latest` tags for base images; this can help with package versions environment but does not fully satisfy the required constraints.
- D. Store environment specs in source control.

## Correct
A;B;D

## Explanation
Correct Answer: A B D | Why Correct: Versioning, pinning, and source-controlled environment specs create reproducible runs. | Why Others Are Wrong: C introduces drift and weakens reproducibility. | Concept Anchor: Environment reproducibility controls.

## Rationale Links
[]

---

# Question 388

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_03::Q2
- version_id: batch_20260223_03::Q2::v2
- version_number: 2
- question_type: MultiSelect
- section_number: 3
- subsection_refs: 3.1.3
- subsection_titles: Configure an environment for a job run
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 21:32:15
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
Your team trains a fraud model nightly on a compute cluster and also reruns older experiments during incident reviews. The current setup references a floating base image tag, installs one dependency interactively before each run, and keeps environment YAML only on one engineer's laptop. Auditors require that two reruns six weeks apart produce dependency-identical environments and that environment changes are reviewable.

Which practices should you implement to satisfy both reproducibility and governance requirements while ensuring reproducibility across reruns and auditable configuration changes?

## Selection Instruction
Select all that apply.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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

# Question 389

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_03::Q20
- version_id: batch_20260223_03::Q20::v1
- version_number: 1
- question_type: DragDropReorder
- section_number: 4
- subsection_refs: 4.1.1|4.2.2
- subsection_titles: Select and deploy a language model from the model catalog | Define and track prompt variants
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
Arrange the rollout steps for introducing a new prompt variant against a managed model endpoint.

## Selection Instruction
Drag and drop all options into the correct order.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Define baseline and candidate prompt variants with fixed success criteria.
- B. Run controlled evaluation with frozen model/temperature settings.
- C. Review quality and safety results, then approve one variant.
- D. Deploy the approved prompt configuration to the managed endpoint.
- E. Monitor production outcomes and incident signals post-release.

## Correct
A>B>C>D>E

## Explanation
Correct Answer: A>B>C>D>E | Why Correct: Define variants, evaluate under controls, choose candidate, deploy, then monitor. | Why Others Are Wrong: Other sequences skip decision gates or operational safeguards. | Concept Anchor: Prompt rollout governance with managed deployment.

## Rationale Links
[]

---

# Question 390

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_03::Q3
- version_id: batch_20260223_03::Q3::v1
- version_number: 1
- question_type: HotspotCodeCompletion
- section_number: 3
- subsection_refs: 3.1.5
- subsection_titles: Define parameters for a job
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
```yaml
command: >-
  python train.py --epochs ___1___ --lr ___2___
inputs:
  epochs: 12
  learning_rate: 0.0005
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
Correct Answer: ___1___=A ___2___=B | Why Correct: Declared job inputs are referenced through `${{inputs.*}}` placeholders in commands. | Why Others Are Wrong: Output references and unrelated placeholders break parameter binding. | Concept Anchor: Azure ML command parameter mapping.

## Rationale Links
[]

---

# Question 391

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_03::Q3
- version_id: batch_20260223_03::Q3::v2
- version_number: 2
- question_type: HotspotCodeCompletion
- section_number: 3
- subsection_refs: 3.1.5
- subsection_titles: Define parameters for a job
- change_reason: iteration2_missing_options_payload_repair
- created_utc: 2026-03-04 21:40:45
- author: iteration2-missing-options-fix
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
```yaml
command: >-
  python train.py --epochs ___1___ --lr ___2___
inputs:
  epochs: 12
  learning_rate: 0.0005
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
Correct Answer: ___1___=A ___2___=B | Why Correct: Declared job inputs are referenced through `${{inputs.*}}` placeholders in commands. | Why Others Are Wrong: Output references and unrelated placeholders break parameter binding. | Concept Anchor: Azure ML command parameter mapping.

## Rationale Links
[]

---

# Question 392

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_03::Q3
- version_id: batch_20260223_03::Q3::v3
- version_number: 3
- question_type: HotspotCodeCompletion
- section_number: 3
- subsection_refs: 3.1.5
- subsection_titles: Define parameters for a job
- change_reason: session24_nearpass_gap_le_4
- created_utc: 2026-03-05 01:41:56
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
```yaml command: >- python train.py --epochs ___1___ --lr ___2___ inputs: epochs: 12 learning_rate: 0.0005 ```. Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Pick the completion that enforces required behavior in pipeline and endpoint execution without unintended side effects.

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
Correct Answer: ___1___=A ___2___=B | Why Correct: Declared job inputs are referenced through `${{inputs.*}}` placeholders in commands. | Why Others Are Wrong: Output references and unrelated placeholders break parameter binding. | Concept Anchor: Azure ML command parameter mapping.

## Rationale Links
[]

---

# Question 393

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_03::Q3
- version_id: batch_20260223_03::Q3::v4
- version_number: 4
- question_type: HotspotCodeCompletion
- section_number: 3
- subsection_refs: 3.1.5
- subsection_titles: Define parameters for a job
- change_reason: iter3_round2_td_retirement_hotspot
- created_utc: 2026-03-07 11:11:04
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
```yaml command: >- python train.py --epochs ___1___ --lr ___2___ inputs: epochs: 12 learning_rate: 0.0005 ```. Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Pick the completion that enforces required behavior in pipeline and endpoint execution without unintended side effects.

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
Correct Answer: ___1___=A ___2___=B | Why Correct: Declared job inputs are referenced through `${{inputs.*}}` placeholders in commands. | Why Others Are Wrong: Output references and unrelated placeholders break parameter binding. | Concept Anchor: Azure ML command parameter mapping.

## Rationale Links
[]

---

# Question 394

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_03::Q4
- version_id: batch_20260223_03::Q4::v1
- version_number: 1
- question_type: YesNo
- section_number: 3
- subsection_refs: 3.2.2
- subsection_titles: Create a pipeline
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
You have the following goal:
Reuse a training workflow with parameterized steps and explicit component boundaries.

Proposed solution:
Create one monolithic script job without pipeline components to reduce complexity.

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
Correct Answer: No | Why Correct: Monolithic scripts reduce pipeline reusability and explicit component orchestration. | Why Others Are Wrong: Yes would conflict with the stated reusable pipeline goal. | Concept Anchor: Pipeline modularity and reusability.

## Rationale Links
[]

---

# Question 395

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_03::Q5
- version_id: batch_20260223_03::Q5::v1
- version_number: 1
- question_type: DragDropReorder
- section_number: 3
- subsection_refs: 3.2.2|3.2.3
- subsection_titles: Create a pipeline | Pass data between steps in a pipeline
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
Arrange the pipeline authoring flow in best-practice order.

## Selection Instruction
Drag and drop all options into the correct order.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Define reusable components with explicit interfaces.
- B. Compose components into a pipeline graph.
- C. Bind upstream outputs to downstream inputs explicitly.
- D. Submit and monitor the pipeline run with telemetry capture.
- E. Register/promote model artifact after evaluation.

## Correct
A>B>C>D>E

## Explanation
Correct Answer: A>B>C>D>E | Why Correct: Define components then compose graph then bind data, run, and finally promote artifacts. | Why Others Are Wrong: Other sequences create dependency or contract issues. | Concept Anchor: Pipeline authoring lifecycle.

## Rationale Links
[]

---

# Question 396

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_03::Q5
- version_id: batch_20260223_03::Q5::v2
- version_number: 2
- question_type: DragDropReorder
- section_number: 3
- subsection_refs: 3.2.2|3.2.3
- subsection_titles: Create a pipeline | Pass data between steps in a pipeline
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:30:10
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
A team is standardizing pipeline authoring so reuse, dependency wiring, and release governance remain auditable. Arrange the authoring-to-promotion workflow in the best-practice order.

## Selection Instruction
Drag and drop all options into the correct order.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Define reusable components with explicit interfaces.
- B. Compose components into a pipeline graph.
- C. Bind upstream outputs to downstream inputs explicitly.
- D. Submit and monitor the pipeline run with telemetry capture.
- E. Register/promote model artifact after evaluation.

## Correct
A>B>C>D>E

## Explanation
Correct Answer: A>B>C>D>E | Why Correct: Component definition precedes graph composition and dependency binding; execution telemetry precedes registration/promotion decisions. | Why Others Are Wrong: Reordering steps breaks dependency traceability and governance order. | Concept Anchor: Pipeline authoring dependency flow.

## Rationale Links
[]

---

# Question 397

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_03::Q5
- version_id: batch_20260223_03::Q5::v3
- version_number: 3
- question_type: DragDropReorder
- section_number: 3
- subsection_refs: 3.2.2|3.2.3
- subsection_titles: Create a pipeline | Pass data between steps in a pipeline
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-05 00:12:56
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
A platform team is standardizing ML pipeline authoring for reusable components, explicit dependency wiring, and auditable promotion decisions. Arrange the workflow in best-practice order.

## Selection Instruction
Drag and drop all options into the correct order.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
- A. Define reusable components with explicit interfaces.
- B. Compose components into a pipeline graph.
- C. Bind upstream outputs to downstream inputs explicitly.
- D. Submit and monitor the pipeline run with telemetry capture.
- E. Register/promote model artifact after evaluation.

## Correct
A>B>C>D>E

## Explanation
Correct Answer: A>B>C>D>E | Why Correct: Component definition precedes composition and binding; execution telemetry should exist before registration/promotion. | Why Others Are Wrong: Reordered flows weaken dependency traceability and governance evidence. | Concept Anchor: Auditable pipeline orchestration order.

## Rationale Links
[]

---

# Question 398

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_03::Q5
- version_id: batch_20260223_03::Q5::v4
- version_number: 4
- question_type: DragDropReorder
- section_number: 3
- subsection_refs: 3.2.2|3.2.3
- subsection_titles: Create a pipeline | Pass data between steps in a pipeline
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-05 00:17:26
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
A platform team is standardizing pipeline authoring for reusable components, explicit dependency wiring, and auditable release governance. Arrange the workflow in best-practice order.

## Selection Instruction
Drag and drop all options into the correct order.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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

# Question 399

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_03::Q6
- version_id: batch_20260223_03::Q6::v1
- version_number: 1
- question_type: DragDropMatching
- section_number: 3
- subsection_refs: 3.3.1
- subsection_titles: Define the signature in the MLmodel file
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
Match each deployment concern to the most relevant model-signature benefit.

## Selection Instruction
Match each concept with its description.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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
Correct Answer: A-1 B-2 C-3 | Why Correct: Signature helps enforce input shape, clarify outputs, and validate interfaces before release. | Why Others Are Wrong: Incorrect mappings weaken deployment contract clarity. | Concept Anchor: MLmodel signature benefits.

## Rationale Links
[]

---

# Question 400

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_03::Q6
- version_id: batch_20260223_03::Q6::v2
- version_number: 2
- question_type: DragDropMatching
- section_number: 3
- subsection_refs: 3.3.1
- subsection_titles: Define the signature in the MLmodel file
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:18:03
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
A deployment governance board is reviewing model-serving incidents involving schema mismatches, response-contract drift, and weak pre-release integration checks across multiple APIs. Match each deployment concern to the model-signature benefit that best prevents that specific failure mode while maintaining production safety.

## Selection Instruction
Match each concept with its description.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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
Correct Answer: A-1;B-2;C-3 | Why Correct: Signatures enforce input schema, define output contracts, and support pre-release interface validation. | Why Others Are Wrong: Mis-mappings fail to address the specific deployment risk each concern represents. | Concept Anchor: Model signature controls for deployment reliability.

## Rationale Links
[]

---

# Question 401

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_03::Q6
- version_id: batch_20260223_03::Q6::v3
- version_number: 3
- question_type: DragDropMatching
- section_number: 3
- subsection_refs: 3.3.1
- subsection_titles: Define the signature in the MLmodel file
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:25:13
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
A deployment governance board is reviewing model-serving incidents involving schema mismatches, response-contract drift, and weak pre-release integration checks across multiple APIs. Match each deployment concern to the model-signature benefit that best prevents that specific failure mode while maintaining production safety and release auditability.

## Selection Instruction
Match each concept with its description.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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
Correct Answer: A-1;B-2;C-3 | Why Correct: Model signatures enforce input schemas, clarify outputs, and strengthen pre-release integration checks. | Why Others Are Wrong: Mis-mappings fail to address the specific deployment failure mode represented by each concern. | Concept Anchor: Deployment contracts with model signatures.

## Rationale Links
[]

---

# Question 402

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_03::Q6
- version_id: batch_20260223_03::Q6::v4
- version_number: 4
- question_type: DragDropMatching
- section_number: 3
- subsection_refs: 3.3.1
- subsection_titles: Define the signature in the MLmodel file
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:30:10
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
A deployment board is investigating incidents from schema mismatches, output-contract drift, and weak pre-release API integration checks. Match each deployment concern to the model-signature benefit that most directly prevents that failure mode.

## Selection Instruction
Match each concept with its description.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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
Correct Answer: A-1;B-2;C-3 | Why Correct: Signatures stabilize inputs, outputs, and pre-release interface validation across dependent services. | Why Others Are Wrong: Misaligned mappings fail to address the specific deployment risk represented by each concern. | Concept Anchor: Signature contracts for safe deployment.

## Rationale Links
[]

---

# Question 403

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_03::Q6
- version_id: batch_20260223_03::Q6::v5
- version_number: 5
- question_type: DragDropMatching
- section_number: 3
- subsection_refs: 3.3.1
- subsection_titles: Define the signature in the MLmodel file
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-05 00:12:56
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
A deployment board is analyzing incidents from input-schema mismatches, output-contract drift, and missing pre-release interface checks. Match each concern to the model-signature capability that most directly prevents that failure mode.

## Selection Instruction
Match each concept with its description.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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
Correct Answer: A-1;B-2;C-3 | Why Correct: Signatures stabilize input schemas, output contracts, and pre-release compatibility checks. | Why Others Are Wrong: Misaligned mappings fail to mitigate the specific deployment risk tied to each concern. | Concept Anchor: Signature-based deployment contracts.

## Rationale Links
[]

---

# Question 404

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_03::Q6
- version_id: batch_20260223_03::Q6::v6
- version_number: 6
- question_type: DragDropMatching
- section_number: 3
- subsection_refs: 3.3.1
- subsection_titles: Define the signature in the MLmodel file
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-05 00:17:26
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
A deployment board investigates incidents from input-schema mismatches, output-contract drift, and weak pre-release interface checks. Match each concern to the model-signature capability that most directly mitigates it.

## Selection Instruction
Match each concept with its description.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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

# Question 405

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_03::Q7
- version_id: batch_20260223_03::Q7::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 3
- subsection_refs: 3.1.6
- subsection_titles: Run a script as a job
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
A data scientist runs training only from notebooks and cannot reproduce results in CI. Which change is best?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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

# Question 406

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_03::Q7
- version_id: batch_20260223_03::Q7::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 3
- subsection_refs: 3.1.6
- subsection_titles: Run a script as a job
- change_reason: session25_gap_5_7_nonhard
- created_utc: 2026-03-05 08:57:47
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
A data scientist runs training only from notebooks and cannot reproduce results in CI. Which change is best? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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

# Question 407

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_03::Q8
- version_id: batch_20260223_03::Q8::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 3
- subsection_refs: 3.2.3
- subsection_titles: Pass data between steps in a pipeline
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
Step B intermittently fails to locate features produced by step A due to hard-coded folders. What is the best fix?

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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

# Question 408

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_03::Q8
- version_id: batch_20260223_03::Q8::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 3
- subsection_refs: 3.2.3
- subsection_titles: Pass data between steps in a pipeline
- change_reason: iter3_round4_ssms_residual_closeout
- created_utc: 2026-03-08 11:49:26
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
Step B intermittently fails to locate features produced by step A due to hard-coded folders. What is the best fix? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk.

## Selection Instruction
Select one answer.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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

# Question 409

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_03::Q9
- version_id: batch_20260223_03::Q9::v1
- version_number: 1
- question_type: MultiSelect
- section_number: 3
- subsection_refs: 3.3.1
- subsection_titles: Define the signature in the MLmodel file
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
Which actions help reduce runtime scoring errors caused by malformed payloads?

## Selection Instruction
Select two answers.

## Options
> Note: option payload is sourced from the current snapshot of this `bank_question_id` in `questions` table.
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

# Question 410

## Identity
- status: deactivated_version
- bank_question_id: batch_20260223_04::Q1
- version_id: batch_20260223_04::Q1::v1
- version_number: 1
- question_type: MultiSelect
- section_number: 3
- subsection_refs: 3.1.3|3.1.6
- subsection_titles: Configure an environment for a job run | Run a script as a job
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
Which practices improve reproducibility for scheduled training jobs?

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
