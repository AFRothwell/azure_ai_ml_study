# Azure AI/ML Revision Guide

## How to Use This Guide
- Study in syllabus order and do not skip “low-frequency” topics.
- For each sub-subsection: lock the definition first, then tools, then traps.
- Use the Fast Recall bullets for quick revision before practice questions.

## Section Index
- 1.1.1 Identify the structure and format for datasets
- 1.1.2 Determine the compute specifications for machine learning workloads
- 1.1.3 Select the development approach to train a model
- 1.2.1 Create and manage a workspace
- 1.2.2 Create and manage datastores
- 1.2.3 Create and manage compute targets
- 1.2.4 Set up Git integration for source control
- 2.1.1 Use automated machine learning for tabular data
- 2.1.2 Use automated machine learning for computer vision
- 2.1.3 Use automated machine learning for natural language processing
- 2.1.4 Select and understand training options, including preprocessing and algorithms
- 2.1.5 Evaluate an automated machine learning run, including responsible AI guidelines
- 2.2.1 Use the terminal to configure a compute instance
- 2.2.2 Access and wrangle data in notebooks
- 2.2.3 Wrangle data interactively with attached Synapse Spark pools and serverless Spark compute
- 2.2.4 Retrieve features from a feature store to train a model
- 2.2.5 Track model training by using MLflow
- 2.2.6 Evaluate a model, including responsible AI guidelines
- 2.3.1 Select a sampling method
- 2.3.2 Define the search space
- 2.3.3 Define the primary metric
- 2.3.4 Define early termination options
- 3.1.1 Consume data in a job
- 3.1.2 Configure compute for a job run
- 3.1.3 Configure an environment for a job run
- 3.1.4 Track model training with MLflow in a job run
- 3.1.5 Define parameters for a job
- 3.1.6 Run a script as a job
- 3.1.7 Use logs to troubleshoot job run errors
- 3.2.1 Create custom components
- 3.2.2 Create a pipeline
- 3.2.3 Pass data between steps in a pipeline
- 3.2.4 Run and schedule a pipeline
- 3.2.5 Monitor and troubleshoot pipeline runs
- 3.3.1 Define the signature in the MLmodel file
- 3.3.2 Package a feature retrieval specification with the model artifact
- 3.3.3 Register an MLflow model
- 3.3.4 Assess a model by using responsible AI principles
- 4.1.1 Select and deploy a language model from the model catalog
- 4.1.2 Compare language models using benchmarks
- 4.1.3 Test a deployed language model in the playground
- 4.1.4 Select an optimization approach
- 4.2.1 Test prompts with manual evaluation
- 4.2.2 Define and track prompt variants
- 4.2.3 Create prompt templates
- 4.2.4 Define chaining logic with the prompt flow SDK
- 4.2.5 Use tracing to evaluate your flow
- 4.3.1 Prepare data for RAG, including cleaning, chunking, and embedding
- 4.3.2 Configure a vector store
- 4.3.3 Configure an Azure AI Search-based index store
- 4.3.4 Evaluate your RAG solution
- 4.4.1 Prepare data for fine-tuning
- 4.4.2 Select an appropriate base model
- 4.4.3 Run a fine-tuning job
- 4.4.4 Evaluate your fine-tuned model

## 1.1.1 Identify the structure and format for datasets
### Core Definition
- Structured data: fixed rows/columns with stable types.
- Semi-structured data: tagged/keyed data without rigid tables.
- Unstructured data: free text/image/audio requiring extra preparation.

### Plain-English Breakdown
- First decide what shape your data really has.
- Then choose storage/format and preprocessing that matches that shape.

### Tools and When to Use Them
- Azure ML Data Assets + MLTable: use for reproducible tabular ingestion.
- Azure Data Factory/Synapse: use for ETL before model training.

### Required Concepts and Terms
- Dataset split: train/validation/test separation.
- Data preprocessing: cleaning/encoding/scaling before training.

### Code/Config Hotspots
- `az ml data create -f data.yml` registers versioned input data.

### Common Traps and Fixes
- Trap: treating semi-structured JSON as ready tabular data.
- Fix: normalize schema first, then register as a governed data asset.

### Fast Recall
- Shape first, model second.
- No clean schema, no reliable training.
- Versioned data beats ad-hoc paths.

## 1.1.2 Determine the compute specifications for machine learning workloads
### Core Definition
- Compute spec is CPU/GPU, memory, disk I/O, and scaling behavior.
- Compute instance is for interactive development; cluster is for jobs.

### Plain-English Breakdown
- Match hardware to workload, not preference.
- Under-size causes failures; over-size wastes budget.

### Tools and When to Use Them
- Azure ML Compute Clusters: use for scalable training jobs.
- VM SKU + Quota tools: use before selecting GPU-heavy configurations.

### Required Concepts and Terms
- VM SKU: Azure hardware family/size choice.
- Spot node: cheaper, interruptible compute.

### Code/Config Hotspots
- `az ml compute create -f cluster.yml` defines autoscale cluster behavior.

### Common Traps and Fixes
- Trap: selecting GPU by default for all workloads.
- Fix: profile workload and only use GPU when model/data actually needs it.

### Fast Recall
- Right-size compute.
- Cluster for jobs, instance for notebooks.
- Quota is a hard constraint.

## 1.1.3 Select the development approach to train a model
### Core Definition
- Code-first means scripts/SDK/CLI driven training.
- Low-code means Designer/AutoML with less custom code.

### Plain-English Breakdown
- Choose based on team skill, flexibility needed, and production intent.
- More control usually means more engineering overhead.

### Tools and When to Use Them
- AutoML: use for rapid baselines.
- Designer: use for visual workflows.
- SDK/CLI: use for repeatable MLOps workflows.

### Required Concepts and Terms
- Reproducibility: same inputs/config produce comparable results.
- Traceability: ability to connect model outputs to code/data versions.

### Code/Config Hotspots
- `command(code="./src", command="python train.py ...")` in SDK v2.

### Common Traps and Fixes
- Trap: using low-code for highly custom logic.
- Fix: shift to code-first once complexity or governance requirements rise.

### Fast Recall
- Baseline quickly, productize carefully.
- Flexibility favors code-first.
- Keep migration path from prototype to production.

## 1.2.1 Create and manage a workspace
### Core Definition
- Workspace is the central Azure ML boundary for assets, runs, and governance.
- It links dependent resources (storage, key vault, registry/logging components).

### Plain-English Breakdown
- Think of workspace as your ML operating perimeter.
- Wrong setup here creates friction everywhere else.

### Tools and When to Use Them
- Azure Portal/CLI: use to create and configure workspace.
- RBAC in IAM: use to enforce least-privilege access.

### Required Concepts and Terms
- RBAC: role-based permission model.
- Private endpoint/VNet: network isolation controls.

