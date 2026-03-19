## Q1

Sub-subsection 1.1.1: Identify the structure and format for datasets

Which steps improve supervised tabular data readiness before training? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Select all options that are jointly necessary under the constraints and exclude actions that weaken governance controls.
Select all that apply.

- A. Convert all numeric columns to free text.
- B. Validate schema and feature data types.
- C. Handle missing target rows according to policy.
- D. Normalize label values into a consistent encoding.

## Q2

Sub-subsection 1.1.2: Determine the compute specifications for machine learning workloads

```yaml compute: dev: ___1___ train: ___2___ ```. Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Pick the completion that enforces required behavior for robust pipeline and endpoint execution.
Select the correct option for each placeholder.

Placeholder ___1___:
- A. compute instance
- B. batch endpoint
Placeholder ___2___:
- A. notebook kernel
- B. autoscaling compute cluster

## Q3

Sub-subsection 1.2.2: Create and manage datastores

Match each datastore approach with its operational characteristic. Your team is operating this in an Azure ML workspace with strict reproducibility, governance, and deployment safety constraints. Choose the answer that satisfies dependency order, minimizes rollback risk, and preserves traceability across pipeline runs.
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

You have the following goal: Reproduce exactly which reviewed code produced a model. Proposed solution: Require PR merges and log commit SHA in run metadata. Does the solution meet the goal? Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Answer based on whether the proposal satisfies the technical and governance constraints in this scenario.
Select one answer.

- Yes
- No

## Q5

Sub-subsection 1.1.1: Identify the structure and format for datasets
Sub-subsection 1.2.2: Create and manage datastores

Arrange the data onboarding sequence before model training. Your team is operating this in an Azure ML workspace with strict reproducibility, governance, and deployment safety constraints. Choose the answer that satisfies dependency order, minimizes rollback risk, and preserves traceability across pipeline runs.
Drag and drop all options into the correct order.

- A. Register secure datastore access.
- B. Ingest source data.
- C. Normalize schema and labels.
- D. Validate quality constraints.
- E. Launch training run.

## Q6

Sub-subsection 1.1.2: Determine the compute specifications for machine learning workloads

A platform team supports weekly scheduled retraining and daily analyst-driven feature exploration. They must balance cost, scalability during bursts, and workload-appropriate compute controls. Which two architecture choices best match this operating model?
Select two answers.

- A. Use an autoscaling cluster for scheduled retraining jobs.
- B. Use a compute instance for interactive exploration and debugging.
- C. Consolidate all workloads onto a single fixed VM to reduce variance.
- D. Use online endpoint serving infrastructure as the primary training runtime.

## Q7

Sub-subsection 1.2.1: Create and manage a workspace

An enterprise Azure ML workspace needs governed experimentation, secure secret handling, least-privilege resource access, and clear authorization for who can submit jobs or manage compute and endpoint assets. Match each workspace element with its role.
Match each concept with its description.

Items:
- A. Workspace governance boundary
- B. Default artifact storage account
- C. Secret management key vault
- D. Managed identity principal
- E. RBAC role assignment policy
Targets:
- 1. Stores run artifacts and default workspace data assets.
- 2. Logical boundary that organizes experiments, jobs, and model assets.
- 3. Stores connection secrets and credential material.
- 4. Accesses Azure resources without embedding long-lived secrets in code.
- 5. Grants principals permission to perform scoped management actions.

## Q8

Sub-subsection 1.2.3: Create and manage data assets

```yaml compute: type: ___1___ min_instances: ___2___ max_instances: ___3___ ```. Your team is operating this in an Azure ML workspace with strict reproducibility, governance, and deployment safety constraints. Choose the answer that satisfies dependency order, minimizes rollback risk, and preserves traceability across pipeline runs.
Select the correct option for each placeholder.

Placeholder ___1___:
- A. amlcompute
- B. computeinstance
Placeholder ___2___:
- A. 0
- B. 1
Placeholder ___3___:
- A. 1
- B. 6

## Q9

Sub-subsection 2.1.1: Use automated machine learning for tabular data
Sub-subsection 2.1.4: Select and understand training options, including preprocessing and algorithms

Which setup choices are appropriate for imbalanced churn classification? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk.
Select two answers.

- A. Regression objective; this partially addresses classification task type but misses one required constraint.
- B. Disable validation strategy; this partially addresses classification task type but misses one required constraint.
- C. Classification task type with monitored quality gates and governance checks.
- D. Imbalance-aware primary metric with explicit validation checkpoints and operational safeguards.

## Q10

Sub-subsection 2.2.4: Retrieve features from a feature store to train a model

Match each feature-store concept with its purpose. Your team is operating this in an Azure ML workspace with strict reproducibility, governance, and deployment safety constraints. Choose the answer that satisfies dependency order, minimizes rollback risk, and preserves traceability across pipeline runs.
Match each concept with its description.

Items:
- A. Retrieval specification
- B. Point-in-time join
- C. Offline feature set
Targets:
- 1. Defines which features and transformations are fetched for a training scenario.
- 2. Aligns features to event timestamps to prevent future-data leakage.
- 3. Materialized table used as model-training input.

