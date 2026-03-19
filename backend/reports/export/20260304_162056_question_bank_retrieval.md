# Question Bank (ChatGPT Retrieval Format)

- generated_utc: 2026-03-04T16:20:56Z
- source_db: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/backend/question_bank.db
- generator_script: export_question_bank_markdown.py
- filters_applied: {}

Total questions: 220

## batch_20260303_07::Q8
Sub-subsection refs: 4.3.3
Topic title: Configure an Azure AI Search-based index store
Type: HotspotCodeCompletion

```json
{
  "fields": [
    {"name": "content", "type": "Edm.String", "searchable": true},
    {"name": "contentVector", "type": "Collection(Edm.Single)", "searchable": true},
    {"name": "region", "type": "Edm.String", "___1___": true},
    {"name": "product_line", "type": "Edm.String", "___2___": true}
  ]
}
```

The retrieval layer must execute vector search constrained by `region` and `product_line` without prompt-time post-processing hacks.
Select the correct option for each placeholder.

Answer key (internal): ___1___=A;___2___=B | count=2

## batch_20260303_08::Q9
Sub-subsection refs: 4.3.3
Topic title: Configure an Azure AI Search-based index store
Type: HotspotCodeCompletion

```json
{
  "fields": [
    {"name": "content", "type": "Edm.String", "searchable": true},
    {"name": "contentVector", "type": "Collection(Edm.Single)", "searchable": true},
    {"name": "region", "type": "Edm.String", "___1___": true},
    {"name": "product_line", "type": "Edm.String", "___2___": true}
  ]
}
```

The application requires vector retrieval constrained by `region` and `product_line` at query time.
Select the correct option for each placeholder.

Answer key (internal): ___1___=A;___2___=B | count=2

## batch_20260303_07::Q1
Sub-subsection refs: 2.3.4|2.3.2
Topic title: Select the best trial | Define a search space
Type: SingleSelect

Your team runs 60 HyperDrive trials on an imbalanced fraud dataset with fixed compute budget and model-review SLA. The run used primary metric `accuracy`, broad but mostly insensitive ranges, and no metric constraints, so the winning trial has high overall accuracy but poor minority-class recall and weak reproducibility notes. Compliance requires a finalist that is both performance-robust and reviewable.

Which change set is most appropriate for the next sweep configuration?
Select one answer.

Answer key (internal): B | count=1

## batch_20260303_08::Q2
Sub-subsection refs: 1.1.2|3.1.2
Topic title: Determine the compute specifications for machine learning workloads | Configure compute for a job run
Type: MultiSelect

You need nightly distributed training with predictable completion time for SLA reporting. The team also runs occasional ad-hoc experiments and wants to minimize idle spend. Recent failures show queued jobs when all nodes are busy, and startup delays are acceptable up to a few minutes.

Which configuration choices are most appropriate?
Select two answers.

Answer key (internal): A;C | count=2

## batch_20260303_07::Q2
Sub-subsection refs: 2.3.2|2.3.4
Topic title: Define a search space | Select the best trial
Type: MultiSelect

A teammate proposes this sweep config for gradient boosting:

```yaml
search_space:
  learning_rate:
    type: choice
    values: [0.05]
  max_depth:
    type: choice
    values: [6]
  subsample:
    type: uniform
    min_value: 0.4
    max_value: 1.0
objective:
  primary_metric: AUC_weighted
```

The project goal is to discover robust trade-offs under time-limited compute while avoiding pseudo-random winner selection.

Which edits should you apply?
Select two answers.

Answer key (internal): A;C | count=2

## batch_20260303_07::Q3
Sub-subsection refs: 3.1.3|3.1.6
Topic title: Configure an environment for a job run | Run a script as a job
Type: MultiSelect

A model retraining job succeeds on Monday but fails on Thursday after a base image update; another team also cannot reproduce Monday results for incident review. Current job definition references a floating image tag and installs dependencies interactively before submission. You need deterministic reruns and auditable change history without blocking normal release cadence.

Which practices should be adopted?
Select all that apply.

Answer key (internal): A;B;D | count=3

## batch_20260222_s1_01::Q14
Sub-subsection refs: 1.2.2
Topic title: Create and manage datastores
Type: HotspotCodeCompletion

```yaml
inputs:
  raw_data:
    type: uri_folder
    path: azureml://datastores/workspaceblobstore/paths/churn/
command: >-
  python prep.py --input_path ___1___
```
Select the correct option for each placeholder.

Answer key (internal): ___1___=A | count=1

## batch_20260303_07::Q4
Sub-subsection refs: 3.2.2|3.2.3
Topic title: Create a pipeline | Pass data between steps in a pipeline
Type: SingleSelect

A three-step training pipeline intermittently fails because feature engineering writes to a hard-coded folder and downstream steps infer paths from naming conventions. At the same time, the platform team must support component reuse across projects and enforce explicit data lineage for audits. You need a design that improves reliability without collapsing into a monolithic script.

Which approach is best?
Select one answer.

Answer key (internal): B | count=1

## batch_20260303_07::Q7
Sub-subsection refs: 4.3.1|4.3.3
Topic title: Prepare data for RAG, including cleaning, chunking, and embedding | Configure an Azure AI Search-based index store
Type: SingleSelect

You are building a support copilot for regulated products. Retrieval must support vector similarity plus filters by region and product line, and responses must include source traceability for audit reviews. Current prototype stores chunk text and vectors but omits metadata normalization and source IDs.

Which design best meets the requirements?
Select one answer.

Answer key (internal): B | count=1

## batch_20260222_03::Q20
Sub-subsection refs: 4.4.3
Topic title: Run a fine-tuning job
Type: HotspotCodeCompletion

```python
config = {
  "epochs": ___1___,
  "learning_rate": ___2___,
  "train_data": "azureml:dialog_train:5",
  "validation_data": "azureml:dialog_val:5"
}

# Observation:
# validation loss starts increasing while training loss keeps decreasing
```
Select the correct option for each placeholder.

Answer key (internal): ___1___=A;___2___=B | count=2

## batch_20260303_08::Q3
Sub-subsection refs: 2.3.1|2.3.2|2.3.4
Topic title: Select a sampling method | Define a search space | Define early termination options
Type: SingleSelect

A team tunes a model with six sensitive hyperparameters under a strict trial budget. Grid search is too expensive, and random search often spends trials in weak regions. They need faster convergence while avoiding premature cancellation of runs that improve after warm-up.

Which strategy best fits?
Select one answer.

Answer key (internal): A | count=1

## batch_20260303_08::Q5
Sub-subsection refs: 3.2.2|3.2.3
Topic title: Create a pipeline | Pass data between steps in a pipeline
Type: SingleSelect

A pipeline currently writes feature files to hard-coded folders and downstream steps infer paths by naming conventions. The team needs reproducible runs across environments, explicit lineage, and easy component reuse in future projects.

Which design should replace the current approach?
Select one answer.

Answer key (internal): C | count=1

## batch_20260303_07::Q5
Sub-subsection refs: 3.3.1
Topic title: Define the signature in the MLmodel file
Type: MultiSelect

A scoring endpoint receives payloads from two internal services and one partner integration. Recent incidents show malformed requests, swapped feature names, and incompatible output parsing in downstream systems. The team wants to reduce runtime failures while keeping pre-production checks lightweight and repeatable.

Which controls should be implemented?
Select two answers.

Answer key (internal): A;C | count=2

## batch_20260303_07::Q9
Sub-subsection refs: 4.4.3
Topic title: Run a fine-tuning job
Type: MultiSelect

During supervised fine-tuning, training loss steadily decreases while validation loss rises across several checkpoints, and qualitative evaluation shows narrower response diversity. You must improve generalization before the release gate while preserving an auditable model-selection decision.

Which responses are most appropriate?
Select all that apply.

Answer key (internal): A;B;D | count=3

## batch_20260223_04::Q2
Sub-subsection refs: 3.1.5
Topic title: Define parameters for a job
Type: HotspotCodeCompletion

```yaml
command: >-
  python train.py --batch_size ___1___
inputs:
  batch_size: 64
```
Select the correct option for each placeholder.

Answer key (internal): ___1___=B | count=1

## batch_20260222_03::Q4
Sub-subsection refs: 1.2.4
Topic title: Set up Git integration for source control
Type: YesNo

You have the following goal:
Track exactly which code revision produced each registered model.

Proposed solution:
Store the repository commit hash with run metadata and require pull-request merges for training code.

Does the solution meet the goal?
Select one answer.

Answer key (internal): Yes | count=1

## batch_20260222_02::Q4
Sub-subsection refs: 1.2.4
Topic title: Set up Git integration for source control
Type: YesNo

You have the following goal:
Guarantee that every production model can be traced to an exact code snapshot.

Proposed solution:
Tag the commit used for training and persist the tag/commit hash with run metadata.

Does the solution meet the goal?
Select one answer.

Answer key (internal): Yes | count=1

## batch_20260222_s1_01::Q16
Sub-subsection refs: 1.2.4
Topic title: Set up Git integration for source control
Type: YesNo

You have the following goal:
Reproduce any model artifact with exact training code context.

Proposed solution:
Require code in Git, run training from committed branches, and record commit SHA with each run.

Does the solution meet the goal?
Select one answer.

Answer key (internal): Yes | count=1

## batch_20260223_s2_01::Q5
Sub-subsection refs: 2.1.5
Topic title: Evaluate an automated machine learning run, including responsible AI guidelines
Type: YesNo