### Code/Config Hotspots
- `az ml workspace create --name <ws> --resource-group <rg>`.

### Common Traps and Fixes
- Trap: broad contributor access for all users.
- Fix: assign minimal role needed per persona.

### Fast Recall
- Workspace first.
- Security early.
- Governance is easier to add now than later.

## 1.2.2 Create and manage datastores
### Core Definition
- Datastore is a connection definition to storage, not storage itself.
- It standardizes authentication/access for jobs and notebooks.

### Plain-English Breakdown
- Use datastores to stop hardcoding secrets and paths.
- Treat them as managed connectors.

### Tools and When to Use Them
- Datastore UI/CLI: use to create and test connectivity.
- Key Vault integration: use for credential-backed access.

### Required Concepts and Terms
- Identity-based auth: managed identity/AAD access model.
- Credential-based auth: key/SAS/service principal model.

### Code/Config Hotspots
- `az ml datastore create -f datastore.yml`.

### Common Traps and Fixes
- Trap: embedding storage keys directly in scripts.
- Fix: store credentials through datastore + key vault path.

### Fast Recall
- Datastore = pointer + auth.
- Prefer identity-based access.
- Test connection before job submission.

## 1.2.3 Create and manage compute targets
### Core Definition
- Compute targets are execution backends for notebooks/jobs/endpoints.
- Different targets suit different runtime patterns.

### Plain-English Breakdown
- Pick compute by execution mode: interactive vs scheduled vs scalable.
- Lifecycle management is part of cost control.

### Tools and When to Use Them
- Compute Instances: use for development.
- Compute Clusters: use for queued training jobs.
- Attached compute: use when external Spark/Databricks is required.

### Required Concepts and Terms
- Autoscale: dynamic node scaling on demand.
- Idle shutdown: cost-saving stop behavior.

### Code/Config Hotspots
- Cluster settings: `min_instances`, `max_instances`, `idle_time_before_scale_down`.

### Common Traps and Fixes
- Trap: keeping min nodes > 0 without need.
- Fix: set min to 0 for bursty workloads.

### Fast Recall
- Target follows workload.
- Autoscale reduces waste.
- Monitor before resizing.

## 1.2.4 Set up Git integration for source control
### Core Definition
- Git integration provides code versioning and collaboration workflow.
- Run metadata should link to commit SHA for traceability.

### Plain-English Breakdown
- If you can’t map model to commit, reproducibility is weak.
- Git is your audit trail for training code evolution.

### Tools and When to Use Them
- GitHub/Azure DevOps Repos: use for branch/PR workflows.
- VS Code + compute instance terminal: use for day-to-day commits and sync.

### Required Concepts and Terms
- Commit SHA: exact code snapshot identifier.
- Branch policy: merge controls for quality gates.

### Code/Config Hotspots
- Log commit hash in run tags: `git rev-parse HEAD`.

### Common Traps and Fixes
- Trap: training from uncommitted local changes.
- Fix: require clean commit/PR flow before production runs.

### Fast Recall
- No SHA, no trust.
- PRs are quality gates.
- Traceability is an exam favorite.

## 2.1.1 Use automated machine learning for tabular data
### Core Definition
- AutoML for tabular automates model + hyperparameter exploration.
- It supports classification, regression, and forecasting tasks.

### Plain-English Breakdown
- You define target, metric, compute, and constraints.
- Service searches candidate pipelines and ranks results.

### Tools and When to Use Them
- AutoML UI/SDK: use for fast strong baselines.
- Compute cluster: use for scalable AutoML execution.

### Required Concepts and Terms
- Primary metric: ranking objective for best run selection.
- Featurization: automatic preprocessing/transform step.

### Code/Config Hotspots
- Ensure target column and time column (for forecasting) are correct.

### Common Traps and Fixes
- Trap: optimizing an irrelevant metric.
- Fix: align metric with real business objective.

### Fast Recall
- Right task type first.
- Metric drives winner.
- Forecasting needs time semantics.

## 2.1.2 Use automated machine learning for computer vision
### Core Definition
- Vision AutoML trains image models with managed search/transfer learning.
- Common tasks: classification, detection, segmentation.

### Plain-English Breakdown
- You provide labeled image data and task type.
- AutoML evaluates architecture and training settings automatically.

### Tools and When to Use Them
- AutoML Vision in Studio: use for low-code vision model building.
- GPU compute clusters: use for practical training times.

### Required Concepts and Terms
- Transfer learning: fine-tuning pretrained backbones.
- mAP/accuracy: common task-specific metrics.

### Code/Config Hotspots
- Verify annotation/data format before launch.

### Common Traps and Fixes
- Trap: using CPU-only compute for heavy vision jobs.
- Fix: provision suitable GPU SKUs and quota.

### Fast Recall
- Vision needs labels + GPU.
- Task type controls metric.
- Data format errors break runs early.

## 2.1.3 Use automated machine learning for natural language processing
### Core Definition
- NLP AutoML automates training for text tasks like classification/NER.
- It handles model selection and text preprocessing pipelines.

### Plain-English Breakdown
- Use labeled text data and correct task mapping.
- Service compares candidate NLP approaches under one objective.

### Tools and When to Use Them
- AutoML NLP in Studio/SDK: use for managed text experiments.
- GPU clusters: use when transformer models are involved.

### Required Concepts and Terms
- Tokenization: splitting text into model-consumable units.
- F1/accuracy: common NLP evaluation metrics.

### Code/Config Hotspots
- Validate text and label columns before job submission.

### Common Traps and Fixes
- Trap: noisy labels treated as model weakness.
- Fix: audit label quality before tuning model settings.

### Fast Recall
- Clean labels matter.
- Pick the right NLP task.
- GPU often improves throughput.

## 2.1.4 Select and understand training options, including preprocessing and algorithms
### Core Definition
- AutoML options govern featurization, algorithm set, and validation behavior.
- These settings shape both performance and interpretability.

### Plain-English Breakdown
- You are controlling the search boundaries and quality checks.
- Better constraints produce better, cheaper exploration.

### Tools and When to Use Them
- AutoML config panel/YAML: use to allow/block algorithms.
- Validation settings: use to enforce robust evaluation design.

### Required Concepts and Terms
- Algorithm constraints: include/exclude model families.
- Ensembling: combining top candidates for stronger performance.

### Code/Config Hotspots
- Explicitly set validation and algorithm constraints in run config.

### Common Traps and Fixes
- Trap: defaulting everything without understanding consequences.
- Fix: set options intentionally per use case and explain trade-offs.

### Fast Recall
- Defaults are not always optimal.
- Validation strategy is non-negotiable.
- Constrain search with purpose.

