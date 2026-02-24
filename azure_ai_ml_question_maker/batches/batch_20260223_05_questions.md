# Batch 2026-02-23 05 (Gap-Balancing, Non-SingleSelect)

## Q1
Sub-subsection 1.1.1: Identify the structure and format for datasets

Which steps are appropriate when preparing a tabular dataset with mixed data types and inconsistent labels?
Select all that apply.

- A. Normalize label encoding before training.
- B. Enforce a stable schema definition at ingestion.
- C. Validate null handling for required target fields.
- D. Randomly drop columns with inferred type conflicts.

## Q2
Sub-subsection 1.1.2: Determine the compute specifications for machine learning workloads

```yaml
compute:
  notebook: ___1___
  training: ___2___
```

Select the correct option for each placeholder.

For each blank, select the correct option:
- ___1___
  - A. compute instance
  - B. online endpoint
- ___2___
  - A. local laptop only
  - B. autoscaling compute cluster

## Q3
Sub-subsection 1.2.2: Create and manage datastores

Match each datastore security approach to its characteristic.
Match each concept with its description.

Items:
- A. Managed identity + RBAC
- B. Embedded storage key in YAML
- C. Per-run manual SAS token

Targets:
- 1. Centralized credential governance with least secret sprawl
- 2. High secret leakage and rotation burden
- 3. Operationally brittle token handling

## Q4
Sub-subsection 1.2.4: Set up Git integration for source control

You have the following goal:
Trace each trained model to an exact reviewed source revision.

Proposed solution:
Use pull requests and store the commit SHA in run metadata.

Does the solution meet the goal?
Select one answer.

- Yes
- No

## Q5
Sub-subsection 1.1.1: Identify the structure and format for datasets
Sub-subsection 1.2.2: Create and manage datastores

Arrange the data-readiness flow before training jobs.
Drag and drop all options into the correct order.

- A. Register secure datastore access.
- B. Ingest source data.
- C. Normalize schema and target encoding.
- D. Validate required fields and quality constraints.
- E. Launch training job.

## Q6
Sub-subsection 1.2.2: Create and manage datastores
Sub-subsection 1.2.4: Set up Git integration for source control

Which actions strengthen governance and reproducibility for data access configuration?
Select two answers.

- A. Use RBAC-based datastore auth.
- B. Keep account keys only in notebook cells.
- C. Rotate secrets by editing each script manually.
- D. Store datastore and pipeline definitions in source control.

## Q7
Sub-subsection 2.1.1: Use automated machine learning for tabular data
Sub-subsection 2.1.4: Select and understand training options, including preprocessing and algorithms

For an imbalanced binary classification task, which choices are appropriate?
Select two answers.

- A. Switch to regression to simplify evaluation.
- B. Use an imbalance-aware metric.
- C. Configure classification task type.
- D. Disable validation split.

## Q8
Sub-subsection 2.2.4: Retrieve features from a feature store to train a model

Match each feature-store concept with its role.
Match each concept with its description.

Items:
- A. Retrieval specification
- B. Point-in-time lookup
- C. Offline feature dataset

Targets:
- 1. Defines entities and feature retrieval logic
- 2. Prevents temporal leakage
- 3. Produces training-ready feature matrix

## Q9
Sub-subsection 2.3.2: Define the search space
Sub-subsection 2.3.3: Define the primary metric

```python
sweep = {
  "search_space": {"lr": ___1___},
  "primary_metric": ___2___
}
```

Select the correct option for each placeholder.

For each blank, select the correct option:
- ___1___
  - A. {"choice": [0.0005, 0.001, 0.005]}
  - B. {"choice": [0.001]}
- ___2___
  - A. "random_note"
  - B. "validation_auc"

## Q10
Sub-subsection 2.3.1: Select a sampling method
Sub-subsection 2.3.2: Define the search space
Sub-subsection 2.3.3: Define the primary metric
Sub-subsection 2.3.4: Define early termination options

Arrange the hyperparameter sweep setup sequence.
Drag and drop all options into the correct order.

