# Batch 2026-02-23 02 (Question-Only)

## Q1
Sub-subsection 1.1.1: Identify the structure and format for datasets

Your team receives daily CSV drops where label values are `yes/no` in one file and `1/0` in another. You need a robust training dataset for repeatable runs. What should you do?
Select one answer.

- A. Normalize label encoding and schema during ingestion before training.
- B. Keep both formats and let training infer equivalence.
- C. Remove all rows where labels are `yes/no`.
- D. Convert every feature to text to avoid type mismatch.

## Q2
Sub-subsection 1.1.2: Determine the compute specifications for machine learning workloads

You need cheap ad-hoc experimentation and separately scheduled, parallel model training jobs. Which setup is most appropriate?
Select one answer.

- A. One always-running large GPU instance for everything.
- B. Dedicated compute instance for interactive work plus autoscaling cluster for training.
- C. Online endpoint for notebooks and training.
- D. Local laptop execution only.

## Q3
Sub-subsection 1.2.2: Create and manage datastores

A security audit requires that no storage secrets are embedded in pipeline YAML. Jobs still need storage access. Which option best meets this requirement?
Select one answer.

- A. Rotate SAS tokens manually before each run.
- B. Put access keys in environment variables in each pipeline step.
- C. Use workspace managed identity and RBAC-based datastore access.
- D. Mount storage anonymously for read-only access.

## Q4
Sub-subsection 1.2.4: Set up Git integration for source control

You have the following goal:
Reproduce exactly which source code version created a model artifact.

Proposed solution:
Tag releases but do not record commit IDs in run metadata.

Does the solution meet the goal?
Select one answer.

- Yes
- No

## Q5
Sub-subsection 2.1.1: Use automated machine learning for tabular data
Sub-subsection 2.1.4: Select and understand training options, including preprocessing and algorithms

A binary classification project has 2% positive samples. Which AutoML setup is best?
Select one answer.

- A. Regression with R2 objective.
- B. Clustering with no labels.
- C. Forecasting with seasonal decomposition.
- D. Classification with imbalance-sensitive metric and proper validation.

## Q6
Sub-subsection 2.1.5: Evaluate an automated machine learning run, including responsible AI guidelines

Two models have similar aggregate scores, but one has significantly worse recall for a protected subgroup. What should you do?
Select one answer.

- A. Run subgroup fairness analysis and mitigate before release.
- B. Deploy the one with the highest aggregate score.
- C. Ignore subgroup metrics because they are noisy.
- D. Disable explainability and re-evaluate later.

## Q7
Sub-subsection 2.2.5: Track model training by using MLflow

What is the best way to improve experiment comparability in MLflow?
Select all that apply.

- A. Log standardized metric names across runs.
- B. Capture key hyperparameters and dataset version.
- C. Store important tags such as model family.
- D. Rename metrics each run for flexibility.

## Q8
Sub-subsection 2.3.1: Select a sampling method
Sub-subsection 2.3.2: Define the search space
Sub-subsection 2.3.3: Define the primary metric
Sub-subsection 2.3.4: Define early termination options

Arrange the recommended sweep setup sequence.
Drag and drop all options into the correct order.

- A. Choose sampling strategy.
- B. Define hyperparameter search space.
- C. Set optimization metric and objective direction.
- D. Configure early termination.
- E. Launch sweep.

## Q9
Sub-subsection 2.2.4: Retrieve features from a feature store to train a model

Match each concept with the correct description.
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

You optimize for `accuracy` in a highly imbalanced fraud dataset. What is the main risk?
Select one answer.

- A. Accuracy is unsupported for classification.
- B. Accuracy can hide poor minority-class detection.
- C. Accuracy always causes overfitting.
- D. Accuracy can only be used with regression.

## Q11
Sub-subsection 3.1.1: Consume data in a job

A command job must read tabular input from a registered data asset path provided at submission time. Which approach is correct?
Select one answer.

