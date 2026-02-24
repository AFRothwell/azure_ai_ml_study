# Batch 2026-02-22 02 (Question-Only)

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

A team runs unpredictable burst training jobs and wants cost control without manual cluster resize operations. They also need separate interactive compute for notebook debugging. Which setup best fits?
Select one answer.

- A. Single always-on compute instance for all workloads.
- B. Autoscaling compute cluster for jobs plus a separate compute instance for notebooks.
- C. Managed online endpoint for both training and development.
- D. One attached AKS cluster dedicated to experimentation.

## Q3
Sub-subsection 1.2.2: Create and manage datastores

Security policy forbids long-lived secrets in code or YAML files. Jobs must still access Blob storage reliably. Which datastore strategy should you use?
Select one answer.

- A. Account key stored in environment variables in each script.
- B. SAS token hard-coded in pipeline component definitions.
- C. Identity-based datastore access with role assignments.
- D. Public read container with private naming conventions.

## Q4
Sub-subsection 1.2.4: Set up Git integration for source control

You have the following goal:
Guarantee that every production model can be traced to an exact code snapshot.

Proposed solution:
Tag the commit used for training and persist the tag/commit hash with run metadata.

Does the solution meet the goal?
Select one answer.

- Yes
- No

## Q5
Sub-subsection 2.1.1: Use automated machine learning for tabular data
Sub-subsection 2.1.4: Select and understand training options, including preprocessing and algorithms

You must build a tabular demand forecast for the next 14 days from timestamped sales records. Which AutoML configuration is most appropriate?
Select one answer.

- A. Classification with random split and accuracy as primary metric.
- B. Regression with no time column and no forecast horizon.
- C. NLP with text featurization on item descriptions only.
- D. Forecasting with time column configured and horizon set to 14.

## Q6
Sub-subsection 2.1.5: Evaluate an automated machine learning run, including responsible AI guidelines

Your best AutoML candidate increases overall AUC, but one protected subgroup shows a large false-negative increase. What should you do before deployment?
Select one answer.

- A. Review fairness metrics and subgroup behavior, then mitigate before release.
- B. Deploy because aggregate AUC improved.
- C. Ignore subgroup drift if confidence intervals overlap.
- D. Re-run AutoML with more iterations only.

## Q7
Sub-subsection 2.2.5: Track model training by using MLflow
Sub-subsection 2.3.3: Define the primary metric

A sweep configuration optimizes `f1_score`, but your script logs only `f1`. Trials complete, yet optimization behaves unexpectedly. What is the most likely cause?
Select one answer.

- A. Sweep ignores MLflow metrics completely.
- B. Primary metric name must exactly match the logged metric key.
- C. F1 metrics are auto-normalized by Azure Machine Learning.
- D. Early termination prevents primary metric evaluation.

## Q8
Sub-subsection 2.3.1: Select a sampling method
Sub-subsection 2.3.2: Define the search space
Sub-subsection 2.3.3: Define the primary metric
Sub-subsection 2.3.4: Define early termination options

Arrange the hyperparameter tuning setup in the best sequence.
Drag and drop all options into the correct order.

- A. Choose a sampling strategy.
- B. Define search-space bounds.
- C. Set primary metric and optimization direction.
- D. Configure early termination policy.
- E. Submit the sweep job.

## Q9
Sub-subsection 2.2.4: Retrieve features from a feature store to train a model

Match each feature-store concept with its function.
Match each concept with its description.

Items:
- A. Feature set specification
- B. Point-in-time correct join
- C. Materialized training dataset

Targets:
- 1. Defines which features, keys, and transformations are retrieved
- 2. Ensures only historically available feature values are used
- 3. Output table used directly for model training

## Q10
Sub-subsection 3.1.1: Consume data in a job
Sub-subsection 3.1.5: Define parameters for a job

A training job works in local notebooks but fails in cloud runs because the script uses `./data/train.csv`. Which correction is best?
Select one answer.

