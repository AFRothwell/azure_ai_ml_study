# Glossary Terms Source

### Structured data
Data in fixed columns and types (like tables). This is important because affects format choices, preprocessing, and model compatibility.

### Semi-structured data
Data with tags/keys but not fixed tables (like JSON). This is important because impacts parsing strategy and transformation effort.

### Unstructured data
Data without predefined schema (text, image, audio). This is important because requires labeling/chunking/feature extraction before modeling.

### Dataset split
Separation into train, validation, and test sets. This is important because prevents leakage and supports trustworthy evaluation.

### Data preprocessing
Cleaning and transforming raw data for training. This is important because wrong preprocessing can break model quality and reproducibility.

### Feature engineering
Creating better input variables from raw fields. This is important because strong features often matter more than model choice.

### Compute specification
CPU/GPU, memory, and storage requirements for jobs. This is important because mis-sizing compute causes failures, slowness, or high cost.

### VM SKU
Azure VM size/family selected for workload type. This is important because SKU choice controls performance, quota usage, and budget.

### Distributed training
Training one model across multiple nodes/workers. This is important because needed for large models/data and affects job configuration.

### Workspace
Top-level Azure ML container for assets and runs. This is important because all lifecycle operations depend on correct workspace setup.

### RBAC
Role-based access control for permissions on resources. This is important because common confusion in security and collaboration scenarios.

### Datastore
Workspace connection definition to external storage. This is important because wrong datastore auth/path causes job data failures.

### Identity-based auth
Access model using managed identity or Entra ID context. This is important because reduces secret handling risk and supports least-privilege design.

### Credential-based auth
Access model using keys, SAS tokens, or service principal secrets. This is important because needed when identity-based access is not feasible.

### Data asset
Versioned data reference used in jobs and pipelines. This is important because enables reproducibility and safer retraining.

### MLTable
Declarative schema for tabular data over files. This is important because standard way to make data consumable across jobs/tools.

### Compute instance
Single-user dev VM for notebooks and terminal work. This is important because best for interactive development, not autoscaled training.

### Compute cluster (AmlCompute)
Autoscaling multi-node compute target for jobs. This is important because core primitive for scalable training and pipelines.

### Autoscale
Automatic scaling of compute resources based on demand. This is important because prevents overprovisioning and reduces idle cost.

### Instance count
Number of compute instances/nodes allocated to a job. This is important because directly impacts runtime, parallelism, and cost.

### Git traceability
Linking runs/models to commit SHA and branch state. This is important because critical for reproducibility and auditability questions.

### Commit SHA
Unique hash identifying an exact source code revision. This is important because required for exact run-to-code traceability.

### Automated ML (AutoML)
Service that tests model/parameter options automatically. This is important because fast baseline and benchmark option for many task types.

### Featurization
AutoML preprocessing/feature transforms before training. This is important because configuration affects fairness, accuracy, and comparability.

### Ensemble model
Combined predictions from multiple models. This is important because can improve score but may reduce interpretability.

### Primary metric
Single metric used to rank/tune candidate runs. This is important because wrong metric leads to selecting the wrong model.

### Metric alignment
Matching optimized metric to actual business objective. This is important because prevents selecting technically “best” models that fail real goals.

### Goal direction
Whether metric should be maximized or minimized. This is important because incorrect direction can invert tuning decisions.

### Learning rate
Step size used when updating model weights during training. This is important because too high diverges; too low can stall progress.

### Trial budget
Limit on number/duration of tuning trials. This is important because forces practical search-space and sampling decisions.

### Accuracy
Fraction of predictions that are correct. This is important because can look good even when minority classes are predicted poorly.

### Precision
Of predicted positives, how many were truly positive. This is important because critical when false positives are costly.

### Recall
Of true positives, how many the model actually found. This is important because critical when missing positives is high risk.

### F1 score
Harmonic mean of precision and recall. This is important because better than accuracy for many imbalanced classification tasks.