You have the following goal:
Promote only models that meet both performance and responsible AI quality gates.

Proposed solution:
Use leaderboard rank alone as release approval criteria.

Does the solution meet the goal?
Select one answer.

Answer key (internal): No | count=1

## batch_20260223_05::Q11
Sub-subsection refs: 2.1.5
Topic title: Evaluate an automated machine learning run, including responsible AI guidelines
Type: YesNo

You have the following goal:
Prevent promotion of models that underperform for specific user subgroups.

Proposed solution:
Add subgroup-level fairness checks to evaluation gates before deployment.

Does the solution meet the goal?
Select one answer.

Answer key (internal): Yes | count=1

## batch_20260303_08::Q1
Sub-subsection refs: 1.2.2|3.1.1
Topic title: Create and manage datastores | Consume data in a job
Type: SingleSelect

A training job failed after migration from a shared key to managed identity. The datastore points to ADLS Gen2 and interactive notebook access still works for one engineer, but scheduled command jobs on the cluster now fail with authorization errors. Security policy requires removing embedded secrets while preserving reproducible non-interactive runs.

Which remediation is best?
Select one answer.

Answer key (internal): B | count=1

## batch_20260223_02::Q20
Sub-subsection refs: 4.4.3
Topic title: Run a fine-tuning job
Type: MultiSelect

During fine-tuning, training loss steadily decreases, but validation loss has increased for the last four checkpoints. Your team must deliver a model this week, but governance requires evidence that overfitting is actively mitigated before promotion.

What are the best responses?
Select two answers.

Answer key (internal): B;C | count=2

## batch_20260303_07::Q6
Sub-subsection refs: 4.2.2|4.2.5
Topic title: Define and track prompt variants | Use tracing to evaluate your flow
Type: MultiSelect

A team compares two prompt variants but changes temperature and model deployment between runs, then reports the newer variant as better based on three ad-hoc examples. Leadership asks for defensible evidence before rollout to production.

Which evaluation design should you use?
Select all that apply.

Answer key (internal): A;B;D | count=3

## batch_20260303_08::Q7
Sub-subsection refs: 4.3.1|4.3.3
Topic title: Prepare data for RAG, including cleaning, chunking, and embedding | Configure an Azure AI Search-based index store
Type: MultiSelect

A support assistant must answer from internal policy docs with citations. Current chunks are very large, include boilerplate headers, and retrieval often misses the exact section users ask about. The team wants better retrieval precision without retraining the LLM.

Which changes should be prioritized?
Select all that apply.

Answer key (internal): A;B | count=2

## batch_20260223_03::Q14
Sub-subsection refs: 4.3.3
Topic title: Configure an Azure AI Search-based index store
Type: HotspotCodeCompletion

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

Answer key (internal): ___1___=A | count=1

## batch_20260222_02::Q20
Sub-subsection refs: 4.4.3
Topic title: Run a fine-tuning job
Type: HotspotCodeCompletion

```python
job = {
  "epochs": ___1___,
  "learning_rate": ___2___,
  "train_data": "azureml:chat_train:2",
  "validation_data": "azureml:chat_val:2"
}

# Observed:
# - train loss decreases
# - validation loss worsens after early epochs
```
Select the correct option for each placeholder.

Answer key (internal): ___1___=A;___2___=B | count=2

## batch_20260223_s2_01::Q18
Sub-subsection refs: 2.3.2|2.3.3
Topic title: Define the search space | Define the primary metric
Type: HotspotCodeCompletion

```python
search_space = {
  "max_depth": ___1___,
  "learning_rate": ___2___
}
primary_metric = "auc"
```
Select the correct option for each placeholder.

Answer key (internal): ___1___=A;___2___=B | count=2

## batch_20260303_08::Q4
Sub-subsection refs: 2.3.3|2.1.5
Topic title: Define the primary metric | Evaluate an automated machine learning run, including responsible AI guidelines
Type: MultiSelect

A healthcare triage classifier predicts urgent cases where missed positives are high-risk, but false alarms increase workload. Leadership asks for model selection that balances safety and operations while making subgroup behavior reviewable.

Which evaluation setup is most appropriate?
Select all that apply.

Answer key (internal): A;C | count=2

## batch_20260223_s2_01::Q14
Sub-subsection refs: 2.3.4
Topic title: Define early termination options
Type: HotspotCodeCompletion

```yaml
limits:
  max_total_trials: 40
  max_concurrent_trials: 4
early_termination:
  policy: ___1___
```
Select the correct option for the placeholder.

Answer key (internal): ___1___=B | count=1

## batch_20260222_02::Q1
Sub-subsection refs: 1.1.1
Topic title: Identify the structure and format for datasets
Type: SingleSelect

You receive CSV exports from multiple business units with different date formats and missing target labels in some rows. You need a training dataset that is reproducible and safe for scheduled retraining. Which approach is best?
Select one answer.

Answer key (internal): A | count=1

## batch_20260222_02::Q14
Sub-subsection refs: 3.1.5
Topic title: Define parameters for a job
Type: HotspotCodeCompletion

```yaml
command: >-
  python train.py --train_data ___1___ --epochs ___2___
inputs:
  train_data: azureml:customer_train:4
  epochs: 30
```
Select the correct option for each placeholder.

Answer key (internal): ___1___=A;___2___=B | count=2

## batch_20260223_s2_01::Q1
Sub-subsection refs: 2.1.1|2.1.4
Topic title: Use automated machine learning for tabular data | Select and understand training options, including preprocessing and algorithms
Type: SingleSelect

You need to predict weekly sales from historical tabular records with a timestamp column and known seasonal effects. Which AutoML setup is most appropriate?
Select one answer.

Answer key (internal): A | count=1

## batch_20260223_01::Q1
Sub-subsection refs: 1.1.1
Topic title: Identify the structure and format for datasets
Type: SingleSelect

A training table includes `customer_id`, `event_time`, and `churn_label`. Some rows miss `churn_label` and some columns are inferred as string in one partition and integer in another. What should you do first?
Select one answer.

Answer key (internal): C | count=1

## batch_20260222_03::Q14
Sub-subsection refs: 3.1.5
Topic title: Define parameters for a job
Type: HotspotCodeCompletion

```yaml
command: >-
  python train.py --batch_size ___1___ --learning_rate ___2___
inputs:
  batch_size: 64
  learning_rate: 0.001
```
Select the correct option for each placeholder.

Answer key (internal): ___1___=A;___2___=B | count=2

## batch_20260223_02::Q15
Sub-subsection refs: 3.1.5
Topic title: Define parameters for a job
Type: HotspotCodeCompletion

```yaml
command: >-
  python train.py --max_depth ___1___ --min_samples_leaf ___2___
inputs:
  max_depth: 8
  min_samples_leaf: 16
```
Select the correct option for each placeholder.

Answer key (internal): ___1___=A;___2___=B | count=2

## batch_20260303_08::Q6
Sub-subsection refs: 3.3.3|3.3.1
Topic title: Register an MLflow model | Define the signature in the MLmodel file
Type: MultiSelect

A team can reproduce training metrics but repeatedly breaks inference integrations because input payloads drift across services. They also need versioned promotion gates and rollback options with clear lineage.

Which actions are best?
Select two answers.

Answer key (internal): A;C | count=2

## batch_20260223_05::Q13
Sub-subsection refs: 3.1.5
Topic title: Define parameters for a job
Type: HotspotCodeCompletion

```yaml
command: >-
  python train.py --epochs ___1___ --lr ___2___
inputs:
  epochs: 20
  learning_rate: 0.0007
```
Select the correct option for each placeholder.

Answer key (internal): ___1___=B;___2___=A | count=2

## batch_20260223_04::Q7
Sub-subsection refs: 3.1.5
Topic title: Define parameters for a job
Type: HotspotCodeCompletion

```yaml
command: >-
  python train.py --lr ___1___ --epochs ___2___
inputs:
  learning_rate: 0.001
  epochs: 10
```
Select the correct option for each placeholder.

Answer key (internal): ___1___=A;___2___=B | count=2

## batch_20260223_05::Q9
Sub-subsection refs: 2.3.2|2.3.3
Topic title: Define the search space | Define the primary metric
Type: HotspotCodeCompletion

```python
sweep = {
  "search_space": {"lr": ___1___},
  "primary_metric": ___2___
}
```
Select the correct option for each placeholder.

Answer key (internal): ___1___=B;___2___=A | count=2

## batch_20260223_02::Q1
Sub-subsection refs: 1.1.1
Topic title: Identify the structure and format for datasets
Type: SingleSelect

Your team receives daily CSV drops where label values are `yes/no` in one file and `1/0` in another. You need a robust training dataset for repeatable runs. What should you do?
Select one answer.

Answer key (internal): D | count=1

## batch_20260223_01::Q5
Sub-subsection refs: 2.1.1|2.1.4
Topic title: Use automated machine learning for tabular data | Select and understand training options, including preprocessing and algorithms
Type: SingleSelect

You need to predict customer churn and classes are imbalanced. Which AutoML setup is most appropriate?
Select one answer.

Answer key (internal): B | count=1

## batch_20260223_06::Q18
Sub-subsection refs: 4.3.3
Topic title: Configure an Azure AI Search-based index store
Type: HotspotCodeCompletion

