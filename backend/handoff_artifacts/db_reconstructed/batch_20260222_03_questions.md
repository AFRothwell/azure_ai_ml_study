## Q1

Sub-subsection 1.1.1: Identify the structure and format for datasets

Training data arrives as partitioned Parquet where one partition uses an alternate target-column name and another introduces nullable numeric drift. You need deterministic, scheduled ingestion with reproducible schema behavior across runs. Which approach is best?
Select one answer.

- A. Convert Parquet partitions to images and train a vision model.
- B. Merge partitions unchanged and reconcile schema only after training.
- C. Define MLTable schema mapping and normalize target columns before training.
- D. Drop inconsistent partitions to keep pipeline steps simple.

## Q2

Sub-subsection 1.1.2: Determine the compute specifications for machine learning workloads

A team needs low-latency notebook startup for exploration and separate elastic compute for heavy nightly training. Which setup best satisfies both goals while ensuring reproducibility across reruns and auditable configuration changes?
Select one answer.

- A. One CPU compute instance for daytime exploration only, not scheduled training.
- B. Managed online endpoint for both exploration and training. and requires separate batch compute for retraining jobs.
- C. One autoscaling compute cluster for daytime exploration only, not scheduled training.
- D. Dedicated compute instance for notebooks plus autoscaling cluster for jobs.

## Q3

Sub-subsection 1.2.2: Create and manage datastores

Your organization requires centralized secret rotation with minimal YAML changes across projects. Jobs must read from ADLS Gen2 securely. Which datastore authentication model is best? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.
Select one answer.

- A. Use identity-based access and RBAC assignments.
- B. Generate per-run SAS tokens manually in notebooks.
- C. Embed account keys in job definitions.
- D. Enable anonymous access and mask container names.

## Q4

Sub-subsection 1.2.4: Set up Git integration for source control

You have the following goal: Track exactly which code revision produced each registered model so investigations, rollback decisions, and compliance reviews can reconstruct training context without ambiguity. Proposed solution: Store the repository commit hash with run metadata and require pull-request merges for training code before release branches trigger production training. Does the solution meet the goal? Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Answer based on whether the proposal satisfies the technical and governance constraints in this scenario.
Select one answer.

- Yes
- No

## Q5

Sub-subsection 2.1.1: Use automated machine learning for tabular data
Sub-subsection 2.1.4: Select and understand training options, including preprocessing and algorithms

You are configuring AutoML for binary churn prediction with highly imbalanced classes. Which setup is most appropriate? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.
Select one answer.

- A. Forecasting task with horizon 7.
- B. Classification task with suitable primary metric for imbalance (for example AUC or F1).
- C. Regression task with RMSE as primary metric.
- D. NLP task using prompt flow.

## Q6

Sub-subsection 2.1.5: Evaluate an automated machine learning run, including responsible AI guidelines

A candidate model improves average precision but increases false positives in one customer segment. What is the best next action? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.
Select one answer.

- A. Disable model explanations to reduce complexity; this can help with perform subgroup analysis but does not fully satisfy the required constraints.
- B. Approve deployment because average precision improved; this can help with perform subgroup analysis but does not fully satisfy the required constraints.
- C. Perform subgroup analysis and fairness review before promotion.
- D. Retrain only with more epochs and no diagnostics; this can help with perform subgroup analysis but does not fully satisfy the required constraints.

## Q7

Sub-subsection 2.2.5: Track model training by using MLflow
Sub-subsection 2.3.3: Define the primary metric

A sweep sets `primary_metric="val_loss"`, but the script logs `validation_loss`. Jobs complete, yet ranking does not track true loss behavior. What change fixes optimization selection? Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Choose the single best option that satisfies all constraints and avoids creating downstream operational risk.
Select one answer.

- A. Keep names unchanged because alias mapping resolves metric differences.
- B. Convert the sweep into a pipeline job to avoid objective key matching.
- C. Stop logging metrics and rank runs by final artifact quality.
- D. Rename logged metric or configured objective so the keys align.

## Q8

Sub-subsection 2.3.1: Select a sampling method
Sub-subsection 2.3.2: Define the search space
Sub-subsection 2.3.3: Define the primary metric
Sub-subsection 2.3.4: Define early termination options

Arrange the sweep design steps in the best order. Your team is operating this in an Azure ML workspace with strict reproducibility, governance, and deployment safety constraints. Choose the answer that satisfies dependency order, minimizes rollback risk, and preserves traceability across pipeline runs.
Drag and drop all options into the correct order.

- A. Choose sampling strategy.
- B. Define search space bounds.
- C. Set primary metric and objective direction.
- D. Configure early termination policy.
- E. Submit run configuration.

## Q9

Sub-subsection 2.2.4: Retrieve features from a feature store to train a model

Match each feature-store concept with its description. Your team is operating this in an Azure ML workspace with strict reproducibility, governance, and deployment safety constraints. Choose the answer that satisfies dependency order, minimizes rollback risk, and preserves traceability across pipeline runs.
Match each concept with its description.

Items:
- A. Retrieval specification
- B. Point-in-time join
- C. Offline feature set
Targets:
- 1. Defines which features and transformations are fetched for a training scenario.
- 2. Aligns features to event timestamps to prevent future-data leakage.
- 3. Materialized table used as model-training input.

## Q10

Sub-subsection 3.1.1: Consume data in a job
Sub-subsection 3.1.5: Define parameters for a job

A command job fails because the script ignores passed inputs and reads a local absolute path. What is the best correction? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.
Select one answer.

- A. Use `${{inputs.<name>}}` in command and parse it as script argument.
- B. Copy source data into Docker image at build time; this can help with inputs name command but does not fully satisfy the required constraints.
- C. Replace data input with model registry URI; this can help with inputs name command but does not fully satisfy the required constraints.
- D. Run the script only on compute instance terminals; this can help with inputs name command but does not fully satisfy the required constraints.

