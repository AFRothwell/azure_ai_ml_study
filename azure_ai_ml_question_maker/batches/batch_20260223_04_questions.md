# Batch 2026-02-23 04 (Non-SingleSelect Heavy, Question-Only)

## Q1
Sub-subsection 3.1.3: Configure an environment for a job run
Sub-subsection 3.1.6: Run a script as a job

Which practices improve reproducibility for scheduled training jobs?
Select all that apply.

- A. Pin dependency versions in the environment specification.
- B. Reference immutable environment versions in job definitions.
- C. Keep environment YAML in source control.
- D. Use floating `latest` tags for packages.

## Q2
Sub-subsection 3.1.5: Define parameters for a job

```yaml
command: >-
  python train.py --batch_size ___1___
inputs:
  batch_size: 64
```

Select the correct option for each placeholder.

For each blank, select the correct option:
- ___1___
  - A. ${{inputs.batch_size}}
  - B. ${{outputs.batch_size}}

## Q3
Sub-subsection 3.2.2: Create a pipeline
Sub-subsection 3.2.3: Pass data between steps in a pipeline

Arrange the pipeline implementation flow.
Drag and drop all options into the correct order.

- A. Define component interfaces.
- B. Build pipeline graph.
- C. Bind component outputs to downstream inputs.
- D. Submit and monitor run.
- E. Promote artifact after validation.

## Q4
Sub-subsection 3.3.1: Define the signature in the MLmodel file

Match each issue with the relevant signature outcome.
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

You have the following goal:
Create modular training orchestration with reusable components.

Proposed solution:
Place all preprocessing, training, and evaluation logic in one script job with no component boundaries.

Does the solution meet the goal?
Select one answer.

- Yes
- No

## Q6
Sub-subsection 3.1.1: Consume data in a job
Sub-subsection 3.1.5: Define parameters for a job

A job must consume training data that varies per run. Which approaches are correct?
Select two answers.

- A. Define a job input and pass `${{inputs.training_data}}` into command arguments.
- B. Hard-code `C:\\data\\train.csv` in production scripts.
- C. Copy files manually into containers for each run.
- D. Parse the provided path argument in the training script.

## Q7
Sub-subsection 3.1.5: Define parameters for a job

```yaml
command: >-
  python train.py --lr ___1___ --epochs ___2___
inputs:
  learning_rate: 0.001
  epochs: 10
```

Select the correct option for each placeholder.

For each blank, select the correct option:
- ___1___
  - A. ${{inputs.compute_name}}
  - B. ${{inputs.learning_rate}}
- ___2___
  - A. ${{inputs.epochs}}
  - B. ${{outputs.epochs}}

## Q8
Sub-subsection 3.1.3: Configure an environment for a job run
Sub-subsection 3.1.6: Run a script as a job

Arrange the environment lifecycle for repeatable training.
Drag and drop all options into the correct order.

- A. Define environment dependencies.
- B. Version and register environment.
- C. Reference environment version in job spec.
- D. Submit job run.
- E. Record run metadata for traceability.

## Q9
Sub-subsection 3.3.1: Define the signature in the MLmodel file

Which controls reduce runtime payload errors after deployment?
Select all that apply.

- A. Remove input checks for lower latency.
- B. Validate scoring payloads against expected schema in testing.
- C. Define model signature in MLmodel.
- D. Require contract checks in deployment gates.

## Q10
Sub-subsection 3.2.3: Pass data between steps in a pipeline

Match each pipeline data-passing pattern with its characteristic.
Match each concept with its description.

Items:
- A. Explicit output-input binding
- B. Implicit shared folder assumption
- C. Typed component contract

Targets:
- 1. Robust and refactor-safe data flow
- 2. Fragile coupling to implementation details
- 3. Clear interface validation between steps

## Q11
Sub-subsection 4.3.1: Prepare data for RAG, including cleaning, chunking, and embedding

Which steps are required before retrieval-quality evaluation?
Select all that apply.

- A. Normalize and clean source text.
- B. Chunk documents while preserving metadata.
- C. Generate embeddings for chunks.
- D. Remove source identifiers permanently.

## Q12
Sub-subsection 4.3.3: Configure an Azure AI Search-based index store

```json
{"name":"product","type":"Edm.String","___1___":true}
```

Select the correct option for each placeholder.

For each blank, select the correct option:
- ___1___
  - A. hiddenOnly
  - B. filterable

## Q13
Sub-subsection 4.2.2: Define and track prompt variants
Sub-subsection 4.2.5: Use tracing to evaluate your flow

Arrange the controlled prompt-evaluation process.
Drag and drop all options into the correct order.

- A. Define baseline and candidate prompts.
- B. Keep model/deployment parameters fixed.
- C. Run evaluation set and collect traces.
- D. Compare outcomes and select candidate.
- E. Deploy approved prompt and monitor.

## Q14
Sub-subsection 4.1.2: Compare language models using benchmarks

Match each selection criterion with the strongest interpretation.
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

You have the following goal:
Locate which prompt-flow step causes factual grounding failures.

Proposed solution:
Enable tracing and compare step-level inputs/outputs on failing cases.

Does the solution meet the goal?
Select one answer.

- Yes
- No

## Q16
Sub-subsection 4.4.3: Run a fine-tuning job

Validation loss rises while training loss falls after several epochs. Which actions are appropriate?
Select two answers.

- A. Use early stopping on validation metric.
- B. Ignore validation and continue training.
- C. Re-check split quality and data leakage risk.
- D. Reduce epochs or increase regularization.

## Q17
Sub-subsection 4.1.1: Select and deploy a language model from the model catalog

```yaml
deployment:
  model: ___1___
  endpoint_type: ___2___
```

Select the correct option for each placeholder.

For each blank, select the correct option:
- ___1___
  - A. supported model-catalog asset
  - B. random local file path
- ___2___
  - A. notebook cell output
  - B. managed online endpoint

## Q18
Sub-subsection 4.3.1: Prepare data for RAG, including cleaning, chunking, and embedding

Arrange the RAG data-preparation sequence.
Drag and drop all options into the correct order.

- A. Clean and normalize source content.
- B. Chunk documents and attach metadata.
- C. Generate embeddings for chunks.
- D. Index vectors and metadata.
- E. Run retrieval-quality evaluation.

## Q19
Sub-subsection 4.3.3: Configure an Azure AI Search-based index store

Match each index-design decision with its purpose.
Match each concept with its description.

Items:
- A. Vector field
- B. Filterable metadata field
- C. Analyzer/text field settings

Targets:
- 1. Enables similarity search
- 2. Enables structured narrowing of candidates
- 3. Improves lexical matching behavior

## Q20
Sub-subsection 4.1.1: Select and deploy a language model from the model catalog

Which deployment path best fits enterprise-managed real-time inferencing with minimal infrastructure burden?
Select one answer.

- A. Deploy supported model-catalog asset to managed endpoint.
- B. Build custom serving stack on unmanaged VMs for every team.
- C. Use batch endpoints for interactive chat-only workloads.
- D. Avoid deployment and use local prompt files.
