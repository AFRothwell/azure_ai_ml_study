## Q1

Sub-subsection 1.1.1: Identify the structure and format for datasets

You receive CSV exports from multiple business units with different date formats and missing target labels in some rows. You need a training dataset that is reproducible and safe for scheduled retraining. Which approach is best?
Select one answer.

- A. Standardize schema and types with MLTable transformations, then enforce non-null label rows.
- B. Drop all rows that contain null values in any column.
- C. Train directly from raw files and let the model infer date formats.
- D. Convert every field to string to avoid schema conflicts.

## Q2

Sub-subsection 1.1.2: Determine the compute specifications for machine learning workloads

A team runs unpredictable burst training jobs and wants cost control without manual cluster resize operations. They also need separate interactive compute for notebook debugging. Which setup best fits while ensuring reproducibility across reruns and auditable configuration changes?
Select one answer.

- A. Single typically-on compute instance for all workloads.
- B. Autoscaling compute cluster for jobs plus a separate compute instance for notebooks.
- C. Managed online endpoint for both training and development. and requires separate batch compute for retraining jobs.
- D. One attached AKS cluster dedicated to experimentation.

## Q3

Sub-subsection 1.2.2: Create and manage datastores

Security policy forbids long-lived secrets in code or YAML files. Jobs must still access Blob storage reliably. Which datastore strategy should you use? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk.
Select one answer.

- A. Account key stored in environment variables in each script; this partially addresses identity based datastore but misses one required constraint.
- B. SAS token hard-coded in pipeline component definitions; this partially addresses identity based datastore but misses one required constraint.
- C. Identity-based datastore access with role assignments. with monitored quality gates and governance checks.
- D. Public read container with private naming conventions; this partially addresses identity based datastore but misses one required constraint.

## Q4

Sub-subsection 1.2.4: Set up Git integration for source control

You have the following goal: Guarantee that each production model can be reconstructed from exact training code state for reproducibility and audit response. Proposed solution: Store immutable commit SHA and release tag with training runs and model registrations, and require reviewed merges before production training triggers. Does the solution meet the goal? Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Answer based on whether the proposal satisfies the technical and governance constraints in this scenario.
Select one answer.

- Yes
- No

## Q5

Sub-subsection 2.1.1: Use automated machine learning for tabular data
Sub-subsection 2.1.4: Select and understand training options, including preprocessing and algorithms

You must build a tabular demand forecast for the next 14 days from timestamped sales records. Which AutoML configuration is most appropriate? Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Choose the single best option that satisfies all constraints and avoids creating downstream operational risk.
Select one answer.

- A. Classification with random split and accuracy as primary metric.
- B. Regression with no time column and no forecast horizon.
- C. NLP with text featurization on item descriptions only.
- D. Forecasting with time column configured and horizon set to 14.

## Q6

Sub-subsection 2.1.5: Evaluate an automated machine learning run, including responsible AI guidelines

Your best AutoML candidate increases overall AUC, but one protected subgroup shows a large false-negative increase. What should you do before deployment? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.
Select one answer.

- A. Review fairness metrics and subgroup behavior, then mitigate before release.
- B. Deploy because aggregate AUC improved; this can help with review fairness metrics but does not fully satisfy the required constraints.
- C. Ignore subgroup drift if confidence intervals overlap; this can help with review fairness metrics but does not fully satisfy the required constraints.
- D. Re-run AutoML with more iterations only; this can help with review fairness metrics but does not fully satisfy the required constraints.

## Q7

Sub-subsection 2.2.5: Track model training by using MLflow
Sub-subsection 2.3.3: Define the primary metric

A hyperparameter sweep sets objective metric `f1_score`, but the training script logs only `f1`. Trials run and complete, yet ranking chooses weak candidates and does not reflect intended optimization behavior. What is the most likely root cause?
Select one answer.

- A. Sweep ranking ignores logged metrics and uses job duration by default.
- B. The configured objective key must match the logged metric name exactly.
- C. Similar metric names are automatically aliased during optimization.
- D. Early termination usually prevents objective metric collection.

## Q8

Sub-subsection 2.3.1: Select a sampling method
Sub-subsection 2.3.2: Define the search space
Sub-subsection 2.3.3: Define the primary metric
Sub-subsection 2.3.4: Define early termination options

Arrange the hyperparameter tuning setup in the best sequence. Your team is operating this in an Azure ML workspace with strict reproducibility, governance, and deployment safety constraints. Choose the answer that satisfies dependency order, minimizes rollback risk, and preserves traceability across pipeline runs.
Drag and drop all options into the correct order.

- A. Choose a sampling strategy.
- B. Define search-space bounds.
- C. Set primary metric and optimization direction.
- D. Configure early termination policy.
- E. Submit the sweep job.

## Q9

Sub-subsection 2.2.4: Retrieve features from a feature store to train a model

Match each feature-store concept with its function. Your team is operating this in an Azure ML workspace with strict reproducibility, governance, and deployment safety constraints. Choose the answer that satisfies dependency order, minimizes rollback risk, and preserves traceability across pipeline runs.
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

A training script works locally but fails in cloud runs because it reads `./data/train.csv`. You need reproducible jobs with explicit input binding and portable paths. Which correction is best?
Select one answer.

- A. Replace training input with endpoint scoring URI paths.
- B. Copy data into source tree before every job submission.
- C. Declare job input and pass mounted path as runtime argument.
- D. Keep relative paths and increase timeout/retry settings.

## Q11

Sub-subsection 3.1.3: Configure an environment for a job run
Sub-subsection 3.1.6: Run a script as a job

Two team members run the same script and get different results due to package drift. Which practice best improves reproducibility? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.
Select one answer.

