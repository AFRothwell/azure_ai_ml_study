# Batch 2026-02-23 01 (Question-Only)

## Q1
Sub-subsection 1.1.1: Identify the structure and format for datasets

A training table includes `customer_id`, `event_time`, and `churn_label`. Some rows miss `churn_label` and some columns are inferred as string in one partition and integer in another. What should you do first?
Select one answer.

- A. Standardize schema and handle missing target values before training.
- B. Train immediately and let the algorithm infer target semantics.
- C. Convert all columns to string to avoid schema mismatch.
- D. Drop `event_time` and keep all other rows unchanged.

## Q2
Sub-subsection 1.1.2: Determine the compute specifications for machine learning workloads

Data scientists need interactive notebooks during work hours and autoscaling GPU training at night. Which design is best?
Select one answer.

- A. A single always-on GPU compute instance for every workload.
- B. A compute instance for development plus a separate autoscaling cluster for jobs.
- C. One autoscaling cluster for notebooks and training together.
- D. A managed online endpoint for notebook execution.

## Q3
Sub-subsection 1.2.2: Create and manage datastores

Security policy disallows embedded credentials in YAML files. Jobs must access ADLS Gen2 from Azure ML. Which datastore approach is preferred?
Select one answer.

- A. Hard-code storage account keys in each job.
- B. Upload data to local notebook folders before each run.
- C. Use identity-based access with RBAC.
- D. Use anonymous blob access for non-production.

## Q4
Sub-subsection 1.2.4: Set up Git integration for source control

You have the following goal:
Ensure every production model can be traced to an exact reviewed code version.

Proposed solution:
Require pull requests for training code and log the commit SHA in run metadata.

Does the solution meet the goal?
Select one answer.

- Yes
- No

## Q5
Sub-subsection 2.1.1: Use automated machine learning for tabular data
Sub-subsection 2.1.4: Select and understand training options, including preprocessing and algorithms

You need to predict customer churn and classes are imbalanced. Which AutoML setup is most appropriate?
Select one answer.

- A. Forecasting with horizon set to 30.
- B. Image classification with transfer learning.
- C. Regression with MAE as the primary metric.
- D. Classification with an imbalance-aware metric such as AUC weighted.

## Q6
Sub-subsection 2.1.5: Evaluate an automated machine learning run, including responsible AI guidelines

A model raises overall accuracy but worsens false negative rate for one demographic group. What is the best next step?
Select one answer.

- A. Perform subgroup evaluation and fairness review before promotion.
- B. Deploy because global accuracy increased.
- C. Remove sensitive features and skip further checks.
- D. Increase training epochs and deploy the new model.

## Q7
Sub-subsection 2.2.5: Track model training by using MLflow

You log metrics and parameters in MLflow but runs are hard to compare across experiments. Which practice improves traceability most?
Select one answer.

- A. Reuse one run name for all experiments.
- B. Log consistent metric names and key parameters for every run.
- C. Disable autologging to reduce metadata.
- D. Keep results only in notebook output cells.

## Q8
Sub-subsection 2.3.1: Select a sampling method
Sub-subsection 2.3.2: Define the search space
Sub-subsection 2.3.3: Define the primary metric
Sub-subsection 2.3.4: Define early termination options

Arrange the hyperparameter sweep design sequence.
Drag and drop all options into the correct order.

- A. Select sampling strategy.
- B. Define parameter search space.
- C. Set optimization metric and objective direction.
- D. Configure early termination policy.
- E. Submit sweep run.

## Q9
Sub-subsection 2.2.4: Retrieve features from a feature store to train a model

Match each feature-store concept with its description.
Match each concept with its description.

Items:
- A. Feature retrieval specification
- B. Point-in-time join
- C. Offline feature dataset

Targets:
- 1. Defines entities and feature lookup rules
- 2. Uses event-time aligned values to avoid leakage
- 3. Materialized dataset for model training

## Q10
Sub-subsection 2.3.2: Define the search space

A teammate proposes this search space for learning rate: `{choice: [0.001]}`. What is the main issue?
Select one answer.