```json
{
  "name": "product_line",
  "type": "Edm.String",
  "___1___": true
}
```
Select the correct option for each placeholder.

Answer key (internal): ___1___=A | count=1

## batch_20260303_07::Q10
Sub-subsection refs: 3.2.2|3.2.3
Topic title: Create a pipeline | Pass data between steps in a pipeline
Type: DragDropReorder

Arrange the release workflow for a reusable pipeline that must preserve explicit data contracts and auditable promotion decisions.
Drag and drop all options into the correct order.

Answer key (internal): A>B>C>D>E | count=5

## batch_20260223_01::Q7
Sub-subsection refs: 2.2.5
Topic title: Track model training by using MLflow
Type: SingleSelect

You log metrics and parameters in MLflow but runs are hard to compare across experiments. Which practice improves traceability most?
Select one answer.

Answer key (internal): D | count=1

## batch_20260223_05::Q2
Sub-subsection refs: 1.1.2
Topic title: Determine the compute specifications for machine learning workloads
Type: HotspotCodeCompletion

```yaml
compute:
  notebook: ___1___
  training: ___2___
```
Select the correct option for each placeholder.

Answer key (internal): ___1___=B;___2___=A | count=2

## batch_20260223_04::Q17
Sub-subsection refs: 4.1.1
Topic title: Select and deploy a language model from the model catalog
Type: HotspotCodeCompletion

```yaml
deployment:
  model: ___1___
  endpoint_type: ___2___
```
Select the correct option for each placeholder.

Answer key (internal): ___1___=B;___2___=A | count=2

## batch_20260223_05::Q18
Sub-subsection refs: 4.3.3
Topic title: Configure an Azure AI Search-based index store
Type: HotspotCodeCompletion

```json
{
  "name": "region",
  "type": "Edm.String",
  "___1___": true
}
```
Select the correct option for each placeholder.

Answer key (internal): ___1___=B | count=1

## batch_20260222_02::Q19
Sub-subsection refs: 4.3.3
Topic title: Configure an Azure AI Search-based index store
Type: SingleSelect

You need hybrid retrieval with semantic ranking and metadata filters by `region`. Which index configuration best supports this?
Select one answer.

Answer key (internal): B | count=1

## batch_20260223_06::Q2
Sub-subsection refs: 1.1.2
Topic title: Determine the compute specifications for machine learning workloads
Type: HotspotCodeCompletion

```yaml
compute:
  dev: ___1___
  train: ___2___
```
Select the correct option for each placeholder.

Answer key (internal): ___1___=A;___2___=B | count=2

## batch_20260222_s1_01::Q20
Sub-subsection refs: 1.2.4
Topic title: Set up Git integration for source control
Type: HotspotCodeCompletion

```text
Release checklist
```
Select the correct option for the placeholder.

Answer key (internal): ___1___=B | count=1

## batch_20260222_s1_01::Q1
Sub-subsection refs: 1.1.1
Topic title: Identify the structure and format for datasets
Type: SingleSelect

You are preparing data for supervised training, but incoming files contain mixed date formats and optional columns that vary by source. Which approach best ensures repeatable ingestion for training jobs?
Select one answer.

Answer key (internal): A | count=1

## batch_20260223_02::Q19
Sub-subsection refs: 4.3.3
Topic title: Configure an Azure AI Search-based index store
Type: SingleSelect

You need semantic vector retrieval and strict metadata filtering by `product`. What should you configure?
Select one answer.

Answer key (internal): C | count=1

## batch_20260223_03::Q4
Sub-subsection refs: 3.2.2
Topic title: Create a pipeline
Type: YesNo

You have the following goal:
Reuse a training workflow with parameterized steps and explicit component boundaries.

Proposed solution:
Create one monolithic script job without pipeline components to reduce complexity.

Does the solution meet the goal?
Select one answer.

Answer key (internal): No | count=1

## batch_20260222_03::Q1
Sub-subsection refs: 1.1.1
Topic title: Identify the structure and format for datasets
Type: SingleSelect

Your training data arrives as partitioned Parquet files where one partition uses a different column name for the target. You need a repeatable ingestion design for scheduled pipelines. Which approach is best?
Select one answer.

Answer key (internal): C | count=1

## batch_20260222_02::Q7
Sub-subsection refs: 2.2.5|2.3.3
Topic title: Track model training by using MLflow | Define the primary metric
Type: SingleSelect

A sweep configuration optimizes `f1_score`, but your script logs only `f1`. Trials complete, yet optimization behaves unexpectedly. What is the most likely cause?
Select one answer.

Answer key (internal): B | count=1

## batch_20260222_03::Q17
Sub-subsection refs: 4.2.2|4.2.5
Topic title: Define and track prompt variants | Use tracing to evaluate your flow
Type: SingleSelect

You want to compare two system prompts for grounded answers while keeping the experiment fair. What should you do?
Select one answer.

Answer key (internal): C | count=1

## batch_20260303_08::Q10
Sub-subsection refs: 3.1.3|3.1.4
Topic title: Configure an environment for a job run | Track model training with MLflow in a job run
Type: DragDropReorder

Arrange the run-hardening workflow for reproducible experiment execution and auditable model promotion.
Drag and drop all options into the correct order.

Answer key (internal): A>B>C>D>E | count=5

## batch_20260222_s1_01::Q3
Sub-subsection refs: 1.1.1
Topic title: Identify the structure and format for datasets
Type: SingleSelect

You need to join transaction data and customer features where one table has nested JSON attributes. Which step is most appropriate before model training?
Select one answer.

Answer key (internal): C | count=1

## batch_20260222_03::Q13
Sub-subsection refs: 3.3.1
Topic title: Define the signature in the MLmodel file
Type: SingleSelect

An MLflow model is promoted to endpoint, but callers send a column with wrong type and get runtime errors. Which model artifact helps detect this earlier?
Select one answer.

Answer key (internal): D | count=1

## batch_20260223_04::Q5
Sub-subsection refs: 3.2.2
Topic title: Create a pipeline
Type: YesNo

You have the following goal:
Create modular training orchestration with reusable components.

Proposed solution:
Place all preprocessing, training, and evaluation logic in one script job with no component boundaries.

Does the solution meet the goal?
Select one answer.

Answer key (internal): No | count=1

## batch_20260222_03::Q7
Sub-subsection refs: 2.2.5|2.3.3
Topic title: Track model training by using MLflow | Define the primary metric
Type: SingleSelect

A sweep job specifies `primary_metric="val_loss"`, but your script logs `validation_loss`. How should you fix optimization behavior?
Select one answer.

Answer key (internal): D | count=1

## batch_20260222_02::Q10
Sub-subsection refs: 3.1.1|3.1.5
Topic title: Consume data in a job | Define parameters for a job
Type: SingleSelect

A training job works in local notebooks but fails in cloud runs because the script uses `./data/train.csv`. Which correction is best?
Select one answer.

Answer key (internal): C | count=1

## batch_20260223_03::Q17
Sub-subsection refs: 4.2.5
Topic title: Use tracing to evaluate your flow
Type: YesNo

You have the following goal:
Diagnose where answer quality drops in a multi-step prompt flow.

Proposed solution:
Enable tracing and inspect per-step inputs/outputs and latency.

Does the solution meet the goal?
Select one answer.

Answer key (internal): Yes | count=1

## batch_20260222_02::Q17
Sub-subsection refs: 4.2.2|4.2.5
Topic title: Define and track prompt variants | Use tracing to evaluate your flow
Type: SingleSelect

You need to determine whether a rewritten system prompt improves groundedness. Which experiment design is best?
Select one answer.

Answer key (internal): A | count=1

## batch_20260223_01::Q17
Sub-subsection refs: 4.2.2|4.2.5
Topic title: Define and track prompt variants | Use tracing to evaluate your flow
Type: SingleSelect

You are comparing two prompt variants and need a fair experiment. Which setup is best?
Select one answer.

Answer key (internal): B | count=1

## batch_20260223_01::Q4
Sub-subsection refs: 1.2.4
Topic title: Set up Git integration for source control
Type: YesNo

You have the following goal:
Ensure every production model can be traced to an exact reviewed code version.

Proposed solution:
Require pull requests for training code and log the commit SHA in run metadata.

Does the solution meet the goal?
Select one answer.

Answer key (internal): Yes | count=1

## batch_20260223_03::Q20
Sub-subsection refs: 4.1.1|4.2.2
Topic title: Select and deploy a language model from the model catalog | Define and track prompt variants
Type: DragDropReorder

Arrange the rollout steps for introducing a new prompt variant against a managed model endpoint.
Drag and drop all options into the correct order.

Answer key (internal): A>B>C>D>E | count=5

## batch_20260222_02::Q5
Sub-subsection refs: 2.1.1|2.1.4
Topic title: Use automated machine learning for tabular data | Select and understand training options, including preprocessing and algorithms
Type: SingleSelect

You must build a tabular demand forecast for the next 14 days from timestamped sales records. Which AutoML configuration is most appropriate?
Select one answer.

Answer key (internal): D | count=1

## batch_20260223_s2_01::Q6
Sub-subsection refs: 2.2.5
Topic title: Track model training by using MLflow
Type: SingleSelect

A training script logs parameters and metrics with MLflow, but artifacts are missing from run history. What is the most likely missing step?
Select one answer.

Answer key (internal): A | count=1

## batch_20260223_06::Q8
Sub-subsection refs: 1.2.3
Topic title: Create and manage data assets
Type: HotspotCodeCompletion