- A. Choose sampling strategy.
- B. Define search space.
- C. Select primary metric and objective direction.
- D. Configure early termination.
- E. Execute sweep run.

## Q11
Sub-subsection 2.1.5: Evaluate an automated machine learning run, including responsible AI guidelines

You have the following goal:
Prevent promotion of models that underperform for specific user subgroups.

Proposed solution:
Add subgroup-level fairness checks to evaluation gates before deployment.

Does the solution meet the goal?
Select one answer.

- Yes
- No

## Q12
Sub-subsection 3.1.3: Configure an environment for a job run
Sub-subsection 3.1.6: Run a script as a job

Which practices improve reproducibility of job runs?
Select all that apply.

- A. Pin package versions in environment definitions.
- B. Reference immutable environment versions in jobs.
- C. Install dependencies manually per run.
- D. Track environment specs in source control.

## Q13
Sub-subsection 3.1.5: Define parameters for a job

```yaml
command: >-
  python train.py --epochs ___1___ --lr ___2___
inputs:
  epochs: 20
  learning_rate: 0.0007
```

Select the correct option for each placeholder.

For each blank, select the correct option:
- ___1___
  - A. ${{inputs.epochs}}
  - B. ${{outputs.epochs}}
- ___2___
  - A. ${{inputs.compute_name}}
  - B. ${{inputs.learning_rate}}

## Q14
Sub-subsection 3.3.1: Define the signature in the MLmodel file

Match each deployment risk to the signature-related mitigation.
Match each concept with its description.

Items:
- A. Wrong input type at scoring
- B. Unexpected output format for consumers
- C. Late-stage integration failures

Targets:
- 1. Signature enforces expected input schema
- 2. Signature documents expected output structure
- 3. Signature aids contract checks pre-release

## Q15
Sub-subsection 3.2.2: Create a pipeline
Sub-subsection 3.2.3: Pass data between steps in a pipeline

Arrange the pipeline orchestration flow.
Drag and drop all options into the correct order.

- A. Define component interfaces.
- B. Build pipeline graph.
- C. Bind outputs to downstream inputs.
- D. Run and monitor pipeline.
- E. Register validated model artifact.

## Q16
Sub-subsection 3.1.1: Consume data in a job
Sub-subsection 3.1.5: Define parameters for a job

Which actions are correct for runtime data input handling?
Select two answers.

- A. Hard-code local file paths for production jobs.
- B. Copy files manually into containers each run.
- C. Pass `${{inputs.training_data}}` through command arguments.
- D. Parse data path argument inside script.

## Q17
Sub-subsection 4.3.1: Prepare data for RAG, including cleaning, chunking, and embedding

Which steps are required before retrieval quality evaluation?
Select all that apply.

- A. Clean/normalize source text.
- B. Chunk documents with metadata retained.
- C. Generate embeddings for chunks.
- D. Remove provenance identifiers.

## Q18
Sub-subsection 4.3.3: Configure an Azure AI Search-based index store

```json
{
  "name": "region",
  "type": "Edm.String",
  "___1___": true
}
```

Select the correct option for each placeholder.

For each blank, select the correct option:
- ___1___
  - A. filterable
  - B. vectorOnly

## Q19
Sub-subsection 4.1.2: Compare language models using benchmarks

Match each criterion to its strongest purpose.
Match each concept with its description.

Items:
- A. Task-relevant benchmark score
- B. Safety evaluation evidence
- C. Cost/latency profile

Targets:
- 1. Indicates workload fit
- 2. Indicates risk profile for deployment
- 3. Indicates operational feasibility

## Q20
Sub-subsection 4.2.2: Define and track prompt variants
Sub-subsection 4.2.5: Use tracing to evaluate your flow

Arrange the prompt-variant rollout process.
Drag and drop all options into the correct order.

- A. Define baseline and candidate prompts.
- B. Hold model/deployment parameters constant.
- C. Run evaluation set and collect traces.
- D. Choose candidate based on evidence.
- E. Deploy and monitor outcomes.
