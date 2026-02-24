# Batch 2026-02-22 01 (Question-Only)

## Q1
Sub-subsection 1.1.1: Identify the structure and format for datasets

You have event data in nested JSON with inconsistent fields and must train a supervised model in Azure Machine Learning. You need reproducible schema handling and a clear label column for training jobs. Which approach is best?
Select one answer.

- A. Flatten to tabular schema, define parsing with MLTable, and include explicit label column.
- B. Keep raw JSON and rely on model deployment to infer missing features.
- C. Convert all fields to free text and train a text classification model.
- D. Split data by folder only and let compute cluster infer target labels.

## Q2
Sub-subsection 1.1.2: Determine the compute specifications for machine learning workloads

A nightly deep learning workload requires GPUs, autoscale, and low idle cost. Daytime experimentation must remain interactive and isolated from scheduled jobs. Which configuration best satisfies all constraints?
Select one answer.

- A. One GPU compute instance for notebooks and nightly training.
- B. One GPU compute cluster for jobs and a separate compute instance for interactive work.
- C. One managed online endpoint with autoscale for training and notebooks.
- D. One attached AKS cluster for both training and data profiling.

## Q3
Sub-subsection 1.2.2: Create and manage datastores

Your team rotates storage secrets frequently and wants least operational overhead while preserving secure data access from jobs. Which datastore authentication approach is most appropriate?
Select one answer.

- A. Hard-code storage account key in every training script.
- B. Use SAS tokens embedded in component YAML and rotate manually.
- C. Use identity-based access with appropriate role assignments.
- D. Use anonymous blob access and restrict by file naming convention.

## Q4
Sub-subsection 1.2.4: Set up Git integration for source control

You have the following goal:
Reproduce a training run with the exact code version used at training time.

Proposed solution:
Store run name and metrics only in a spreadsheet, and keep notebook edits outside Git.

Does the solution meet the goal?
Select one answer.

- Yes
- No

## Q5
Sub-subsection 2.1.1: Use automated machine learning for tabular data
Sub-subsection 2.1.4: Select and understand training options, including preprocessing and algorithms

You run AutoML for hourly demand forecasting and must avoid leakage while producing a 24-step forecast. Which configuration is required?
Select one answer.

- A. Classification task with target as categorical bins and random split.
- B. Regression task with no time column and manual lag creation only.
- C. NLP task with transformer featurization and sequence labels.
- D. Forecasting task with defined time column and forecast horizon.

## Q6
Sub-subsection 2.1.5: Evaluate an automated machine learning run, including responsible AI guidelines

An AutoML model has top accuracy on the leaderboard, but stakeholders require evidence of fairness and explainability before release. What is the best next step?
Select one answer.

- A. Evaluate slices for fairness and review model explanations before deployment.
- B. Register top model immediately because leaderboard rank is sufficient.
- C. Increase iteration count only and compare new accuracy.
- D. Export model to ONNX and skip subgroup analysis.

## Q7
Sub-subsection 2.2.5: Track model training by using MLflow
Sub-subsection 2.3.3: Define the primary metric

A Sweep job sets `primary_metric="accuracy"`, while the training script logs `Accuracy` via MLflow. Sweep does not optimize as expected. Why?
Select one answer.

- A. Metric names are case-insensitive, so optimization failure is unrelated.
- B. Primary metric matching depends on exact logged metric name.
- C. Sweep jobs cannot consume MLflow metrics.
- D. Model registration must occur before metric optimization.

## Q8
Sub-subsection 2.3.1: Select a sampling method
Sub-subsection 2.3.2: Define the search space
Sub-subsection 2.3.3: Define the primary metric
Sub-subsection 2.3.4: Define early termination options

Arrange the Sweep job setup flow in the most appropriate order.
Drag and drop all options into the correct order.

- A. Select sampling method.
- B. Define hyperparameter search space.
- C. Define primary metric and optimization goal.
- D. Configure early termination policy.
- E. Submit sweep job to compute.

## Q9
Sub-subsection 2.2.4: Retrieve features from a feature store to train a model

Match each feature-store concept with its primary purpose.
Match each concept with its description.

Items:
- A. Point-in-time join
- B. Feature retrieval specification
- C. Offline feature retrieval output

Targets:
- 1. Prevents leakage by using feature values available at observation time
- 2. Encodes feature sets, keys, and retrieval logic for reproducible training/inference
- 3. Produces training-ready dataset joined with selected features

## Q10
Sub-subsection 3.1.1: Consume data in a job
Sub-subsection 3.1.5: Define parameters for a job

A command job defines input `training_data`, but the script reads a hard-coded local path and fails in cloud execution. What is the best correction?
Select one answer.