- A. Install packages interactively on compute instance before each run; this can help with version azure environment but does not fully satisfy the required constraints.
- B. Store `pip freeze` in notebook markdown only; this can help with version azure environment but does not fully satisfy the required constraints.
- C. Use latest package versions each time for freshness; this can help with version azure environment but does not fully satisfy the required constraints.
- D. Pin and version the Azure ML environment used by the job.

## Q12

Sub-subsection 3.2.2: Create a pipeline
Sub-subsection 3.2.3: Pass data between steps in a pipeline

In a pipeline, preprocessing output path is manually retyped in training step arguments, causing intermittent path mismatches. What is the most robust design? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.
Select one answer.

- A. Pass artifacts through explicit component output/input bindings.
- B. Use hard-coded shared storage paths across all components; this can help with pass artifacts through but does not fully satisfy the required constraints.
- C. Use environment variables to infer previous step paths; this can help with pass artifacts through but does not fully satisfy the required constraints.
- D. Merge all steps into one script to avoid outputs; this can help with pass artifacts through but does not fully satisfy the required constraints.

## Q13

Sub-subsection 3.3.1: Define the signature in the MLmodel file

A logged model fails online inference when callers send unexpected columns. Which logging addition reduces this risk? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk.
Select one answer.

- A. Add datastore URI to model tags; this partially addresses define model signature but misses one required constraint.
- B. Define model signature (and optionally input example) during logging.
- C. Set endpoint SKU in MLmodel metadata; this partially addresses define model signature but misses one required constraint.
- D. Increase request timeout; this partially addresses define model signature but misses one required constraint.

## Q14

Sub-subsection 3.1.5: Define parameters for a job

A reproducible command job must bind runtime parameters from declared inputs so reviewers can validate configuration lineage before promotion. Complete both placeholders so training data and epoch controls are wired through the correct input references.

```yaml
command: >-
  python train.py --train_data ___1___ --epochs ___2___
inputs:
  train_data: azureml:customer_train:4
  epochs: 30
```
Select the correct option for each placeholder.

Placeholder ___1___:
- A. ${{inputs.train_data}}
- B. ${{outputs.train_data}}
- C. ${{inputs.training_data_uri}}
Placeholder ___2___:
- A. ${{inputs.compute_name}}
- B. ${{inputs.epochs}}
- C. ${{outputs.epochs}}

## Q15

Sub-subsection 4.1.1: Select and deploy a language model from the model catalog

A product team wants low-ops, API-based access to a foundation model with managed infrastructure and production-friendly defaults. Which option is best? Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Choose the single best option that satisfies all constraints and avoids creating downstream operational risk.
Select one answer.

- A. Use batch endpoint for interactive chat traffic.
- B. Build custom VM inference service from scratch.
- C. Deploy as Global Standard model endpoint.
- D. Host model artifacts in Blob and call directly.

## Q16

Sub-subsection 4.1.2: Compare language models using benchmarks

You are selecting among several instruction-tuned models for summarization and QA. Which evidence should drive the initial shortlist? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.
Select one answer.

- A. Lowest embedding dimension; this can help with benchmark results aligned but does not fully satisfy the required constraints.
- B. Highest parameter count only; this can help with benchmark results aligned but does not fully satisfy the required constraints.
- C. Most recent model release date only; this can help with benchmark results aligned but does not fully satisfy the required constraints.
- D. Benchmark results aligned to summarization/QA tasks.

## Q17

Sub-subsection 4.2.2: Define and track prompt variants
Sub-subsection 4.2.5: Use tracing to evaluate your flow

You need to determine whether a rewritten system prompt improves groundedness in a governed workspace flow. The experiment must isolate prompt effects, keep model settings fixed, and preserve step-level tracing for audit. Which design is best?
Select one answer.

- A. Keep model/settings fixed, compare prompt variants, and inspect traces.
- B. Change prompt, model, and temperature together for maximum gain.
- C. Compare only latency metrics and skip output review.
- D. Disable tracing to avoid observer effects.

## Q18

Sub-subsection 4.3.1: Prepare data for RAG, including cleaning, chunking, and embedding

Which actions are part of robust RAG data preparation? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk. Decisions must remain valid across CI/CD promotion gates, rollback drills, and compliance audits. Choose the option set that satisfies all constraints while preserving reproducibility and rollback safety.
Select all that apply.

- A. Remove boilerplate/noise and normalize source text. with explicit constraints for reproducibility, traceability, and rollback safety.
- B. Chunk content using semantic or overlap-aware strategy. with explicit constraints for reproducibility, traceability, and rollback safety.
- C. Store chunk metadata such as source and section identifiers. with explicit constraints for reproducibility, traceability, and rollback safety.
- D. Generate embeddings only at query time and skip vector indexing during ingestion. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.

## Q19

Sub-subsection 4.3.3: Configure an Azure AI Search-based index store

You need hybrid retrieval with semantic ranking and metadata filters by `region`. Which index configuration best supports this?
Select one answer.

- A. Keep only vector field and filter by prompt instructions.
- B. Include vector field and configure `region` as filterable metadata.
- C. Store metadata inside plain text body only.
- D. Avoid schema fields and depend on default parser behavior.

## Q20

Sub-subsection 4.4.3: Run a fine-tuning job

```python job = { "epochs": ___1___, "learning_rate": ___2___, "train_data": "azureml:chat_train:2", "validation_data": "azureml:chat_val:2" } # Observed: # - train loss decreases # - validation loss worsens after early epochs ```. Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Pick the completion that enforces required behavior for robust pipeline and endpoint execution.
Select the correct option for each placeholder.

Placeholder ___1___:
- A. Decrease epochs
- B. Increase epochs significantly
Placeholder ___2___:
- A. Increase learning rate sharply
- B. Keep validated conservative learning rate
