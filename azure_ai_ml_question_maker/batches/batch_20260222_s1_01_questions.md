# Batch 2026-02-22 S1-01 (Question-Only)

## Q1
Sub-subsection 1.1.1: Identify the structure and format for datasets

You are preparing data for supervised training, but incoming files contain mixed date formats and optional columns that vary by source. Which approach best ensures repeatable ingestion for training jobs?
Select one answer.

- A. Normalize schema with MLTable transformations and enforce a stable label column.
- B. Convert every column to free text and parse later during scoring.
- C. Train directly from raw files and let model runtime infer missing columns.
- D. Exclude all rows with any optional field populated.

## Q2
Sub-subsection 1.1.1: Identify the structure and format for datasets

A team stores target labels in different column names (`y`, `label`, `target`) across monthly files. What is the best data preparation decision before training?
Select one answer.

- A. Keep all names as-is to preserve source fidelity.
- B. Rename all target variants to one canonical label field before building the training table.
- C. Remove target columns and train unsupervised models.
- D. Add a model feature that indicates which column held the label.

## Q3
Sub-subsection 1.1.1: Identify the structure and format for datasets

You need to join transaction data and customer features where one table has nested JSON attributes. Which step is most appropriate before model training?
Select one answer.

- A. Replace nested fields with random hashes.
- B. Keep JSON raw and run endpoint-time extraction only.
- C. Flatten nested attributes to consistent tabular columns.
- D. Store nested fields in image format for faster parsing.

## Q4
Sub-subsection 1.1.1: Identify the structure and format for datasets

You have a reproducibility requirement: the same training query should yield the same logical dataset definition over time. Which approach best supports this?
Select one answer.

- A. Use ad hoc notebook cells with manual path edits for each run.
- B. Depend on endpoint payload schema to standardize training data.
- C. Copy data into local folders and train from local paths only.
- D. Encode data loading and transformation rules in MLTable definitions under source control.

## Q5
Sub-subsection 1.1.1: Identify the structure and format for datasets

Which dataset-design choice most directly reduces training failures caused by unexpected type drift?
Select one answer.

- A. Enforce stable data types and null handling during dataset preparation.
- B. Leave schema untyped and cast at model deployment.
- C. Remove all numeric features from training.
- D. Combine all fields into one text blob.

## Q6
Sub-subsection 1.1.2: Determine the compute specifications for machine learning workloads

Your jobs run once per night, require GPU acceleration, and should minimize idle cost. Analysts also need daytime notebook sessions. Which setup is best?
Select one answer.

- A. One always-on GPU compute instance for both notebooks and jobs.
- B. Autoscaling GPU cluster for jobs plus separate compute instance for notebooks.
- C. Managed online endpoint for training and exploration.
- D. Attached AKS cluster for ad hoc notebook work.

## Q7
Sub-subsection 1.1.2: Determine the compute specifications for machine learning workloads

A model team needs isolated environments for interactive debugging and production training execution. Which design aligns best?
Select one answer.

- A. Use one shared compute instance to simplify access control.
- B. Use batch endpoint as development machine.
- C. Use compute instance for interactive work and compute cluster for submitted jobs.
- D. Use serverless language endpoint for tabular model training.

## Q8
Sub-subsection 1.1.2: Determine the compute specifications for machine learning workloads

Arrange the compute planning steps for a new workload in a practical sequence.
Drag and drop all options into the correct order.

- A. Estimate workload profile (CPU/GPU, memory, runtime).
- B. Choose compute type (instance vs cluster).
- C. Configure autoscale and limits for job compute.
- D. Validate quotas and region availability.
- E. Submit pilot job and monitor utilization.

## Q9
Sub-subsection 1.1.2: Determine the compute specifications for machine learning workloads

Match each compute concept with its primary purpose.
Match each concept with its description.

Items:
- A. Compute instance
- B. Compute cluster
- C. Autoscale settings

Targets:
- 1. Interactive development and notebook execution
- 2. Elastic execution target for submitted training jobs
- 3. Controls min/max nodes and scale behavior