```yaml
data:
  path: ___1___
  type: ___2___
```
Select the correct option for each placeholder.

Answer key (internal): ___1___=A;___2___=B | count=2

## batch_20260222_s1_01::Q7
Sub-subsection refs: 1.1.2
Topic title: Determine the compute specifications for machine learning workloads
Type: SingleSelect

A model team needs isolated environments for interactive debugging and production training execution. Which design aligns best?
Select one answer.

Answer key (internal): C | count=1

## batch_20260223_s2_01::Q11
Sub-subsection refs: 2.3.1
Topic title: Select a sampling method
Type: SingleSelect

You have a large hyperparameter search space and a limited trial budget. Which sampling method is generally most efficient?
Select one answer.

Answer key (internal): D | count=1

## batch_20260223_01::Q16
Sub-subsection refs: 4.1.1
Topic title: Select and deploy a language model from the model catalog
Type: SingleSelect

You want managed hosting for a chat model with enterprise controls and minimal infrastructure management. Which option is best?
Select one answer.

Answer key (internal): A | count=1

## batch_20260222_02::Q12
Sub-subsection refs: 3.2.2|3.2.3
Topic title: Create a pipeline | Pass data between steps in a pipeline
Type: SingleSelect

In a pipeline, preprocessing output path is manually retyped in training step arguments, causing intermittent path mismatches. What is the most robust design?
Select one answer.

Answer key (internal): A | count=1

## batch_20260223_04::Q15
Sub-subsection refs: 4.2.5
Topic title: Use tracing to evaluate your flow
Type: YesNo

You have the following goal:
Locate which prompt-flow step causes factual grounding failures.

Proposed solution:
Enable tracing and compare step-level inputs/outputs on failing cases.

Does the solution meet the goal?
Select one answer.

Answer key (internal): Yes | count=1

## batch_20260223_s2_01::Q20
Sub-subsection refs: 2.1.1|2.1.5
Topic title: Use automated machine learning for tabular data | Evaluate an automated machine learning run, including responsible AI guidelines
Type: SingleSelect

After AutoML completes, you need to choose a candidate for deployment in a regulated domain. Which process is best?
Select one answer.

Answer key (internal): A | count=1

## batch_20260223_02::Q4
Sub-subsection refs: 1.2.4
Topic title: Set up Git integration for source control
Type: YesNo

You have the following goal:
Reproduce exactly which source code version created a model artifact.

Proposed solution:
Tag releases but do not record commit IDs in run metadata.

Does the solution meet the goal?
Select one answer.

Answer key (internal): No | count=1

## batch_20260222_03::Q10
Sub-subsection refs: 3.1.1|3.1.5
Topic title: Consume data in a job | Define parameters for a job
Type: SingleSelect

A command job fails because the script ignores passed inputs and reads a local absolute path. What is the best correction?
Select one answer.

Answer key (internal): A | count=1

## batch_20260222_02::Q11
Sub-subsection refs: 3.1.3|3.1.6
Topic title: Configure an environment for a job run | Run a script as a job
Type: SingleSelect

Two team members run the same script and get different results due to package drift. Which practice best improves reproducibility?
Select one answer.

Answer key (internal): D | count=1

## batch_20260223_05::Q6
Sub-subsection refs: 1.2.2|1.2.4
Topic title: Create and manage datastores | Set up Git integration for source control
Type: MultiSelect

Which actions strengthen governance and reproducibility for data access configuration?
Select two answers.

Answer key (internal): B;C | count=2

## batch_20260222_02::Q15
Sub-subsection refs: 4.1.1
Topic title: Select and deploy a language model from the model catalog
Type: SingleSelect

A product team wants low-ops, API-based access to a foundation model with managed infrastructure and production-friendly defaults. Which option is best?
Select one answer.

Answer key (internal): C | count=1

## batch_20260223_05::Q4
Sub-subsection refs: 1.2.4
Topic title: Set up Git integration for source control
Type: YesNo

You have the following goal:
Trace each trained model to an exact reviewed source revision.

Proposed solution:
Use pull requests and store the commit SHA in run metadata.

Does the solution meet the goal?
Select one answer.

Answer key (internal): Yes | count=1

## batch_20260222_03::Q12
Sub-subsection refs: 3.2.2|3.2.3
Topic title: Create a pipeline | Pass data between steps in a pipeline
Type: SingleSelect

A pipeline uses implicit folder conventions between components and breaks after a refactor. Which redesign is best?
Select one answer.

Answer key (internal): C | count=1

## batch_20260223_02::Q3
Sub-subsection refs: 1.2.2
Topic title: Create and manage datastores
Type: SingleSelect

A security audit requires that no storage secrets are embedded in pipeline YAML. Jobs still need storage access. Which option best meets this requirement?
Select one answer.

Answer key (internal): B | count=1

## batch_20260223_01::Q11
Sub-subsection refs: 3.1.1|3.1.5
Topic title: Consume data in a job | Define parameters for a job
Type: SingleSelect

A command job must read an input folder supplied at runtime. Which command pattern is correct?
Select one answer.

Answer key (internal): B | count=1

## batch_20260222_s1_01::Q11
Sub-subsection refs: 1.2.2
Topic title: Create and manage datastores
Type: SingleSelect

You want to avoid embedding storage secrets in scripts while keeping scheduled jobs authorized. Which datastore method is preferred?
Select one answer.

Answer key (internal): A | count=1

## batch_20260223_04::Q16
Sub-subsection refs: 4.4.3
Topic title: Run a fine-tuning job
Type: MultiSelect

Validation loss rises while training loss falls after several epochs. Which actions are appropriate?
Select two answers.

Answer key (internal): A;B | count=2

## batch_20260222_03::Q3
Sub-subsection refs: 1.2.2
Topic title: Create and manage datastores
Type: SingleSelect

Your organization requires centralized secret rotation with minimal YAML changes across projects. Jobs must read from ADLS Gen2 securely. Which datastore authentication model is best?
Select one answer.

Answer key (internal): A | count=1

## batch_20260223_06::Q4
Sub-subsection refs: 1.2.4
Topic title: Set up Git integration for source control
Type: YesNo

You have the following goal:
Reproduce exactly which reviewed code produced a model.

Proposed solution:
Require PR merges and log commit SHA in run metadata.

Does the solution meet the goal?
Select one answer.

Answer key (internal): Yes | count=1

## batch_20260223_04::Q6
Sub-subsection refs: 3.1.1|3.1.5
Topic title: Consume data in a job | Define parameters for a job
Type: MultiSelect

A job must consume training data that varies per run. Which approaches are correct?
Select two answers.

Answer key (internal): A;B | count=2

## batch_20260223_s2_01::Q3
Sub-subsection refs: 2.1.4
Topic title: Select and understand training options, including preprocessing and algorithms
Type: SingleSelect

Your dataset has class imbalance and occasional null values in non-critical features. Which training option choice is best?
Select one answer.

Answer key (internal): C | count=1

## batch_20260223_02::Q6
Sub-subsection refs: 2.1.5
Topic title: Evaluate an automated machine learning run, including responsible AI guidelines
Type: SingleSelect

Two models have similar aggregate scores, but one has significantly worse recall for a protected subgroup. What should you do?
Select one answer.

Answer key (internal): D | count=1

## batch_20260223_s2_01::Q4
Sub-subsection refs: 2.1.5
Topic title: Evaluate an automated machine learning run, including responsible AI guidelines
Type: SingleSelect

A model has the best overall AUC, but subgroup false-negative rate differs significantly. What is the best next step before release?
Select one answer.

Answer key (internal): D | count=1

## batch_20260222_03::Q15
Sub-subsection refs: 4.1.1
Topic title: Select and deploy a language model from the model catalog
Type: SingleSelect

You need managed deployment for a generative model with enterprise-ready API access and reduced ops burden. Which choice is best?
Select one answer.

Answer key (internal): A | count=1

## batch_20260222_03::Q5
Sub-subsection refs: 2.1.1|2.1.4
Topic title: Use automated machine learning for tabular data | Select and understand training options, including preprocessing and algorithms
Type: SingleSelect

You are configuring AutoML for binary churn prediction with highly imbalanced classes. Which setup is most appropriate?
Select one answer.

Answer key (internal): B | count=1

## batch_20260223_02::Q13
Sub-subsection refs: 3.2.2|3.2.3
Topic title: Create a pipeline | Pass data between steps in a pipeline
Type: SingleSelect

Pipeline step B intermittently fails because it assumes step A output folder naming convention. What is the best fix?
Select one answer.

Answer key (internal): C | count=1

## batch_20260223_03::Q5
Sub-subsection refs: 3.2.2|3.2.3
Topic title: Create a pipeline | Pass data between steps in a pipeline
Type: DragDropReorder

Arrange the pipeline authoring flow in best-practice order.
Drag and drop all options into the correct order.

Answer key (internal): A>B>C>D>E | count=5

## batch_20260222_02::Q6
Sub-subsection refs: 2.1.5
Topic title: Evaluate an automated machine learning run, including responsible AI guidelines
Type: SingleSelect

Your best AutoML candidate increases overall AUC, but one protected subgroup shows a large false-negative increase. What should you do before deployment?
Select one answer.

Answer key (internal): A | count=1

## batch_20260223_01::Q6
Sub-subsection refs: 2.1.5
Topic title: Evaluate an automated machine learning run, including responsible AI guidelines
Type: SingleSelect