- A. Replace data input with online endpoint URL.
- B. Upload dataset into code directory before each run.
- C. Add script parameter and pass `${{inputs.training_data}}` through command.
- D. Remove job inputs and depend on local notebook state.

## Q11
Sub-subsection 3.1.3: Configure an environment for a job run
Sub-subsection 3.1.6: Run a script as a job

You need reproducible training runs across weeks and team members. Which job definition choice is most important?
Select one answer.

- A. Use latest system Python from compute image at runtime.
- B. Copy wheel files into outputs after training.
- C. Install required packages interactively on compute instance once.
- D. Pin an Azure ML environment version in the job definition.

## Q12
Sub-subsection 3.2.2: Create a pipeline
Sub-subsection 3.2.3: Pass data between steps in a pipeline

A three-step pipeline intermittently fails because downstream components cannot locate upstream outputs. Which design is most robust?
Select one answer.

- A. Explicitly wire component outputs to downstream inputs in pipeline graph.
- B. Share a local temporary path between components.
- C. Use global environment variables for artifact path propagation.
- D. Write all outputs to notebook working directory.

## Q13
Sub-subsection 3.3.1: Define the signature in the MLmodel file

A deployed MLflow model receives payloads with inconsistent column sets, causing runtime scoring failures. What should be added during logging?
Select one answer.

- A. Compute target name and VM SKU metadata.
- B. Model signature and optional input example.
- C. Datastore credential artifact.
- D. Endpoint traffic split policy.

## Q14
Sub-subsection 3.1.5: Define parameters for a job

```yaml
command: >-
  python train.py --learning_rate ___1___ --epochs ___2___
inputs:
  learning_rate: 0.01
  epochs: 20
```

Select the correct option for each placeholder.

For each blank, select the correct option:
- ___1___
  - A. ${{inputs.learning_rate}}
  - B. ${{outputs.learning_rate}}
- ___2___
  - A. ${{inputs.instance_count}}
  - B. ${{inputs.epochs}}

## Q15
Sub-subsection 4.1.1: Select and deploy a language model from the model catalog

You need serverless deployment with automatic regional routing and strong default throughput behavior for a language model endpoint. Which option best matches this requirement?
Select one answer.

- A. Batch endpoint with nightly scheduling.
- B. Managed online endpoint with fixed single-region compute.
- C. Global Standard deployment.
- D. Datastore-backed deployment.

## Q16
Sub-subsection 4.1.2: Compare language models using benchmarks

You must choose among candidate models for coding assistance using objective evidence, not ad hoc prompt impressions. What is the best basis for selection?
Select one answer.

- A. Storage account redundancy tier.
- B. Parameter count only.
- C. Number of prompt variants in your project.
- D. Benchmark and leaderboard results for relevant tasks.

## Q17
Sub-subsection 4.2.2: Define and track prompt variants
Sub-subsection 4.2.5: Use tracing to evaluate your flow

Two prompt variants show output differences, but one also changed temperature and top_p. You must isolate prompt wording impact. What should you do?
Select one answer.

- A. Hold model and parameters constant, vary prompt only, and compare traces.
- B. Keep changing prompt and parameters together until quality improves.
- C. Use different deployments so any difference is attributable to prompt.
- D. Disable tracing to reduce instrumentation overhead.

## Q18
Sub-subsection 4.3.1: Prepare data for RAG, including cleaning, chunking, and embedding

Which activities belong to data preparation before retrieval evaluation?
Select all that apply.

- A. Clean/normalize text and remove sensitive or irrelevant boilerplate.
- B. Chunk documents with overlap or semantic boundaries.
- C. Add metadata and source identifiers to chunks.
- D. Tune query-time retrieval threshold against validation prompts.

## Q19
Sub-subsection 4.3.3: Configure an Azure AI Search-based index store

A RAG system requires vector similarity plus filtering by `department` at query time. Which index design best supports this?
Select one answer.

- A. Vector field only, with filtering done by model prompt.
- B. Vector field plus `department` configured as filterable.
- C. Store department inside concatenated embedding text only.
- D. Skip schema definition and rely on automatic PDF inference.

## Q20
Sub-subsection 4.4.3: Run a fine-tuning job

```python
job = {
  "train_data": "azureml:ft_data:3",
  "epochs": ___1___,
  "learning_rate": ___2___,
  "validation_data": "azureml:ft_val:1"
}

# Training behavior observed:
# - train loss decreases
# - validation loss increases after epoch 2
```

Select the correct option for each placeholder.

For each blank, select the correct option:
- ___1___
  - A. Reduce epochs from current setting
  - B. Increase epochs substantially
- ___2___
  - A. Raise LR aggressively to force faster fit
  - B. Keep conservative/validated LR setting
