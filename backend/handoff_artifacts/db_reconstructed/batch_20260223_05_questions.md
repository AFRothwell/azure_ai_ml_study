## Q1

Sub-subsection 1.1.1: Identify the structure and format for datasets

Which steps are appropriate when preparing a tabular dataset with mixed data types and inconsistent labels? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk.
Select all that apply.

- A. Normalize label encoding before training.
- B. Randomly drop columns with inferred type conflicts; this partially addresses normalize label encoding but misses one required constraint.
- C. Validate null handling for required target fields.
- D. Enforce a stable schema definition at ingestion.

## Q2

Sub-subsection 1.1.2: Determine the compute specifications for machine learning workloads

```yaml compute: notebook: ___1___ training: ___2___ ```. Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Pick the completion that enforces required behavior for robust pipeline and endpoint execution.
Select the correct option for each placeholder.

Placeholder ___1___:
- A. online endpoint
- B. compute instance
Placeholder ___2___:
- A. autoscaling compute cluster
- B. local laptop only

## Q3

Sub-subsection 1.2.2: Create and manage datastores

Your team must harden datastore access for regulated workloads where secret sprawl, rotation burden, and brittle token practices increase operational risk during pipeline runs. Match each datastore security approach to the characteristic it most strongly introduces so governance and reliability trade-offs are explicit.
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

You have the following goal: Trace each trained model to an exact reviewed source revision. Proposed solution: Use pull requests and store the commit SHA in run metadata. Does the solution meet the goal? Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Answer based on whether the proposal satisfies the technical and governance constraints in this scenario.
Select one answer.

- Yes
- No

## Q5

Sub-subsection 1.1.1: Identify the structure and format for datasets
Sub-subsection 1.2.2: Create and manage datastores

Before launching training jobs, your team must guarantee secure datastore access in the workspace, detect quality issues while preventing leakage, and preserve reproducibility through versioned assets and compute-stable splits. Arrange the data-readiness flow.
Drag and drop all options into the correct order.

- A. Register datastore access using managed identity or approved credential scope.
- B. Ingest source extracts and run profiling for nulls, skew, and outlier patterns.
- C. Define target-label semantics and explicitly exclude leakage-prone fields.
- D. Apply cleaning/encoding transformations and publish a versioned curated data asset.
- E. Validate train/validation split strategy and lock asset version for the run.

## Q6

Sub-subsection 1.2.2: Create and manage datastores
Sub-subsection 1.2.4: Set up Git integration for source control

Your team is preparing a cross-project data-access baseline for regulated ML workloads. You need controls that strengthen governance, reduce secret-handling risk, and keep pipeline definitions reproducible across environments. Which two actions are best?
Select two answers.

- A. Store long-lived account keys directly in notebooks for convenience.
- B. Use RBAC-based datastore authentication for least-privilege access.
- C. Version datastore and pipeline definitions in source control.
- D. Copy secrets manually into each script to avoid shared configs.

## Q7

Sub-subsection 2.1.1: Use automated machine learning for tabular data
Sub-subsection 2.1.4: Select and understand training options, including preprocessing and algorithms

For an imbalanced binary classification task, which choices are appropriate? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk.
Select two answers.

- A. Use an imbalance-aware metric. with explicit validation checkpoints and operational safeguards.
- B. Switch to regression to simplify evaluation; this partially addresses imbalance aware metric but misses one required constraint.
- C. Disable validation split; this partially addresses imbalance aware metric but misses one required constraint.
- D. Configure classification task type. with explicit validation checkpoints and operational safeguards.

## Q8

Sub-subsection 2.2.4: Retrieve features from a feature store to train a model

Match each feature-store concept with its role. Your team is operating this in an Azure ML workspace with strict reproducibility, governance, and deployment safety constraints. Choose the answer that satisfies dependency order, minimizes rollback risk, and preserves traceability across pipeline runs.
Match each concept with its description.

Items:
- A. Retrieval specification
- B. Point-in-time join
- C. Offline feature set
Targets:
- 1. Defines which features and transformations are fetched for a training scenario.
- 2. Aligns features to event timestamps to prevent future-data leakage.
- 3. Materialized table used as model-training input.

## Q9

Sub-subsection 2.3.2: Define the search space
Sub-subsection 2.3.3: Define the primary metric

```python sweep = { "sampling_algorithm": ___1___, "search_space": {"lr": ___2___}, "objective": {"primary_metric": ___3___, "goal": "Maximize"} } ```. Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Pick the completion that enforces required behavior for robust pipeline and endpoint execution.
Select the correct option for each placeholder.

Placeholder ___1___:
- A. "random"
- B. "grid"
Placeholder ___2___:
- A. {"uniform": [0.0001, 0.01]}
- B. {"choice": [0.001]}
Placeholder ___3___:
- A. "validation_auc"
- B. "training_loss"

## Q10

Sub-subsection 2.3.1: Select a sampling method
Sub-subsection 2.3.2: Define the search space
Sub-subsection 2.3.3: Define the primary metric
Sub-subsection 2.3.4: Define early termination options

Arrange the hyperparameter sweep setup sequence. Assume production controls require validation gates, observability, and rollback readiness at each step.
Drag and drop all options into the correct order.

