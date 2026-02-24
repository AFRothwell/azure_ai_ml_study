# Batch 2026-02-22 03 (Question-Only)

## Q1
Sub-subsection 1.1.1: Identify the structure and format for datasets

Your training data arrives as partitioned Parquet files where one partition uses a different column name for the target. You need a repeatable ingestion design for scheduled pipelines. Which approach is best?
Select one answer.

- A. Define a consistent schema mapping in MLTable and normalize target column names before training.
- B. Merge all partitions as-is and fix schema after training.
- C. Convert Parquet to images and use computer vision training.
- D. Ignore inconsistent partitions to keep the pipeline simple.

## Q2
Sub-subsection 1.1.2: Determine the compute specifications for machine learning workloads

A team needs low-latency notebook startup for exploration and separate elastic compute for heavy nightly training. Which setup best satisfies both goals?
Select one answer.

- A. One CPU compute instance for everything.
- B. Dedicated compute instance for notebooks plus autoscaling cluster for jobs.
- C. One autoscaling compute cluster for everything.
- D. Managed online endpoint for both exploration and training.

## Q3
Sub-subsection 1.2.2: Create and manage datastores

Your organization requires centralized secret rotation with minimal YAML changes across projects. Jobs must read from ADLS Gen2 securely. Which datastore authentication model is best?
Select one answer.

- A. Embed account keys in job definitions.
- B. Generate per-run SAS tokens manually in notebooks.
- C. Use identity-based access and RBAC assignments.
- D. Enable anonymous access and mask container names.

## Q4
Sub-subsection 1.2.4: Set up Git integration for source control

You have the following goal:
Track exactly which code revision produced each registered model.

Proposed solution:
Store the repository commit hash with run metadata and require pull-request merges for training code.

Does the solution meet the goal?
Select one answer.

- Yes
- No

## Q5
Sub-subsection 2.1.1: Use automated machine learning for tabular data
Sub-subsection 2.1.4: Select and understand training options, including preprocessing and algorithms

You are configuring AutoML for binary churn prediction with highly imbalanced classes. Which setup is most appropriate?
Select one answer.

- A. Forecasting task with horizon 7.
- B. NLP task using prompt flow.
- C. Regression task with RMSE as primary metric.
- D. Classification task with suitable primary metric for imbalance (for example AUC or F1).

## Q6
Sub-subsection 2.1.5: Evaluate an automated machine learning run, including responsible AI guidelines

A candidate model improves average precision but increases false positives in one customer segment. What is the best next action?
Select one answer.

- A. Perform subgroup analysis and fairness review before promotion.
- B. Approve deployment because average precision improved.
- C. Disable model explanations to reduce complexity.
- D. Retrain only with more epochs and no diagnostics.

## Q7
Sub-subsection 2.2.5: Track model training by using MLflow
Sub-subsection 2.3.3: Define the primary metric

A sweep job specifies `primary_metric="val_loss"`, but your script logs `validation_loss`. How should you fix optimization behavior?
Select one answer.

- A. Change nothing because metric aliases are resolved automatically.
- B. Rename the logged metric or primary metric so names exactly match.
- C. Stop logging metrics to MLflow.
- D. Convert the sweep job to a pipeline job.

## Q8
Sub-subsection 2.3.1: Select a sampling method
Sub-subsection 2.3.2: Define the search space
Sub-subsection 2.3.3: Define the primary metric
Sub-subsection 2.3.4: Define early termination options

Arrange the sweep design steps in the best order.
Drag and drop all options into the correct order.

- A. Choose sampling strategy.
- B. Define search space bounds.
- C. Set primary metric and objective direction.
- D. Configure early termination policy.
- E. Submit run configuration.

## Q9
Sub-subsection 2.2.4: Retrieve features from a feature store to train a model

Match each feature-store concept with its description.
Match each concept with its description.

Items:
- A. Feature retrieval spec
- B. Point-in-time lookup
- C. Offline training set

Targets:
- 1. Defines entities, features, and retrieval logic
- 2. Prevents leakage by using event-time-consistent values
- 3. Output dataset for model fitting

## Q10
Sub-subsection 3.1.1: Consume data in a job
Sub-subsection 3.1.5: Define parameters for a job