### AUC (ROC-AUC)
Ranking quality across classification thresholds. This is important because useful for comparing classifiers, especially with class imbalance.

### MSE
Mean squared prediction error. This is important because penalizes large errors heavily; common regression objective.

### RMSE
Square root of MSE in target units. This is important because easier to interpret than MSE when communicating error size.

### MAE
Mean absolute prediction error. This is important because more robust than MSE to outliers in target values.

### R²
Proportion of variance explained by the model. This is important because fast sanity check for regression fit quality.

### MAPE (and sMAPE)
Percent-based forecast error metrics. This is important because common for business forecasting where relative error matters.

### mAP
Mean Average Precision for detection/retrieval ranking tasks. This is important because standard quality metric in object detection comparisons.

### Validation strategy
How model quality is estimated during training/tuning. This is important because bad strategy causes misleading performance estimates.

### Cross-validation
Repeated train/validate splits across folds. This is important because improves robustness when data is limited or noisy.

### Train/validation split
Division of data for fitting vs selecting configuration. This is important because needed to detect overfit before final testing.

### Validation loss trend
How validation loss changes over epochs/steps. This is important because primary signal for early stopping and overfitting detection.

### Data leakage
Training setup uses information unavailable at real prediction time. This is important because produces unrealistically high scores and brittle deployments.

### Data profiling
Quick quality/distribution checks before modeling. This is important because catches schema/null/skew issues early.

### Missing-value handling
Explicit treatment of null/empty feature values. This is important because poor handling causes unstable metrics and model bias.

### Confusion matrix
Table of predicted vs actual classes. This is important because reveals class-specific errors hidden by single summary metrics.

### Residual plot
Visualization of prediction errors vs predicted/actual values. This is important because helps detect bias, nonlinearity, and heteroscedasticity in regression.

### Fairness
Similar model performance across relevant groups. This is important because required for responsible AI and production readiness.

### Disparity
Measured performance gap between cohorts/groups. This is important because quantifies fairness risk instead of relying on intuition.

### Error analysis
Structured investigation of where model errors concentrate. This is important because turns aggregate performance issues into fixable cohorts/patterns.

### Explainability
Ability to understand model behavior and predictions. This is important because needed for trust, debugging, and compliance.

### Feature importance
Relative influence of features on model outputs. This is important because supports model debugging and stakeholder interpretation.

### SHAP value
Per-feature contribution estimate for a specific prediction. This is important because high-value tool for local and global explanation analysis.

### LIME explanation
Local surrogate-model explanation around one prediction. This is important because useful when model is complex but local transparency is needed.

### Cohort analysis
Performance comparison across defined subgroups. This is important because essential for fairness and risk-focused model assessment.

### MLflow run
Unit of tracked execution with params/metrics/artifacts. This is important because foundation for experiment comparisons and lineage.

### Run
Single recorded execution with logs/metrics/outputs. This is important because core unit for troubleshooting and experiment governance.

### Artifact
File output logged from a run (model, plot, report). This is important because artifacts are evidence for evaluation and deployment.

### Artifact path
Storage location where run/job outputs are written. This is important because wrong paths break downstream step inputs and reproducibility.

### Input binding
Mapping job/pipeline inputs into script arguments. This is important because prevents broken paths and inconsistent runtime behavior.

### Job lifecycle
States a job moves through (queued, running, completed, failed). This is important because helps isolate where and why execution failed.

### Default value
Fallback parameter value used when input is not provided. This is important because prevents run failures while keeping component interfaces stable.

### Hyperparameter tuning
Automated search over model parameter values. This is important because often produces major gains over default settings.

### Sampling method
Strategy for selecting trial configurations. This is important because drives quality/cost trade-offs in tuning.

### Search space
Allowed parameter values/ranges for tuning. This is important because defines what the optimizer can and cannot discover.

### Early termination policy
Rule to stop weak trials before completion. This is important because saves cost/time but can prematurely stop late improvers.

