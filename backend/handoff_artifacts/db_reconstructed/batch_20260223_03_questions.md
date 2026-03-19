## Q1

Sub-subsection 3.1.1: Consume data in a job
Sub-subsection 3.1.5: Define parameters for a job

A scheduled command job fails because the script reads `C:\\data\\train.csv` directly. What should you change? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.
Select one answer.

- A. Use endpoint URI as a local file path.
- B. Bake training data into the container image.
- C. Run only on a compute instance terminal.
- D. Pass runtime data via `${{inputs.training_data}}` and read from CLI args.

## Q2

Sub-subsection 3.1.3: Configure an environment for a job run

Your team trains a fraud model nightly on a compute cluster and also reruns older experiments during incident reviews. The current setup references a floating base image tag, installs one dependency interactively before each run, and keeps environment YAML only on one engineer's laptop. Auditors require that two reruns six weeks apart produce dependency-identical environments and that environment changes are reviewable.

Which practices should you implement to satisfy both reproducibility and governance requirements while ensuring reproducibility across reruns and auditable configuration changes?
Select all that apply.

- A. Pin package versions in environment definitions.
- B. Version environments and reference specific versions in jobs.
- C. typically use `latest` tags for base images; this can help with package versions environment but does not fully satisfy the required constraints.
- D. Store environment specs in source control.

## Q3

Sub-subsection 3.1.5: Define parameters for a job

```yaml command: >- python train.py --epochs ___1___ --lr ___2___ inputs: epochs: 12 learning_rate: 0.0005 ```. Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Pick the completion that enforces required behavior in pipeline and endpoint execution without unintended side effects.
Select the correct option for each placeholder.

Placeholder ___1___:
- A. ${{inputs.epochs}}
- B. ${{outputs.model_path}}
Placeholder ___2___:
- A. ${{outputs.model_path}}
- B. ${{inputs.learning_rate}}

## Q4

Sub-subsection 3.2.2: Create a pipeline

You have the following goal:
Enable a reusable workspace pipeline with parameterized components, explicit data contracts, and auditable promotion decisions across compute environments.

Proposed solution:
Create one monolithic script job without pipeline components to reduce complexity and rely on ad-hoc endpoint reruns for reuse.

Does the solution meet the goal?
Select one answer.

- Yes
- No

## Q5

Sub-subsection 3.2.2: Create a pipeline
Sub-subsection 3.2.3: Pass data between steps in a pipeline

A platform team is standardizing pipeline authoring for reusable components, explicit dependency wiring, and auditable release governance. Arrange the workflow in best-practice order. Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Order the steps by dependency so prerequisites are completed before downstream actions, and verify observability before production exposure.
Drag and drop all options into the correct order.

- A. Define reusable components with explicit interfaces.
- B. Compose components into a pipeline graph.
- C. Bind upstream outputs to downstream inputs explicitly.
- D. Submit and monitor the pipeline run with telemetry capture.
- E. Register/promote model artifact after evaluation.

## Q6

Sub-subsection 3.3.1: Define the signature in the MLmodel file

A deployment board investigates incidents from input-schema mismatches, output-contract drift, and weak pre-release interface checks. Match each concern to the model-signature capability that most directly mitigates it. Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Match each item to the target that preserves end-to-end correctness and traceability across the workflow.
Match each concept with its description.

Items:
- A. Input schema mismatch at serving time
- B. Output contract drift for clients
- C. Pre-release API compatibility validation
Targets:
- 1. Signature enforces expected input feature names/types
- 2. Signature defines stable output structure for consumers
- 3. Signature supports compatibility checks before release

## Q7

Sub-subsection 3.1.6: Run a script as a job

A data scientist runs training only from notebooks and cannot reproduce results in CI. Which change is best? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.
Select one answer.

- A. Package training as a script and submit as command job.
- B. Increase notebook compute size; this can help with package training script but does not fully satisfy the required constraints.
- C. Copy notebook cells into wiki documentation; this can help with package training script but does not fully satisfy the required constraints.
- D. Use interactive terminal sessions only; this can help with package training script but does not fully satisfy the required constraints.

## Q8

Sub-subsection 3.2.3: Pass data between steps in a pipeline

Step B intermittently fails to locate features produced by step A due to hard-coded folders. What is the best fix? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk.
Select one answer.

- A. Disable component isolation; this partially addresses explicit output input but misses one required constraint.
- B. Use explicit output-to-input wiring between components. with traceability controls and rollback readiness.
- C. Add retries while keeping hard-coded paths; this partially addresses explicit output input but misses one required constraint.
- D. Merge both steps into one component permanently; this partially addresses explicit output input but misses one required constraint.

## Q9

Sub-subsection 3.3.1: Define the signature in the MLmodel file

Which actions help reduce runtime scoring errors caused by malformed payloads? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Select all options that are jointly necessary under the constraints and exclude actions that weaken governance controls.
Select two answers.

- A. Remove all input validation for latency.
- B. Let clients discover schema through trial and error.
- C. Define and validate model signature in MLmodel.
- D. Add request-schema checks in pre-deployment testing.

## Q10

Sub-subsection 3.1.3: Configure an environment for a job run

A model governance reviewer compares two training pipelines that differ only in environment reference strategy. Why should jobs reference immutable environment versions instead of floating tags when reproducibility evidence is required for promotion? Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Choose the single best option that satisfies all constraints and avoids creating downstream operational risk.
Select one answer.

