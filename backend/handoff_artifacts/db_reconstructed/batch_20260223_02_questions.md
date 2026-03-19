## Q1

Sub-subsection 1.1.1: Identify the structure and format for datasets

Your team receives daily CSV drops where label values are `yes/no` in one file and `1/0` in another. You need a robust training dataset for repeatable runs. What should you do?
Select one answer.

- A. Convert every feature to text to avoid type mismatch.
- B. Keep both formats and let training infer equivalence.
- C. Remove all rows where labels are `yes/no`.
- D. Normalize label encoding and schema during ingestion before training.

## Q2

Sub-subsection 1.1.2: Determine the compute specifications for machine learning workloads

You need cheap ad-hoc experimentation and separately scheduled, parallel model training jobs. Which setup is most appropriate while ensuring reproducibility across reruns and auditable configuration changes?
Select one answer.

- A. Dedicated compute instance for interactive work plus autoscaling cluster for training.
- B. One typically-running large GPU instance for everything.
- C. Online endpoint for notebooks and training.
- D. Local laptop execution only.

## Q3

Sub-subsection 1.2.2: Create and manage datastores

A security audit requires that no storage secrets are embedded in pipeline YAML. Jobs still need storage access. Which option best meets this requirement? Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Choose the single best option that satisfies all constraints and avoids creating downstream operational risk.
Select one answer.

- A. Rotate SAS tokens manually before each run.
- B. Use workspace managed identity and RBAC-based datastore access.
- C. Put access keys in environment variables in each pipeline step.
- D. Mount storage anonymously for read-only access.

## Q4

Sub-subsection 1.2.4: Set up Git integration for source control

You have the following goal: Reproduce exactly which source code version created a model artifact. Proposed solution: Tag releases but do not record commit IDs in run metadata. Does the solution meet the goal? Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Answer based on whether the proposal satisfies the technical and governance constraints in this scenario.
Select one answer.

- Yes
- No

## Q5

Sub-subsection 2.1.1: Use automated machine learning for tabular data
Sub-subsection 2.1.4: Select and understand training options, including preprocessing and algorithms

A binary classification project has 2% positive samples. Which AutoML setup is best? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.
Select one answer.

- A. Regression with R2 objective.
- B. Clustering with no labels.
- C. Classification with imbalance-sensitive metric and proper validation.
- D. Forecasting with seasonal decomposition.

## Q6

Sub-subsection 2.1.5: Evaluate an automated machine learning run, including responsible AI guidelines

Two models have similar aggregate scores, but one has significantly worse recall for a protected subgroup. What should you do? Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Choose the single best option that satisfies all constraints and avoids creating downstream operational risk.
Select one answer.

- A. Disable explainability and re-evaluate later.
- B. Deploy the one with the highest aggregate score.
- C. Ignore subgroup metrics because they are noisy.
- D. Run subgroup fairness analysis and mitigate before release.

## Q7

Sub-subsection 2.2.5: Track model training by using MLflow

What is the best way to improve experiment comparability in MLflow? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Select all options that are jointly necessary under the constraints and exclude actions that weaken governance controls.
Select all that apply.

- A. Rename metrics each run for flexibility; this can help with capture hyperparameters dataset but does not fully satisfy the required constraints.
- B. Capture key hyperparameters and dataset version.
- C. Store important tags such as model family.
- D. Log standardized metric names across runs.

## Q8

Sub-subsection 2.3.1: Select a sampling method
Sub-subsection 2.3.2: Define the search space
Sub-subsection 2.3.3: Define the primary metric
Sub-subsection 2.3.4: Define early termination options

Arrange the recommended sweep setup sequence. Assume production controls require validation gates, observability, and rollback readiness at each step. Decisions must remain valid across CI/CD promotion gates, rollback drills, and compliance audits.
Drag and drop all options into the correct order.

- A. Choose sampling strategy. with explicit validation, observability evidence, and rollback checkpoints.
- B. Define hyperparameter search space. with explicit validation, observability evidence, and rollback checkpoints.
- C. Set optimization metric and objective direction. with explicit validation, observability evidence, and rollback checkpoints.
- D. Configure early termination. with explicit validation, observability evidence, and rollback checkpoints.
- E. Launch sweep. with explicit validation, observability evidence, and rollback checkpoints.

## Q9

Sub-subsection 2.2.4: Retrieve features from a feature store to train a model

Match each concept with the correct description. Your team is operating this in an Azure ML workspace with strict reproducibility, governance, and deployment safety constraints. Choose the answer that satisfies dependency order, minimizes rollback risk, and preserves traceability across pipeline runs.
Match each concept with its description.

Items:
- A. Feature set specification
- B. Point-in-time retrieval
- C. Offline feature materialization
Targets:
- 1. Defines feature entities and retrieval logic
- 2. Aligns feature values to event timestamps to avoid leakage
- 3. Produces a training-ready dataset snapshot

## Q10

Sub-subsection 2.3.3: Define the primary metric

You are selecting the primary metric for an AutoML fraud classifier where positives are 0.8% of transactions. Compliance requires minimizing missed fraud cases, and operations can tolerate a moderate increase in manual reviews. If you optimize only for `accuracy`, what is the main risk while ensuring reproducibility across reruns and auditable configuration changes?
Select one answer.

- A. Accuracy can hide poor minority-class detection.
- B. Accuracy is unsupported for classification.
- C. Accuracy typically causes overfitting.
- D. Accuracy can only be used with regression.