A model raises overall accuracy but worsens false negative rate for one demographic group. What is the best next step?
Select one answer.

Answer key (internal): C | count=1

## batch_20260223_03::Q1
Sub-subsection refs: 3.1.1|3.1.5
Topic title: Consume data in a job | Define parameters for a job
Type: SingleSelect

A scheduled command job fails because the script reads `C:\\data\\train.csv` directly. What should you change?
Select one answer.

Answer key (internal): D | count=1

## batch_20260222_03::Q11
Sub-subsection refs: 3.1.3|3.1.6
Topic title: Configure an environment for a job run | Run a script as a job
Type: SingleSelect

Your team must reproduce a training run six months later. Which environment practice is most reliable?
Select one answer.

Answer key (internal): B | count=1

## batch_20260223_01::Q13
Sub-subsection refs: 3.2.2|3.2.3
Topic title: Create a pipeline | Pass data between steps in a pipeline
Type: SingleSelect

A pipeline breaks after component refactoring because paths are implicitly shared. What should you do?
Select one answer.

Answer key (internal): C | count=1

## batch_20260223_04::Q3
Sub-subsection refs: 3.2.2|3.2.3
Topic title: Create a pipeline | Pass data between steps in a pipeline
Type: DragDropReorder

Arrange the pipeline implementation flow.
Drag and drop all options into the correct order.

Answer key (internal): A>B>C>D>E | count=5

## batch_20260223_03::Q16
Sub-subsection refs: 4.3.3
Topic title: Configure an Azure AI Search-based index store
Type: SingleSelect

Your system requires vector retrieval with filtering by `region` and `product_line`. Which design is best?
Select one answer.

Answer key (internal): B | count=1

## batch_20260223_01::Q19
Sub-subsection refs: 4.3.3
Topic title: Configure an Azure AI Search-based index store
Type: SingleSelect

You need vector similarity plus filtering by `region`. Which index design is correct?
Select one answer.

Answer key (internal): C | count=1

## batch_20260222_s1_01::Q4
Sub-subsection refs: 1.1.1
Topic title: Identify the structure and format for datasets
Type: SingleSelect

You have a reproducibility requirement: the same training query should yield the same logical dataset definition over time. Which approach best supports this?
Select one answer.

Answer key (internal): D | count=1

## batch_20260223_05::Q15
Sub-subsection refs: 3.2.2|3.2.3
Topic title: Create a pipeline | Pass data between steps in a pipeline
Type: DragDropReorder

Arrange the pipeline orchestration flow.
Drag and drop all options into the correct order.

Answer key (internal): A>B>C>D>E | count=5

## batch_20260223_06::Q15
Sub-subsection refs: 3.2.2|3.2.3
Topic title: Create a pipeline | Pass data between steps in a pipeline
Type: DragDropReorder

Arrange the component pipeline flow.
Drag and drop all options into the correct order.

Answer key (internal): A>B>C>D>E | count=5

## batch_20260222_02::Q16
Sub-subsection refs: 4.1.2
Topic title: Compare language models using benchmarks
Type: SingleSelect

You are selecting among several instruction-tuned models for summarization and QA. Which evidence should drive the initial shortlist?
Select one answer.

Answer key (internal): D | count=1

## batch_20260223_s2_01::Q19
Sub-subsection refs: 2.1.4
Topic title: Select and understand training options, including preprocessing and algorithms
Type: SingleSelect

You need to reduce overfitting while retaining model capacity. Which option set is most appropriate?
Select one answer.

Answer key (internal): D | count=1

## batch_20260222_02::Q8
Sub-subsection refs: 2.3.1|2.3.2|2.3.3|2.3.4
Topic title: Select a sampling method | Define the search space | Define the primary metric | Define early termination options
Type: DragDropReorder

Arrange the hyperparameter tuning setup in the best sequence.
Drag and drop all options into the correct order.

Answer key (internal): A>B>C>D>E | count=5

## batch_20260222_s1_01::Q2
Sub-subsection refs: 1.1.1
Topic title: Identify the structure and format for datasets
Type: SingleSelect

A team stores target labels in different column names (`y`, `label`, `target`) across monthly files. What is the best data preparation decision before training?
Select one answer.

Answer key (internal): B | count=1

## batch_20260223_02::Q5
Sub-subsection refs: 2.1.1|2.1.4
Topic title: Use automated machine learning for tabular data | Select and understand training options, including preprocessing and algorithms
Type: SingleSelect

A binary classification project has 2% positive samples. Which AutoML setup is best?
Select one answer.

Answer key (internal): C | count=1

## batch_20260223_02::Q17
Sub-subsection refs: 4.2.2|4.2.5
Topic title: Define and track prompt variants | Use tracing to evaluate your flow
Type: SingleSelect

You are testing two prompt templates. Which setup produces the fairest comparison?
Select one answer.

Answer key (internal): B | count=1

## batch_20260223_03::Q13
Sub-subsection refs: 4.2.2|4.2.5
Topic title: Define and track prompt variants | Use tracing to evaluate your flow
Type: MultiSelect

Which steps are appropriate for fair prompt-variant evaluation?
Select two answers.

Answer key (internal): A;B | count=2

## batch_20260222_03::Q6
Sub-subsection refs: 2.1.5
Topic title: Evaluate an automated machine learning run, including responsible AI guidelines
Type: SingleSelect

A candidate model improves average precision but increases false positives in one customer segment. What is the best next action?
Select one answer.

Answer key (internal): C | count=1

## batch_20260223_06::Q5
Sub-subsection refs: 1.1.1|1.2.2
Topic title: Identify the structure and format for datasets | Create and manage datastores
Type: DragDropReorder

Arrange the data onboarding sequence before model training.
Drag and drop all options into the correct order.

Answer key (internal): A>B>C>D>E | count=5

## batch_20260222_s1_01::Q8
Sub-subsection refs: 1.1.2
Topic title: Determine the compute specifications for machine learning workloads
Type: DragDropReorder

Arrange the compute planning steps for a new workload in a practical sequence.
Drag and drop all options into the correct order.

Answer key (internal): A>B>C>D>E | count=5

## batch_20260223_01::Q3
Sub-subsection refs: 1.2.2
Topic title: Create and manage datastores
Type: SingleSelect

Security policy disallows embedded credentials in YAML files. Jobs must access ADLS Gen2 from Azure ML. Which datastore approach is preferred?
Select one answer.

Answer key (internal): A | count=1

## batch_20260222_s1_01::Q10
Sub-subsection refs: 1.1.2
Topic title: Determine the compute specifications for machine learning workloads
Type: SingleSelect

A team picks an undersized VM SKU and jobs keep failing due to out-of-memory errors. What is the best correction?
Select one answer.

Answer key (internal): D | count=1

## batch_20260223_s2_01::Q8
Sub-subsection refs: 2.2.4
Topic title: Retrieve features from a feature store to train a model
Type: SingleSelect

Your team needs reproducible feature retrieval for both training and inference. Which artifact is most important?
Select one answer.

Answer key (internal): C | count=1

## batch_20260223_06::Q6
Sub-subsection refs: 1.1.2
Topic title: Determine the compute specifications for machine learning workloads
Type: MultiSelect

Which choices are suitable for cost-efficient, scalable training architecture?
Select two answers.

Answer key (internal): A;B | count=2

## batch_20260223_03::Q10
Sub-subsection refs: 3.1.3
Topic title: Configure an environment for a job run
Type: SingleSelect

Why should training jobs reference immutable environment versions rather than floating tags?
Select one answer.

Answer key (internal): C | count=1

## batch_20260223_02::Q14
Sub-subsection refs: 3.3.1
Topic title: Define the signature in the MLmodel file
Type: SingleSelect

What is the primary benefit of a model signature in MLflow when deploying inference services?
Select one answer.

Answer key (internal): D | count=1

## batch_20260223_06::Q12
Sub-subsection refs: 2.1.5
Topic title: Evaluate an automated machine learning run, including responsible AI guidelines
Type: YesNo

You have the following goal:
Block promotion when subgroup performance is unacceptable.

Proposed solution:
Add subgroup-level fairness checks as release gates.

Does the solution meet the goal?
Select one answer.

Answer key (internal): Yes | count=1

## batch_20260222_03::Q8
Sub-subsection refs: 2.3.1|2.3.2|2.3.3|2.3.4
Topic title: Select a sampling method | Define the search space | Define the primary metric | Define early termination options
Type: DragDropReorder

Arrange the sweep design steps in the best order.
Drag and drop all options into the correct order.

Answer key (internal): A>B>C>D>E | count=5

## batch_20260223_04::Q13
Sub-subsection refs: 4.2.2|4.2.5
Topic title: Define and track prompt variants | Use tracing to evaluate your flow
Type: DragDropReorder

Arrange the controlled prompt-evaluation process.
Drag and drop all options into the correct order.

Answer key (internal): A>B>C>D>E | count=5

## batch_20260223_05::Q20
Sub-subsection refs: 4.2.2|4.2.5
Topic title: Define and track prompt variants | Use tracing to evaluate your flow
Type: DragDropReorder

Arrange the prompt-variant rollout process.
Drag and drop all options into the correct order.

Answer key (internal): A>B>C>D>E | count=5

