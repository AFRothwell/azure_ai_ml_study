# Glossary

## Terms

| Term | Plain-English definition | Why it matters in questions | Where it appears |
|---|---|---|---|
| Structured data | Data in fixed columns and types (like tables). | Affects format choices, preprocessing, and model compatibility. | 1.1.1 |
| Semi-structured data | Data with tags/keys but not fixed tables (like JSON). | Impacts parsing strategy and transformation effort. | 1.1.1 |
| Unstructured data | Data without predefined schema (text, image, audio). | Requires labeling/chunking/feature extraction before modeling. | 1.1.1, 2.1.2, 2.1.3 |
| Dataset split | Separation into train, validation, and test sets. | Prevents leakage and supports trustworthy evaluation. | 1.1.1, 2.1.5, 2.2.6 |
| Data preprocessing | Cleaning and transforming raw data for training. | Wrong preprocessing can break model quality and reproducibility. | 1.1.1, 2.1.4, 2.2.2 |
| Feature engineering | Creating better input variables from raw fields. | Strong features often matter more than model choice. | 1.1.1, 2.2.2, 2.2.4 |
| Compute specification | CPU/GPU, memory, and storage requirements for jobs. | Mis-sizing compute causes failures, slowness, or high cost. | 1.1.2, 3.1.2 |
| VM SKU | Azure VM size/family selected for workload type. | SKU choice controls performance, quota usage, and budget. | 1.1.2, 1.2.3 |
| Distributed training | Training one model across multiple nodes/workers. | Needed for large models/data and affects job configuration. | 1.1.2, 3.1.2 |
| Workspace | Top-level Azure ML container for assets and runs. | All lifecycle operations depend on correct workspace setup. | 1.2.1 |
| RBAC | Role-based access control for permissions on resources. | Common exam trap in security and collaboration scenarios. | 1.2.1 |
| Datastore | Workspace connection definition to external storage. | Wrong datastore auth/path causes job data failures. | 1.2.2, 3.1.1 |
| Identity-based auth | Access model using managed identity or Entra ID context. | Reduces secret handling risk and supports least-privilege design. | 1.2.2 |
| Credential-based auth | Access model using keys, SAS tokens, or service principal secrets. | Needed when identity-based access is not feasible. | 1.2.2 |
| Data asset | Versioned data reference used in jobs and pipelines. | Enables reproducibility and safer retraining. | 1.1.1, 1.2.2, 3.1.1 |
| MLTable | Declarative schema for tabular data over files. | Standard way to make data consumable across jobs/tools. | 1.1.1, 2.1.3, 3.2.3 |
| Compute instance | Single-user dev VM for notebooks and terminal work. | Best for interactive development, not autoscaled training. | 1.1.2, 1.2.3, 2.2.1 |
| Compute cluster (AmlCompute) | Autoscaling multi-node compute target for jobs. | Core primitive for scalable training and pipelines. | 1.1.2, 1.2.3, 3.1.2 |
| Autoscale | Automatic scaling of compute resources based on demand. | Prevents overprovisioning and reduces idle cost. | 1.1.2, 1.2.3 |
| Instance count | Number of compute instances/nodes allocated to a job. | Directly impacts runtime, parallelism, and cost. | 3.1.2 |
| Git traceability | Linking runs/models to commit SHA and branch state. | Critical for reproducibility and auditability questions. | 1.2.4 |
| Commit SHA | Unique hash identifying an exact source code revision. | Required for exact run-to-code traceability. | 1.2.4 |
| Automated ML (AutoML) | Service that tests model/parameter options automatically. | Fast baseline and benchmark option for many task types. | 1.1.3, 2.1.1-2.1.5 |
| Featurization | AutoML preprocessing/feature transforms before training. | Configuration affects fairness, accuracy, and comparability. | 2.1.4 |
| Ensemble model | Combined predictions from multiple models. | Can improve score but may reduce interpretability. | 2.1.1, 2.1.4 |
| Primary metric | Single metric used to rank/tune candidate runs. | Wrong metric leads to selecting the wrong model. | 2.1.1, 2.3.3 |
| Metric alignment | Matching optimized metric to actual business objective. | Prevents selecting technically “best” models that fail real goals. | 2.3.3 |
| Goal direction | Whether metric should be maximized or minimized. | Incorrect direction can invert tuning decisions. | 2.3.3 |
| Learning rate | Step size used when updating model weights during training. | Too high diverges; too low can stall progress. | 4.4.3 |
| Trial budget | Limit on number/duration of tuning trials. | Forces practical search-space and sampling decisions. | 2.3.1 |
| Accuracy | Fraction of predictions that are correct. | Can look good even when minority classes are predicted poorly. | 2.1.1, 2.1.3, 2.3.3 |
| Precision | Of predicted positives, how many were truly positive. | Critical when false positives are costly. | 2.3.3, 2.2.6 |
| Recall | Of true positives, how many the model actually found. | Critical when missing positives is high risk. | 2.3.3, 2.2.6 |
| F1 score | Harmonic mean of precision and recall. | Better than accuracy for many imbalanced classification tasks. | 2.1.3, 2.3.3 |
| AUC (ROC-AUC) | Ranking quality across classification thresholds. | Useful for comparing classifiers, especially with class imbalance. | 2.3.3 |
| MSE | Mean squared prediction error. | Penalizes large errors heavily; common regression objective. | 2.3.3 |
| RMSE | Square root of MSE in target units. | Easier to interpret than MSE when communicating error size. | 2.1.1, 2.3.3 |
| MAE | Mean absolute prediction error. | More robust than MSE to outliers in target values. | 2.3.3 |
| R² | Proportion of variance explained by the model. | Fast sanity check for regression fit quality. | 2.3.3 |
| MAPE (and sMAPE) | Percent-based forecast error metrics. | Common for business forecasting where relative error matters. | 2.3.3 |
| mAP | Mean Average Precision for detection/retrieval ranking tasks. | Standard quality metric in object detection comparisons. | 2.1.2 |
| Validation strategy | How model quality is estimated during training/tuning. | Bad strategy causes misleading performance estimates. | 2.1.4, 2.2.6 |
| Cross-validation | Repeated train/validate splits across folds. | Improves robustness when data is limited or noisy. | 2.1.4, 2.2.6 |
| Train/validation split | Division of data for fitting vs selecting configuration. | Needed to detect overfit before final testing. | 4.4.1, 4.4.3 |
| Validation loss trend | How validation loss changes over epochs/steps. | Primary signal for early stopping and overfitting detection. | 4.4.3 |
| Data leakage | Training setup uses information unavailable at real prediction time. | Produces unrealistically high scores and brittle deployments. | 2.2.4, 4.4.1 |
| Data profiling | Quick quality/distribution checks before modeling. | Catches schema/null/skew issues early. | 2.2.2 |
| Missing-value handling | Explicit treatment of null/empty feature values. | Poor handling causes unstable metrics and model bias. | 1.1.1, 2.2.2 |
| Confusion matrix | Table of predicted vs actual classes. | Reveals class-specific errors hidden by single summary metrics. | 2.1.5, 2.2.6 |
| Residual plot | Visualization of prediction errors vs predicted/actual values. | Helps detect bias, nonlinearity, and heteroscedasticity in regression. | 2.1.5, 2.2.6 |
| Fairness | Similar model performance across relevant groups. | Required for responsible AI and production readiness. | 2.1.5, 2.2.6, 3.3.4 |
| Disparity | Measured performance gap between cohorts/groups. | Quantifies fairness risk instead of relying on intuition. | 3.3.4 |
| Error analysis | Structured investigation of where model errors concentrate. | Turns aggregate performance issues into fixable cohorts/patterns. | 2.1.5, 3.3.4 |
| Explainability | Ability to understand model behavior and predictions. | Needed for trust, debugging, and compliance. | 2.1.5, 2.2.6, 3.3.4 |
| Feature importance | Relative influence of features on model outputs. | Supports model debugging and stakeholder interpretation. | 2.1.5, 3.3.4 |
| SHAP value | Per-feature contribution estimate for a specific prediction. | High-value tool for local and global explanation analysis. | 2.1.5, 3.3.4 |
| LIME explanation | Local surrogate-model explanation around one prediction. | Useful when model is complex but local transparency is needed. | 3.3.4 |
| Cohort analysis | Performance comparison across defined subgroups. | Essential for fairness and risk-focused model assessment. | 2.2.6, 3.3.4 |
| MLflow run | Unit of tracked execution with params/metrics/artifacts. | Foundation for experiment comparisons and lineage. | 2.2.5, 3.1.4 |
| Run | Single recorded execution with logs/metrics/outputs. | Core unit for troubleshooting and experiment governance. | 3.1.4, 3.2.5 |
| Artifact | File output logged from a run (model, plot, report). | Artifacts are evidence for evaluation and deployment. | 2.2.5, 3.1.4, 3.3.1 |
| Artifact path | Storage location where run/job outputs are written. | Wrong paths break downstream step inputs and reproducibility. | 3.2.3 |
| Input binding | Mapping job/pipeline inputs into script arguments. | Prevents broken paths and inconsistent runtime behavior. | 3.1.1, 3.1.5 |
| Job lifecycle | States a job moves through (queued, running, completed, failed). | Helps isolate where and why execution failed. | 3.1.6, 3.1.7 |
| Default value | Fallback parameter value used when input is not provided. | Prevents run failures while keeping component interfaces stable. | 3.1.5 |
| Hyperparameter tuning | Automated search over model parameter values. | Often produces major gains over default settings. | 2.3.1-2.3.4 |
| Sampling method | Strategy for selecting trial configurations. | Drives quality/cost trade-offs in tuning. | 2.3.1 |
| Search space | Allowed parameter values/ranges for tuning. | Defines what the optimizer can and cannot discover. | 2.3.2 |
| Early termination policy | Rule to stop weak trials before completion. | Saves cost/time but can prematurely stop late improvers. | 2.3.4 |
| Evaluation interval | Frequency at which early termination checks run. | Too aggressive intervals can terminate promising runs early. | 2.3.4 |
| Bandit policy | Stops runs outside a configured slack from best. | Commonly tested as a practical pruning policy. | 2.3.4 |
| Median stopping | Stops runs performing worse than median baseline. | Good default when many parallel trials are running. | 2.3.4 |
| Command job | Azure ML job executing a script/command remotely. | Core workload unit for training and scoring scripts. | 3.1.6 |
| Environment | Runtime definition (image + dependencies) for a job. | Reproducibility and package compatibility depend on it. | 3.1.3 |
| Environment isolation | Keeping project dependencies separate from global runtime. | Reduces version conflicts and “works on my machine” failures. | 2.2.1, 3.1.3 |
| Dependency pinning | Fixing exact package/image versions. | Prevents silent environment drift between reruns. | 3.1.3 |
| Curated environment | Microsoft-maintained environment image in Azure ML. | Reduces setup risk and image build time. | 3.1.3 |
| Job parameter | Runtime argument injected into training/inference script. | Enables reuse, sweeps, and cleaner pipeline design. | 3.1.5 |
| Pipeline component | Reusable step with declared inputs/outputs. | Supports modular orchestration and versioned reuse. | 3.2.1 |
| Interface contract | Declared inputs/outputs and behavior expected from a component. | Prevents broken handoffs between pipeline steps. | 3.2.1 |
| Component versioning | Managing immutable versions of component definitions. | Keeps old pipelines reproducible while enabling safe updates. | 3.2.1 |
| Pipeline | Directed workflow of connected components/jobs. | Standard pattern for repeatable ML operations. | 3.2.2 |
| Pipeline parameter | Config value passed across one or more pipeline steps. | Enables one pipeline definition to support many scenarios. | 3.2.2 |
| Pipeline caching | Reusing unchanged step outputs on reruns. | Speeds iteration and reduces compute spend. | 3.2.2, 3.2.5 |
| Cache reuse | Pipeline behavior that reuses prior compatible step results. | Great for speed, but can mask expected reruns if not understood. | 3.2.5 |
| MLmodel file | MLflow metadata file describing model flavor/schema. | Needed to understand packaging and serving behavior. | 3.3.1 |
| Model signature | Explicit input/output schema for an MLflow model. | Prevents payload mismatches at deployment time. | 3.3.1 |
| Input schema | Expected input fields/types for model inference. | Required to validate payload compatibility before scoring. | 3.3.1 |
| Output schema | Expected output structure/types from model inference. | Supports downstream integration and contract testing. | 3.3.1 |
| Feature store | Managed repository of reusable engineered features. | Reduces duplication and improves train/serve consistency. | 2.2.4, 3.3.2 |
| Point-in-time join | Feature lookup using only values known at event time. | Prevents leakage from future information. | 2.2.4 |
| Feature retrieval spec | Saved definition of how features were fetched. | Enables reproducibility and model-feature lineage. | 3.3.2 |
| Feature lineage | Trace from model to exact feature definitions and versions used. | Supports reproducibility, governance, and change impact analysis. | 3.3.2 |
| Model registry | Versioned catalog of trained models and metadata. | Central handoff point from training to deployment. | 2.1.5, 3.3.3 |
| Model version | Specific immutable revision under a model name. | Enables safe rollout, rollback, and comparison. | 3.3.3 |
| Promotion | Moving a chosen model version toward production use. | Enforces controlled release decisions. | 3.3.3 |
| Reproducibility | Ability to rerun and obtain comparable results from same setup. | Core requirement for trustworthy ML operations. | 1.1.3, 3.1.3 |
| Traceability | Ability to connect outputs back to exact code/data/model lineage. | Critical for audit, debugging, and governance. | 1.2.4, 3.3.3 |
| Prompt engineering | Improving outputs by refining instructions/context. | First optimization approach before heavier methods. | 4.1.4, 4.2.1 |
| Prompt variant | Alternative phrasing/structure for same task. | Supports controlled A/B comparison of prompts. | 4.2.2 |
| Prompt template | Prompt pattern with placeholders for dynamic values. | Improves consistency and maintainability at scale. | 4.2.3 |
| Prompt flow | Multi-step orchestration for LLM + tools logic. | Enables repeatable, testable prompt pipelines. | 4.2.4, 4.2.5 |
| Tracing | Capturing step-by-step flow inputs/outputs/latency. | Essential for debugging and evaluating LLM flows. | 4.2.5 |
| Execution trace | Chronological record of node/tool execution inside a flow. | Shows where flow logic fails or slows down. | 4.2.5 |
| RAG (Retrieval-Augmented Generation) | Answering with retrieved external context plus an LLM. | Reduces hallucination and adds domain grounding. | 4.1.4, 4.3.1-4.3.4 |
| Grounding | Constraining answers to retrieved, verifiable source context. | Reduces hallucinations in knowledge tasks. | 4.1.4, 4.3.4 |
| Groundedness | Degree to which answer claims are supported by retrieved evidence. | Key quality gate in RAG evaluation. | 4.3.4 |
| Chunking | Splitting source docs into retrieval-sized units. | Strongly affects retrieval relevance and answer quality. | 4.3.1 |
| Embedding | Numeric vector representation of text semantics. | Powers vector similarity retrieval in RAG. | 4.3.1-4.3.3 |
| Similarity metric | Function used to compare vector closeness (e.g., cosine). | Directly affects retrieval ranking quality. | 4.3.2 |
| ANN index | Approximate nearest-neighbor structure for fast vector search. | Enables scalable retrieval with acceptable latency. | 4.3.2 |
| Vector search | Nearest-neighbor lookup over embeddings. | Core retrieval mechanism in modern RAG systems. | 4.3.2, 4.3.3 |
| Hybrid search | Combining lexical and vector retrieval signals. | Often improves precision/recall over pure vector search. | 4.3.3 |
| Retrieval recall@k | Fraction of relevant chunks retrieved in top-k results. | Primary metric for diagnosing retriever quality. | 4.3.4 |
| Fine-tuning | Updating model weights on task-specific examples. | Useful when prompting/RAG are not enough. | 4.1.4, 4.4.1-4.4.4 |
| Base model | Starting pretrained model used for optimization/fine-tuning. | Base choice drives quality, cost, and feasibility. | 4.4.2 |
| Transfer learning | Adapting pretrained model knowledge to a target task/domain. | Speeds training and reduces data requirements. | 2.1.2, 4.4.2 |
| Tokenization | Converting text into model-consumable token units. | Affects context length, cost, and model behavior. | 2.1.3, 4.3.1 |
| Throughput quota | Allowed request/token capacity for a deployment. | Governs scaling limits and production reliability. | 4.1.1 |
| Deployment SKU/type | Chosen deployment capacity/performance tier. | Determines latency, concurrency, and cost profile. | 4.1.1 |
| Deployment readiness | Evidence-based go/no-go state before production promotion. | Prevents premature release of fragile or unsafe models. | 4.4.4 |
| Overfitting | Model learning training-specific noise, not general signal. | Key risk during fine-tuning and repeated tuning. | 4.4.3, 4.4.4 |
| Content filter | Safety control that blocks/flags risky prompts/responses. | Important for compliance and production behavior. | 4.1.3, 4.4.4 |
| Content filter outcomes | Filter result states (allowed, flagged, blocked) for prompts/responses. | Guides prompt fixes and runtime safety handling. | 4.1.3 |
| Adaptation cost | Total effort/cost to implement and maintain an optimization approach. | Helps choose between prompting, RAG, and fine-tuning realistically. | 4.1.4 |
| Algorithm constraints | Rules that include or exclude model families during search. | Prevents wasted trials on unsuitable algorithms. | 2.1.4 |
| Bottleneck node | Slowest flow/pipeline node limiting overall throughput. | First target when optimizing latency. | 4.2.5 |
| Branch policy | Repository rule controlling merge and review requirements. | Enforces quality gates before training changes ship. | 1.2.4 |
| Child job | Step-level execution spawned by a parent pipeline run. | Needed for precise pipeline troubleshooting. | 3.2.5 |
| Controlled comparison | Evaluating variants under identical settings and inputs. | Avoids false conclusions from confounded tests. | 4.2.2 |
| Counterfactual insight | Understanding how minimal input change alters output. | Useful for fairness and explainability diagnostics. | 2.2.6, 3.3.4 |
| Dependency edge | Data/control linkage between pipeline steps. | Defines execution order and data handoff correctness. | 3.2.2 |
| Distributed config | Settings defining multi-node/process training behavior. | Misconfiguration causes failed or inefficient distributed runs. | 3.1.2 |
| Distribution type | Statistical shape used for parameter sampling. | Impacts tuning efficiency and coverage of search space. | 2.3.2 |
| Driver log | Primary run log containing script stdout/stderr. | First place to inspect when jobs fail. | 3.1.7 |
| Ensembling | Combining multiple model outputs into one predictor. | Often boosts performance over single models. | 2.1.4 |
| Environment build log | Log from image/dependency build stage before execution. | Identifies package/build failures before script starts. | 3.1.7 |
| Evaluation rubric | Explicit criteria used to judge output quality. | Keeps manual prompt/model evaluation consistent. | 4.2.1 |
| Exploration vs exploitation | Balance between trying new options and refining known good ones. | Core trade-off in tuning/sweep strategy. | 2.3.1 |
| External validity | How well benchmark/test performance transfers to real workload. | Prevents over-relying on leaderboard results. | 4.1.2 |
| F1/accuracy | Practical choice trade-off between balanced and overall correctness metrics. | Common exam decision point in classification evaluation. | 2.3.3 |
| Fine-tune eligibility | Whether a base model supports fine-tuning in the platform. | Prevents planning against unsupported models. | 4.4.2 |
| Hyperparameter prior | Initial belief/range guidance for parameter search. | Improves search efficiency when budget is limited. | 2.3.2 |
| Idle shutdown | Automatic stop/scale-down behavior when compute is inactive. | Important for cost control in dev and training environments. | 1.2.3 |
| Image build cache | Reuse of previously built environment image layers. | Speeds repeated job startup and reduces build cost. | 3.1.3 |
| Kernel selection | Choosing notebook runtime environment/kernel. | Wrong kernel causes package mismatch and execution issues. | 2.2.1 |
| Lazy evaluation | Delayed execution model where work runs only on action. | Key Spark behavior affecting performance/debugging. | 2.2.3 |
| mAP/accuracy | Metric choice trade-off between detection and classification tasks. | Prevents applying wrong metric to vision scenario. | 2.1.2 |
| Model capacity | Model expressiveness/complexity bound by architecture size. | Affects quality ceiling, overfit risk, and compute cost. | 4.4.2 |
| Nested run | Run created inside another run context for structured tracking. | Helps organize complex experiments and sweeps. | 3.1.4 |
| Node orchestration | Coordination of step/node execution in a multi-step flow. | Determines correctness and observability in prompt/pipeline systems. | 4.2.4 |
| Output contract | Defined format/type expected from a step/component output. | Prevents downstream parsing and schema errors. | 3.2.3 |
| Override | Explicit replacement of default config/parameter at run time. | Enables scenario-specific runs without changing baseline specs. | 3.1.5 |
| Parameterized rerun | Re-execution using different input/config values. | Core pattern for reproducible iteration and scheduling. | 3.2.4 |
| Partitioning | Splitting data across executors/nodes for parallel processing. | Major driver of Spark performance and skew behavior. | 2.2.3 |
| Placeholder variable | Template slot filled with runtime value. | Required for reusable prompt/component templates. | 4.2.3 |
| Private endpoint/VNet | Network isolation pattern restricting resource access paths. | Critical for secure ML environments and data access. | 1.2.1 |
| Prompt contract | Expected structure/inputs/outputs for a prompt template. | Improves consistency and integration reliability. | 4.2.3 |
| Prompt intent | Intended task behavior a prompt is designed to produce. | Clarifies what variant testing is actually optimizing. | 4.2.1 |
| Recurrence trigger | Time-based schedule condition for automated pipeline runs. | Enables reliable retraining/inference cadence. | 3.2.4 |
| Regression risk | Chance that a new version performs worse than baseline. | Governs rollout safety and comparison discipline. | 4.4.4 |
| Searchable/filterable fields | Index field behaviors controlling query and filtering operations. | Essential to correct Azure AI Search schema design. | 4.3.3 |
| Slack factor | Relative tolerance threshold used by bandit early-stop policy. | Too strict/loose settings can waste budget or kill good runs. | 2.3.4 |
| Source snapshot | Captured code state packaged with a submitted job. | Supports reproducibility and postmortem debugging. | 3.1.6 |
| Spot node | Low-cost, interruptible compute instance type. | Cost saver for resilient workloads; risky for non-checkpointed jobs. | 1.1.2 |
| Step metric | Metric logged at intermediate training steps/epochs. | Powers learning curves and early-termination decisions. | 3.1.4, 2.3.4 |
| Temperature/top_p | LLM sampling controls for randomness/diversity. | Directly changes response style and determinism. | 4.1.3 |
| Tool node | Prompt flow node that calls deterministic code/tooling. | Enables retrieval/calculation beyond raw model generation. | 4.2.4 |
| Trade-off analysis | Comparing quality, latency, cost, and risk together. | Prevents one-metric optimization mistakes. | 4.1.2, 4.1.4 |
| Train/serve consistency | Ensuring training and inference use equivalent feature logic. | Prevents silent performance drops after deployment. | 2.2.4, 3.3.2 |
| Variant ID | Stable identifier for a prompt/model variant. | Necessary for controlled tracking and comparison. | 4.2.2 |

