## Q1

Sub-subsection 1.1.1: Identify the structure and format for datasets

A training table includes `customer_id`, `event_time`, and `churn_label`. Some rows miss `churn_label` and some columns are inferred as string in one partition and integer in another. What should you do first?
Select one answer.

- A. Convert all columns to string to avoid schema mismatch.
- B. Train immediately and let the algorithm infer target semantics.
- C. Standardize schema and handle missing target values before training.
- D. Drop `event_time` and keep all other rows unchanged.

## Q2

Sub-subsection 1.1.2: Determine the compute specifications for machine learning workloads

Data scientists need interactive notebooks during work hours and autoscaling GPU training at night. Which design is best while ensuring reproducibility across reruns and auditable configuration changes?
Select one answer.

- A. A single typically-on GPU compute instance for every workload.
- B. A managed online endpoint for notebook execution.
- C. One autoscaling cluster for notebooks and training together.
- D. A compute instance for development plus a separate autoscaling cluster for jobs.

## Q3

Sub-subsection 1.2.2: Create and manage datastores

Security policy disallows embedded credentials in YAML files. Jobs must access ADLS Gen2 from Azure ML. Which datastore approach is preferred? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.
Select one answer.

- A. Use identity-based access with RBAC.
- B. Upload data to local notebook folders before each run.
- C. Hard-code storage account keys in each job.
- D. Use anonymous blob access for non-production.

## Q4

Sub-subsection 1.2.4: Set up Git integration for source control

You have the following goal: Ensure every production model can be traced to an exact reviewed code version. Proposed solution: Require pull requests for training code and log the commit SHA in run metadata. Does the solution meet the goal? Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Answer based on whether the proposal satisfies the technical and governance constraints in this scenario.
Select one answer.

- Yes
- No

## Q5

Sub-subsection 2.1.1: Use automated machine learning for tabular data
Sub-subsection 2.1.4: Select and understand training options, including preprocessing and algorithms

You need to predict customer churn and classes are imbalanced. Which AutoML setup is most appropriate?
Select one answer.

- A. Forecasting with horizon set to 30.
- B. Classification with an imbalance-aware metric such as AUC weighted.
- C. Regression with MAE as the primary metric.
- D. Image classification with transfer learning.

## Q6

Sub-subsection 2.1.5: Evaluate an automated machine learning run, including responsible AI guidelines

A candidate model improves aggregate accuracy but increases false negatives for one protected subgroup. Release policy requires subgroup-level quality gates and documented risk review before deployment. What is the best next action for promotion governance?
Select one answer.

- A. Remove subgroup identifiers and skip subgroup fairness review.
- B. Promote immediately because aggregate accuracy improved.
- C. Run subgroup fairness evaluation and gate promotion on subgroup outcomes.
- D. Increase training epochs and approve release without subgroup checks.

## Q7

Sub-subsection 2.2.5: Track model training by using MLflow

You log metrics and parameters in MLflow but runs are hard to compare across experiments. Which practice improves traceability most?
Select one answer.

- A. Reuse one run name for all experiments.
- B. Keep results only in notebook output cells.
- C. Disable autologging to reduce metadata.
- D. Log consistent metric names and key parameters for every run.

## Q8

Sub-subsection 2.3.1: Select a sampling method
Sub-subsection 2.3.2: Define the search space
Sub-subsection 2.3.3: Define the primary metric
Sub-subsection 2.3.4: Define early termination options

Arrange the hyperparameter sweep design sequence. Assume production controls require validation gates, observability, and rollback readiness at each step. Decisions must remain valid across CI/CD promotion gates, rollback drills, and compliance audits.
Drag and drop all options into the correct order.

- A. Select sampling strategy. with explicit validation, observability evidence, and rollback checkpoints.
- B. Define parameter search space. with explicit validation, observability evidence, and rollback checkpoints.
- C. Set optimization metric and objective direction. with explicit validation, observability evidence, and rollback checkpoints.
- D. Configure early termination policy. with explicit validation, observability evidence, and rollback checkpoints.
- E. Submit sweep run. with explicit validation, observability evidence, and rollback checkpoints.

## Q9

Sub-subsection 2.2.4: Retrieve features from a feature store to train a model

A feature-store rollout must prevent leakage, preserve event-time correctness, and keep training datasets reproducible for audits. Match each feature-store concept to the description that best captures its primary governance and correctness role. Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Match each item to the target that preserves end-to-end correctness and traceability across the workflow.
Match each concept with its description.

Items:
- A. Feature retrieval specification
- B. Point-in-time join
- C. Offline feature dataset
Targets:
- 1. Defines entities, keys, and lookup rules for feature retrieval
- 2. Uses event-time aligned values to prevent temporal leakage
- 3. Materializes reproducible training data for offline model development

## Q10

Sub-subsection 2.3.2: Define the search space

You are tuning a gradient-boosted model under a strict compute budget. Validation AUC has high variance across data slices, and prior runs show that learning-rate sensitivity strongly affects generalization. A teammate proposes this sweep config for learning rate:

`{choice: [0.001]}`

What is the main issue with this design while ensuring reproducibility across reruns and auditable configuration changes?
Select one answer.

- A. It removes search diversity and behaves like fixed training.
- B. It typically causes overfitting.
- C. It is invalid because learning rate must be integer.
- D. It forces Bayesian sampling only.

## Q11