## batch_20260223_06::Q20
Sub-subsection refs: 4.2.2|4.2.5
Topic title: Define and track prompt variants | Use tracing to evaluate your flow
Type: DragDropReorder

Arrange the controlled prompt rollout process.
Drag and drop all options into the correct order.

Answer key (internal): A>B>C>D>E | count=5

## batch_20260223_s2_01::Q7
Sub-subsection refs: 2.2.5|2.3.3
Topic title: Track model training by using MLflow | Define the primary metric
Type: SingleSelect

A sweep job targets `f1_score`, but the script logs metric as `f1`. What should you do?
Select one answer.

Answer key (internal): B | count=1

## batch_20260222_s1_01::Q12
Sub-subsection refs: 1.2.2
Topic title: Create and manage datastores
Type: SingleSelect

A security review mandates centralized key rotation with minimal pipeline changes. Which approach best satisfies this requirement?
Select one answer.

Answer key (internal): B | count=1

## batch_20260222_s1_01::Q17
Sub-subsection refs: 1.2.4
Topic title: Set up Git integration for source control
Type: SingleSelect

A team edits notebooks directly on shared compute without commits, then cannot explain model drift. Which policy best fixes this?
Select one answer.

Answer key (internal): A | count=1

## batch_20260223_02::Q11
Sub-subsection refs: 3.1.1
Topic title: Consume data in a job
Type: SingleSelect

A command job must read tabular input from a registered data asset path provided at submission time. Which approach is correct?
Select one answer.

Answer key (internal): B | count=1

## batch_20260223_03::Q7
Sub-subsection refs: 3.1.6
Topic title: Run a script as a job
Type: SingleSelect

A data scientist runs training only from notebooks and cannot reproduce results in CI. Which change is best?
Select one answer.

Answer key (internal): A | count=1

## batch_20260223_03::Q19
Sub-subsection refs: 4.3.1
Topic title: Prepare data for RAG, including cleaning, chunking, and embedding
Type: SingleSelect

What is the strongest reason to keep document/source IDs attached to chunks in RAG data?
Select one answer.

Answer key (internal): C | count=1

## batch_20260223_05::Q7
Sub-subsection refs: 2.1.1|2.1.4
Topic title: Use automated machine learning for tabular data | Select and understand training options, including preprocessing and algorithms
Type: MultiSelect

For an imbalanced binary classification task, which choices are appropriate?
Select two answers.

Answer key (internal): A;D | count=2

## batch_20260223_06::Q9
Sub-subsection refs: 2.1.1|2.1.4
Topic title: Use automated machine learning for tabular data | Select and understand training options, including preprocessing and algorithms
Type: MultiSelect

Which setup choices are appropriate for imbalanced churn classification?
Select two answers.

Answer key (internal): C;D | count=2

## batch_20260223_02::Q16
Sub-subsection refs: 4.1.1
Topic title: Select and deploy a language model from the model catalog
Type: SingleSelect

You need enterprise-managed API serving for a foundation model with minimal infrastructure work. Which path is best?
Select one answer.

Answer key (internal): A | count=1

## batch_20260222_03::Q18
Sub-subsection refs: 4.3.1
Topic title: Prepare data for RAG, including cleaning, chunking, and embedding
Type: MultiSelect

For a RAG pipeline, which steps should be completed before retrieval evaluation?
Select two answers.

Answer key (internal): A;B | count=2

## batch_20260222_02::Q3
Sub-subsection refs: 1.2.2
Topic title: Create and manage datastores
Type: SingleSelect

Security policy forbids long-lived secrets in code or YAML files. Jobs must still access Blob storage reliably. Which datastore strategy should you use?
Select one answer.

Answer key (internal): C | count=1

## batch_20260223_04::Q1
Sub-subsection refs: 3.1.3|3.1.6
Topic title: Configure an environment for a job run | Run a script as a job
Type: MultiSelect

Which practices improve reproducibility for scheduled training jobs?
Select all that apply.

Answer key (internal): B;C;D | count=3

## batch_20260223_05::Q1
Sub-subsection refs: 1.1.1
Topic title: Identify the structure and format for datasets
Type: MultiSelect

Which steps are appropriate when preparing a tabular dataset with mixed data types and inconsistent labels?
Select all that apply.

Answer key (internal): A;C;D | count=3

## batch_20260223_04::Q10
Sub-subsection refs: 3.2.3
Topic title: Pass data between steps in a pipeline
Type: DragDropMatching

Match each pipeline data-passing pattern with its characteristic.
Match each concept with its description.

Answer key (internal): A-1;B-2;C-3 | count=3

## batch_20260223_01::Q14
Sub-subsection refs: 3.3.1
Topic title: Define the signature in the MLmodel file
Type: SingleSelect

Consumers often send wrong column types to your endpoint. Which artifact helps catch this mismatch earlier?
Select one answer.

Answer key (internal): D | count=1

## batch_20260222_03::Q19
Sub-subsection refs: 4.3.3
Topic title: Configure an Azure AI Search-based index store
Type: SingleSelect

Your solution needs vector search plus metadata filtering by `product_line`. Which index design is correct?
Select one answer.

Answer key (internal): D | count=1

## batch_20260223_05::Q5
Sub-subsection refs: 1.1.1|1.2.2
Topic title: Identify the structure and format for datasets | Create and manage datastores
Type: DragDropReorder

Arrange the data-readiness flow before training jobs.
Drag and drop all options into the correct order.

Answer key (internal): A>B>C>D>E | count=5

## batch_20260223_s2_01::Q10
Sub-subsection refs: 2.3.1|2.3.2|2.3.3|2.3.4
Topic title: Select a sampling method | Define the search space | Define the primary metric | Define early termination options
Type: DragDropReorder

Arrange the sweep configuration workflow in the best order.
Drag and drop all options into the correct order.

Answer key (internal): A>B>C>D>E | count=5

## batch_20260223_04::Q8
Sub-subsection refs: 3.1.3|3.1.6
Topic title: Configure an environment for a job run | Run a script as a job
Type: DragDropReorder

Arrange the environment lifecycle for repeatable training.
Drag and drop all options into the correct order.

Answer key (internal): A>B>C>D>E | count=5

## batch_20260223_05::Q16
Sub-subsection refs: 3.1.1|3.1.5
Topic title: Consume data in a job | Define parameters for a job
Type: MultiSelect

Which actions are correct for runtime data input handling?
Select two answers.

Answer key (internal): A;B | count=2

## batch_20260223_05::Q12
Sub-subsection refs: 3.1.3|3.1.6
Topic title: Configure an environment for a job run | Run a script as a job
Type: MultiSelect

Which practices improve reproducibility of job runs?
Select all that apply.

Answer key (internal): B;C;D | count=3

## batch_20260222_s1_01::Q9
Sub-subsection refs: 1.1.2
Topic title: Determine the compute specifications for machine learning workloads
Type: DragDropMatching

Match each compute concept with its primary purpose.
Match each concept with its description.

Answer key (internal): A-1;B-2;C-3 | count=3

## batch_20260223_03::Q9
Sub-subsection refs: 3.3.1
Topic title: Define the signature in the MLmodel file
Type: MultiSelect

Which actions help reduce runtime scoring errors caused by malformed payloads?
Select two answers.

Answer key (internal): C;D | count=2

## batch_20260223_01::Q8
Sub-subsection refs: 2.3.1|2.3.2|2.3.3|2.3.4
Topic title: Select a sampling method | Define the search space | Define the primary metric | Define early termination options
Type: DragDropReorder

Arrange the hyperparameter sweep design sequence.
Drag and drop all options into the correct order.

Answer key (internal): A>B>C>D>E | count=5

## batch_20260223_02::Q8
Sub-subsection refs: 2.3.1|2.3.2|2.3.3|2.3.4
Topic title: Select a sampling method | Define the search space | Define the primary metric | Define early termination options
Type: DragDropReorder

Arrange the recommended sweep setup sequence.
Drag and drop all options into the correct order.

Answer key (internal): A>B>C>D>E | count=5

## batch_20260223_05::Q10
Sub-subsection refs: 2.3.1|2.3.2|2.3.3|2.3.4
Topic title: Select a sampling method | Define the search space | Define the primary metric | Define early termination options
Type: DragDropReorder

Arrange the hyperparameter sweep setup sequence.
Drag and drop all options into the correct order.

Answer key (internal): A>B>C>D>E | count=5

## batch_20260223_s2_01::Q13
Sub-subsection refs: 2.3.3
Topic title: Define the primary metric
Type: SingleSelect

A binary classification project prioritizes balanced precision/recall. Which metric is best as primary optimization target?
Select one answer.

Answer key (internal): B | count=1

## batch_20260223_06::Q1
Sub-subsection refs: 1.1.1
Topic title: Identify the structure and format for datasets
Type: MultiSelect

Which steps improve supervised tabular data readiness before training?
Select all that apply.

Answer key (internal): B;C;D | count=3

## batch_20260222_s1_01::Q13
Sub-subsection refs: 1.2.2
Topic title: Create and manage datastores
Type: SingleSelect

Which action most directly improves least-privilege access for training jobs reading data?
Select one answer.

Answer key (internal): C | count=1

## batch_20260222_s1_01::Q18
Sub-subsection refs: 1.2.4
Topic title: Set up Git integration for source control
Type: MultiSelect

Which actions improve source-control traceability for ML jobs?
Select all that apply.

Answer key (internal): A;C;D | count=3