## 2.1.5 Evaluate an automated machine learning run, including responsible AI guidelines
### Core Definition
- Evaluation means ranking quality, error behavior, and RAI suitability.
- Best leaderboard score is necessary but not sufficient.

### Plain-English Breakdown
- Check if model is good, fair, and understandable.
- Confirm it generalizes beyond AutoML’s internal split.

### Tools and When to Use Them
- AutoML run details: use for model/metric comparison.
- Responsible AI dashboard: use for fairness and explanation checks.

### Required Concepts and Terms
- Fairness: performance consistency across groups.
- Explainability: why model made outputs.

### Code/Config Hotspots
- Export confusion matrix, residual plots, and feature importance artifacts.

### Common Traps and Fixes
- Trap: deploying solely by top metric rank.
- Fix: include fairness/explainability and external validation checks.

### Fast Recall
- Leaderboard is step one.
- Validate on held-out data.
- RAI checks before promotion.

## 2.2.1 Use the terminal to configure a compute instance
### Core Definition
- Terminal access enables package, environment, and system configuration.
- It complements notebook UI for repeatable setup tasks.

### Plain-English Breakdown
- Treat compute instance like a managed dev VM.
- Configure dependencies once, then reuse reliably.

### Tools and When to Use Them
- `pip`/`conda`: use for Python dependency management.
- Git CLI: use for source sync and branch workflows.

### Required Concepts and Terms
- Environment isolation: separating project dependencies.
- Kernel selection: binding notebooks to correct runtime.

### Code/Config Hotspots
- `pip install -r requirements.txt` and environment activation commands.

### Common Traps and Fixes
- Trap: mixing dependencies in base environment.
- Fix: use dedicated virtual/conda environment per project.

### Fast Recall
- Terminal = control plane for setup.
- Isolate environments.
- Script setup where possible.

## 2.2.2 Access and wrangle data in notebooks
### Core Definition
- Notebook wrangling is interactive transformation + exploration.
- It converts raw inputs into model-ready datasets.

### Plain-English Breakdown
- Load data, inspect quality, clean/transform, validate assumptions.
- Keep steps reproducible for later pipeline conversion.

### Tools and When to Use Them
- pandas: use for in-memory tabular wrangling.
- Data assets/datastores: use for governed data access.

### Required Concepts and Terms
- Missing-value handling: strategy for null management.
- Data profiling: quick distribution and quality checks.

### Code/Config Hotspots
- `df.isna().sum()` and schema checks before model fitting.

### Common Traps and Fixes
- Trap: silent type coercion causing feature bugs.
- Fix: enforce explicit dtypes and validation asserts.

### Fast Recall
- Explore before training.
- Validate schema every time.
- Reproducibility beats ad-hoc notebook edits.

## 2.2.3 Wrangle data interactively with attached Synapse Spark pools and serverless Spark compute
### Core Definition
- Spark compute enables distributed wrangling for large datasets.
- Attached Synapse pools integrate big data prep with Azure ML workflows.

### Plain-English Breakdown
- Use Spark when data outgrows single-node memory/performance.
- Keep transformations scalable and partition-aware.

### Tools and When to Use Them
- Synapse Spark pools: use for heavy distributed transformations.
- Serverless Spark: use for sporadic workloads with less cluster management.

### Required Concepts and Terms
- Partitioning: distribution layout affecting performance.
- Lazy evaluation: Spark executes when action is triggered.

### Code/Config Hotspots
- `spark.read.parquet(...)` + `repartition(...)` in transformation steps.

### Common Traps and Fixes
- Trap: collecting large datasets back to pandas early.
- Fix: keep transforms distributed; collect only small summaries.

### Fast Recall
- Big data, big compute.
- Partition strategy matters.
- Avoid unnecessary `collect()`.

## 2.2.4 Retrieve features from a feature store to train a model
### Core Definition
- Feature store centralizes reusable feature definitions and retrieval.
- Offline retrieval should use point-in-time correctness.

### Plain-English Breakdown
- Reuse engineered features instead of rebuilding each project.
- Retrieve features exactly as-of event timestamp to avoid leakage.

### Tools and When to Use Them
- Managed Feature Store: use for governed feature reuse.
- Feature retrieval spec: use for reproducible joins and lineage.

### Required Concepts and Terms
- Point-in-time join: no future data in historical training rows.
- Feature lineage: trace model back to feature definitions/versions.

### Code/Config Hotspots
- Persist feature retrieval configuration with model outputs.

### Common Traps and Fixes
- Trap: joining latest features to historical observations.
- Fix: enforce event-time lookup semantics during retrieval.

### Fast Recall
- Reuse features, don’t re-invent.
- Time-aware joins only.
- Package retrieval spec with model.

## 2.2.5 Track model training by using MLflow
### Core Definition
- MLflow tracks params, metrics, artifacts, and model outputs per run.
- Azure ML integrates MLflow as core experiment tracking.

### Plain-English Breakdown
- Logging creates evidence for comparison and reproducibility.
- Untracked training is hard to trust and hard to debug.

### Tools and When to Use Them
- MLflow logging APIs: use in scripts/notebooks.
- Azure ML run UI: use to inspect run history and artifacts.

### Required Concepts and Terms
- Run: single execution record.
- Artifact: file output linked to run.

### Code/Config Hotspots
- `mlflow.log_param(...)`, `mlflow.log_metric(...)`, `mlflow.log_artifact(...)`.

### Common Traps and Fixes
- Trap: inconsistent metric names across runs.
- Fix: standardize metric keys and logging cadence.

### Fast Recall
- Log early, log consistently.
- Metrics + artifacts together.
- Standard names matter.

## 2.2.6 Evaluate a model, including responsible AI guidelines
### Core Definition
- Evaluation includes performance, robustness, fairness, and explainability.
- Responsible AI checks are part of model quality, not an add-on.

### Plain-English Breakdown
- Ask: is it accurate, stable, fair, and understandable?
- Validate with both aggregate and sliced performance views.

### Tools and When to Use Them
- Evaluation notebooks/metrics packages: use for core scoring.
- RAI dashboard/Fairlearn: use for fairness and explanation analysis.

### Required Concepts and Terms
- Cohort analysis: subgroup-based performance examination.
- Counterfactual insight: behavior under minimal input changes.

### Code/Config Hotspots
- Save evaluation reports and attach to run/model metadata.

### Common Traps and Fixes
- Trap: reporting one metric on one split only.
- Fix: use multiple metrics + subgroup checks + held-out data.

### Fast Recall
- Accuracy is necessary, not sufficient.
- Slice metrics by group.
- Document limitations explicitly.

## 2.3.1 Select a sampling method
### Core Definition
- Sampling method determines how tuning trials are proposed.
- Common methods: grid, random, Bayesian.