### Evaluation interval
Frequency at which early termination checks run. This is important because too aggressive intervals can terminate promising runs early.

### Bandit policy
Stops runs outside a configured slack from best. This is important because commonly tested as a practical pruning policy.

### Median stopping
Stops runs performing worse than median baseline. This is important because good default when many parallel trials are running.

### Command job
Azure ML job executing a script/command remotely. This is important because core workload unit for training and scoring scripts.

### Environment
Runtime definition (image + dependencies) for a job. This is important because reproducibility and package compatibility depend on it.

### Environment isolation
Keeping project dependencies separate from global runtime. This is important because reduces version conflicts and “works on my machine” failures.

### Dependency pinning
Fixing exact package/image versions. This is important because prevents silent environment drift between reruns.

### Curated environment
Microsoft-maintained environment image in Azure ML. This is important because reduces setup risk and image build time.

### Job parameter
Runtime argument injected into training/inference script. This is important because enables reuse, sweeps, and cleaner pipeline design.

### Pipeline component
Reusable step with declared inputs/outputs. This is important because supports modular orchestration and versioned reuse.

### Interface contract
Declared inputs/outputs and behavior expected from a component. This is important because prevents broken handoffs between pipeline steps.

### Component versioning
Managing immutable versions of component definitions. This is important because keeps old pipelines reproducible while enabling safe updates.

### Pipeline
Directed workflow of connected components/jobs. This is important because standard pattern for repeatable ML operations.

### Pipeline parameter
Config value passed across one or more pipeline steps. This is important because enables one pipeline definition to support many scenarios.

### Pipeline caching
Reusing unchanged step outputs on reruns. This is important because speeds iteration and reduces compute spend.

### Cache reuse
Pipeline behavior that reuses prior compatible step results. This is important because great for speed, but can mask expected reruns if not understood.

### MLmodel file
MLflow metadata file describing model flavor/schema. This is important because needed to understand packaging and serving behavior.

### Model signature
Explicit input/output schema for an MLflow model. This is important because prevents payload mismatches at deployment time.

### Input schema
Expected input fields/types for model inference. This is important because required to validate payload compatibility before scoring.

### Output schema
Expected output structure/types from model inference. This is important because supports downstream integration and contract testing.

### Feature store
Managed repository of reusable engineered features. This is important because reduces duplication and improves train/serve consistency.

### Point-in-time join
Feature lookup using only values known at event time. This is important because prevents leakage from future information.

### Feature retrieval spec
Saved definition of how features were fetched. This is important because enables reproducibility and model-feature lineage.

### Feature lineage
Trace from model to exact feature definitions and versions used. This is important because supports reproducibility, governance, and change impact analysis.

### Model registry
Versioned catalog of trained models and metadata. This is important because central handoff point from training to deployment.

### Model version
Specific immutable revision under a model name. This is important because enables safe rollout, rollback, and comparison.

### Promotion
Moving a chosen model version toward production use. This is important because enforces controlled release decisions.

### Reproducibility
Ability to rerun and obtain comparable results from same setup. This is important because core requirement for trustworthy ML operations.

### Traceability
Ability to connect outputs back to exact code/data/model lineage. This is important because critical for audit, debugging, and governance.

### Prompt engineering
Improving outputs by refining instructions/context. This is important because first optimization approach before heavier methods.

### Prompt variant
Alternative phrasing/structure for same task. This is important because supports controlled A/B comparison of prompts.

### Prompt template
Prompt pattern with placeholders for dynamic values. This is important because improves consistency and maintainability at scale.

### Prompt flow
Multi-step orchestration for LLM + tools logic. This is important because enables repeatable, testable prompt pipelines.

### Tracing
Capturing step-by-step flow inputs/outputs/latency. This is important because essential for debugging and evaluating LLM flows.

### Execution trace
Chronological record of node/tool execution inside a flow. This is important because shows where flow logic fails or slows down.