## Q11

Sub-subsection 3.1.3: Configure an environment for a job run
Sub-subsection 3.1.6: Run a script as a job

Your team must reproduce a training run six months later. Which environment practice is most reliable? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.
Select one answer.

- A. Use unpinned `latest` package versions; this can help with version azure environment but does not fully satisfy the required constraints.
- B. Version and pin the Azure ML environment in the job spec.
- C. Keep package notes in a wiki page only; this can help with version azure environment but does not fully satisfy the required constraints.
- D. Install dependencies interactively before each run; this can help with version azure environment but does not fully satisfy the required constraints.

## Q12

Sub-subsection 3.2.2: Create a pipeline
Sub-subsection 3.2.3: Pass data between steps in a pipeline

A pipeline uses implicit folder conventions between components and breaks after a refactor. Which redesign is best? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.
Select one answer.

- A. Write all intermediate files to notebook temp paths; this can help with explicit component output but does not fully satisfy the required constraints.
- B. Depend on shared current working directory; this can help with explicit component output but does not fully satisfy the required constraints.
- C. Use explicit component output-input bindings in the pipeline graph.
- D. Disable component isolation; this can help with explicit component output but does not fully satisfy the required constraints.

## Q13

Sub-subsection 3.3.1: Define the signature in the MLmodel file

A model team is promoting an MLflow package to a governed workspace endpoint, and integration consumers submit tabular payloads from multiple services. You must catch schema drift before runtime failures, preserve reproducibility across model versions, and document expected field types for contract testing. Which model artifact helps detect this earlier?
Select one answer.

- A. MLmodel flavor metadata for runtime packaging only.
- B. Model registry tags for ownership and approval only.
- C. Model artifact path references for storage location only.
- D. Model signature with expected input column names and types.

## Q14

Sub-subsection 3.1.5: Define parameters for a job

A governed training workflow must bind batch and learning-rate parameters from declared inputs to avoid schema drift and hidden defaults during scheduled reruns. Complete both placeholders so command arguments are mapped to the correct runtime inputs.

```yaml
command: >-
  python train.py --batch_size ___1___ --learning_rate ___2___
inputs:
  batch_size: 64
  learning_rate: 0.001
```
Select the correct option for each placeholder.

Placeholder ___1___:
- A. ${{inputs.batch_size}}
- B. ${{outputs.batch_size}}
- C. ${{inputs.batch}}
Placeholder ___2___:
- A. ${{inputs.compute_cluster}}
- B. ${{inputs.learning_rate}}
- C. ${{outputs.learning_rate}}

## Q15

Sub-subsection 4.1.1: Select and deploy a language model from the model catalog

You need managed deployment for a generative model with enterprise API governance, predictable scaling, and low operational overhead in an Azure workspace. The solution must support production traffic patterns without custom infrastructure maintenance. Which choice is best?
Select one answer.

- A. Global Standard model-catalog deployment with managed scaling.
- B. Manual VM deployment with custom app-managed scaling.
- C. Static blob hosting with app-layer request handling.
- D. Batch endpoint deployment for interactive chat traffic.

## Q16

Sub-subsection 4.1.2: Compare language models using benchmarks

You must shortlist models for multilingual customer support. Which evidence should be prioritized first? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk.
Select one answer.

- A. Number of training GPUs reported; this partially addresses relevant benchmark leaderboard but misses one required constraint.
- B. Relevant benchmark/leaderboard performance for multilingual tasks.
- C. Newest release timestamp only; this partially addresses relevant benchmark leaderboard but misses one required constraint.
- D. Highest context window only; this partially addresses relevant benchmark leaderboard but misses one required constraint.

## Q17

Sub-subsection 4.2.2: Define and track prompt variants
Sub-subsection 4.2.5: Use tracing to evaluate your flow

You are comparing two prompt variants for grounded answers in the same workspace, and leadership requires a fair experiment with reproducible evidence before endpoint rollout. You must isolate prompt impact from model and temperature changes while preserving trace-based diagnostics. What should you do?
Select one answer.

- A. Evaluate only with one anecdotal example.
- B. Change model deployment and prompt together.
- C. Keep model and parameters fixed, vary prompt, and compare traces.
- D. Turn off tracing to reduce latency.

## Q18

Sub-subsection 4.3.1: Prepare data for RAG, including cleaning, chunking, and embedding

For a RAG pipeline, which steps should be completed before retrieval evaluation? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Select all options that are jointly necessary under the constraints and exclude actions that weaken governance controls.
Select two answers.

- A. Normalize source text and remove irrelevant boilerplate.
- B. Chunk content and preserve metadata per chunk.
- C. Disable embeddings and use lexical search only; this can help with normalize source text but does not fully satisfy the required constraints.
- D. Skip document-level identifiers; this can help with normalize source text but does not fully satisfy the required constraints.

## Q19

Sub-subsection 4.3.3: Configure an Azure AI Search-based index store

Your solution needs vector search plus metadata filtering by `product_line`. Which index design is correct? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.
Select one answer.

- A. Use vector field only and perform filtering in prompts.
- B. Avoid schema definitions to keep ingestion fast.
- C. Store metadata exclusively in external files.
- D. Configure vector field and mark `product_line` as filterable.

## Q20

Sub-subsection 4.4.3: Run a fine-tuning job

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
Select the correct option for each placeholder.

Placeholder ___1___:
- A. Reduce epochs to limit overfitting drift
- B. Increase epochs to force memorization
Placeholder ___2___:
- A. Increase learning rate aggressively
- B. Keep conservative validated learning rate