## batch_20260223_02::Q7
Sub-subsection refs: 2.2.5
Topic title: Track model training by using MLflow
Type: MultiSelect

What is the best way to improve experiment comparability in MLflow?
Select all that apply.

Answer key (internal): B;C;D | count=3

## batch_20260223_04::Q9
Sub-subsection refs: 3.3.1
Topic title: Define the signature in the MLmodel file
Type: MultiSelect

Which controls reduce runtime payload errors after deployment?
Select all that apply.

Answer key (internal): A;C;D | count=3

## batch_20260223_03::Q11
Sub-subsection refs: 4.1.1
Topic title: Select and deploy a language model from the model catalog
Type: SingleSelect

Which approach best supports managed enterprise deployment of a foundation model?
Select one answer.

Answer key (internal): D | count=1

## batch_20260223_01::Q18
Sub-subsection refs: 4.3.1
Topic title: Prepare data for RAG, including cleaning, chunking, and embedding
Type: MultiSelect

Which preparation tasks should be completed before retrieval testing?
Select two answers.

Answer key (internal): A;B | count=2

## batch_20260223_s2_01::Q2
Sub-subsection refs: 2.1.1
Topic title: Use automated machine learning for tabular data
Type: SingleSelect

A business analyst asks to use AutoML for customer churn where target is `true/false`. Which task type should be selected?
Select one answer.

Answer key (internal): B | count=1

## batch_20260223_03::Q8
Sub-subsection refs: 3.2.3
Topic title: Pass data between steps in a pipeline
Type: SingleSelect

Step B intermittently fails to locate features produced by step A due to hard-coded folders. What is the best fix?
Select one answer.

Answer key (internal): B | count=1

## batch_20260223_03::Q6
Sub-subsection refs: 3.3.1
Topic title: Define the signature in the MLmodel file
Type: DragDropMatching

Match each deployment concern to the most relevant model-signature benefit.
Match each concept with its description.

Answer key (internal): A-1;B-2;C-3 | count=3

## batch_20260222_s1_01::Q15
Sub-subsection refs: 1.2.2
Topic title: Create and manage datastores
Type: SingleSelect

A dataset path changed and jobs now fail with "path not found" errors. What should you verify first?
Select one answer.

Answer key (internal): D | count=1

## batch_20260223_06::Q17
Sub-subsection refs: 4.3.1
Topic title: Prepare data for RAG, including cleaning, chunking, and embedding
Type: MultiSelect

Which tasks are required before retrieval evaluation?
Select all that apply.

Answer key (internal): A;B;D | count=3

## batch_20260223_06::Q11
Sub-subsection refs: 2.3.1|2.3.2|2.3.3|2.3.4
Topic title: Select a sampling method | Define the search space | Define the primary metric | Define early termination options
Type: DragDropReorder

Arrange the sweep setup flow.
Drag and drop all options into the correct order.

Answer key (internal): A>B>C>D>E | count=5

## batch_20260223_05::Q3
Sub-subsection refs: 1.2.2
Topic title: Create and manage datastores
Type: DragDropMatching

Match each datastore security approach to its characteristic.
Match each concept with its description.

Answer key (internal): A-1;B-2;C-3 | count=3

## batch_20260223_06::Q3
Sub-subsection refs: 1.2.2
Topic title: Create and manage datastores
Type: DragDropMatching

Match each datastore approach with its operational characteristic.
Match each concept with its description.

Answer key (internal): A-1;B-2;C-3 | count=3

## batch_20260223_05::Q14
Sub-subsection refs: 3.3.1
Topic title: Define the signature in the MLmodel file
Type: DragDropMatching

Match each deployment risk to the signature-related mitigation.
Match each concept with its description.

Answer key (internal): A-1;B-2;C-3 | count=3

## batch_20260223_04::Q20
Sub-subsection refs: 4.1.1
Topic title: Select and deploy a language model from the model catalog
Type: SingleSelect

Which deployment path best fits enterprise-managed real-time inferencing with minimal infrastructure burden?
Select one answer.

Answer key (internal): D | count=1

## batch_20260223_03::Q12
Sub-subsection refs: 4.1.2
Topic title: Compare language models using benchmarks
Type: SingleSelect

When shortlisting models for multilingual support scenarios, what evidence should carry most weight first?
Select one answer.

Answer key (internal): A | count=1

## batch_20260223_04::Q14
Sub-subsection refs: 4.1.2
Topic title: Compare language models using benchmarks
Type: DragDropMatching

Match each selection criterion with the strongest interpretation.
Match each concept with its description.

Answer key (internal): A-1;B-2;C-3 | count=3

## batch_20260223_04::Q18
Sub-subsection refs: 4.3.1
Topic title: Prepare data for RAG, including cleaning, chunking, and embedding
Type: DragDropReorder

Arrange the RAG data-preparation sequence.
Drag and drop all options into the correct order.

Answer key (internal): A>B>C>D>E | count=5

## batch_20260222_s1_01::Q5
Sub-subsection refs: 1.1.1
Topic title: Identify the structure and format for datasets
Type: SingleSelect

Which dataset-design choice most directly reduces training failures caused by unexpected type drift?
Select one answer.

Answer key (internal): A | count=1

## batch_20260223_01::Q9
Sub-subsection refs: 2.2.4
Topic title: Retrieve features from a feature store to train a model
Type: DragDropMatching

Match each feature-store concept with its description.
Match each concept with its description.

Answer key (internal): A-1;B-2;C-3 | count=3

## batch_20260223_04::Q4
Sub-subsection refs: 3.3.1
Topic title: Define the signature in the MLmodel file
Type: DragDropMatching

Match each issue with the relevant signature outcome.
Match each concept with its description.

Answer key (internal): A-1;B-2;C-3 | count=3

## batch_20260223_06::Q16
Sub-subsection refs: 3.3.1
Topic title: Define the signature in the MLmodel file
Type: DragDropMatching

Match each inference concern to the signature benefit.
Match each concept with its description.

Answer key (internal): A-1;B-2;C-3 | count=3

## batch_20260223_06::Q19
Sub-subsection refs: 4.1.2
Topic title: Compare language models using benchmarks
Type: DragDropMatching

Match each model-selection criterion with its strongest use.
Match each concept with its description.

Answer key (internal): A-1;B-2;C-3 | count=3

## batch_20260223_03::Q15
Sub-subsection refs: 4.3.1
Topic title: Prepare data for RAG, including cleaning, chunking, and embedding
Type: DragDropMatching

Match each RAG preparation step to its primary purpose.
Match each concept with its description.

Answer key (internal): A-1;B-2;C-3 | count=3

## batch_20260222_s1_01::Q19
Sub-subsection refs: 1.2.4
Topic title: Set up Git integration for source control
Type: SingleSelect

A release manager wants to identify exactly which code version produced a registered model. Which metadata field is most useful?
Select one answer.

Answer key (internal): B | count=1

## batch_20260223_s2_01::Q16
Sub-subsection refs: 2.2.4
Topic title: Retrieve features from a feature store to train a model
Type: SingleSelect

A training dataset shows suspiciously high validation scores due to data leakage. Which feature-store practice helps prevent this?
Select one answer.

Answer key (internal): C | count=1

## batch_20260223_06::Q13
Sub-subsection refs: 3.1.3|3.1.6
Topic title: Configure an environment for a job run | Run a script as a job
Type: MultiSelect

Which actions improve run reproducibility?
Select all that apply.

Answer key (internal): A;B;C | count=3

## batch_20260223_06::Q7
Sub-subsection refs: 1.2.1
Topic title: Create and manage a workspace
Type: DragDropMatching

Match each workspace element with its role.
Match each concept with its description.

Answer key (internal): A-1;B-2;C-3 | count=3

## batch_20260223_02::Q9
Sub-subsection refs: 2.2.4
Topic title: Retrieve features from a feature store to train a model
Type: DragDropMatching

Match each concept with the correct description.
Match each concept with its description.

Answer key (internal): A-1;B-2;C-3 | count=3

## batch_20260223_s2_01::Q9
Sub-subsection refs: 2.2.4
Topic title: Retrieve features from a feature store to train a model
Type: DragDropMatching

Match each feature-store concept with its purpose.
Match each concept with its description.

Answer key (internal): A-1;B-2;C-3 | count=3

## batch_20260223_s2_01::Q17
Sub-subsection refs: 2.2.5
Topic title: Track model training by using MLflow
Type: MultiSelect

Which items should be captured for strong experiment traceability?
Select all that apply.

Answer key (internal): A;B;C | count=3

## batch_20260223_01::Q12
Sub-subsection refs: 3.1.3
Topic title: Configure an environment for a job run
Type: MultiSelect

What is the best way to improve reproducibility of Azure ML jobs?
Select all that apply.

Answer key (internal): B;C;D | count=3

## batch_20260223_05::Q19
Sub-subsection refs: 4.1.2
Topic title: Compare language models using benchmarks
Type: DragDropMatching

Match each criterion to its strongest purpose.
Match each concept with its description.

Answer key (internal): A-1;B-2;C-3 | count=3

## batch_20260223_02::Q18
Sub-subsection refs: 4.3.1
Topic title: Prepare data for RAG, including cleaning, chunking, and embedding
Type: MultiSelect

Which tasks are required before building retrieval evaluation sets?
Select all that apply.

Answer key (internal): A;C;D | count=3