### Plain-English Breakdown
- You’re choosing exploration strategy under budget constraints.
- Better strategy improves quality per compute-hour.

### Tools and When to Use Them
- Sweep job config: use to set sampling algorithm.
- Bayesian: use when trials are expensive and space is continuous.

### Required Concepts and Terms
- Exploration vs exploitation: broad search vs focused refinement.
- Trial budget: maximum runs/time allowed.

### Code/Config Hotspots
- `sampling_algorithm: random|grid|bayesian` in sweep config.

### Common Traps and Fixes
- Trap: grid over huge high-dimensional spaces.
- Fix: switch to random/Bayesian and tighten ranges.

### Fast Recall
- Grid is exhaustive, expensive.
- Random is strong baseline.
- Bayesian is budget-efficient on costly trials.

## 2.3.2 Define the search space
### Core Definition
- Search space is the allowed domain for tunable parameters.
- It constrains what the optimizer can discover.

### Plain-English Breakdown
- Good ranges make tuning efficient and meaningful.
- Bad ranges waste runs or miss strong solutions.

### Tools and When to Use Them
- Sweep distributions: use `choice`, `uniform`, `loguniform` by parameter type.
- YAML/SDK search definitions: use for reproducible tuning jobs.

### Required Concepts and Terms
- Distribution type: shape of sampled values.
- Hyperparameter prior: informed expected value range.

### Code/Config Hotspots
- Example: `learning_rate: loguniform(1e-4, 1e-1)`.

### Common Traps and Fixes
- Trap: extremely broad ranges with limited budget.
- Fix: narrow using domain knowledge and pilot experiments.

### Fast Recall
- Range quality drives result quality.
- Log scale for learning rates.
- Document why each bound exists.

## 2.3.3 Define the primary metric
### Core Definition
- Primary metric is the objective used to rank tuning runs.
- Goal direction must be explicit (maximize/minimize).

### Plain-English Breakdown
- Optimizer follows exactly what you declare.
- Wrong metric or direction gives wrong “best” model.

### Tools and When to Use Them
- Sweep objective config: use to set `primary_metric` and `goal`.
- MLflow logging: use to ensure metric appears with exact name.

### Required Concepts and Terms
- Metric alignment: objective must match business intent.
- Goal direction: maximize for score metrics, minimize for error metrics.

### Code/Config Hotspots
- `objective: {primary_metric: f1_score, goal: Maximize}`.

### Common Traps and Fixes
- Trap: config expects `f1_score`, script logs `f1` only.
- Fix: align metric names exactly across code and sweep definition.

### Fast Recall
- Name match must be exact.
- Goal direction matters.
- One primary metric drives ranking.

## 2.3.4 Define early termination options
### Core Definition
- Early termination stops weak trials before full completion.
- Policies include bandit, median stopping, truncation.

### Plain-English Breakdown
- Save cost by cutting low-performing runs early.
- Use carefully to avoid killing late-improving trials.

### Tools and When to Use Them
- Sweep early termination policy: use with long-running trials.
- Delay/evaluation interval settings: use to avoid premature stopping.

### Required Concepts and Terms
- Slack factor: tolerance from best run in bandit policy.
- Evaluation interval: checkpoint frequency for stopping decisions.

### Code/Config Hotspots
- Configure `early_termination` with type and thresholds in YAML.

### Common Traps and Fixes
- Trap: aggressive policy with noisy metrics.
- Fix: increase delay and moderate stopping thresholds.

### Fast Recall
- Early stop saves budget.
- Tune policy aggressiveness.
- Needs regular metric logging.

## 3.1.1 Consume data in a job
### Core Definition
- Job inputs are mounted/downloaded data references available at runtime.
- Scripts should consume these paths through explicit arguments.

### Plain-English Breakdown
- Define data in job config, then pass path to script.
- Avoid hardcoded local paths.

### Tools and When to Use Them
- Command job inputs (`uri_file`, `uri_folder`, `mltable`): use for governed data access.
- Data assets: use for reproducible dataset versions.

### Required Concepts and Terms
- Input binding: mapping job input to script argument.
- Reproducibility: stable data references across reruns.

### Code/Config Hotspots
- `python train.py --training_data ${{inputs.training_data}}`.

### Common Traps and Fixes
- Trap: script expects local path not provided by job input.
- Fix: parse and validate input argument at startup.

### Fast Recall
- Inputs are declared, not assumed.
- Pass paths explicitly.
- Versioned data prevents drift.

## 3.1.2 Configure compute for a job run
### Core Definition
- Job compute defines hardware and scaling for execution.
- It must align with model complexity and SLA/cost targets.

### Plain-English Breakdown
- Pick the smallest compute that reliably meets runtime goals.
- Scale out only when code supports parallel/distributed execution.

### Tools and When to Use Them
- Compute clusters: use for queued, scalable jobs.
- Distribution settings: use for MPI/PyTorch multi-node training.

### Required Concepts and Terms
- Instance count: number of nodes for a job.
- Distributed config: execution strategy across workers.

### Code/Config Hotspots
- Set `compute`, `resources.instance_count`, and `distribution` in job spec.

### Common Traps and Fixes
- Trap: multi-node config without distributed-ready code.
- Fix: validate framework/distributed launcher setup first.

### Fast Recall
- Compute follows workload.
- Parallelism needs code support.
- Quota and SKU availability are practical limits.

## 3.1.3 Configure an environment for a job run
### Core Definition
- Environment is container image + dependency specification.
- It guarantees consistent runtime behavior across runs.

### Plain-English Breakdown
- If dependencies vary, outcomes vary.
- Pin package versions to preserve reproducibility.

### Tools and When to Use Them
- Curated environments: use for fast, stable defaults.
- Custom environment YAML: use when project-specific packages are required.

### Required Concepts and Terms
- Dependency pinning: explicit package versions.
- Image build cache: reuse of previously built environments.

### Code/Config Hotspots
- Reference environment as `azureml:<name>:<version>` in job specs.

### Common Traps and Fixes
- Trap: using floating `latest` package/image versions.
- Fix: pin versions and increment intentionally.

### Fast Recall
- Environment drift breaks reproducibility.
- Prefer curated when possible.
- Version everything.

## 3.1.4 Track model training with MLflow in a job run
### Core Definition
- MLflow tracking inside jobs captures full run lineage.
- It records params, metrics, artifacts, and model outputs.

### Plain-English Breakdown
- Job logs should explain what was run and how it performed.
- This enables objective run-to-run comparison.

### Tools and When to Use Them
- `azureml-mlflow`: use for seamless AML integration.
- Run UI + artifacts panel: use for investigation and review.

### Required Concepts and Terms
- Step metric: metric value logged over training progress.
- Nested run: sub-run within higher-level orchestration.

