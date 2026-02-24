# Batch 2026-02-23 03 (Balanced Section/Type Mix, Question-Only)

## Q1
Sub-subsection 3.1.1: Consume data in a job
Sub-subsection 3.1.5: Define parameters for a job

A scheduled command job fails because the script reads `C:\\data\\train.csv` directly. What should you change?
Select one answer.

- A. Pass runtime data via `${{inputs.training_data}}` and read from CLI args.
- B. Bake training data into the container image.
- C. Run only on a compute instance terminal.
- D. Use endpoint URI as a local file path.

## Q2
Sub-subsection 3.1.3: Configure an environment for a job run

Which practices improve reproducibility for Azure ML job environments?
Select all that apply.

- A. Pin package versions in environment definitions.
- B. Version environments and reference specific versions in jobs.
- C. Store environment specs in source control.
- D. Always use `latest` tags for base images.

## Q3
Sub-subsection 3.1.5: Define parameters for a job

```yaml
command: >-
  python train.py --epochs ___1___ --lr ___2___
inputs:
  epochs: 12
  learning_rate: 0.0005
```

Select the correct option for each placeholder.

For each blank, select the correct option:
- ___1___
  - A. ${{inputs.epochs}}
  - B. ${{outputs.epochs}}
- ___2___
  - A. ${{inputs.cluster_name}}
  - B. ${{inputs.learning_rate}}

## Q4
Sub-subsection 3.2.2: Create a pipeline

You have the following goal:
Reuse a training workflow with parameterized steps and explicit component boundaries.

Proposed solution:
Create one monolithic script job without pipeline components to reduce complexity.

Does the solution meet the goal?
Select one answer.

- Yes
- No

## Q5
Sub-subsection 3.2.2: Create a pipeline
Sub-subsection 3.2.3: Pass data between steps in a pipeline

Arrange the pipeline authoring flow in best-practice order.
Drag and drop all options into the correct order.

- A. Define reusable components with clear inputs/outputs.
- B. Compose components into a pipeline graph.
- C. Bind upstream outputs to downstream inputs explicitly.
- D. Submit and monitor the pipeline run.
- E. Register/promote resulting model artifact.

## Q6
Sub-subsection 3.3.1: Define the signature in the MLmodel file

Match each deployment concern to the most relevant model-signature benefit.
Match each concept with its description.

Items:
- A. Input schema mismatch
- B. Unexpected response contract drift
- C. Integration validation before production

Targets:
- 1. Signature enforces expected feature names/types
- 2. Signature clarifies output structure
- 3. Signature supports interface checks during validation

## Q7
Sub-subsection 3.1.6: Run a script as a job

A data scientist runs training only from notebooks and cannot reproduce results in CI. Which change is best?
Select one answer.

- A. Increase notebook compute size.
- B. Package training as a script and submit as command job.
- C. Copy notebook cells into wiki documentation.
- D. Use interactive terminal sessions only.

## Q8
Sub-subsection 3.2.3: Pass data between steps in a pipeline

Step B intermittently fails to locate features produced by step A due to hard-coded folders. What is the best fix?
Select one answer.

- A. Disable component isolation.
- B. Add retries while keeping hard-coded paths.
- C. Use explicit output-to-input wiring between components.
- D. Merge both steps into one component permanently.

## Q9
Sub-subsection 3.3.1: Define the signature in the MLmodel file

Which actions help reduce runtime scoring errors caused by malformed payloads?
Select two answers.

- A. Define and validate model signature in MLmodel.
- B. Remove all input validation for latency.
- C. Let clients discover schema through trial and error.
- D. Add request-schema checks in pre-deployment testing.

## Q10
Sub-subsection 3.1.3: Configure an environment for a job run

Why should training jobs reference immutable environment versions rather than floating tags?
Select one answer.

- A. To disable dependency resolution.
- B. To increase endpoint throughput automatically.
- C. To avoid using datastores.
- D. To reduce reproducibility drift across reruns.

## Q11
Sub-subsection 4.1.1: Select and deploy a language model from the model catalog

Which approach best supports managed enterprise deployment of a foundation model?
Select one answer.

- A. Deploy a supported model from the model catalog to a managed endpoint.
- B. Build custom VM serving from scratch for every team.
- C. Use only batch inference for interactive chat.
- D. Keep model local with no endpoint.

## Q12
Sub-subsection 4.1.2: Compare language models using benchmarks

When shortlisting models for multilingual support scenarios, what evidence should carry most weight first?
Select one answer.

- A. Newest release date only.
- B. Relevant benchmark performance for multilingual tasks.
- C. Highest parameter count only.
- D. Longest context window only.

## Q13
Sub-subsection 4.2.2: Define and track prompt variants
Sub-subsection 4.2.5: Use tracing to evaluate your flow

Which steps are appropriate for fair prompt-variant evaluation?
Select two answers.

- A. Change model and prompt together each run.
- B. Compare traces over the same evaluation dataset.
- C. Keep model deployment and parameters fixed.
- D. Use only one anecdotal test query.

## Q14
Sub-subsection 4.3.3: Configure an Azure AI Search-based index store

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

For each blank, select the correct option:
- ___1___
  - A. filterable
  - B. sortableOnly

## Q15
Sub-subsection 4.3.1: Prepare data for RAG, including cleaning, chunking, and embedding

Match each RAG preparation step to its primary purpose.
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

Your system requires vector retrieval with filtering by `region` and `product_line`. Which design is best?
Select one answer.

- A. Keep metadata in external files outside index.
- B. Use vectors only and apply metadata filters in prompts.
- C. Define vector field and mark metadata fields as filterable.
- D. Disable schema to maximize ingestion speed.

## Q17
Sub-subsection 4.2.5: Use tracing to evaluate your flow

You have the following goal:
Diagnose where answer quality drops in a multi-step prompt flow.

Proposed solution:
Enable tracing and inspect per-step inputs/outputs and latency.

Does the solution meet the goal?
Select one answer.

- Yes
- No

## Q18
Sub-subsection 4.4.3: Run a fine-tuning job

Validation loss rises while training loss falls after epoch 4. Which actions are appropriate?
Select all that apply.

- A. Apply early stopping and keep best validation checkpoint.
- B. Increase regularization or reduce epochs.
- C. Ignore validation metrics and continue training.
- D. Re-check train/validation split quality.

## Q19
Sub-subsection 4.3.1: Prepare data for RAG, including cleaning, chunking, and embedding

What is the strongest reason to keep document/source IDs attached to chunks in RAG data?
Select one answer.

- A. It guarantees perfect model answers.
- B. It speeds GPU provisioning.
- C. It removes the need for embeddings.
- D. It supports citation, traceability, and targeted updates.

## Q20
Sub-subsection 4.1.1: Select and deploy a language model from the model catalog
Sub-subsection 4.2.2: Define and track prompt variants

Arrange the rollout steps for introducing a new prompt variant against a managed model endpoint.
Drag and drop all options into the correct order.

- A. Define baseline and candidate prompt variants.
- B. Run controlled evaluations with fixed model settings.
- C. Review quality/safety outcomes and choose candidate.
- D. Deploy approved prompt configuration.
- E. Monitor production behavior and iterate.
