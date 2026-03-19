## Q1

Sub-subsection 2.3.4: Select the best trial
Sub-subsection 2.3.2: Define a search space

Your team runs 60 HyperDrive trials on an imbalanced fraud dataset with fixed compute budget and model-review SLA. The run used primary metric `accuracy`, broad but mostly insensitive ranges, and no metric constraints, so the winning trial has high overall accuracy but poor minority-class recall and weak reproducibility notes. Compliance requires a finalist that is both performance-robust and reviewable.

Which change set is most appropriate for the next sweep configuration?
Select one answer.

- A. Keep `accuracy` as primary metric, expand every range, and pick the fastest completed trial.
- B. Switch primary metric to recall/F1 aligned to risk goals, tighten ranges around sensitive parameters, and require logged trial metrics/artifacts for review.
- C. Reduce trial count to five, disable logging, and select the most recent checkpoint by timestamp.
- D. Keep search space fixed, optimize for training duration only, and approve any trial above baseline accuracy.

## Q2

Sub-subsection 2.3.2: Define a search space
Sub-subsection 2.3.4: Select the best trial

Your team reviews this workspace sweep configuration for a compute-constrained pipeline, and you need meaningful search coverage while preserving reproducibility and objective-aligned trial comparison before endpoint promotion. Select two changes that strengthen the sweep design.
Select two answers.

- A. Expand single-value `choice` fields into meaningful ranges for sensitive parameters.
- B. Keep all fixed values because reproducibility and exploration are mutually exclusive; this can help with expand single value but does not fully satisfy the required constraints.
- C. Add an early-termination policy and compare top trials on the same validation metric.
- D. Replace metric-based selection with first-completed trial to reduce queue time; this can help with expand single value but does not fully satisfy the required constraints.

## Q3

Sub-subsection 3.1.3: Configure an environment for a job run
Sub-subsection 3.1.6: Run a script as a job

A model retraining job succeeds on Monday but fails on Thursday after a base image update; another team also cannot reproduce Monday results for incident review. Current job definition references a floating image tag and installs dependencies interactively before submission. You need deterministic reruns and auditable change history without blocking normal release cadence.

Which practices should be adopted?
Select all that apply.

- A. Pin package versions and capture the environment definition in source control.
- B. Reference immutable environment versions in job definitions.
- C. Keep using floating tags and rely on notebook output screenshots as evidence.
- D. Require environment updates through reviewed pull requests.

## Q4

Sub-subsection 3.2.2: Create a pipeline
Sub-subsection 3.2.3: Pass data between steps in a pipeline

A three-step training pipeline intermittently fails because feature engineering writes to a hard-coded folder and downstream steps infer paths from naming conventions. At the same time, the platform team must support component reuse across projects and enforce explicit data lineage for audits. You need a design that improves reliability without collapsing into a monolithic script.

Which approach is best?
Select one answer.

- A. Merge all steps into one script so path assumptions no longer cross boundaries.
- B. Keep separate components, declare explicit outputs, and bind upstream outputs to downstream inputs in the pipeline graph.
- C. Keep hard-coded folders but add retries and longer timeouts to absorb transient issues.
- D. Run each step manually from notebooks so engineers can adjust paths per run.

## Q5

Sub-subsection 3.3.1: Define the signature in the MLmodel file

A scoring endpoint receives payloads from two internal services and one partner integration. Recent incidents show malformed requests, swapped feature names, and incompatible output parsing in downstream systems. The team wants to reduce runtime failures while keeping pre-production checks lightweight and repeatable.

Which controls should be implemented?
Select two answers.

- A. Define a model signature for expected input/output schema and validate sample payloads before deployment.
- B. Remove schema checks to reduce latency and let clients infer required fields from error responses.
- C. Add contract tests that fail release if payload fields/types diverge from the declared signature.
- D. Accept any JSON body and normalize fields at runtime with silent fallbacks.

## Q6

Sub-subsection 4.2.2: Define and track prompt variants
Sub-subsection 4.2.5: Use tracing to evaluate your flow

Your team is validating two prompt-flow variants in the same workspace pipeline, and leadership requires defensible evidence before endpoint rollout while controlling for model and compute changes. Which actions are required to make the comparison valid?
Select all that apply.

- A. Hold deployment and model parameters constant while varying only the prompt.
- B. Evaluate both variants on the same representative dataset and compare trace-level outputs.
- C. Rotate deployment, prompt, and sampling settings together to maximize exploration speed.
- D. Record per-step traces and failure categories to support reproducible analysis.

## Q7

Sub-subsection 4.3.1: Prepare data for RAG, including cleaning, chunking, and embedding
Sub-subsection 4.3.3: Configure an Azure AI Search-based index store

You are building a support copilot for regulated products. Retrieval must support vector similarity plus filters by region and product line, and responses must include source traceability for audit reviews. Current prototype stores chunk text and vectors but omits metadata normalization and source IDs.

Which design best meets the requirements?
Select one answer.

- A. Store vectors only, skip metadata fields, and rely on prompt instructions for filtering.
- B. Include chunk embeddings, normalized metadata fields marked filterable, and stable source IDs for citation and update targeting.
- C. Keep metadata in external spreadsheets and perform filtering after generation.
- D. Avoid chunking to preserve full-document context in every retrieval call.

## Q8

Sub-subsection 4.3.3: Configure an Azure AI Search-based index store

Your team is configuring an Azure AI Search index for a workspace RAG endpoint, and you need region and sensitivity metadata for strict compute-time filtering while preserving vector recall and lexical relevance. Complete the placeholders in the schema snippet.

```json
{
  "fields": [
    {"name": "content", "type": "Edm.String", "searchable": true},
    {"name": "contentVector", "type": "Collection(Edm.Single)", "searchable": true},
    {"name": "region", "type": "Edm.String", "___1___": true},
    {"name": "sensitivity", "type": "Edm.String", "___2___": true}
  ]
}
```
Select the correct option for each placeholder.

Placeholder ___1___:
- A. filterable
- B. facetableOnly
Placeholder ___2___:
- A. sortableOnly
- B. filterable

## Q9

Sub-subsection 4.4.3: Run a fine-tuning job

During supervised fine-tuning, training loss steadily decreases while validation loss rises across several checkpoints, and qualitative evaluation shows narrower response diversity. You must improve generalization before the release gate while preserving an auditable model-selection decision.

Which responses are most appropriate?
Select all that apply.

- A. Keep the checkpoint with best validation metrics and enable early stopping.
- B. Increase regularization or reduce effective training duration.
- C. Ignore validation behavior and promote the final epoch because training loss improved.
- D. Re-check data split quality and leakage risk before the next run.

## Q10

Sub-subsection 3.2.2: Create a pipeline
Sub-subsection 3.2.3: Pass data between steps in a pipeline

Arrange the release workflow for a reusable workspace pipeline that must preserve explicit data contracts, auditable promotion decisions, and compute-governance evidence before endpoint rollout.
Drag and drop all options into the correct order.

- A. Define reusable components with declared inputs and outputs.
- B. Compose components into a pipeline graph with explicit bindings.
- C. Execute pipeline and capture run artifacts/metrics.
- D. Review quality and governance checks for promotion.
- E. Register and promote the selected model artifact.