## Q11

Sub-subsection 3.1.1: Consume data in a job

A command job must read tabular input from a registered data asset path provided at submission time. Which approach is correct? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.
Select one answer.

- A. Hard-code local absolute file paths in the script.
- B. Pass data path via `${{inputs.training_data}}` and parse as CLI argument.
- C. Copy data manually into the container image before every run.
- D. Use endpoint URL directly as filesystem path.

## Q12

Sub-subsection 3.1.3: Configure an environment for a job run
Sub-subsection 3.1.6: Run a script as a job

Which practices improve reproducibility for scheduled training jobs? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Select all options that are jointly necessary under the constraints and exclude actions that weaken governance controls.
Select two answers.

- A. Pin package versions and base image digests in the training environment definition.
- B. Reference a versioned environment asset in the scheduled job instead of latest aliases.
- C. Use floating dependency constraints and rely on auto-updated base images.
- D. Rebuild the runtime from ad-hoc notebook state before each schedule trigger.

## Q13

Sub-subsection 3.2.2: Create a pipeline
Sub-subsection 3.2.3: Pass data between steps in a pipeline

Pipeline step B intermittently fails because it assumes step A output folder naming convention. What is the best fix? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.
Select one answer.

- A. Disable component isolation; this can help with replace assumptions with but does not fully satisfy the required constraints.
- B. Add retry logic without changing data wiring; this can help with replace assumptions with but does not fully satisfy the required constraints.
- C. Replace assumptions with explicit output-to-input bindings.
- D. Merge all steps into one component; this can help with replace assumptions with but does not fully satisfy the required constraints.

## Q14

Sub-subsection 3.3.1: Define the signature in the MLmodel file

What is the primary benefit of a model signature in MLflow when deploying inference services? Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Choose the single best option that satisfies all constraints and avoids creating downstream operational risk.
Select one answer.

- A. It creates a datastore connection.
- B. It increases endpoint throughput automatically.
- C. It manages autoscaling rules.
- D. It validates expected input/output schema at scoring time.

## Q15

Sub-subsection 3.1.5: Define parameters for a job

A model-validation team needs deterministic parameter wiring for tree-depth controls in YAML command jobs so review gates can verify exact run configuration and reproduce outcomes. Complete both placeholders using the proper input bindings.

```yaml
command: >-
  python train.py --max_depth ___1___ --min_samples_leaf ___2___
inputs:
  max_depth: 8
  min_samples_leaf: 16
```
Select the correct option for each placeholder.

Placeholder ___1___:
- A. ${{inputs.max_depth}}
- B. ${{outputs.max_depth}}
- C. ${{inputs.depth_max}}
Placeholder ___2___:
- A. ${{inputs.compute_name}}
- B. ${{inputs.min_samples_leaf}}
- C. ${{outputs.min_samples_leaf}}

## Q16

Sub-subsection 4.1.1: Select and deploy a language model from the model catalog

You need enterprise-managed API serving for a foundation model with minimal infrastructure work. Which path is best? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.
Select one answer.

- A. Deploy a supported catalog model to a managed endpoint.
- B. Build custom GPU VM serving stack for every team; this can help with deploy supported catalog but does not fully satisfy the required constraints.
- C. Use batch endpoints for conversational real-time use; this can help with deploy supported catalog but does not fully satisfy the required constraints.
- D. Skip deployment and call local files; this can help with deploy supported catalog but does not fully satisfy the required constraints.

## Q17

Sub-subsection 4.2.2: Define and track prompt variants
Sub-subsection 4.2.5: Use tracing to evaluate your flow

You are testing two prompt templates. Which setup produces the fairest comparison? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.
Select one answer.

- A. Evaluate with a single hand-picked prompt input.
- B. Keep model and generation parameters fixed, then compare trace outcomes.
- C. Change model and prompt together for each run.
- D. Disable trace capture to reduce cost.

## Q18

Sub-subsection 4.3.1: Prepare data for RAG, including cleaning, chunking, and embedding

Which tasks are required before building retrieval evaluation sets? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk.
Select all that apply.

- A. Chunk content with metadata retained. with explicit validation checkpoints and operational safeguards.
- B. Remove document provenance identifiers; this partially addresses chunk content with but misses one required constraint.
- C. Clean and normalize source text. with monitored quality gates and governance checks.
- D. Generate embeddings for indexed chunks. with explicit validation checkpoints and operational safeguards.

## Q19

Sub-subsection 4.3.3: Configure an Azure AI Search-based index store

You need semantic vector retrieval and strict metadata filtering by `product`. What should you configure?
Select one answer.

- A. Dynamic schema with no declared filterable fields.
- B. Vector field only; apply product filter in system prompt.
- C. Vector field plus `product` marked filterable in index schema.
- D. Separate metadata file outside the index.

## Q20

Sub-subsection 4.4.3: Run a fine-tuning job

During fine-tuning, training loss steadily decreases, but validation loss has increased for the last four checkpoints. Your team must deliver a model this week, but governance requires evidence that overfitting is actively mitigated before promotion.

What are the best responses?
Select two answers.

- A. Ignore validation because training loss is lower.
- B. Increase regularization or reduce epochs.
- C. Stop early and keep the best validation checkpoint.
- D. Increase model size immediately without diagnosis.