### Code/Config Hotspots
- Log per-epoch loss and final validation metric with step numbers.

### Common Traps and Fixes
- Trap: logging only final metric with no context.
- Fix: log parameters and periodic metrics throughout training.

### Fast Recall
- Track enough to explain outcomes.
- Keep metric names consistent.
- Artifacts are part of evidence.

## 3.1.5 Define parameters for a job
### Core Definition
- Job parameters are runtime-configurable values passed to scripts/components.
- They enable reuse and controlled experimentation.

### Plain-English Breakdown
- One script can serve many runs if inputs/params are explicit.
- Parameterization is key to automation.

### Tools and When to Use Them
- `argparse` in scripts: use to parse runtime options.
- Job/component YAML inputs: use to bind values cleanly.

### Required Concepts and Terms
- Default value: fallback when parameter is omitted.
- Override: run-specific parameter replacement.

### Code/Config Hotspots
- `inputs: {epochs: 30}` and command substitution into script args.

### Common Traps and Fixes
- Trap: mismatch between parameter names in YAML and script.
- Fix: enforce naming conventions and startup validation checks.

### Fast Recall
- Parameterize everything variable.
- Name consistency prevents runtime failure.
- Defaults should be safe.

## 3.1.6 Run a script as a job
### Core Definition
- A command job packages code and runs it on selected compute.
- Outputs and logs are captured by the platform.

### Plain-English Breakdown
- You submit code + command + env + inputs.
- Azure ML executes remotely and tracks lifecycle.

### Tools and When to Use Them
- `az ml job create -f job.yml`: use for repeatable submissions.
- SDK `command(...)`: use for programmatic orchestration.

### Required Concepts and Terms
- Source snapshot: uploaded code package at submission time.
- Job lifecycle: queued, running, completed/failed.

### Code/Config Hotspots
- Keep `code:` path minimal and deterministic.

### Common Traps and Fixes
- Trap: uploading huge project roots with unrelated files.
- Fix: narrow source directory and use ignore rules.

### Fast Recall
- Command job is execution unit.
- Logs and outputs are first-class artifacts.
- Keep snapshots lean.

## 3.1.7 Use logs to troubleshoot job run errors
### Core Definition
- Job logs are the primary source of failure diagnostics.
- Different log files map to different failure phases.

### Plain-English Breakdown
- First identify where failure happened: setup, data prep, or script logic.
- Then inspect the matching log artifact.

### Tools and When to Use Them
- `az ml job stream`: use for live runtime output.
- Studio Outputs + logs: use for full postmortem inspection.

### Required Concepts and Terms
- Driver log: main script stdout/stderr.
- Environment build log: dependency/image build diagnostics.

### Code/Config Hotspots
- Check `70_driver_log.txt` and environment/dataprep logs first.

### Common Traps and Fixes
- Trap: debugging code before confirming environment build succeeded.
- Fix: verify lifecycle order and failing stage before changes.

### Fast Recall
- Stage first, fix second.
- Driver log is high value.
- Capture enough script logging detail.

## 3.2.1 Create custom components
### Core Definition
- Component is a reusable pipeline step with typed inputs/outputs.
- It encapsulates command, code, environment, and interface.

### Plain-English Breakdown
- Build once, reuse many times across pipelines.
- Components enforce modular boundaries.

### Tools and When to Use Them
- Component YAML/SDK definitions: use for reusable step contracts.
- Component registry in workspace: use for versioned reuse.

### Required Concepts and Terms
- Interface contract: required inputs/outputs and types.
- Component versioning: immutable snapshots of step behavior.

### Code/Config Hotspots
- `az ml component create -f component.yml`.

### Common Traps and Fixes
- Trap: hidden assumptions not declared in component interface.
- Fix: declare all required inputs/outputs explicitly.

### Fast Recall
- Components are building blocks.
- Strong interfaces reduce pipeline fragility.
- Version before reuse.

## 3.2.2 Create a pipeline
### Core Definition
- Pipeline is an orchestrated graph of dependent components/jobs.
- It defines execution order, data flow, and parameter propagation.

### Plain-English Breakdown
- Use pipelines for repeatable end-to-end training workflows.
- Keep each step focused and composable.

### Tools and When to Use Them
- SDK `@dsl.pipeline`: use for code-first pipeline authoring.
- Pipeline YAML jobs: use for declarative CI/CD execution.

### Required Concepts and Terms
- Dependency edge: output-input linkage between steps.
- Pipeline parameter: value injected across one or more steps.

### Code/Config Hotspots
- Connect step outputs directly into downstream step inputs.

### Common Traps and Fixes
- Trap: monolithic single-step “pipeline”.
- Fix: split into preprocessing/training/evaluation components.

### Fast Recall
- Pipeline = orchestration + lineage.
- Wire outputs, don’t hardcode paths.
- Keep steps modular.

## 3.2.3 Pass data between steps in a pipeline
### Core Definition
- Pipeline data passing uses typed outputs and input bindings.
- Platform handles artifact persistence and routing.

### Plain-English Breakdown
- Step A writes to output path; Step B consumes that output reference.
- Correct typing and format consistency are essential.

### Tools and When to Use Them
- `uri_file`, `uri_folder`, `mltable`: use by artifact shape.
- Step output bindings: use instead of manual path strings.

### Required Concepts and Terms
- Output contract: what downstream step can expect.
- Artifact path: persisted location backing step outputs.

### Code/Config Hotspots
- `train_step(..., training_data=prep_step.outputs.cleaned_data)`.

### Common Traps and Fixes
- Trap: manually retyping intermediate output paths.
- Fix: use native output-input bindings only.

### Fast Recall
- Bind, don’t retype.
- Type outputs correctly.
- Keep format stable between steps.

## 3.2.4 Run and schedule a pipeline
### Core Definition
- Pipeline run executes full graph once; schedule triggers repeat execution.
- Scheduling supports recurring retraining/evaluation operations.

### Plain-English Breakdown
- Submit manually for ad-hoc runs.
- Add schedule for reliable periodic automation.

### Tools and When to Use Them
- `az ml job create`: use for one-off pipeline runs.
- Azure ML schedules: use for recurring executions.

### Required Concepts and Terms
- Recurrence trigger: time-based scheduling rule.
- Parameterized rerun: scheduled run with injected values.

### Code/Config Hotspots
- Schedule definition with cron/recurrence plus pipeline reference.

### Common Traps and Fixes
- Trap: scheduling without compute capacity planning.
- Fix: verify cluster scaling and overlap behavior before enabling.

### Fast Recall
- Run once, then automate.
- Schedule requires operational readiness.
- Monitor first scheduled cycles closely.

## 3.2.5 Monitor and troubleshoot pipeline runs
### Core Definition
- Pipeline monitoring tracks status and quality across all steps.
- Troubleshooting requires step-level diagnosis, not only pipeline-level status.