- A. They avoid dependency drift by binding reruns to identical resolved environments.
- B. They automatically optimize endpoint throughput without profiling.
- C. They disable the need for datastore versioning in training.
- D. They remove the need to track model lineage metadata.

## Q11

Sub-subsection 4.1.1: Select and deploy a language model from the model catalog

Which approach best supports managed enterprise deployment of a foundation model? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.
Select one answer.

- A. Keep model local with no endpoint.
- B. Build custom VM serving from scratch for every team.
- C. Use only batch inference for interactive chat.
- D. Deploy a supported model from the model catalog to a managed endpoint.

## Q12

Sub-subsection 4.1.2: Compare language models using benchmarks

When shortlisting models for multilingual support scenarios, what evidence should carry most weight first? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk.
Select one answer.

- A. Relevant benchmark performance for multilingual tasks. with explicit validation checkpoints and operational safeguards.
- B. Newest release date only; this partially addresses relevant benchmark performance but misses one required constraint.
- C. Highest parameter count only; this partially addresses relevant benchmark performance but misses one required constraint.
- D. Longest context window only; this partially addresses relevant benchmark performance but misses one required constraint.

## Q13

Sub-subsection 4.2.2: Define and track prompt variants
Sub-subsection 4.2.5: Use tracing to evaluate your flow

Which steps are appropriate for fair prompt-variant evaluation? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Select all options that are jointly necessary under the constraints and exclude actions that weaken governance controls.
Select two answers.

- A. Keep model deployment and parameters fixed.
- B. Compare traces over the same evaluation dataset.
- C. Change model and prompt together each run.
- D. Use only one anecdotal test query.

## Q14

Sub-subsection 4.3.3: Configure an Azure AI Search-based index store

You are designing an Azure AI Search index for RAG where retrieval must support vector similarity and deterministic metadata filtering by product and region while preserving lexical quality. Complete the placeholder so metadata fields can participate in governance filters at query time.

```json
{
  "fields": [
    {"name": "contentVector", "type": "Collection(Edm.Single)", "searchable": true},
    {"name": "product", "type": "Edm.String", "___1___": true},
    {"name": "content", "type": "Edm.String", "searchable": true}
  ]
}
```
Select the correct option for each placeholder.

Placeholder ___1___:
- A. filterable
- B. searchableOnly
- C. retrievableOnly

## Q15

Sub-subsection 4.3.1: Prepare data for RAG, including cleaning, chunking, and embedding

Match each RAG preparation step to its primary purpose. Your team is operating this in an Azure ML workspace with strict reproducibility, governance, and deployment safety constraints. Choose the answer that satisfies dependency order, minimizes rollback risk, and preserves traceability across pipeline runs.
Match each concept with its description.

Items:
- A. Cleaning and normalization
- B. Chunking with metadata
- C. Embedding generation
Targets:
- 1. Remove noisy boilerplate and harmonize text
- 2. Preserve retrievable context boundaries and provenance
- 3. Represent chunk semantics for vector retrieval

## Q16

Sub-subsection 4.3.3: Configure an Azure AI Search-based index store

Your retrieval system requires vector search with strict metadata filters by `region` and `product_line`, and the index must support both similarity quality and deterministic policy constraints. Which design is best?
Select one answer.

- A. Use external metadata files and keep index schema minimal.
- B. Define vector field and mark metadata fields as filterable.
- C. Use vector retrieval only and apply metadata rules in prompts.
- D. Disable schema metadata fields to optimize ingestion only.

## Q17

Sub-subsection 4.2.5: Use tracing to evaluate your flow

You have the following goal:
Diagnose where answer quality drops in a multi-step prompt-flow pipeline while preserving reproducible evidence for deployment review.

Proposed solution:
Enable tracing and inspect per-step inputs, outputs, and latency, and correlate failures with node-level compute behavior before endpoint changes.

Does the solution meet the goal?
Select one answer.

- Yes
- No

## Q18

Sub-subsection 4.4.3: Run a fine-tuning job

Validation loss rises while training loss falls after epoch 4. Which actions are appropriate? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Select all options that are jointly necessary under the constraints and exclude actions that weaken governance controls.
Select all that apply.

- A. Increase regularization and apply early stopping based on validation metrics.
- B. Continue training unchanged because training loss is still decreasing; this can help with increase regularization apply but does not fully satisfy the required constraints.
- C. Augment data or adjust sampling to improve generalization.
- D. Reduce model capacity or tune dropout to limit overfitting.

## Q19

Sub-subsection 4.3.1: Prepare data for RAG, including cleaning, chunking, and embedding

What is the strongest reason to keep document/source IDs attached to chunks in RAG data? Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Choose the single best option that satisfies all constraints and avoids creating downstream operational risk.
Select one answer.

- A. It guarantees perfect model answers.
- B. It speeds GPU provisioning.
- C. It supports citation, traceability, and targeted updates.
- D. It removes the need for embeddings.

## Q20

Sub-subsection 4.1.1: Select and deploy a language model from the model catalog
Sub-subsection 4.2.2: Define and track prompt variants

Your team is rolling out a new prompt variant for a customer-support copilot on a managed endpoint. Arrange the release workflow so prompt impact is isolated from model settings, safety review is explicit, and production behavior is monitored after gated deployment.
Drag and drop all options into the correct order.

- A. Define baseline and candidate prompt variants with fixed success criteria.
- B. Run controlled evaluation with frozen model/temperature settings.
- C. Review quality and safety results, then approve one variant.
- D. Deploy the approved prompt configuration to the managed endpoint.
- E. Monitor production outcomes and incident signals post-release.