## Tools & Services

| Tool/Service | What it is | When to use | Common confusion |
|---|---|---|---|
| Azure Machine Learning workspace | Control plane for ML assets, runs, and governance. | Use as the primary project boundary for ML work. | It is not compute itself; it manages resources. |
| Azure Machine Learning Studio | Web UI for jobs, assets, models, pipelines, endpoints. | Use for visual operations and troubleshooting. | Studio is an interface, not a separate ML engine. |
| Azure ML CLI v2 (`az ml`) | Command-line automation for workspace operations. | Use for repeatable setup, jobs, pipelines, and CI/CD. | CLI does not replace model code; it orchestrates it. |
| Azure ML Python SDK (`azure.ai.ml`) | Programmatic API for jobs, assets, and pipelines. | Use for code-first workflows and automation. | SDK v1 and v2 objects are different ecosystems. |
| Azure ML Compute Instance | Managed VM for notebook and terminal development. | Use for interactive exploration and prototyping. | Not autoscaling; not ideal for heavy queued training. |
| Azure ML Compute Cluster (AmlCompute) | Managed autoscaling cluster for job execution. | Use for training/sweep/pipeline execution at scale. | Cluster settings must fit quota and workload profile. |
| Azure ML Datastores | Connection objects to Azure storage services. | Use when jobs need governed access to data sources. | A datastore is a pointer, not the data itself. |
| Azure ML Data Assets | Versioned data references in workspace catalog. | Use for reproducible training and lineage tracking. | Using raw storage paths loses version guarantees. |
| MLTable | Tabular schema layer over one or more files. | Use when consistent tabular ingestion is required. | It does not transform quality by itself; schema only. |
| Automated ML (AutoML) | Managed service for automatic model/parameter exploration. | Use for fast baselines and candidate model discovery. | AutoML still needs correct metric and validation setup. |
| Azure ML Designer | Low-code visual authoring for ML workflows. | Use for prototype pipelines with minimal coding. | It is less flexible than fully custom script pipelines. |
| MLflow in Azure ML | Tracking/logging stack integrated with Azure ML runs. | Use to log params, metrics, artifacts, and models. | Missing metric name alignment breaks sweep objectives. |
| Azure ML Model Registry | Versioned model catalog inside workspace/registry. | Use to promote trained models into deployment lifecycle. | Registering a model is not the same as deploying it. |
| Responsible AI Dashboard | Azure tooling for fairness, explanations, and errors. | Use during model assessment before promotion. | It supports analysis; it does not auto-fix issues. |
| Fairlearn | Fairness measurement/mitigation library. | Use to quantify disparities across cohorts. | Fairness metric selection depends on scenario goals. |
| InterpretML / SHAP tooling | Explainability libraries for local/global feature impact. | Use to understand and communicate model behavior. | High importance is correlation, not guaranteed causation. |
| Azure Synapse Spark (attached) | Distributed Spark compute attachable to Azure ML. | Use for large-scale interactive wrangling in notebooks. | Spark attachment does not replace AML job orchestration. |
| Azure ML Managed Feature Store | Managed feature definitions and retrieval infrastructure. | Use for reusable, governed, train/serve-consistent features. | Feature store is not automatic feature engineering magic. |
| Managed Online Endpoints | Real-time model serving endpoint type in Azure ML. | Use for low-latency synchronous inference APIs. | Endpoint creation alone does not validate payload schema. |
| Batch Endpoints | Asynchronous bulk scoring endpoint type in Azure ML. | Use for high-volume scheduled/offline inference. | Not suitable for low-latency interactive chat calls. |
| Azure Monitor / Log Analytics | Observability platform for metrics, logs, alerts. | Use for job/endpoint health, capacity, and alerting. | AML run logs and platform metrics are complementary. |
| Azure AI Foundry | Azure portal experience for building AI apps/flows. | Use for LLM app design, model selection, and evaluation workflows. | Foundry UX unifies tools; resources still live in Azure services. |
| Azure AI model catalog | Catalog of deployable foundation and partner models. | Use to shortlist candidate models by capability and constraints. | Benchmarks guide selection but are not your final validation. |
| Azure OpenAI Service | Managed access to OpenAI models on Azure. | Use for chat/completions/embeddings with enterprise controls. | Deployment name is not the same as model family/version. |
| Playground (Azure OpenAI/Foundry) | Interactive prompt testing interface. | Use for fast manual validation and parameter tuning. | Playground success does not equal production robustness. |
| Prompt Flow SDK | Framework for defining multi-step prompt/tool chains. | Use for structured LLM orchestration and evaluation. | It organizes logic; it does not improve prompts automatically. |
| Azure AI Search | Search service with lexical/semantic/vector capabilities. | Use as index store and retriever in RAG systems. | Vector index quality depends on chunking and embeddings upstream. |
| Azure AI Document Intelligence | OCR/structure extraction from complex documents. | Use to convert PDFs/forms into usable text for RAG prep. | It extracts content; it does not handle retrieval ranking. |
| Azure Cosmos DB with vector indexing | Operational database option supporting vector search. | Use when app data and vector retrieval should co-reside. | Not every Cosmos tier/config supports vector features equally. |
| GitHub or Azure DevOps Repos | External source control systems used with Azure ML. | Use for code versioning and run-to-commit traceability. | Azure ML integrates with Git; it does not host Git natively. |
