# Batch 2026-02-23 06 (Balance Pass, Question-Only)

## Q1
Sub-subsection 1.1.1: Identify the structure and format for datasets

Which steps improve supervised tabular data readiness before training?
Select all that apply.

- A. Normalize label values into a consistent encoding.
- B. Validate schema and feature data types.
- C. Handle missing target rows according to policy.
- D. Convert all numeric columns to free text.

## Q2
Sub-subsection 1.1.2: Determine the compute specifications for machine learning workloads

```yaml
compute:
  dev: ___1___
  train: ___2___
```

Select the correct option for each placeholder.

For each blank, select the correct option:
- ___1___
  - A. compute instance
  - B. batch endpoint
- ___2___
  - A. notebook kernel
  - B. autoscaling compute cluster

## Q3
Sub-subsection 1.2.2: Create and manage datastores

Match each datastore approach with its operational characteristic.
Match each concept with its description.

Items:
- A. Managed identity + RBAC
- B. Embedded key in YAML
- C. Manual SAS refresh workflow

Targets:
- 1. Lower secret sprawl and centralized access control
- 2. High leakage risk and maintenance burden
- 3. Operationally fragile token management

## Q4
Sub-subsection 1.2.4: Set up Git integration for source control

You have the following goal:
Reproduce exactly which reviewed code produced a model.

Proposed solution:
Require PR merges and log commit SHA in run metadata.

Does the solution meet the goal?
Select one answer.

- Yes
- No

## Q5
Sub-subsection 1.1.1: Identify the structure and format for datasets
Sub-subsection 1.2.2: Create and manage datastores

Arrange the data onboarding sequence before model training.
Drag and drop all options into the correct order.

- A. Register secure datastore access.
- B. Ingest source data.
- C. Normalize schema and labels.
- D. Validate quality constraints.
- E. Launch training run.

## Q6
Sub-subsection 1.1.2: Determine the compute specifications for machine learning workloads

Which choices are suitable for cost-efficient, scalable training architecture?
Select two answers.

- A. Autoscaling cluster for scheduled training jobs.
- B. Single fixed VM for all workloads.
- C. Endpoint-only architecture for training jobs.
- D. Compute instance for interactive development.

## Q7
Sub-subsection 1.2.1: Create and manage a workspace

Match each workspace element with its role.
Match each concept with its description.

Items:
- A. Workspace
- B. Default storage account
- C. Key Vault

Targets:
- 1. Logical container for ML assets and runs
- 2. Stores data and run artifacts
- 3. Stores secrets and credentials

## Q8
Sub-subsection 1.2.3: Create and manage data assets

```yaml
data:
  path: ___1___
  type: ___2___
```

Select the correct option for each placeholder.

For each blank, select the correct option:
- ___1___
  - A. azureml://datastores/workspaceblobstore/paths/churn/
  - B. C:/temp/local-only
- ___2___
  - A. random
  - B. mltable

## Q9
Sub-subsection 2.1.1: Use automated machine learning for tabular data
Sub-subsection 2.1.4: Select and understand training options, including preprocessing and algorithms

Which setup choices are appropriate for imbalanced churn classification?
Select two answers.

- A. Regression objective
- B. Imbalance-aware primary metric
- C. Classification task type
- D. Disable validation strategy

## Q10
Sub-subsection 2.2.4: Retrieve features from a feature store to train a model

Match each feature-store concept with its purpose.
Match each concept with its description.

Items:
- A. Retrieval specification
- B. Point-in-time join
- C. Offline feature set

Targets:
- 1. Defines entities and retrieval logic
- 2. Prevents temporal leakage
- 3. Produces training-ready dataset

## Q11
Sub-subsection 2.3.1: Select a sampling method
Sub-subsection 2.3.2: Define the search space
Sub-subsection 2.3.3: Define the primary metric
Sub-subsection 2.3.4: Define early termination options

Arrange the sweep setup flow.
Drag and drop all options into the correct order.

- A. Choose sampling strategy.
- B. Define search space.
- C. Set optimization metric and objective direction.
- D. Configure early termination policy.
- E. Launch sweep run.

## Q12
Sub-subsection 2.1.5: Evaluate an automated machine learning run, including responsible AI guidelines

You have the following goal:
Block promotion when subgroup performance is unacceptable.

Proposed solution:
Add subgroup-level fairness checks as release gates.

Does the solution meet the goal?
Select one answer.

- Yes
- No

## Q13
Sub-subsection 3.1.3: Configure an environment for a job run
Sub-subsection 3.1.6: Run a script as a job

Which actions improve run reproducibility?
Select all that apply.

- A. Pin package versions.
- B. Reference immutable environment versions.
- C. Install dependencies manually every run.
- D. Store environment definitions in source control.

## Q14
Sub-subsection 3.1.5: Define parameters for a job

```yaml
command: >-
  python train.py --epochs ___1___ --lr ___2___
inputs:
  epochs: 16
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

## Q15
Sub-subsection 3.2.2: Create a pipeline
Sub-subsection 3.2.3: Pass data between steps in a pipeline

Arrange the component pipeline flow.
Drag and drop all options into the correct order.

- A. Define component interfaces.
- B. Compose pipeline graph.
- C. Bind outputs to downstream inputs.
- D. Submit and monitor run.
- E. Register validated artifact.

## Q16
Sub-subsection 3.3.1: Define the signature in the MLmodel file

Match each inference concern to the signature benefit.
Match each concept with its description.

Items:
- A. Invalid input payload fields
- B. Unexpected output structure
- C. Pre-release interface verification

Targets:
- 1. Enforces expected input schema
- 2. Clarifies output contract
- 3. Supports deployment-time contract checks

## Q17
Sub-subsection 4.3.1: Prepare data for RAG, including cleaning, chunking, and embedding

Which tasks are required before retrieval evaluation?
Select all that apply.

- A. Clean and normalize source text.
- B. Remove source identifiers.
- C. Generate embeddings for chunks.
- D. Chunk with metadata retained.

## Q18
Sub-subsection 4.3.3: Configure an Azure AI Search-based index store

```json
{
  "name": "product_line",
  "type": "Edm.String",
  "___1___": true
}
```

Select the correct option for each placeholder.

For each blank, select the correct option:
- ___1___
  - A. filterable
  - B. hiddenOnly

## Q19
Sub-subsection 4.1.2: Compare language models using benchmarks

Match each model-selection criterion with its strongest use.
Match each concept with its description.

Items:
- A. Task benchmark score
- B. Safety evidence
- C. Cost/latency profile

Targets:
- 1. Workload fitness estimate
- 2. Deployment risk estimate
- 3. Operational feasibility estimate

## Q20
Sub-subsection 4.2.2: Define and track prompt variants
Sub-subsection 4.2.5: Use tracing to evaluate your flow

Arrange the controlled prompt rollout process.
Drag and drop all options into the correct order.

- A. Define baseline and candidate prompts.
- B. Keep model/deployment settings fixed.
- C. Run evaluation set with tracing.
- D. Select candidate from evidence.
- E. Deploy and monitor outcomes.