## Q11

Sub-subsection 2.3.1: Select a sampling method
Sub-subsection 2.3.2: Define the search space
Sub-subsection 2.3.3: Define the primary metric
Sub-subsection 2.3.4: Define early termination options

A team is configuring a sweep for imbalanced classification under a limited compute budget. They need reproducible search coverage, early pruning of weak trials, and a business-aligned objective while preserving governance traceability for run selection. Arrange the sweep setup flow in the most defensible order.
Drag and drop all options into the correct order.

- A. Define optimization metric and objective direction aligned to business risk.
- B. Constrain search space to realistic ranges and invalid-combination guards.
- C. Choose sampling strategy and early-termination policy for budget-aware exploration.
- D. Set compute parallelism and trial budget limits.
- E. Submit sweep and compare trial telemetry before selecting promoted run.

## Q12

Sub-subsection 2.1.5: Evaluate an automated machine learning run, including responsible AI guidelines

You have the following goal: Block promotion when subgroup performance is unacceptable while maintaining a fast release cadence. Proposed solution: Gate releases only on aggregate validation AUC; review subgroup metrics in a monthly dashboard after deployment. Does the solution meet the goal? Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Answer based on whether the proposal satisfies the technical and governance constraints in this scenario.
Select one answer.

- Yes
- No

## Q13

Sub-subsection 3.1.3: Configure an environment for a job run
Sub-subsection 3.1.6: Run a script as a job

Your Azure ML team is preparing a production promotion and must satisfy three constraints at the same time: deterministic reruns, reliable rollback drills, and audit-grade traceability.

A prior incident review showed the release could not be reproduced because dependency resolution changed at runtime and environment changes were made outside source control. The new release policy requires every deployment decision to remain defensible across CI/CD gates, post-incident forensics, and compliance review.

Which actions improve run reproducibility while preserving rollback safety?
Select all that apply.

- A. Pin package versions with lockfiles and enforce dependency validation before promotion so runtime resolution cannot drift between runs.
- B. Use immutable, versioned environment artifacts (for example, environment version + image digest) and promote only approved versions.
- C. Store environment definitions in source control and link each run and deployment to commit SHA plus run ID for end-to-end traceability.
- D. Install dependencies manually on each run so engineers can pick the latest compatible patches without rebuilding registered artifacts.

## Q14

Sub-subsection 3.1.5: Define parameters for a job

```yaml command: >- python train.py --epochs ___1___ --lr ___2___ inputs: epochs: 16 learning_rate: 0.001 ```. Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Pick the completion that enforces required behavior in pipeline and endpoint execution without unintended side effects.
Select the correct option for each placeholder.

Placeholder ___1___:
- A. ${{inputs.epochs}}
- B. ${{outputs.model_path}}
Placeholder ___2___:
- A. ${{outputs.model_path}}
- B. ${{inputs.learning_rate}}

## Q15

Sub-subsection 3.2.2: Create a pipeline
Sub-subsection 3.2.3: Pass data between steps in a pipeline

Arrange the component pipeline flow. Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Order steps by true dependency so each prerequisite is established before downstream actions and production exposure.
Drag and drop all options into the correct order.

- A. Define component interfaces.
- B. Compose pipeline graph.
- C. Bind outputs to downstream inputs.
- D. Submit and monitor run.
- E. Register validated artifact.

## Q16

Sub-subsection 3.3.1: Define the signature in the MLmodel file

Match each inference concern to the signature benefit. Your team is operating this in an Azure ML workspace with strict reproducibility, governance, and deployment safety constraints. Choose the answer that satisfies dependency order, minimizes rollback risk, and preserves traceability across pipeline runs.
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

Which tasks are required before retrieval evaluation? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Select all options that are jointly necessary under the constraints and exclude actions that weaken governance controls.
Select all that apply.

- A. Clean and normalize source text.
- B. Generate embeddings for chunks.
- C. Remove source identifiers.
- D. Chunk with metadata retained.

## Q18

Sub-subsection 4.3.3: Configure an Azure AI Search-based index store

```json { "name": "product_line", "type": "Edm.String", "___1___": true } ```. Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Pick the completion that enforces required behavior in pipeline and endpoint execution without unintended side effects.
Select the correct option for each placeholder.

Placeholder ___1___:
- A. filterable
- B. hiddenOnly

## Q19

Sub-subsection 4.1.2: Compare language models using benchmarks

Match each model-selection criterion with its strongest use. Your team is operating this in an Azure ML workspace with strict reproducibility, governance, and deployment safety constraints. Choose the answer that satisfies dependency order, minimizes rollback risk, and preserves traceability across pipeline runs.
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

Arrange the controlled prompt rollout process. Your team is operating this in an Azure ML workspace with strict reproducibility, governance, and deployment safety constraints. Choose the answer that satisfies dependency order, minimizes rollback risk, and preserves traceability across pipeline runs.
Drag and drop all options into the correct order.

- A. Define baseline and candidate prompts.
- B. Keep model/deployment settings fixed.
- C. Run evaluation set with tracing.
- D. Select candidate from evidence.
- E. Deploy and monitor outcomes.