A command job fails because the script ignores passed inputs and reads a local absolute path. What is the best correction?
Select one answer.

- A. Replace data input with model registry URI.
- B. Copy source data into Docker image at build time.
- C. Use `${{inputs.<name>}}` in command and parse it as script argument.
- D. Run the script only on compute instance terminals.

## Q11
Sub-subsection 3.1.3: Configure an environment for a job run
Sub-subsection 3.1.6: Run a script as a job

Your team must reproduce a training run six months later. Which environment practice is most reliable?
Select one answer.

- A. Use unpinned `latest` package versions.
- B. Install dependencies interactively before each run.
- C. Keep package notes in a wiki page only.
- D. Version and pin the Azure ML environment in the job spec.

## Q12
Sub-subsection 3.2.2: Create a pipeline
Sub-subsection 3.2.3: Pass data between steps in a pipeline

A pipeline uses implicit folder conventions between components and breaks after a refactor. Which redesign is best?
Select one answer.

- A. Use explicit component output-input bindings in the pipeline graph.
- B. Depend on shared current working directory.
- C. Write all intermediate files to notebook temp paths.
- D. Disable component isolation.

## Q13
Sub-subsection 3.3.1: Define the signature in the MLmodel file

An MLflow model is promoted to endpoint, but callers send a column with wrong type and get runtime errors. Which model artifact helps detect this earlier?
Select one answer.

- A. Endpoint traffic split config.
- B. Signature with expected column names and types.
- C. Datastore mount path.
- D. Workspace location metadata.

## Q14
Sub-subsection 3.1.5: Define parameters for a job

```yaml
command: >-
  python train.py --batch_size ___1___ --learning_rate ___2___
inputs:
  batch_size: 64
  learning_rate: 0.001
```

Select the correct option for each placeholder.

For each blank, select the correct option:
- ___1___
  - A. ${{inputs.batch_size}}
  - B. ${{outputs.batch_size}}
- ___2___
  - A. ${{inputs.compute_cluster}}
  - B. ${{inputs.learning_rate}}

## Q15
Sub-subsection 4.1.1: Select and deploy a language model from the model catalog

You need managed deployment for a generative model with enterprise-ready API access and reduced ops burden. Which choice is best?
Select one answer.

- A. Blob storage static hosting.
- B. Manual VM hosting with custom Flask app only.
- C. Global Standard deployment from model catalog.
- D. Batch endpoint for chat requests.

## Q16
Sub-subsection 4.1.2: Compare language models using benchmarks

You must shortlist models for multilingual customer support. Which evidence should be prioritized first?
Select one answer.

- A. Number of training GPUs reported.
- B. Highest context window only.
- C. Newest release timestamp only.
- D. Relevant benchmark/leaderboard performance for multilingual tasks.

## Q17
Sub-subsection 4.2.2: Define and track prompt variants
Sub-subsection 4.2.5: Use tracing to evaluate your flow

You want to compare two system prompts for grounded answers while keeping the experiment fair. What should you do?
Select one answer.

- A. Keep model and parameters fixed, vary prompt, and compare traces.
- B. Change model deployment and prompt together.
- C. Evaluate only with one anecdotal example.
- D. Turn off tracing to reduce latency.

## Q18
Sub-subsection 4.3.1: Prepare data for RAG, including cleaning, chunking, and embedding

For a RAG pipeline, which steps should be completed before retrieval evaluation?
Select two answers.

- A. Normalize source text and remove irrelevant boilerplate.
- B. Chunk content and preserve metadata per chunk.
- C. Disable embeddings and use lexical search only.
- D. Skip document-level identifiers.

## Q19
Sub-subsection 4.3.3: Configure an Azure AI Search-based index store

Your solution needs vector search plus metadata filtering by `product_line`. Which index design is correct?
Select one answer.

- A. Use vector field only and perform filtering in prompts.
- B. Configure vector field and mark `product_line` as filterable.
- C. Store metadata exclusively in external files.
- D. Avoid schema definitions to keep ingestion fast.

## Q20
Sub-subsection 4.4.3: Run a fine-tuning job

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

For each blank, select the correct option:
- ___1___
  - A. Reduce epochs
  - B. Increase epochs significantly
- ___2___
  - A. Increase learning rate aggressively
  - B. Keep conservative validated learning rate