## batch_20260223_05::Q17
Sub-subsection refs: 4.3.1
Topic title: Prepare data for RAG, including cleaning, chunking, and embedding
Type: MultiSelect

Which steps are required before retrieval quality evaluation?
Select all that apply.

Answer key (internal): A;C;D | count=3

## batch_20260222_02::Q13
Sub-subsection refs: 3.3.1
Topic title: Define the signature in the MLmodel file
Type: SingleSelect

A logged model fails online inference when callers send unexpected columns. Which logging addition reduces this risk?
Select one answer.

Answer key (internal): B | count=1

## batch_20260222_02::Q18
Sub-subsection refs: 4.3.1
Topic title: Prepare data for RAG, including cleaning, chunking, and embedding
Type: MultiSelect

Which actions are part of robust RAG data preparation?
Select all that apply.

Answer key (internal): A;B;C;D | count=4

## batch_20260222_03::Q16
Sub-subsection refs: 4.1.2
Topic title: Compare language models using benchmarks
Type: SingleSelect

You must shortlist models for multilingual customer support. Which evidence should be prioritized first?
Select one answer.

Answer key (internal): B | count=1

## batch_20260223_04::Q19
Sub-subsection refs: 4.3.3
Topic title: Configure an Azure AI Search-based index store
Type: DragDropMatching

Match each index-design decision with its purpose.
Match each concept with its description.

Answer key (internal): A-1;B-2;C-3 | count=3

## batch_20260223_s2_01::Q12
Sub-subsection refs: 2.3.2
Topic title: Define the search space
Type: SingleSelect

Which search-space definition is best for learning rate tuning?
Select one answer.

Answer key (internal): A | count=1

## batch_20260223_03::Q2
Sub-subsection refs: 3.1.3
Topic title: Configure an environment for a job run
Type: MultiSelect

Your team trains a fraud model nightly on a compute cluster and also reruns older experiments during incident reviews. The current setup references a floating base image tag, installs one dependency interactively before each run, and keeps environment YAML only on one engineer's laptop. Auditors require that two reruns six weeks apart produce dependency-identical environments and that environment changes are reviewable.

Which practices should you implement to satisfy both reproducibility and governance requirements?
Select all that apply.

Answer key (internal): A;B;D | count=3

## batch_20260303_08::Q8
Sub-subsection refs: 4.2.2|4.2.5
Topic title: Define and track prompt variants | Use tracing to evaluate your flow
Type: SingleSelect

Two prompt variants are tested for a customer support flow. In trial A, model deployment, temperature, and prompt text all changed together. In trial B, only prompt text changed while traces were collected on the same evaluation set.

Which conclusion is valid?
Select one answer.

Answer key (internal): B | count=1

## batch_20260223_s2_01::Q15
Sub-subsection refs: 2.3.4
Topic title: Define early termination options
Type: MultiSelect

A sweep run has `max_total_trials=40`, `max_concurrent_trials=4`, and a fixed budget. After 10 trials, some configurations are clearly underperforming on the primary metric, while a few promising runs still need more iterations. You need to reduce wasted spend without biasing selection toward only short-running trials.

Which outcomes are expected when early termination is configured correctly?
Select two answers.

Answer key (internal): C;D | count=2

## batch_20260223_01::Q10
Sub-subsection refs: 2.3.2
Topic title: Define the search space
Type: SingleSelect

You are tuning a gradient-boosted model under a strict compute budget. Validation AUC has high variance across data slices, and prior runs show that learning-rate sensitivity strongly affects generalization. A teammate proposes this sweep config for learning rate:

`{choice: [0.001]}`

What is the main issue with this design?
Select one answer.

Answer key (internal): A | count=1

## batch_20260223_02::Q10
Sub-subsection refs: 2.3.3
Topic title: Define the primary metric
Type: SingleSelect

You are selecting the primary metric for an AutoML fraud classifier where positives are 0.8% of transactions. Compliance requires minimizing missed fraud cases, and operations can tolerate a moderate increase in manual reviews. If you optimize only for `accuracy`, what is the main risk?
Select one answer.

Answer key (internal): A | count=1

## batch_20260222_02::Q2
Sub-subsection refs: 1.1.2
Topic title: Determine the compute specifications for machine learning workloads
Type: SingleSelect

A team runs unpredictable burst training jobs and wants cost control without manual cluster resize operations. They also need separate interactive compute for notebook debugging. Which setup best fits?
Select one answer.

Answer key (internal): B | count=1

## batch_20260222_03::Q2
Sub-subsection refs: 1.1.2
Topic title: Determine the compute specifications for machine learning workloads
Type: SingleSelect

A team needs low-latency notebook startup for exploration and separate elastic compute for heavy nightly training. Which setup best satisfies both goals?
Select one answer.

Answer key (internal): D | count=1

## batch_20260222_s1_01::Q6
Sub-subsection refs: 1.1.2
Topic title: Determine the compute specifications for machine learning workloads
Type: SingleSelect

Your jobs run once per night, require GPU acceleration, and should minimize idle cost. Analysts also need daytime notebook sessions. Which setup is best?
Select one answer.

Answer key (internal): B | count=1

## batch_20260223_01::Q20
Sub-subsection refs: 4.4.3
Topic title: Run a fine-tuning job
Type: MultiSelect

Which actions are most appropriate when validation loss increases while training loss keeps decreasing?
Select all that apply.

Answer key (internal): A;C;D | count=3

## batch_20260223_02::Q2
Sub-subsection refs: 1.1.2
Topic title: Determine the compute specifications for machine learning workloads
Type: SingleSelect

You need cheap ad-hoc experimentation and separately scheduled, parallel model training jobs. Which setup is most appropriate?
Select one answer.

Answer key (internal): A | count=1

## batch_20260223_01::Q2
Sub-subsection refs: 1.1.2
Topic title: Determine the compute specifications for machine learning workloads
Type: SingleSelect

Data scientists need interactive notebooks during work hours and autoscaling GPU training at night. Which design is best?
Select one answer.

Answer key (internal): D | count=1

## batch_20260222_02::Q9
Sub-subsection refs: 2.2.4
Topic title: Retrieve features from a feature store to train a model
Type: DragDropMatching

Match each feature-store concept with its function.
Match each concept with its description.

Answer key (internal): A-1;B-2;C-3 | count=3

## batch_20260222_03::Q9
Sub-subsection refs: 2.2.4
Topic title: Retrieve features from a feature store to train a model
Type: DragDropMatching

Match each feature-store concept with its description.
Match each concept with its description.

Answer key (internal): A-1;B-2;C-3 | count=3

## batch_20260223_01::Q15
Sub-subsection refs: 3.1.5
Topic title: Define parameters for a job
Type: HotspotCodeCompletion

```yaml
command: >-
  python train.py --epochs ___1___ --lr ___2___
inputs:
  epochs: 10
  learning_rate: 0.001
```
Select the correct option for each placeholder.

Answer key (internal): ___1___=A;___2___=B | count=2

## batch_20260223_02::Q12
Sub-subsection refs: 3.1.3|3.1.6
Topic title: Configure an environment for a job run | Run a script as a job
Type: MultiSelect

Which practices improve reproducibility for scheduled training jobs?
Select two answers.

Answer key (internal): A;B | count=2

## batch_20260223_03::Q18
Sub-subsection refs: 4.4.3
Topic title: Run a fine-tuning job
Type: MultiSelect

Validation loss rises while training loss falls after epoch 4. Which actions are appropriate?
Select all that apply.

Answer key (internal): A;C;D | count=3

## batch_20260223_03::Q3
Sub-subsection refs: 3.1.5
Topic title: Define parameters for a job
Type: HotspotCodeCompletion

```yaml
command: >-
  python train.py --epochs ___1___ --lr ___2___
inputs:
  epochs: 12
  learning_rate: 0.0005
```
Select the correct option for each placeholder.

Answer key (internal): ___1___=A;___2___=B | count=2

## batch_20260223_04::Q11
Sub-subsection refs: 4.3.1
Topic title: Prepare data for RAG, including cleaning, chunking, and embedding
Type: MultiSelect

Which steps are required before retrieval-quality evaluation?
Select all that apply.

Answer key (internal): B;C;D | count=3

## batch_20260223_04::Q12
Sub-subsection refs: 4.3.3
Topic title: Configure an Azure AI Search-based index store
Type: HotspotCodeCompletion

```json
{"name":"product","type":"Edm.String","___1___":true}
```
Select the correct option for each placeholder.

Answer key (internal): ___1___=A | count=1

## batch_20260223_05::Q8
Sub-subsection refs: 2.2.4
Topic title: Retrieve features from a feature store to train a model
Type: DragDropMatching

Match each feature-store concept with its role.
Match each concept with its description.

Answer key (internal): A-1;B-2;C-3 | count=3

## batch_20260223_06::Q10
Sub-subsection refs: 2.2.4
Topic title: Retrieve features from a feature store to train a model
Type: DragDropMatching

Match each feature-store concept with its purpose.
Match each concept with its description.

Answer key (internal): A-1;B-2;C-3 | count=3

## batch_20260223_06::Q14
Sub-subsection refs: 3.1.5
Topic title: Define parameters for a job
Type: HotspotCodeCompletion

```yaml
command: >-
  python train.py --epochs ___1___ --lr ___2___
inputs:
  epochs: 16
  learning_rate: 0.001
```
Select the correct option for each placeholder.

Answer key (internal): ___1___=A;___2___=B | count=2