Sub-subsection 3.1.1: Consume data in a job
Sub-subsection 3.1.5: Define parameters for a job

A command job reads training data provided at submission time by different teams and environments. The command must remain reusable, avoid hard-coded paths, and bind the runtime input artifact correctly. Which command pattern is correct?
Select one answer.

- A. `python train.py --data ./.azureml`
- B. `python train.py --data ${{inputs.training_data}}`
- C. `python train.py --data azureml://datastores/default`
- D. `python train.py --data /tmp/static/path`

## Q12

Sub-subsection 3.1.3: Configure an environment for a job run

What is the best way to improve reproducibility of Azure ML jobs? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk. Decisions must remain valid across CI/CD promotion gates, rollback drills, and compliance audits. Choose the option set that satisfies all constraints while preserving reproducibility and rollback safety.
Select all that apply.

- A. Install latest packages interactively before each run; this partially addresses version environment reference but misses one required constraint. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.
- B. Version the environment and reference that version in jobs. with traceability controls and rollback readiness.
- C. Store environment YAML in source control. with monitored quality gates and governance checks.
- D. Pin package versions in the environment definition. with explicit validation checkpoints and operational safeguards.

## Q13

Sub-subsection 3.2.2: Create a pipeline
Sub-subsection 3.2.3: Pass data between steps in a pipeline

A pipeline breaks after component refactoring because paths are implicitly shared. What should you do? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.
Select one answer.

- A. Depend on current working directory naming conventions; this can help with explicit component outputs but does not fully satisfy the required constraints.
- B. Write intermediate data to local notebook temp directories; this can help with explicit component outputs but does not fully satisfy the required constraints.
- C. Use explicit component outputs and downstream input bindings.
- D. Merge all steps into one script to avoid data passing; this can help with explicit component outputs but does not fully satisfy the required constraints.

## Q14

Sub-subsection 3.3.1: Define the signature in the MLmodel file

Consumers often send wrong column types to your endpoint. Which artifact helps catch this mismatch earlier? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.
Select one answer.

- A. Endpoint scaling policy; this can help with mlflow model signature but does not fully satisfy the required constraints.
- B. Compute cluster minimum nodes setting; this can help with mlflow model signature but does not fully satisfy the required constraints.
- C. Datastore path metadata; this can help with mlflow model signature but does not fully satisfy the required constraints.
- D. MLflow model signature with expected schema.

## Q15

Sub-subsection 3.1.5: Define parameters for a job

```yaml command: >- python train.py --epochs ___1___ --lr ___2___ inputs: epochs: 10 learning_rate: 0.001 ```. Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Pick the completion that enforces required behavior in pipeline and endpoint execution without unintended side effects.
Select the correct option for each placeholder.

Placeholder ___1___:
- A. ${{inputs.epochs}}
- B. ${{outputs.model_path}}
Placeholder ___2___:
- A. ${{outputs.model_path}}
- B. ${{inputs.learning_rate}}

## Q16

Sub-subsection 4.1.1: Select and deploy a language model from the model catalog

A team needs enterprise-grade chat-model hosting with managed scaling, access controls, endpoint lifecycle governance, and minimal infrastructure overhead. They also require versioned promotion and rollback control. Which option best matches these constraints?
Select one answer.

- A. Deploy from model catalog to a managed online endpoint with governance controls.
- B. Host only on self-managed VMs and control scaling manually.
- C. Use a batch endpoint as the primary runtime for interactive chat traffic.
- D. Store prompts externally and skip formal model-serving deployment.

## Q17

Sub-subsection 4.2.2: Define and track prompt variants
Sub-subsection 4.2.5: Use tracing to evaluate your flow

You are comparing two prompt variants and need a fair experiment in a shared workspace pipeline. You must hold model settings stable, evaluate the same dataset, and preserve trace evidence for review before any endpoint change. Which setup is best?
Select one answer.

- A. Change model deployment and prompts at the same time.
- B. Keep model settings fixed and compare prompt traces on the same test set.
- C. Use one anecdotal example per prompt.
- D. Disable tracing to simplify logs.

## Q18

Sub-subsection 4.3.1: Prepare data for RAG, including cleaning, chunking, and embedding

Which preparation tasks should be completed before retrieval testing? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Select all options that are jointly necessary under the constraints and exclude actions that weaken governance controls.
Select two answers.

- A. Clean text and remove boilerplate noise.
- B. Chunk documents and preserve metadata per chunk.
- C. Skip embeddings and rely only on random sampling.
- D. Remove all source identifiers.

## Q19

Sub-subsection 4.3.3: Configure an Azure AI Search-based index store

Your workspace retrieval system requires vector similarity while enforcing filters by `region` and `product_line` for governance. You must keep semantic relevance and deterministic query constraints in the same index schema. Which design is correct?
Select one answer.

- A. Store metadata externally and keep index schema minimal.
- B. Use vector search only and apply filters in prompt text.
- C. Create vector fields and mark `region` as filterable.
- D. Disable schema fields to improve ingestion speed.

## Q20

Sub-subsection 4.4.3: Run a fine-tuning job

Which actions are most appropriate when validation loss increases while training loss keeps decreasing while ensuring reproducibility across reruns and auditable configuration changes?
Select all that apply.

- A. Increase regularization and monitor validation metrics.
- B. Ignore validation loss and optimize only training loss.
- C. Reduce epochs or add early stopping.
- D. Evaluate checkpoint quality and stop when generalization degrades.