### Plain-English Breakdown
- A pipeline fails when one critical step fails.
- Inspect child step logs and outputs for root cause.

### Tools and When to Use Them
- Pipeline graph in Studio: use for visual status and lineage.
- Child job logs/metrics: use for detailed debugging.

### Required Concepts and Terms
- Child job: step execution unit within a pipeline run.
- Cache reuse: skipped step using prior compatible output.

### Code/Config Hotspots
- Query pipeline and child run states via CLI/SDK for automation.

### Common Traps and Fixes
- Trap: ignoring stale cache effects during debugging.
- Fix: disable/refresh cache when validating code changes.

### Fast Recall
- Diagnose by child step.
- Logs beat guesswork.
- Watch cache behavior.

## 3.3.1 Define the signature in the MLmodel file
### Core Definition
- Model signature defines expected input/output schema for serving.
- It is stored in the MLflow `MLmodel` metadata.

### Plain-English Breakdown
- Signature is the model contract.
- It helps prevent invalid payloads at inference time.

### Tools and When to Use Them
- `mlflow.models.infer_signature`: use to infer schema from sample data.
- MLflow model logging: use to persist signature with model artifact.

### Required Concepts and Terms
- Input schema: columns/types expected by model.
- Output schema: response structure/type from model.

### Code/Config Hotspots
- `mlflow.<flavor>.log_model(..., signature=signature)`.

### Common Traps and Fixes
- Trap: deploying models without explicit schema contract.
- Fix: infer and log signature before registration.

### Fast Recall
- Signature = serving contract.
- Contract reduces payload failures.
- Log it at model creation time.

## 3.3.2 Package a feature retrieval specification with the model artifact
### Core Definition
- Feature retrieval spec defines exactly how training features were fetched.
- Packaging it with model preserves train/serve lineage.

### Plain-English Breakdown
- Model quality depends on feature retrieval correctness.
- Keep retrieval logic with the model, not in someone’s memory.

### Tools and When to Use Them
- Feature Store SDK: use to produce retrieval configuration.
- Model artifact packaging: use to persist spec alongside weights.

### Required Concepts and Terms
- Train/serve consistency: same feature logic in both phases.
- Feature lineage: traceability from model to feature definitions.

### Code/Config Hotspots
- Save retrieval spec file into model output folder before registration.

### Common Traps and Fixes
- Trap: model registered without feature lookup context.
- Fix: include retrieval spec and metadata tags during registration.

### Fast Recall
- Features are part of model contract.
- Package retrieval spec every time.
- Lineage prevents silent drift.

## 3.3.3 Register an MLflow model
### Core Definition
- Registration stores versioned model artifacts and metadata for reuse.
- Model registry is the handoff point between training and deployment.

### Plain-English Breakdown
- A trained model file is not enough; version it in registry.
- Registry enables controlled promotion and rollback.

### Tools and When to Use Them
- `mlflow.register_model`: use when model is logged in MLflow runs.
- `az ml model create`: use for explicit CLI-based registration.

### Required Concepts and Terms
- Model version: immutable release of a named model.
- Promotion: moving selected version toward production use.

### Code/Config Hotspots
- Include run ID, metrics, and data/version tags on registration.

### Common Traps and Fixes
- Trap: deploying unregistered ad-hoc artifacts.
- Fix: register, tag, then deploy by model name/version.

### Fast Recall
- Register before deploy.
- Versioning enables rollback.
- Metadata is operational context.

## 3.3.4 Assess a model by using responsible AI principles
### Core Definition
- Responsible AI assessment checks fairness, explanation, reliability, and safety.
- It is a release gate for trustworthy model deployment.

### Plain-English Breakdown
- Good average score can hide harmful subgroup behavior.
- Evaluate model behavior from multiple risk angles.

### Tools and When to Use Them
- Fairlearn/RAI Dashboard: use for subgroup disparity analysis.
- Explainability tools (SHAP/InterpretML): use for decision transparency.

### Required Concepts and Terms
- Disparity: performance gap across cohorts.
- Error analysis: structured diagnosis of failure regions.

### Code/Config Hotspots
- Persist fairness/explainability outputs as run/model artifacts.

### Common Traps and Fixes
- Trap: treating RAI as optional post-deploy task.
- Fix: make RAI checks mandatory before promotion.

### Fast Recall
- Trustworthiness is measurable.
- Slice metrics by cohort.
- Release only with documented risk posture.

## 4.1.1 Select and deploy a language model from the model catalog
### Core Definition
- Model catalog provides candidate foundation models for deployment.
- Deployment creates callable inference endpoint capacity.

### Plain-English Breakdown
- Choose model by task fit, cost, latency, and governance constraints.
- Then deploy with target throughput and regional considerations.

### Tools and When to Use Them
- Azure AI Foundry model catalog: use for model discovery/comparison.
- Azure OpenAI or AML endpoints: use for serving selected model.

### Required Concepts and Terms
- Deployment SKU/type: serving capacity and behavior configuration.
- Throughput quota: practical limit on request volume.

### Code/Config Hotspots
- Validate endpoint health with a smoke-test prompt after deployment.

### Common Traps and Fixes
- Trap: choosing largest model without latency/cost analysis.
- Fix: benchmark candidates against scenario constraints.

### Fast Recall
- Fit before size.
- Deploy, then smoke test.
- Cost/latency are first-class requirements.

## 4.1.2 Compare language models using benchmarks
### Core Definition
- Benchmarks provide standardized comparative signals across models.
- They inform shortlist decisions, not final production truth.

### Plain-English Breakdown
- Use benchmark data to narrow candidates quickly.
- Confirm with scenario-specific evaluation on your own prompts/data.

### Tools and When to Use Them
- Foundry benchmark views/leaderboards: use for candidate filtering.
- Notebook-based side-by-side tests: use for workload-specific validation.

### Required Concepts and Terms
- External validity: how well benchmark transfer to your use case.
- Trade-off analysis: balancing quality, speed, and cost.

### Code/Config Hotspots
- Run identical test set across candidate endpoints for fair comparison.

### Common Traps and Fixes
- Trap: selecting model from leaderboard alone.
- Fix: combine leaderboard insight with in-domain tests.

### Fast Recall
- Benchmarks are guidance.
- Your eval decides production.
- Compare under equal conditions.

## 4.1.3 Test a deployed language model in the playground
### Core Definition
- Playground testing is interactive validation of deployed behavior.
- It checks response quality, formatting, and parameter sensitivity.

### Plain-English Breakdown
- Try realistic prompts and edge cases before app integration.
- Tune generation settings for desired reliability/style.

### Tools and When to Use Them
- Azure OpenAI/Foundry playground: use for manual prompt iteration.
- Endpoint test pane/REST calls: use for schema and auth checks.