- A. It is invalid because learning rate must be integer.
- B. It always causes overfitting.
- C. It removes search diversity and behaves like fixed training.
- D. It forces Bayesian sampling only.

## Q11
Sub-subsection 3.1.1: Consume data in a job
Sub-subsection 3.1.5: Define parameters for a job

A command job must read an input folder supplied at runtime. Which command pattern is correct?
Select one answer.

- A. `python train.py --data ./.azureml`
- B. `python train.py --data /tmp/static/path`
- C. `python train.py --data azureml://datastores/default`
- D. `python train.py --data ${{inputs.training_data}}`

## Q12
Sub-subsection 3.1.3: Configure an environment for a job run

What is the best way to improve reproducibility of Azure ML jobs?
Select all that apply.

- A. Pin package versions in the environment definition.
- B. Version the environment and reference that version in jobs.
- C. Store environment YAML in source control.
- D. Install latest packages interactively before each run.

## Q13
Sub-subsection 3.2.2: Create a pipeline
Sub-subsection 3.2.3: Pass data between steps in a pipeline

A pipeline breaks after component refactoring because paths are implicitly shared. What should you do?
Select one answer.

- A. Use explicit component outputs and downstream input bindings.
- B. Write intermediate data to local notebook temp directories.
- C. Depend on current working directory naming conventions.
- D. Merge all steps into one script to avoid data passing.

## Q14
Sub-subsection 3.3.1: Define the signature in the MLmodel file

Consumers often send wrong column types to your endpoint. Which artifact helps catch this mismatch earlier?
Select one answer.

- A. Endpoint scaling policy.
- B. MLflow model signature with expected schema.
- C. Datastore path metadata.
- D. Compute cluster minimum nodes setting.

## Q15
Sub-subsection 3.1.5: Define parameters for a job

```yaml
command: >-
  python train.py --epochs ___1___ --lr ___2___
inputs:
  epochs: 10
  learning_rate: 0.001
```

Select the correct option for each placeholder.

For each blank, select the correct option:
- ___1___
  - A. ${{inputs.epochs}}
  - B. ${{outputs.epochs}}
- ___2___
  - A. ${{inputs.compute_name}}
  - B. ${{inputs.learning_rate}}

## Q16
Sub-subsection 4.1.1: Select and deploy a language model from the model catalog

You want managed hosting for a chat model with enterprise controls and minimal infrastructure management. Which option is best?
Select one answer.

- A. Use a batch endpoint for interactive chat.
- B. Host on a manually managed VM only.
- C. Deploy from the model catalog to a managed endpoint.
- D. Store prompts in blob storage and skip deployment.

## Q17
Sub-subsection 4.2.2: Define and track prompt variants
Sub-subsection 4.2.5: Use tracing to evaluate your flow

You are comparing two prompt variants and need a fair experiment. Which setup is best?
Select one answer.

- A. Change model deployment and prompts at the same time.
- B. Disable tracing to simplify logs.
- C. Use one anecdotal example per prompt.
- D. Keep model settings fixed and compare prompt traces on the same test set.

## Q18
Sub-subsection 4.3.1: Prepare data for RAG, including cleaning, chunking, and embedding

Which preparation tasks should be completed before retrieval testing?
Select two answers.

- A. Clean text and remove boilerplate noise.
- B. Skip embeddings and rely only on random sampling.
- C. Remove all source identifiers.
- D. Chunk documents and preserve metadata per chunk.

## Q19
Sub-subsection 4.3.3: Configure an Azure AI Search-based index store

You need vector similarity plus filtering by `region`. Which index design is correct?
Select one answer.

- A. Create vector fields and mark `region` as filterable.
- B. Use vector search only and apply filters in prompt text.
- C. Store metadata externally and keep index schema minimal.
- D. Disable schema fields to improve ingestion speed.

## Q20
Sub-subsection 4.4.3: Run a fine-tuning job

Which actions are most appropriate when validation loss increases while training loss keeps decreasing?
Select all that apply.

- A. Ignore validation loss and optimize only training loss.
- B. Increase regularization and monitor validation metrics.
- C. Reduce epochs or add early stopping.
- D. Evaluate checkpoint quality and stop when generalization degrades.
