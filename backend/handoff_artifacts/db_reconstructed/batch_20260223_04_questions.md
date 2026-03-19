## Q1

Sub-subsection 3.1.3: Configure an environment for a job run
Sub-subsection 3.1.6: Run a script as a job

Which practices improve reproducibility for scheduled training jobs? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk. Decisions must remain valid across CI/CD promotion gates, rollback drills, and compliance audits. Choose the option set that satisfies all constraints while preserving reproducibility and rollback safety.
Select all that apply.

- A. Use floating `latest` tags for packages; this partially addresses reference immutable environment but misses one required constraint. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.
- B. Reference immutable environment versions in job definitions. with traceability controls and rollback readiness.
- C. Keep environment YAML in source control. with monitored quality gates and governance checks.
- D. Pin dependency versions in the environment specification. with explicit validation checkpoints and operational safeguards.

## Q2

Sub-subsection 3.1.5: Define parameters for a job

```yaml command: >- python train.py --batch_size ___1___ inputs: batch_size: 64 ```. Your team is operating this in an Azure ML workspace with strict reproducibility, governance, and deployment safety constraints. Choose the answer that satisfies dependency order, minimizes rollback risk, and preserves traceability across pipeline runs.
Select the correct option for each placeholder.

Placeholder ___1___:
- A. ${{outputs.batch_size}}
- B. ${{inputs.batch_size}}

## Q3

Sub-subsection 3.2.2: Create a pipeline
Sub-subsection 3.2.3: Pass data between steps in a pipeline

Arrange the pipeline implementation flow. Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Order steps by true dependency so each prerequisite is established before downstream actions and production exposure.
Drag and drop all options into the correct order.

- A. Define component interfaces.
- B. Build pipeline graph.
- C. Bind component outputs to downstream inputs.
- D. Submit and monitor run.
- E. Promote artifact after validation.

## Q4

Sub-subsection 3.3.1: Define the signature in the MLmodel file

Match each issue with the relevant signature outcome. Your team is operating this in an Azure ML workspace with strict reproducibility, governance, and deployment safety constraints. Choose the answer that satisfies dependency order, minimizes rollback risk, and preserves traceability across pipeline runs.
Match each concept with its description.

Items:
- A. Wrong input column type
- B. Missing expected response field
- C. Early integration check
Targets:
- 1. Signature enforces expected input schema
- 2. Signature clarifies output contract
- 3. Signature helps pre-production validation

## Q5

Sub-subsection 3.2.2: Create a pipeline

You have the following goal: Create modular training orchestration with reusable components that can be versioned, tested independently, and composed across teams. Proposed solution: Place all preprocessing, training, and evaluation logic in one script job with no component boundaries and rely on comments to document reuse intent. Does the solution meet the goal? Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Answer based on whether the proposal satisfies the technical and governance constraints in this scenario.
Select one answer.

- Yes
- No

## Q6

Sub-subsection 3.1.1: Consume data in a job
Sub-subsection 3.1.5: Define parameters for a job

A job must consume training data that varies per run. Which approaches are correct? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Select all options that are jointly necessary under the constraints and exclude actions that weaken governance controls.
Select two answers.

- A. Define a job input and pass `${{inputs.training_data}}` into command arguments.
- B. Parse the provided path argument in the training script.
- C. Hard-code `C:\\data\\train.csv` in production scripts.
- D. Copy files manually into containers for each run.

## Q7

Sub-subsection 3.1.5: Define parameters for a job

A reproducible YAML command job must bind learning-rate and epoch parameters from declared inputs so reviewers can validate run configuration lineage before promotion. Complete both placeholders with the correct input bindings.

```yaml
command: >-
  python train.py --lr ___1___ --epochs ___2___
inputs:
  learning_rate: 0.001
  epochs: 10
```
Select the correct option for each placeholder.