### Required Concepts and Terms
- Temperature/top_p: generation diversity controls.
- Content filter outcomes: safety enforcement responses.

### Code/Config Hotspots
- Keep reusable “golden prompts” for regression checks.

### Common Traps and Fixes
- Trap: relying only on happy-path prompt tests.
- Fix: include ambiguous/adversarial/edge-case prompts.

### Fast Recall
- Test real scenarios.
- Save golden prompts.
- Validate both quality and safety behavior.

## 4.1.4 Select an optimization approach
### Core Definition
- Three main levers: prompt engineering, RAG, and fine-tuning.
- Choice depends on data, constraints, and desired control.

### Plain-English Breakdown
- Start with lightest-weight approach that meets quality target.
- Escalate to heavier approaches only when justified.

### Tools and When to Use Them
- Prompt engineering: use for fast, low-cost behavior steering.
- RAG: use for fresh/private knowledge grounding.
- Fine-tuning: use for persistent task/style adaptation.

### Required Concepts and Terms
- Grounding: forcing responses to retrieved evidence.
- Adaptation cost: engineering and operational overhead per method.

### Code/Config Hotspots
- Decision matrix: quality vs latency vs cost vs governance.

### Common Traps and Fixes
- Trap: jumping to fine-tuning too early.
- Fix: prove prompt/RAG limits first with measurable evals.

### Fast Recall
- Start simple.
- Ground before retrain.
- Optimize by evidence, not hype.

## 4.2.1 Test prompts with manual evaluation
### Core Definition
- Manual prompt evaluation compares output quality across prompt drafts.
- It is qualitative but essential in early iteration.

### Plain-English Breakdown
- Change one thing at a time and inspect output impact.
- Build a repeatable review set for consistency.

### Tools and When to Use Them
- Playground + prompt logs: use for rapid iteration.
- Spreadsheet/notes scorecard: use for structured comparison.

### Required Concepts and Terms
- Prompt intent: instruction objective.
- Evaluation rubric: consistent criteria for quality judgments.

### Code/Config Hotspots
- Store prompt text + output pairs for review history.

### Common Traps and Fixes
- Trap: changing multiple variables per test.
- Fix: isolate edits to understand causal impact.

### Fast Recall
- One change at a time.
- Keep a rubric.
- Save examples.

## 4.2.2 Define and track prompt variants
### Core Definition
- Prompt variants are named alternative prompt formulations.
- Tracking variants enables controlled prompt A/B analysis.

### Plain-English Breakdown
- Treat prompts like versioned assets, not disposable text.
- Measure each variant under identical conditions.

### Tools and When to Use Them
- Prompt Flow + experiment tracking: use for variant management.
- Git for prompt files: use for version history and collaboration.

### Required Concepts and Terms
- Variant ID: stable identifier for a prompt version.
- Controlled comparison: same model/settings/input set across variants.

### Code/Config Hotspots
- Log `prompt_variant_id` with evaluation metrics and outputs.

### Common Traps and Fixes
- Trap: no naming/versioning discipline for prompts.
- Fix: enforce variant conventions and change logs.

### Fast Recall
- Name every variant.
- Compare fairly.
- Keep audit trail.

## 4.2.3 Create prompt templates
### Core Definition
- Prompt templates are reusable prompt structures with placeholders.
- They separate fixed instructions from dynamic runtime content.

### Plain-English Breakdown
- Template once, fill many times.
- This improves consistency and reduces brittle string assembly.

### Tools and When to Use Them
- Prompt Flow template variables: use for managed substitution.
- Jinja/f-string style templating: use in code-first implementations.

### Required Concepts and Terms
- Placeholder variable: dynamic content slot in template.
- Prompt contract: expected inputs required to render template.

### Code/Config Hotspots
- Template example: `Context: {retrieved_context}\nQuestion: {user_query}`.

### Common Traps and Fixes
- Trap: undocumented placeholders causing runtime prompt corruption.
- Fix: define required variables and validate before invocation.

### Fast Recall
- Templates improve consistency.
- Define inputs clearly.
- Validate rendering output.

## 4.2.4 Define chaining logic with the prompt flow SDK
### Core Definition
- Chaining logic orchestrates multi-step LLM/tool workflows.
- Output of one node becomes input/context for later nodes.

### Plain-English Breakdown
- Break hard tasks into manageable, testable stages.
- Add tool calls where deterministic operations are needed.

### Tools and When to Use Them
- Prompt Flow SDK: use to define nodes, edges, and tool integration.
- External tools/APIs: use for retrieval, calculators, policy checks.

### Required Concepts and Terms
- Node orchestration: ordered execution logic across flow steps.
- Tool node: non-LLM operation invoked by flow.

### Code/Config Hotspots
- Map node outputs explicitly into downstream node inputs.

### Common Traps and Fixes
- Trap: opaque chains without intermediate output inspection.
- Fix: expose/log node outputs and validate each stage.

### Fast Recall
- Decompose complex tasks.
- Use tools for deterministic steps.
- Keep node interfaces explicit.

## 4.2.5 Use tracing to evaluate your flow
### Core Definition
- Tracing captures step-by-step execution details in a flow run.
- It supports debugging, quality analysis, and optimization.

### Plain-English Breakdown
- Trace shows where latency/errors/logic breaks happen.
- It turns black-box flow behavior into inspectable evidence.

### Tools and When to Use Them
- Prompt Flow trace view: use for node-level diagnostics.
- App logging/telemetry: use for production behavior monitoring.

### Required Concepts and Terms
- Execution trace: chronological node-level run record.
- Bottleneck node: step causing disproportionate delay/failure.

### Code/Config Hotspots
- Capture node timings, inputs, outputs, and tool responses.

### Common Traps and Fixes
- Trap: evaluating final answer only.
- Fix: inspect intermediate nodes to fix root cause.

### Fast Recall
- Trace before guessing.
- Optimize bottleneck nodes first.
- Keep observability in production.

## 4.3.1 Prepare data for RAG, including cleaning, chunking, and embedding
### Core Definition
- RAG prep transforms source content into retrievable embedded chunks.
- Quality of prep strongly controls final answer quality.

### Plain-English Breakdown
- Clean noisy text, split into coherent chunks, embed consistently.
- Attach metadata so retrieved content is explainable and traceable.

### Tools and When to Use Them
- Document extraction + text cleaning tools: use for source normalization.
- Embedding models: use to convert chunks into vector form.

### Required Concepts and Terms
- Chunking: segmentation strategy for retrieval granularity.
- Embedding: semantic vector representation of text.

### Code/Config Hotspots
- Keep chunk size/overlap explicit and consistent across corpus.