- A. Replace training input with endpoint scoring URI.
- B. Copy data into source folder before each job submission.
- C. Add a job input and pass the mounted path via command-line argument.
- D. Use relative paths and increase timeout.

## Q11
Sub-subsection 3.1.3: Configure an environment for a job run
Sub-subsection 3.1.6: Run a script as a job

Two team members run the same script and get different results due to package drift. Which practice best improves reproducibility?
Select one answer.

- A. Install packages interactively on compute instance before each run.
- B. Store `pip freeze` in notebook markdown only.
- C. Use latest package versions each time for freshness.
- D. Pin and version the Azure ML environment used by the job.

## Q12
Sub-subsection 3.2.2: Create a pipeline
Sub-subsection 3.2.3: Pass data between steps in a pipeline

In a pipeline, preprocessing output path is manually retyped in training step arguments, causing intermittent path mismatches. What is the most robust design?
Select one answer.

- A. Pass artifacts through explicit component output/input bindings.
- B. Use hard-coded shared storage paths across all components.
- C. Use environment variables to infer previous step paths.
- D. Merge all steps into one script to avoid outputs.

## Q13
Sub-subsection 3.3.1: Define the signature in the MLmodel file

A logged model fails online inference when callers send unexpected columns. Which logging addition reduces this risk?
Select one answer.

- A. Add datastore URI to model tags.
- B. Define model signature (and optionally input example) during logging.
- C. Set endpoint SKU in MLmodel metadata.
- D. Increase request timeout.

## Q14
Sub-subsection 3.1.5: Define parameters for a job

```yaml
command: >-
  python train.py --train_data ___1___ --epochs ___2___
inputs:
  train_data: azureml:customer_train:4
  epochs: 30
```

Select the correct option for each placeholder.

For each blank, select the correct option:
- ___1___
  - A. ${{inputs.train_data}}
  - B. ${{outputs.train_data}}
- ___2___
  - A. ${{inputs.compute_name}}
  - B. ${{inputs.epochs}}

## Q15
Sub-subsection 4.1.1: Select and deploy a language model from the model catalog

A product team wants low-ops, API-based access to a foundation model with managed infrastructure and production-friendly defaults. Which option is best?
Select one answer.

- A. Use batch endpoint for interactive chat traffic.
- B. Build custom VM inference service from scratch.
- C. Deploy as Global Standard model endpoint.
- D. Host model artifacts in Blob and call directly.

## Q16
Sub-subsection 4.1.2: Compare language models using benchmarks

You are selecting among several instruction-tuned models for summarization and QA. Which evidence should drive the initial shortlist?
Select one answer.

- A. Lowest embedding dimension.
- B. Highest parameter count only.
- C. Most recent model release date only.
- D. Benchmark results aligned to summarization/QA tasks.

## Q17
Sub-subsection 4.2.2: Define and track prompt variants
Sub-subsection 4.2.5: Use tracing to evaluate your flow

You need to determine whether a rewritten system prompt improves groundedness. Which experiment design is best?
Select one answer.

- A. Keep model/settings fixed, compare prompt variants, and inspect traces.
- B. Change prompt, model, and temperature together for maximum gain.
- C. Compare only latency metrics and skip output review.
- D. Disable tracing to avoid observer effects.

## Q18
Sub-subsection 4.3.1: Prepare data for RAG, including cleaning, chunking, and embedding

Which actions are part of robust RAG data preparation?
Select all that apply.

- A. Remove boilerplate/noise and normalize source text.
- B. Chunk content using semantic or overlap-aware strategy.
- C. Store chunk metadata such as source and section identifiers.
- D. Generate embeddings for indexed chunks.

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

Select the correct option for each placeholder.

For each blank, select the correct option:
- ___1___
  - A. Decrease epochs
  - B. Increase epochs significantly
- ___2___
  - A. Increase learning rate sharply
  - B. Keep validated conservative learning rate