- A. Choose sampling strategy. with explicit validation checkpoints and operational safeguards.
- B. Define search space. with traceability controls and rollback readiness.
- C. Select primary metric and objective direction.
- D. Configure early termination. with explicit validation checkpoints and operational safeguards.
- E. Execute sweep run. with traceability controls and rollback readiness.

## Q11

Sub-subsection 2.1.5: Evaluate an automated machine learning run, including responsible AI guidelines

You have the following goal: Prevent promotion of models that underperform for specific user subgroups while keeping release decisions fast, auditable, and governed across repeated release cycles and exception reviews. Proposed solution: Require per-cohort minimum recall and disparity thresholds as release gates, and allow promotion only when failing cohorts have documented mitigations or approved exceptions with owner sign-off and review timestamps. Does the solution meet the goal? Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Answer based on whether the proposal satisfies the technical and governance constraints in this scenario.
Select one answer.

- Yes
- No

## Q12

Sub-subsection 3.1.3: Configure an environment for a job run
Sub-subsection 3.1.6: Run a script as a job

Which practices improve reproducibility of job runs? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk. Decisions must remain valid across CI/CD promotion gates, rollback drills, and compliance audits. Choose the option set that satisfies all constraints while preserving reproducibility and rollback safety.
Select all that apply.

- A. Install dependencies manually per run; this partially addresses reference immutable environment but misses one required constraint. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.
- B. Reference immutable environment versions in jobs. with traceability controls and rollback readiness.
- C. Pin package versions in environment definitions. with monitored quality gates and governance checks.
- D. Track environment specs in source control. with explicit validation checkpoints and operational safeguards.

## Q13

Sub-subsection 3.1.5: Define parameters for a job

A reproducible command job must bind training hyperparameters from declared inputs so reviewers can trace run configuration directly from the YAML definition. Complete the placeholders with the correct input references.

```yaml
command: >-
  python train.py --epochs ___1___ --lr ___2___
inputs:
  epochs: 20
  learning_rate: 0.0007
```
Select the correct option for each placeholder.

Placeholder ___1___:
- A. ${{outputs.epochs}}
- B. ${{inputs.epochs}}
- C. ${{inputs.compute_name}}
Placeholder ___2___:
- A. ${{inputs.learning_rate}}
- B. ${{inputs.compute_name}}
- C. ${{outputs.learning_rate}}

## Q14

Sub-subsection 3.3.1: Define the signature in the MLmodel file

Match each deployment risk to the signature-related mitigation. Your team is operating this in an Azure ML workspace with strict reproducibility, governance, and deployment safety constraints. Choose the answer that satisfies dependency order, minimizes rollback risk, and preserves traceability across pipeline runs.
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

Arrange the pipeline orchestration flow. Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Order steps by true dependency so each prerequisite is established before downstream actions and production exposure.
Drag and drop all options into the correct order.

- A. Define component interfaces.
- B. Build pipeline graph.
- C. Bind outputs to downstream inputs.
- D. Run and monitor pipeline.
- E. Register validated model artifact.

## Q16

Sub-subsection 3.1.1: Consume data in a job
Sub-subsection 3.1.5: Define parameters for a job

Which actions are correct for runtime data input handling? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk. Decisions must remain valid across CI/CD promotion gates, rollback drills, and compliance audits. Choose the option set that satisfies all constraints while preserving reproducibility and rollback safety.
Select two answers.

- A. Pass `${{inputs.training_data}}` through command arguments. with explicit validation checkpoints and operational safeguards.
- B. Parse data path argument inside script. with traceability controls and rollback readiness. with explicit constraints for reproducibility, traceability, and rollback safety.
- C. Hard-code local file paths for production jobs; this partially addresses pass inputs training but misses one required constraint. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.
- D. Copy files manually into containers each run; this partially addresses pass inputs training but misses one required constraint. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.

## Q17

Sub-subsection 4.3.1: Prepare data for RAG, including cleaning, chunking, and embedding

Which steps are required before retrieval quality evaluation? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk.
Select all that apply.

- A. Clean/normalize source text. with explicit validation checkpoints and operational safeguards.
- B. Remove provenance identifiers; this partially addresses clean normalize source but misses one required constraint.
- C. Generate embeddings for chunks. with monitored quality gates and governance checks.
- D. Chunk documents with metadata retained. with explicit validation checkpoints and operational safeguards.

## Q18

Sub-subsection 4.3.3: Configure an Azure AI Search-based index store

```json { "name": "region", "type": "Edm.String", "___1___": true } ```. Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Pick the completion that enforces required behavior for robust pipeline and endpoint execution.
Select the correct option for each placeholder.

Placeholder ___1___:
- A. vectorOnly
- B. filterable

## Q19

Sub-subsection 4.1.2: Compare language models using benchmarks

Match each criterion to its strongest purpose. Your team is operating this in an Azure ML workspace with strict reproducibility, governance, and deployment safety constraints. Choose the answer that satisfies dependency order, minimizes rollback risk, and preserves traceability across pipeline runs.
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

Arrange the prompt-variant rollout process. Your team is operating this in an Azure ML workspace with strict reproducibility, governance, and deployment safety constraints. Choose the answer that satisfies dependency order, minimizes rollback risk, and preserves traceability across pipeline runs.
Drag and drop all options into the correct order.

- A. Define baseline and candidate prompts.
- B. Hold model/deployment parameters constant.
- C. Run evaluation set and collect traces.
- D. Choose candidate based on evidence.
- E. Deploy and monitor outcomes.