Placeholder ___1___:
- A. ${{inputs.learning_rate}}
- B. ${{inputs.compute_name}}
- C. ${{outputs.learning_rate}}
Placeholder ___2___:
- A. ${{outputs.epochs}}
- B. ${{inputs.epochs}}
- C. ${{inputs.training_epochs}}

## Q8

Sub-subsection 3.1.3: Configure an environment for a job run
Sub-subsection 3.1.6: Run a script as a job

Arrange the environment lifecycle for repeatable training. Assume production controls require validation gates, observability, and rollback readiness at each step. Decisions must remain valid across CI/CD promotion gates, rollback drills, and compliance audits.
Drag and drop all options into the correct order.

- A. Define environment dependencies. with explicit validation, observability evidence, and rollback checkpoints.
- B. Version and register environment. with explicit validation, observability evidence, and rollback checkpoints.
- C. Reference environment version in job spec. with explicit validation, observability evidence, and rollback checkpoints.
- D. Submit job run. with explicit validation, observability evidence, and rollback checkpoints.
- E. Record run metadata for traceability. with explicit validation, observability evidence, and rollback checkpoints.

## Q9

Sub-subsection 3.3.1: Define the signature in the MLmodel file

Which controls reduce runtime payload errors after deployment? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Select all options that are jointly necessary under the constraints and exclude actions that weaken governance controls.
Select all that apply.

- A. Validate scoring payloads against expected schema in testing.
- B. Remove input checks for lower latency.
- C. Define model signature in MLmodel.
- D. Require contract checks in deployment gates.

## Q10

Sub-subsection 3.2.3: Pass data between steps in a pipeline

A platform engineering team is standardizing ML pipeline reliability across projects while preparing for refactors, incident reviews, and compliance audits. Match each data-contract pattern to the operational consequence it most directly creates so handoff safety, schema governance, and reproducibility controls stay explicit.
Match each concept with its description.

Items:
- A. Explicit output-to-input binding between pipeline steps
- B. Implicit shared-folder assumptions between components
- C. Typed component interfaces with declared schemas
- D. Versioned data assets referenced by immutable IDs
- E. Undocumented ad-hoc path conventions across teams
Targets:
- 1. Robust, refactor-safe artifact handoff with explicit lineage
- 2. Fragile coupling to implementation details and local assumptions
- 3. Interface validation with clearer contract enforcement
- 4. Reproducible data snapshots across reruns and audits
- 5. High operational ambiguity and incident-prone debugging paths

## Q11

Sub-subsection 4.3.1: Prepare data for RAG, including cleaning, chunking, and embedding

Which steps are required before retrieval-quality evaluation? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Select all options that are jointly necessary under the constraints and exclude actions that weaken governance controls.
Select all that apply.

- A. Skip chunking and evaluate retrieval quality directly on raw documents.
- B. Clean and normalize source content to reduce noisy retrieval signals.
- C. Chunk content with stable boundaries and keep source metadata.
- D. Generate embeddings for the chunked corpus before running retrieval evaluation.

## Q12

Sub-subsection 4.3.3: Configure an Azure AI Search-based index store

```json {"name":"product","type":"Edm.String","___1___":true} ```. Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Pick the completion that enforces required behavior for robust pipeline and endpoint execution.
Select the correct option for each placeholder.

Placeholder ___1___:
- A. filterable
- B. sortable

## Q13

Sub-subsection 4.2.2: Define and track prompt variants
Sub-subsection 4.2.5: Use tracing to evaluate your flow

Arrange the controlled prompt-evaluation process. Your team is operating this in an Azure ML workspace with strict reproducibility, governance, and deployment safety constraints. Choose the answer that satisfies dependency order, minimizes rollback risk, and preserves traceability across pipeline runs.
Drag and drop all options into the correct order.

- A. Define baseline and candidate prompts.
- B. Keep model/deployment parameters fixed.
- C. Run evaluation set and collect traces.
- D. Compare outcomes and select candidate.
- E. Deploy approved prompt and monitor.

## Q14

Sub-subsection 4.1.2: Compare language models using benchmarks

