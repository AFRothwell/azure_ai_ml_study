## Q1

Sub-subsection 1.1.1: Identify the structure and format for datasets

Your team is standardizing workspace ingestion for regulated training pipelines, and you need repeatable schema handling while preserving optional-column semantics and stable downstream compute jobs. You must avoid endpoint-time parsing drift and maintain reproducible feature contracts. Which approach best ensures repeatable ingestion for training jobs?
Select one answer.

- A. Normalize schema with MLTable transformations and enforce a stable label column.
- B. Convert every column to free text and parse later during scoring.
- C. Train directly from raw files and let model runtime infer missing columns.
- D. Exclude all rows with any optional field populated.

## Q2

Sub-subsection 1.1.1: Identify the structure and format for datasets

A team stores target labels in different column names (`y`, `label`, `target`) across monthly files. What is the best data preparation decision before training? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.
Select one answer.

- A. Keep all names as-is to preserve source fidelity.
- B. Rename all target variants to one canonical label field before building the training table.
- C. Remove target columns and train unsupervised models.
- D. Add a model feature that indicates which column held the label.

## Q3

Sub-subsection 1.1.1: Identify the structure and format for datasets

Your team is joining transaction tables and customer features in a workspace pipeline, and nested JSON attributes must be transformed while preserving compute efficiency and deterministic model inputs. You need a tabular contract that supports reproducible training and robust validation checks. Which step is most appropriate before model training?
Select one answer.

- A. Replace nested fields with random hashes.
- B. Keep JSON raw and run endpoint-time extraction only.
- C. Flatten nested attributes to consistent tabular columns.
- D. Store nested fields in image format for faster parsing.

## Q4

Sub-subsection 1.1.1: Identify the structure and format for datasets

You have a reproducibility requirement: the same training query should yield the same logical dataset definition over time. Which approach best supports this? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.
Select one answer.

- A. Use ad hoc notebook cells with manual path edits for each run.
- B. Depend on endpoint payload schema to standardize training data.
- C. Copy data into local folders and train from local paths only.
- D. Encode data loading and transformation rules in MLTable definitions under source control.

## Q5

Sub-subsection 1.1.1: Identify the structure and format for datasets

Which dataset-design choice most directly reduces training failures caused by unexpected type drift? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk.
Select one answer.

- A. Enforce stable data types and null handling during dataset preparation.
- B. Leave schema untyped and cast at model deployment; this partially addresses enforce stable data but misses one required constraint.
- C. Remove all numeric features from training; this partially addresses enforce stable data but misses one required constraint.
- D. Combine all fields into one text blob; this partially addresses enforce stable data but misses one required constraint.

## Q6

Sub-subsection 1.1.2: Determine the compute specifications for machine learning workloads

Your jobs run once per night, require GPU acceleration, and should minimize idle cost. Analysts also need daytime notebook sessions. Which setup is best while ensuring reproducibility across reruns and auditable configuration changes?
Select one answer.

- A. One typically-on GPU compute instance for both notebooks and jobs.
- B. Autoscaling GPU cluster for jobs plus separate compute instance for notebooks.
- C. Managed online endpoint for training and exploration.
- D. Attached AKS cluster for ad hoc notebook work.

## Q7

Sub-subsection 1.1.2: Determine the compute specifications for machine learning workloads

Your team needs isolated workspace workflows for interactive debugging and scheduled compute training, while maintaining governance boundaries and reproducible pipeline execution. You must keep developer iteration fast but avoid production job contention. Which design aligns best?
Select one answer.

- A. Use one shared compute instance to simplify access control.
- B. Use batch endpoint as development machine.
- C. Use compute instance for interactive work and compute cluster for submitted jobs.
- D. Use serverless language endpoint for tabular model training.

## Q8

Sub-subsection 1.1.2: Determine the compute specifications for machine learning workloads

Arrange the compute planning steps for a new workload in a practical sequence. Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Order steps by true dependency so each prerequisite is established before downstream actions and production exposure.
Drag and drop all options into the correct order.

- A. Estimate workload profile (CPU/GPU, memory, runtime).
- B. Choose compute type (instance vs cluster).
- C. Configure autoscale and limits for job compute.
- D. Validate quotas and region availability.
- E. Submit pilot job and monitor utilization.

## Q9

Sub-subsection 1.1.2: Determine the compute specifications for machine learning workloads

Your team must design Azure ML compute operations for notebook development, scheduled retraining, burst-demand scaling, and strict cost control while preserving auditability for governance reviews. Match each compute concept to the most accurate operational role so workload fit, scaling behavior, and spend controls are all handled together in one workspace strategy.
Match each concept with its description.

Items:
- A. Compute instance
- B. Compute cluster
- C. Autoscale settings
- D. Dedicated GPU node pool
- E. Minimum node setting
Targets:
- 1. Interactive notebooks and development-time experimentation
- 2. Elastic execution target for submitted batch training jobs
- 3. Controls scaling boundaries and scale-out behavior
- 4. Accelerates deep-learning workloads requiring CUDA resources
- 5. Defines baseline warm capacity and idle-cost trade-off

## Q10

Sub-subsection 1.1.2: Determine the compute specifications for machine learning workloads

