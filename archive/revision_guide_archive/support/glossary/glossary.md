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
| Spot (low-priority) node | Discounted VM capacity that can be evicted. | Useful for cost savings when interruption is acceptable. | 1.1.2 |
| Distributed training | Training one model across multiple nodes/workers. | Needed for large models/data and affects job configuration. | 1.1.2, 3.1.2 |
| Workspace | Top-level Azure ML container for assets and runs. | All lifecycle operations depend on correct workspace setup. | 1.2.1 |
| RBAC | Role-based access control for permissions on resources. | Common exam trap in security and collaboration scenarios. | 1.2.1 |
| Datastore | Workspace connection definition to external storage. | Wrong datastore auth/path causes job data failures. | 1.2.2, 3.1.1 |
| Data asset | Versioned data reference used in jobs and pipelines. | Enables reproducibility and safer retraining. | 1.1.1, 1.2.2, 3.1.1 |
| MLTable | Declarative schema for tabular data over files. | Standard way to make data consumable across jobs/tools. | 1.1.1, 2.1.3, 3.2.3 |
| Compute instance | Single-user dev VM for notebooks and terminal work. | Best for interactive development, not autoscaled training. | 1.1.2, 1.2.3, 2.2.1 |
| Compute cluster (AmlCompute) | Autoscaling multi-node compute target for jobs. | Core primitive for scalable training and pipelines. | 1.1.2, 1.2.3, 3.1.2 |
| Git traceability | Linking runs/models to commit SHA and branch state. | Critical for reproducibility and auditability questions. | 1.2.4 |
| Automated ML (AutoML) | Service that tests model/parameter options automatically. | Fast baseline and benchmark option for many task types. | 1.1.3, 2.1.1-2.1.5 |
| Featurization | AutoML preprocessing/feature transforms before training. | Configuration affects fairness, accuracy, and comparability. | 2.1.4 |
| Ensemble model | Combined predictions from multiple models. | Can improve score but may reduce interpretability. | 2.1.1, 2.1.4 |
| Primary metric | Single metric used to rank/tune candidate runs. | Wrong metric leads to selecting the wrong model. | 2.1.1, 2.3.3 |
| Validation strategy | How model quality is estimated during training/tuning. | Bad strategy causes misleading performance estimates. | 2.1.4, 2.2.6 |
| Cross-validation | Repeated train/validate splits across folds. | Improves robustness when data is limited or noisy. | 2.1.4, 2.2.6 |
| Fairness | Similar model performance across relevant groups. | Required for responsible AI and production readiness. | 2.1.5, 2.2.6, 3.3.4 |
| Explainability | Ability to understand model behavior and predictions. | Needed for trust, debugging, and compliance. | 2.1.5, 2.2.6, 3.3.4 |
| MLflow run | Unit of tracked execution with params/metrics/artifacts. | Foundation for experiment comparisons and lineage. | 2.2.5, 3.1.4 |
| Artifact | File output logged from a run (model, plot, report). | Artifacts are evidence for evaluation and deployment. | 2.2.5, 3.1.4, 3.3.1 |
| Hyperparameter tuning | Automated search over model parameter values. | Often produces major gains over default settings. | 2.3.1-2.3.4 |
| Sampling method | Strategy for selecting trial configurations. | Drives quality/cost trade-offs in tuning. | 2.3.1 |
| Search space | Allowed parameter values/ranges for tuning. | Defines what the optimizer can and cannot discover. | 2.3.2 |
| Early termination policy | Rule to stop weak trials before completion. | Saves cost/time but can prematurely stop late improvers. | 2.3.4 |
| Bandit policy | Stops runs outside a configured slack from best. | Commonly tested as a practical pruning policy. | 2.3.4 |
| Median stopping | Stops runs performing worse than median baseline. | Good default when many parallel trials are running. | 2.3.4 |
| Command job | Azure ML job executing a script/command remotely. | Core workload unit for training and scoring scripts. | 3.1.6 |
| Environment | Runtime definition (image + dependencies) for a job. | Reproducibility and package compatibility depend on it. | 3.1.3 |
| Curated environment | Microsoft-maintained environment image in Azure ML. | Reduces setup risk and image build time. | 3.1.3 |
| Job parameter | Runtime argument injected into training/inference script. | Enables reuse, sweeps, and cleaner pipeline design. | 3.1.5 |
| Pipeline component | Reusable step with declared inputs/outputs. | Supports modular orchestration and versioned reuse. | 3.2.1 |
| Pipeline | Directed workflow of connected components/jobs. | Standard pattern for repeatable ML operations. | 3.2.2 |
| Pipeline caching | Reusing unchanged step outputs on reruns. | Speeds iteration and reduces compute spend. | 3.2.2, 3.2.5 |
| MLmodel file | MLflow metadata file describing model flavor/schema. | Needed to understand packaging and serving behavior. | 3.3.1 |
| Model signature | Explicit input/output schema for an MLflow model. | Prevents payload mismatches at deployment time. | 3.3.1 |
| Feature store | Managed repository of reusable engineered features. | Reduces duplication and improves train/serve consistency. | 2.2.4, 3.3.2 |
| Point-in-time join | Feature lookup using only values known at event time. | Prevents leakage from future information. | 2.2.4 |
| Feature retrieval spec | Saved definition of how features were fetched. | Enables reproducibility and model-feature lineage. | 3.3.2 |
| Model registry | Versioned catalog of trained models and metadata. | Central handoff point from training to deployment. | 2.1.5, 3.3.3 |
| Prompt engineering | Improving outputs by refining instructions/context. | First optimization approach before heavier methods. | 4.1.4, 4.2.1 |
| Prompt variant | Alternative phrasing/structure for same task. | Supports controlled A/B comparison of prompts. | 4.2.2 |
| Prompt template | Prompt pattern with placeholders for dynamic values. | Improves consistency and maintainability at scale. | 4.2.3 |
| Prompt flow | Multi-step orchestration for LLM + tools logic. | Enables repeatable, testable prompt pipelines. | 4.2.4, 4.2.5 |
| Tracing | Capturing step-by-step flow inputs/outputs/latency. | Essential for debugging and evaluating LLM flows. | 4.2.5 |
| RAG (Retrieval-Augmented Generation) | Answering with retrieved external context plus an LLM. | Reduces hallucination and adds domain grounding. | 4.1.4, 4.3.1-4.3.4 |
| Chunking | Splitting source docs into retrieval-sized units. | Strongly affects retrieval relevance and answer quality. | 4.3.1 |
| Embedding | Numeric vector representation of text semantics. | Powers vector similarity retrieval in RAG. | 4.3.1-4.3.3 |
| Vector search | Nearest-neighbor lookup over embeddings. | Core retrieval mechanism in modern RAG systems. | 4.3.2, 4.3.3 |
| Hybrid search | Combining lexical and vector retrieval signals. | Often improves precision/recall over pure vector search. | 4.3.3 |
| Fine-tuning | Updating model weights on task-specific examples. | Useful when prompting/RAG are not enough. | 4.1.4, 4.4.1-4.4.4 |
| Base model | Starting pretrained model used for optimization/fine-tuning. | Base choice drives quality, cost, and feasibility. | 4.4.2 |
| Overfitting | Model learning training-specific noise, not general signal. | Key risk during fine-tuning and repeated tuning. | 4.4.3, 4.4.4 |
| Content filter | Safety control that blocks/flags risky prompts/responses. | Important for compliance and production behavior. | 4.1.3, 4.4.4 |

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