- A. Hard-code local absolute file paths in the script.
- B. Copy data manually into the container image before every run.
- C. Pass data path via `${{inputs.training_data}}` and parse as CLI argument.
- D. Use endpoint URL directly as filesystem path.

## Q12
Sub-subsection 3.1.3: Configure an environment for a job run
Sub-subsection 3.1.6: Run a script as a job

Which practices improve reproducibility for scheduled training jobs?
Select two answers.

- A. Pin dependency versions in the environment definition.
- B. Use `latest` for all dependencies.
- C. Install packages interactively right before launch.
- D. Reference versioned environment assets in job specs.

## Q13
Sub-subsection 3.2.2: Create a pipeline
Sub-subsection 3.2.3: Pass data between steps in a pipeline

Pipeline step B intermittently fails because it assumes step A output folder naming convention. What is the best fix?
Select one answer.

- A. Disable component isolation.
- B. Add retry logic without changing data wiring.
- C. Merge all steps into one component.
- D. Replace assumptions with explicit output-to-input bindings.

## Q14
Sub-subsection 3.3.1: Define the signature in the MLmodel file

What is the primary benefit of a model signature in MLflow when deploying inference services?
Select one answer.

- A. It validates expected input/output schema at scoring time.
- B. It increases endpoint throughput automatically.
- C. It manages autoscaling rules.
- D. It creates a datastore connection.

## Q15
Sub-subsection 3.1.5: Define parameters for a job

```yaml
command: >-
  python train.py --max_depth ___1___ --min_samples_leaf ___2___
inputs:
  max_depth: 8
  min_samples_leaf: 16
```

Select the correct option for each placeholder.

For each blank, select the correct option:
- ___1___
  - A. ${{inputs.max_depth}}
  - B. ${{outputs.max_depth}}
- ___2___
  - A. ${{inputs.compute_name}}
  - B. ${{inputs.min_samples_leaf}}

## Q16
Sub-subsection 4.1.1: Select and deploy a language model from the model catalog

You need enterprise-managed API serving for a foundation model with minimal infrastructure work. Which path is best?
Select one answer.

- A. Build custom GPU VM serving stack for every team.
- B. Deploy a supported catalog model to a managed endpoint.
- C. Use batch endpoints for conversational real-time use.
- D. Skip deployment and call local files.

## Q17
Sub-subsection 4.2.2: Define and track prompt variants
Sub-subsection 4.2.5: Use tracing to evaluate your flow

You are testing two prompt templates. Which setup produces the fairest comparison?
Select one answer.

- A. Evaluate with a single hand-picked prompt input.
- B. Change model and prompt together for each run.
- C. Keep model and generation parameters fixed, then compare trace outcomes.
- D. Disable trace capture to reduce cost.

## Q18
Sub-subsection 4.3.1: Prepare data for RAG, including cleaning, chunking, and embedding

Which tasks are required before building retrieval evaluation sets?
Select all that apply.

- A. Remove document provenance identifiers.
- B. Chunk content with metadata retained.
- C. Clean and normalize source text.
- D. Generate embeddings for indexed chunks.

## Q19
Sub-subsection 4.3.3: Configure an Azure AI Search-based index store

You need semantic vector retrieval and strict metadata filtering by `product`. What should you configure?
Select one answer.

- A. Dynamic schema with no declared filterable fields.
- B. Vector field only; apply product filter in system prompt.
- C. Separate metadata file outside the index.
- D. Vector field plus `product` marked filterable in index schema.

## Q20
Sub-subsection 4.4.3: Run a fine-tuning job

During fine-tuning, training loss decreases while validation loss rises for several checkpoints. What are the best responses?
Select two answers.

- A. Stop early and keep the best validation checkpoint.
- B. Increase regularization or reduce epochs.
- C. Ignore validation because training loss is lower.
- D. Increase model size immediately without diagnosis.
