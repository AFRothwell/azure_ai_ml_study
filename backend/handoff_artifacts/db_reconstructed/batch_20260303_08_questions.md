## Q1

Sub-subsection 1.2.2: Create and manage datastores
Sub-subsection 3.1.1: Consume data in a job

A training job failed after migration from a shared key to managed identity. The datastore points to ADLS Gen2 and interactive notebook access still works for one engineer, but scheduled command jobs on the cluster now fail with authorization errors. Security policy requires removing embedded secrets while preserving reproducible non-interactive runs.

Which remediation is best?
Select one answer.

- A. Revert to account keys in the datastore so cluster jobs can run immediately.
- B. Grant the workspace or compute managed identity data-plane access on the storage path and keep identity-based datastore auth.
- C. Store a SAS token in notebook source code and load it dynamically at runtime.
- D. Copy all training data into local compute instance disks before every run.

## Q2

Sub-subsection 1.1.2: Determine the compute specifications for machine learning workloads
Sub-subsection 3.1.2: Configure compute for a job run

You need nightly distributed training with predictable completion time for SLA reporting. The team also runs occasional ad-hoc experiments and wants to minimize idle spend. Recent failures show queued jobs when all nodes are busy, and startup delays are acceptable up to a few minutes.

Which configuration choices are most appropriate?
Select two answers.

- A. Use a compute cluster with autoscaling and set minimum nodes to zero.
- B. Run all workloads on a single long-lived compute instance.
- C. Set an appropriate cluster max node count aligned with expected parallel demand.
- D. Disable autoscaling and keep fixed high node count at all times.

## Q3

Sub-subsection 2.3.1: Select a sampling method
Sub-subsection 2.3.2: Define a search space
Sub-subsection 2.3.4: Define early termination options

A team tunes a model with six sensitive hyperparameters under a strict trial budget. Grid search is too expensive, and random search often spends trials in weak regions. They need faster convergence while avoiding premature cancellation of runs that improve after warm-up.

Which strategy best fits?
Select one answer.

- A. Use Bayesian sampling with delayed early-termination evaluation.
- B. Use exhaustive grid search and terminate trials after first metric report.
- C. Use random sampling with no metric logging until final epoch only.
- D. Use fixed single-value choices for all parameters to maximize reproducibility.

## Q4

Sub-subsection 2.3.3: Define the primary metric
Sub-subsection 2.1.5: Evaluate an automated machine learning run, including responsible AI guidelines

An emergency-triage classifier determines escalation priority for incoming cases. Missed positives can delay care, while excessive false alarms can overload clinicians and degrade response times. Release governance requires clinically aligned metrics, subgroup safety checks, and a documented approval trail. Which actions are required before production promotion?
Select all that apply.

- A. Use recall/F1-oriented gating because missed positives create high clinical risk.
- B. Approve promotion using aggregate accuracy alone to simplify governance review.
- C. Require subgroup disparity/error-slice review before final release approval.
- D. Delay subgroup analysis until post-deployment monitoring detects an issue.

## Q5

Sub-subsection 3.2.2: Create a pipeline
Sub-subsection 3.2.3: Pass data between steps in a pipeline

A pipeline currently writes feature files to hard-coded folders and downstream steps infer paths by naming conventions. The team needs reproducible runs across environments, explicit lineage, and easy component reuse in future projects.

Which design should replace the current approach?
Select one answer.

- A. Keep hard-coded paths and add retries for intermittent failures.
- B. Merge all steps into one script to avoid inter-step contracts.
- C. Declare typed component outputs and bind them explicitly to downstream inputs.
- D. Run each stage manually from notebooks and copy outputs between folders.

## Q6

Sub-subsection 3.3.3: Register an MLflow model
Sub-subsection 3.3.1: Define the signature in the MLmodel file

An ML platform can reproduce training metrics but downstream clients break due to request/response schema drift across model versions. Governance also requires rollback-ready lineage and policy-gated promotion. Which actions are best? Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Select all options that jointly satisfy the stated constraints, and exclude actions that weaken governance or repeatability.
Select two answers.

- A. Register model versions with signature-aware metadata and promotion state.
- B. Deploy notebook-exported artifacts directly without registry governance; this can help with register model versions but does not fully satisfy the required constraints.
- C. Validate request and response payloads against signature contracts pre-release.
- D. Relax schema checks to accelerate downstream onboarding; this can help with register model versions but does not fully satisfy the required constraints.

## Q7

Sub-subsection 4.3.1: Prepare data for RAG, including cleaning, chunking, and embedding
Sub-subsection 4.3.3: Configure an Azure AI Search-based index store

Your team operates a workspace RAG pipeline that must answer with citations from internal policy docs, and retrieval precision is dropping while chunk noise and metadata quality vary across compute runs. Which actions improve retrieval quality without weakening provenance?
Select all that apply.

- A. Clean repetitive boilerplate and preserve source metadata per chunk.
- B. Use coherent chunk sizes with overlap and keep a stable embedding model.
- C. Remove chunk IDs and source fields to reduce index payload size.
- D. Store only generated summaries and discard original chunk text.

## Q8

Sub-subsection 4.2.2: Define and track prompt variants
Sub-subsection 4.2.5: Use tracing to evaluate your flow

Two prompt variants are evaluated for a support assistant. Trial A changes model deployment, temperature, and prompt together. Trial B changes only prompt text while keeping model/deployment settings fixed and using the same evaluation set. Which trial provides stronger attribution of prompt impact?
Select one answer.

- A. Trial A offers stronger attribution because more variables changed together.
- B. Trial B offers stronger attribution because non-prompt factors stayed fixed.
- C. Neither trial can inform prompt quality when tracing is enabled.
- D. Both trials are equally attributable if output quality appears similar.

## Q9

Sub-subsection 4.3.3: Configure an Azure AI Search-based index store

Your team is hardening an Azure AI Search index used by a workspace retrieval pipeline, and query-time governance requires metadata filters while semantic/vector quality must remain stable under endpoint load. Complete the placeholders in the schema snippet.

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

## Q10

Sub-subsection 3.1.3: Configure an environment for a job run
Sub-subsection 3.1.4: Track model training with MLflow in a job run

A regulated ML program must prove reproducibility and governance from environment definition through approved deployment. Arrange the release-hardening sequence so each step provides required evidence for downstream decisions. Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Order the steps by dependency so prerequisites are completed before downstream actions, and verify observability before production exposure.
Drag and drop all options into the correct order.

- A. Pin and version runtime dependencies.
- B. Submit parameterized training on managed compute.
- C. Capture run metrics, artifacts, and lineage metadata.
- D. Compare candidate runs against governance metrics.
- E. Register selected model with approval evidence.
- F. Deploy only after registration and policy checks.