### RAG (Retrieval-Augmented Generation)
Answering with retrieved external context plus an LLM. This is important because reduces hallucination and adds domain grounding.

### Grounding
Constraining answers to retrieved, verifiable source context. This is important because reduces hallucinations in knowledge tasks.

### Groundedness
Degree to which answer claims are supported by retrieved evidence. This is important because key quality gate in RAG evaluation.

### Chunking
Splitting source docs into retrieval-sized units. This is important because strongly affects retrieval relevance and answer quality.

### Embedding
Numeric vector representation of text semantics. This is important because powers vector similarity retrieval in RAG.

### Similarity metric
Function used to compare vector closeness (e.g., cosine). This is important because directly affects retrieval ranking quality.

### ANN index
Approximate nearest-neighbor structure for fast vector search. This is important because enables scalable retrieval with acceptable latency.

### Vector search
Nearest-neighbor lookup over embeddings. This is important because core retrieval mechanism in modern RAG systems.

### Hybrid search
Combining lexical and vector retrieval signals. This is important because often improves precision/recall over pure vector search.

### Retrieval recall@k
Fraction of relevant chunks retrieved in top-k results. This is important because primary metric for diagnosing retriever quality.

### Fine-tuning
Updating model weights on task-specific examples. This is important because useful when prompting/RAG are not enough.

### Base model
Starting pretrained model used for optimization/fine-tuning. This is important because base choice drives quality, cost, and feasibility.

### Transfer learning
Adapting pretrained model knowledge to a target task/domain. This is important because speeds training and reduces data requirements.

### Tokenization
Converting text into model-consumable token units. This is important because affects context length, cost, and model behavior.

### Throughput quota
Allowed request/token capacity for a deployment. This is important because governs scaling limits and production reliability.

### Deployment SKU/type
Chosen deployment capacity/performance tier. This is important because determines latency, concurrency, and cost profile.

### Deployment readiness
Evidence-based go/no-go state before production promotion. This is important because prevents premature release of fragile or unsafe models.

### Overfitting
Model learning training-specific noise, not general signal. This is important because key risk during fine-tuning and repeated tuning.

### Content filter
Safety control that blocks/flags risky prompts/responses. This is important because important for compliance and production behavior.

### Content filter outcomes
Filter result states (allowed, flagged, blocked) for prompts/responses. This is important because guides prompt fixes and runtime safety handling.

### Adaptation cost
Total effort/cost to implement and maintain an optimization approach. This is important because helps choose between prompting, RAG, and fine-tuning realistically.

### Algorithm constraints
Rules that include or exclude model families during search. This is important because prevents wasted trials on unsuitable algorithms.

### Bottleneck node
Slowest flow/pipeline node limiting overall throughput. This is important because first target when optimizing latency.

### Branch policy
Repository rule controlling merge and review requirements. This is important because enforces quality gates before training changes ship.

### Child job
Step-level execution spawned by a parent pipeline run. This is important because needed for precise pipeline troubleshooting.

### Controlled comparison
Evaluating variants under identical settings and inputs. This is important because avoids false conclusions from confounded tests.

### Counterfactual insight
Understanding how minimal input change alters output. This is important because useful for fairness and explainability diagnostics.

### Dependency edge
Data/control linkage between pipeline steps. This is important because defines execution order and data handoff correctness.

### Distributed config
Settings defining multi-node/process training behavior. This is important because misconfiguration causes failed or inefficient distributed runs.

### Distribution type
Statistical shape used for parameter sampling. This is important because impacts tuning efficiency and coverage of search space.

### Driver log
Primary run log containing script stdout/stderr. This is important because first place to inspect when jobs fail.

### Ensembling
Combining multiple model outputs into one predictor. This is important because often boosts performance over single models.

### Environment build log
Log from image/dependency build stage before execution. This is important because identifies package/build failures before script starts.

### Evaluation rubric
Explicit criteria used to judge output quality. This is important because keeps manual prompt/model evaluation consistent.