### Common Traps and Fixes
- Trap: random chunk sizes and no overlap strategy.
- Fix: standardize chunk policy and evaluate retrieval impact.

### Fast Recall
- Clean -> chunk -> embed.
- Metadata matters.
- Consistency beats ad-hoc ingestion.

## 4.3.2 Configure a vector store
### Core Definition
- Vector store persists embeddings for similarity-based retrieval.
- It must be configured for correct dimension, index, and metric.

### Plain-English Breakdown
- Query is embedded, then nearest chunks are retrieved by vector distance.
- Index configuration controls speed/accuracy trade-off.

### Tools and When to Use Them
- Azure-native/managed vector-capable stores: use for operational simplicity.
- ANN index options: use for large-scale retrieval performance.

### Required Concepts and Terms
- Similarity metric: cosine/dot/euclidean comparison basis.
- ANN index: approximate nearest-neighbor retrieval structure.

### Code/Config Hotspots
- Validate embedding dimension and index metric compatibility.

### Common Traps and Fixes
- Trap: mismatch between stored and query embedding models.
- Fix: enforce one embedding model/version per index scope.

### Fast Recall
- Same model for index + query embeddings.
- Metric/index settings matter.
- Validate retrieval quality early.

## 4.3.3 Configure an Azure AI Search-based index store
### Core Definition
- Azure AI Search index stores content + metadata, optionally vectors.
- It can run lexical, semantic, and hybrid retrieval patterns.

### Plain-English Breakdown
- Define schema first, then ingest clean chunked content.
- Use hybrid retrieval when pure vector is insufficient.

### Tools and When to Use Them
- Azure AI Search indexes/skillsets/indexers: use for managed ingestion/search.
- Hybrid search config: use for stronger precision/recall balance.

### Required Concepts and Terms
- Searchable/filterable fields: schema-level retrieval behavior controls.
- Hybrid search: combination of vector and lexical signals.

### Code/Config Hotspots
- Configure key fields, vector field, and retrieval settings explicitly.

### Common Traps and Fixes
- Trap: index without useful metadata filters.
- Fix: include source/type/security metadata in schema design.

### Fast Recall
- Schema drives retrieval behavior.
- Hybrid often wins in practice.
- Index metadata intentionally.

## 4.3.4 Evaluate your RAG solution
### Core Definition
- RAG evaluation checks retrieval relevance and answer grounding quality.
- End-to-end quality depends on both retriever and generator.

### Plain-English Breakdown
- First verify retrieval quality, then response quality.
- Measure hallucination, citation accuracy, and latency.

### Tools and When to Use Them
- Offline eval sets + scorecards: use for repeatable QA checks.
- Trace logs + user feedback: use for iterative improvements.

### Required Concepts and Terms
- Groundedness: answer supported by retrieved evidence.
- Retrieval recall@k: proportion of relevant chunks retrieved.

### Code/Config Hotspots
- Store retrieved chunks alongside answers for audit and diagnosis.

### Common Traps and Fixes
- Trap: blaming model when retrieval is weak.
- Fix: evaluate retriever and generator separately before tuning.

### Fast Recall
- Retrieve well, then generate well.
- Evaluate with evidence.
- Track latency + quality together.

## 4.4.1 Prepare data for fine-tuning
### Core Definition
- Fine-tuning data is supervised examples used to adapt model behavior.
- Data quality and format directly determine adaptation quality.

### Plain-English Breakdown
- Build clean prompt-response pairs for the target task/style.
- Split into train/validation and check policy compliance.

### Tools and When to Use Them
- Data prep scripts/validators: use to enforce schema and quality.
- Secure storage + governance controls: use for sensitive datasets.

### Required Concepts and Terms
- Train/validation split: quality control for fine-tuning.
- Data leakage: unintended information contamination.

### Code/Config Hotspots
- Validate JSONL/expected schema before job submission.

### Common Traps and Fixes
- Trap: noisy or inconsistent labels in tuning corpus.
- Fix: curate dataset rigorously before training.

### Fast Recall
- Fine-tune quality = data quality.
- Validate format early.
- Hold out validation set.

## 4.4.2 Select an appropriate base model
### Core Definition
- Base model is the pretrained checkpoint chosen for adaptation.
- Choice drives capability, cost, and deployment constraints.

### Plain-English Breakdown
- Pick smallest model that can meet quality target.
- Verify fine-tuning support and licensing constraints.

### Tools and When to Use Them
- Model catalog cards: use for capability/support checks.
- Pilot evaluations: use to compare base-model fit before tuning.

### Required Concepts and Terms
- Model capacity: capability bound tied to architecture/size.
- Fine-tune eligibility: whether model supports adaptation flow.

### Code/Config Hotspots
- Record selected base model/version in run metadata.

### Common Traps and Fixes
- Trap: defaulting to largest model without evidence.
- Fix: benchmark candidate bases with representative tasks.

### Fast Recall
- Fit > size.
- Verify fine-tune support.
- Track base version explicitly.

## 4.4.3 Run a fine-tuning job
### Core Definition
- Fine-tuning job updates model parameters from supervised examples.
- Job monitoring is required to catch divergence/overfit early.

### Plain-English Breakdown
- Submit data + base + training config, then monitor curves.
- Tune epochs/LR/batch based on validation behavior.

### Tools and When to Use Them
- Fine-tuning job APIs/SDK: use for managed adaptation workflows.
- Training logs/metrics dashboards: use to monitor run quality.

### Required Concepts and Terms
- Learning rate: update step size per optimization iteration.
- Validation loss trend: key signal for overfit/underfit.

### Code/Config Hotspots
- Track train and validation losses each epoch.

### Common Traps and Fixes
- Trap: long training despite rising validation loss.
- Fix: reduce epochs or enable early stopping strategy.

### Fast Recall
- Monitor, don’t blind-run.
- Validation trend drives decisions.
- Save full run metadata.

## 4.4.4 Evaluate your fine-tuned model
### Core Definition
- Post-tune evaluation confirms gains and checks for regressions/risks.
- Compare against base model on representative workload.

### Plain-English Breakdown
- Measure quality, safety, latency, and consistency.
- Accept tune only if it improves target outcomes without new harms.

### Tools and When to Use Them
- Side-by-side test harness: use for base vs tuned comparison.
- Production telemetry + feedback loops: use for ongoing validation.

### Required Concepts and Terms
- Regression risk: performance drop on previously strong cases.
- Deployment readiness: evidence-backed go/no-go decision.

### Code/Config Hotspots
- Keep a fixed benchmark prompt set for every tuned version.

### Common Traps and Fixes
- Trap: declaring success from a few cherry-picked examples.
- Fix: evaluate broad test set with consistent rubric.

### Fast Recall
- Compare against base.
- Check safety and quality together.
- Promote only with evidence.