## Q10
Sub-subsection 1.1.2: Determine the compute specifications for machine learning workloads

A team picks an undersized VM SKU and jobs keep failing due to out-of-memory errors. What is the best correction?
Select one answer.

- A. Increase retry count and keep the same SKU.
- B. Disable metrics collection.
- C. Move all features to string type.
- D. Select a compute SKU with sufficient memory and profile usage.

## Q11
Sub-subsection 1.2.2: Create and manage datastores

You want to avoid embedding storage secrets in scripts while keeping scheduled jobs authorized. Which datastore method is preferred?
Select one answer.

- A. Use identity-based authentication with RBAC.
- B. Put account keys in plain text YAML.
- C. Embed SAS tokens in notebook cells.
- D. Use anonymous blob access for convenience.

## Q12
Sub-subsection 1.2.2: Create and manage datastores

A security review mandates centralized key rotation with minimal pipeline changes. Which approach best satisfies this requirement?
Select one answer.

- A. Rotate keys in every script and commit updates weekly.
- B. Use workload identity and role assignments for datastore access.
- C. Store credentials in command-line arguments.
- D. Move data into endpoint request payloads.

## Q13
Sub-subsection 1.2.2: Create and manage datastores

Which action most directly improves least-privilege access for training jobs reading data?
Select one answer.

- A. Grant Storage Blob Data Owner to all contributors.
- B. Share one workspace-wide admin key with all teams.
- C. Assign only required data-reader roles to job identity on specific storage scope.
- D. Disable audit logging to reduce overhead.

## Q14
Sub-subsection 1.2.2: Create and manage datastores

```yaml
inputs:
  raw_data:
    type: uri_folder
    path: azureml://datastores/workspaceblobstore/paths/churn/
command: >-
  python prep.py --input_path ___1___
```

Select the correct option for each placeholder.

For each blank, select the correct option:
- ___1___
  - A. ${{inputs.raw_data}}
  - B. ${{outputs.raw_data}}

## Q15
Sub-subsection 1.2.2: Create and manage datastores

A dataset path changed and jobs now fail with "path not found" errors. What should you verify first?
Select one answer.

- A. Endpoint traffic split.
- B. Model benchmark score.
- C. Prompt flow trace IDs.
- D. Datastore path and permissions for the job identity.

## Q16
Sub-subsection 1.2.4: Set up Git integration for source control

You have the following goal:
Reproduce any model artifact with exact training code context.

Proposed solution:
Require code in Git, run training from committed branches, and record commit SHA with each run.

Does the solution meet the goal?
Select one answer.

- Yes
- No

## Q17
Sub-subsection 1.2.4: Set up Git integration for source control

A team edits notebooks directly on shared compute without commits, then cannot explain model drift. Which policy best fixes this?
Select one answer.

- A. Enforce Git commits/PRs before production training runs.
- B. Continue notebook-only edits but store screenshots.
- C. Disable model registry entries.
- D. Increase endpoint timeout.

## Q18
Sub-subsection 1.2.4: Set up Git integration for source control

Which actions improve source-control traceability for ML jobs?
Select all that apply.

- A. Tag releases used for training and persist tag/commit in run metadata.
- B. Store key training scripts in version control.
- C. Use pull requests with required reviews for training pipeline changes.
- D. Keep local untracked edits for faster experimentation in production runs.

## Q19
Sub-subsection 1.2.4: Set up Git integration for source control

A release manager wants to identify exactly which code version produced a registered model. Which metadata field is most useful?
Select one answer.

- A. Endpoint authentication mode.
- B. Repository commit hash (or immutable tag) tied to the run.
- C. Compute cluster idle timeout.
- D. VM OS patch level.

## Q20
Sub-subsection 1.2.4: Set up Git integration for source control

```text
Release checklist
- Merge to main
- Create immutable tag
- Trigger training pipeline
- Record run metadata: ___1___
```

Select the correct option for the placeholder.

For each blank, select the correct option:
- ___1___
  - A. only notebook filename
  - B. commit SHA and tag