### Exploration vs exploitation
Balance between trying new options and refining known good ones. This is important because core trade-off in tuning/sweep strategy.

### External validity
How well benchmark/test performance transfers to real workload. This is important because prevents over-relying on leaderboard results.

### F1/accuracy
Practical choice trade-off between balanced and overall correctness metrics. This is important because common assessment decision point in classification evaluation.

### Fine-tune eligibility
Whether a base model supports fine-tuning in the platform. This is important because prevents planning against unsupported models.

### Hyperparameter prior
Initial belief/range guidance for parameter search. This is important because improves search efficiency when budget is limited.

### Idle shutdown
Automatic stop/scale-down behavior when compute is inactive. This is important because important for cost control in dev and training environments.

### Image build cache
Reuse of previously built environment image layers. This is important because speeds repeated job startup and reduces build cost.

### Kernel selection
Choosing notebook runtime environment/kernel. This is important because wrong kernel causes package mismatch and execution issues.

### Lazy evaluation
Delayed execution model where work runs only on action. This is important because key Spark behavior affecting performance/debugging.

### mAP/accuracy
Metric choice trade-off between detection and classification tasks. This is important because prevents applying wrong metric to vision scenario.

### Model capacity
Model expressiveness/complexity bound by architecture size. This is important because affects quality ceiling, overfit risk, and compute cost.

### Nested run
Run created inside another run context for structured tracking. This is important because helps organize complex experiments and sweeps.

### Node orchestration
Coordination of step/node execution in a multi-step flow. This is important because determines correctness and observability in prompt/pipeline systems.

### Output contract
Defined format/type expected from a step/component output. This is important because prevents downstream parsing and schema errors.

### Override
Explicit replacement of default config/parameter at run time. This is important because enables scenario-specific runs without changing baseline specs.

### Parameterized rerun
Re-execution using different input/config values. This is important because core pattern for reproducible iteration and scheduling.

### Partitioning
Splitting data across executors/nodes for parallel processing. This is important because major driver of Spark performance and skew behavior.

### Placeholder variable
Template slot filled with runtime value. This is important because required for reusable prompt/component templates.

### Private endpoint/VNet
Network isolation pattern restricting resource access paths. This is important because critical for secure ML environments and data access.

### Prompt contract
Expected structure/inputs/outputs for a prompt template. This is important because improves consistency and integration reliability.

### Prompt intent
Intended task behavior a prompt is designed to produce. This is important because clarifies what variant testing is actually optimizing.

### Recurrence trigger
Time-based schedule condition for automated pipeline runs. This is important because enables reliable retraining/inference cadence.

### Regression risk
Chance that a new version performs worse than baseline. This is important because governs rollout safety and comparison discipline.

### Searchable/filterable fields
Index field behaviors controlling query and filtering operations. This is important because essential to correct Azure AI Search schema design.

### Slack factor
Relative tolerance threshold used by bandit early-stop policy. This is important because too strict/loose settings can waste budget or kill good runs.

### Source snapshot
Captured code state packaged with a submitted job. This is important because supports reproducibility and postmortem debugging.

### Spot node
Low-cost, interruptible compute instance type. This is important because cost saver for resilient workloads; risky for non-checkpointed jobs.

### Step metric
Metric logged at intermediate training steps/epochs. This is important because powers learning curves and early-termination decisions.

### Temperature/top_p
LLM sampling controls for randomness/diversity. This is important because directly changes response style and determinism.

### Tool node
Prompt flow node that calls deterministic code/tooling. This is important because enables retrieval/calculation beyond raw model generation.

### Trade-off analysis
Comparing quality, latency, cost, and risk together. This is important because prevents one-metric optimization mistakes.

### Train/serve consistency
Ensuring training and inference use equivalent feature logic. This is important because prevents silent performance drops after deployment.

### Variant ID
Stable identifier for a prompt/model variant. This is important because necessary for controlled tracking and comparison.,