A team picks an undersized VM SKU and jobs keep failing due to out-of-memory errors. What is the best correction? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.
Select one answer.

- A. Increase retry count and keep the same SKU.
- B. Disable metrics collection.
- C. Move all features to string type.
- D. Select a compute SKU with sufficient memory and profile usage.

## Q11

Sub-subsection 1.2.2: Create and manage datastores

You need scheduled jobs to access storage without embedding secrets in code or YAML. Which datastore authentication pattern is preferred? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.
Select one answer.

- A. Use identity-based authentication with least-privilege RBAC.
- B. Store account keys directly in YAML for scheduled runs; this can help with identity based authentication but does not fully satisfy the required constraints.
- C. Embed SAS tokens in notebooks used by training scripts; this can help with identity based authentication but does not fully satisfy the required constraints.
- D. Enable anonymous blob access for lower operational friction; this can help with identity based authentication but does not fully satisfy the required constraints.

## Q12

Sub-subsection 1.2.2: Create and manage datastores

A security review mandates centralized key rotation with minimal pipeline changes. Which approach best satisfies this requirement? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.
Select one answer.

- A. Rotate keys in every script and commit updates weekly; this can help with workload identity role but does not fully satisfy the required constraints.
- B. Use workload identity and role assignments for datastore access.
- C. Store credentials in command-line arguments; this can help with workload identity role but does not fully satisfy the required constraints.
- D. Move data into endpoint request payloads; this can help with workload identity role but does not fully satisfy the required constraints.

## Q13

Sub-subsection 1.2.2: Create and manage datastores

Which action most directly improves least-privilege access for training jobs reading data? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.
Select one answer.

- A. Grant Storage Blob Data Owner to all contributors.
- B. Share one workspace-wide admin key with all teams.
- C. Assign only required data-reader roles to job identity on specific storage scope.
- D. Disable audit logging to reduce overhead.

## Q14

Sub-subsection 1.2.2: Create and manage datastores

```yaml inputs: raw_data: type: uri_folder path: azureml://datastores/workspaceblobstore/paths/churn/ command: >- python prep.py --input_path ___1___ ```. Your team is operating this in an Azure ML workspace with strict reproducibility, governance, and deployment safety constraints. Choose the answer that satisfies dependency order, minimizes rollback risk, and preserves traceability across pipeline runs.
Select the correct option for each placeholder.

Placeholder ___1___:
- A. ${{inputs.raw_data}}
- B. ${{outputs.raw_data}}

## Q15

Sub-subsection 1.2.2: Create and manage datastores

A dataset path changed and jobs now fail with "path not found" errors. What should you verify first? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.
Select one answer.

- A. Endpoint traffic split; this can help with datastore path permissions but does not fully satisfy the required constraints.
- B. Model benchmark score; this can help with datastore path permissions but does not fully satisfy the required constraints.
- C. Prompt flow trace IDs; this can help with datastore path permissions but does not fully satisfy the required constraints.
- D. Datastore path and permissions for the job identity.

## Q16

Sub-subsection 1.2.4: Set up Git integration for source control

You have the following goal: Reproduce any registered artifact with exact source-code lineage while enforcing team governance for review and controlled release workflows. Proposed solution: Run training only from committed Git branches, store commit SHA with run metadata, and link registration events to those run records. Does the solution meet the goal? Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Answer based on whether the proposal satisfies the technical and governance constraints in this scenario.
Select one answer.

- Yes
- No

## Q17

Sub-subsection 1.2.4: Set up Git integration for source control

A team edits notebooks directly on shared compute without commits, then cannot explain model drift. Which policy best fixes this? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.
Select one answer.

- A. Enforce Git commits/PRs before production training runs.
- B. Continue notebook-only edits but store screenshots; this can help with enforce commits before but does not fully satisfy the required constraints.
- C. Disable model registry entries; this can help with enforce commits before but does not fully satisfy the required constraints.
- D. Increase endpoint timeout; this can help with enforce commits before but does not fully satisfy the required constraints.

## Q18

Sub-subsection 1.2.4: Set up Git integration for source control

Which actions improve source-control traceability for ML jobs? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Select all options that are jointly necessary under the constraints and exclude actions that weaken governance controls.
Select all that apply.

- A. Tag releases used for training and persist tag/commit in run metadata.
- B. Keep local untracked edits for faster experimentation in production runs.
- C. Use pull requests with required reviews for training pipeline changes.
- D. Store key training scripts in version control.

## Q19

Sub-subsection 1.2.4: Set up Git integration for source control

A release manager wants to identify exactly which code version produced a registered model. Which metadata field is most useful? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk.
Select one answer.

- A. Endpoint authentication mode; this partially addresses repository commit hash but misses one required constraint.
- B. Repository commit hash (or immutable tag) tied to the run.
- C. Compute cluster idle timeout; this partially addresses repository commit hash but misses one required constraint.
- D. VM OS patch level; this partially addresses repository commit hash but misses one required constraint.

## Q20

Sub-subsection 1.2.4: Set up Git integration for source control

```text Release checklist ```. Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Pick the completion that enforces required behavior for robust pipeline and endpoint execution.
Select the correct option for each placeholder.

Placeholder ___1___:
- A. only notebook filename
- B. commit SHA and tag