Match each selection criterion with the strongest interpretation. Your team is operating this in an Azure ML workspace with strict reproducibility, governance, and deployment safety constraints. Choose the answer that satisfies dependency order, minimizes rollback risk, and preserves traceability across pipeline runs.
Match each concept with its description.

Items:
- A. Task-relevant benchmark score
- B. Safety/performance trade-off evidence
- C. Latency and cost profile
Targets:
- 1. Measures fit to intended workload
- 2. Indicates operational risk posture
- 3. Estimates serving feasibility at scale

## Q15

Sub-subsection 4.2.5: Use tracing to evaluate your flow

You have the following goal: Locate which prompt-flow step causes factual grounding failures. Proposed solution: Enable tracing and compare step-level inputs/outputs on failing cases. Does the solution meet the goal? Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Answer based on whether the proposal satisfies the technical and governance constraints in this scenario.
Select one answer.

- Yes
- No

## Q16

Sub-subsection 4.4.3: Run a fine-tuning job

Validation loss rises while training loss falls after several epochs in a scheduled training pipeline. You must address overfitting risk while preserving evaluation rigor and avoiding premature deployment decisions. Which actions are appropriate?
Select two answers.

- A. Enable early stopping based on validation metrics.
- B. Reduce epochs or increase regularization strength.
- C. Ignore validation drift and continue unchanged training; this can help with enable early stopping but does not fully satisfy the required constraints.
- D. Re-check split integrity and leakage before promotion; this can help with enable early stopping but does not fully satisfy the required constraints.

## Q17

Sub-subsection 4.1.1: Select and deploy a language model from the model catalog

```yaml deployment: model: ___1___ endpoint_type: ___2___ ```. Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Pick the completion that enforces required behavior for robust pipeline and endpoint execution.
Select the correct option for each placeholder.

Placeholder ___1___:
- A. random local file path
- B. supported model-catalog asset
Placeholder ___2___:
- A. managed online endpoint
- B. notebook cell output

## Q18

Sub-subsection 4.3.1: Prepare data for RAG, including cleaning, chunking, and embedding

Arrange the RAG data-preparation sequence. Your team is operating this in an Azure ML workspace with strict reproducibility, governance, and deployment safety constraints. Choose the answer that satisfies dependency order, minimizes rollback risk, and preserves traceability across pipeline runs.
Drag and drop all options into the correct order.

- A. Clean and normalize source content.
- B. Chunk documents and attach metadata.
- C. Generate embeddings for chunks.
- D. Index vectors and metadata.
- E. Run retrieval-quality evaluation.

## Q19

Sub-subsection 4.3.3: Configure an Azure AI Search-based index store

A production RAG system must balance semantic relevance, lexical fallback, tenant/date policy filtering, and citation-grade provenance. Match each index design choice to its primary retrieval or governance role. Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Match each item to the target that preserves end-to-end correctness and traceability across the workflow.
Match each concept with its description.

Items:
- A. Vector field configuration
- B. Filterable metadata field
- C. Analyzer and searchable text settings
- D. Semantic ranker profile
- E. Source/citation field
Targets:
- 1. Improves semantic relevance ranking
- 2. Enables nearest-neighbor similarity retrieval
- 3. Preserves citation/provenance for grounded responses
- 4. Supports tenant/date filtering constraints
- 5. Improves lexical recall and tokenization behavior

## Q20

Sub-subsection 4.1.1: Select and deploy a language model from the model catalog

Which deployment path best fits enterprise-managed real-time inferencing with minimal infrastructure burden? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk.
Select one answer.

- A. Avoid deployment and use local prompt files; this partially addresses deploy supported model but misses one required constraint.
- B. Build custom serving stack on unmanaged VMs for every team; this partially addresses deploy supported model but misses one required constraint.
- C. Use batch endpoints for interactive chat-only workloads; this partially addresses deploy supported model but misses one required constraint.
- D. Deploy supported model-catalog asset to managed endpoint. with explicit validation checkpoints and operational safeguards.
