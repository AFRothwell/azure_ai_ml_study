# Glossary

## Terms

### Structured data
Data organized with fixed columns and predefined types, typically stored in relational tables, CSV files, or databases. In Azure ML, structured data determines which preprocessing steps and feature transformations are appropriate, and directly affects model input compatibility and training efficiency. This contrasts with semi- and unstructured data by having explicit schema constraints that enable direct statistical operations.

### Semi-structured data
Data that has organizational tags or keys (like JSON objects or XML hierarchies) but lacks fixed table schemas. Processing semi-structured data requires custom parsing logic to extract relevant fields before modeling, making the transformation effort typically higher than with structured data but lower than with fully unstructured formats. This format is common in logs, APIs, and document stores.

### Unstructured data
Data without predefined schema, such as raw text, images, audio, or video. Before feeding unstructured data to models, you must typically apply domain-specific preprocessing: text requires tokenization and embedding, images need resizing and normalization, and some forms require manual or automatic labeling. The feature extraction step is often the bottleneck when working with unstructured data.

### Dataset split
The division of your data into separate train, validation, and test sets to enable proper model evaluation. The train set builds the model, validation set tunes hyperparameters and detects overfitting during development, and the test set provides a final unbiased performance estimate. Correct splitting prevents data leakage and ensures your evaluation actually reflects real-world generalization.

### Data preprocessing
The step of cleaning and transforming raw data into a form suitable for model training. Preprocessing includes handling missing values, normalizing ranges, encoding categorical variables, and removing outliers. Errors during preprocessing are often the root cause of poor model quality or irreproducible results, so careful documentation and validation of preprocessing pipelines is critical.

### Feature engineering
The process of creating new, more informative input variables by combining or transforming existing raw fields. Well-engineered features often have more impact on model performance than the choice of algorithm, so investing time here can yield higher returns than algorithm tuning. Examples include deriving ratios, temporal aggregations, or domain-specific transformations.

### Compute specification
The declaration of computational requirements for a job: CPU count, GPU type, memory amount, and storage size. Underspecifying compute causes out-of-memory failures or extreme slowness, while overspecifying wastes budget; getting this right requires understanding both the data size and model complexity. Azure ML enforces these specifications through VM size selection.

### VM SKU
The Azure virtual machine size family and tier (e.g., Standard_D2s_v3) chosen for a workload. The SKU selection directly controls performance characteristics, concurrent capacity, and cost, making it a key decision point in compute planning. Different skus offer trade-offs between CPU, memory, and GPU resources tailored to different workload profiles.

### Distributed training
Training a single model in parallel across multiple compute nodes or GPUs to reduce wall-clock time for large models or datasets. This requires special handling in your training script (data parallelism) or careful model splitting (model parallelism), and affects how you structure your compute cluster and logging. Azure ML handles much of the orchestration, but coordination and communication overhead must be factored into the design.

### Workspace
The top-level container in Azure ML that holds all your project assets: data, compute, models, pipelines, and experiment runs. Creating a workspace establishes authentication, networking, and storage configuration that all downstream operations depend on, so workspace setup errors propagate to all subsequent work. The workspace is also the unit of access control and billing.

### RBAC
Role-based access control system that grants permissions on Azure resources based on assigned roles (Contributor, Reader, Storage Blob Data Contributor, etc.). RBAC confusion is a common source of unexpected permission failures in team ML workflows, especially when managing datastores and model registries across projects. Proper RBAC design supports least-privilege access and team collaboration.

### Datastore
A workspace-level connection definition that links to external storage (blob containers, data lakes, databases) with appropriate authentication credentials. Incorrect datastore configuration—wrong path, stale credentials, or missing permissions—is a frequent cause of job failures that appear to be about data when they're actually connectivity problems. Datastores abstract storage details from your job code for portability.

### Identity-based auth
An authentication model using managed identity or Entra ID credentials that avoids storing explicit secrets in code. This approach is more secure and maintainable than credential-based auth, supporting least-privilege design by granting fine-grained permissions through identity rather than shared keys. Azure ML compute instances and managed identities enable this pattern seamlessly.

### Credential-based auth
An authentication model using explicit keys, SAS tokens, or service principal secrets to authorize access. While less secure than identity-based approaches, credential-based auth is sometimes necessary when connecting to systems that don't support managed identities. Careful secret management (using Key Vault) and regular rotation are essential when using this pattern.

### Data asset
A versioned reference to a dataset that can be used across jobs and pipelines, stored as metadata in the workspace rather than duplicating raw data. Data assets enable reproducibility by recording exactly which version of data was used in each run, and provide a central inventory of available datasets. This versioning support is crucial for retraining scenarios.

### MLTable
A declarative YAML schema that describes how tabular data is structured across multiple files or storage paths, independent of storage format details. MLTable is the standard way to expose data for consumption by Azure ML jobs and AutoML, providing a contract between data producers and consumers. This abstraction reduces downstream brittleness.

### Compute instance
A single-user, on-demand virtual machine attached to your workspace for interactive notebook work and development. Compute instances are suited for exploration, coding, and debugging but not for production training, which should use compute clusters. They provide SSH and Jupyter access and integrate directly with VS Code.

### Compute cluster (AmlCompute)
A multi-node pool that automatically scales up and down based on job demand, serving as the core target for distributed training and batch inference. AmlCompute policies handle autoscaling, node management, and networking, abstracting away infrastructure details. This is the standard production compute target for repeatable, scalable workloads.

### Autoscale
Automatic adjustment of compute resource count based on pending jobs and configured thresholds, enabling cost efficiency by spinning down idle nodes. Autoscale policies can be configured per cluster with parameters like minimum/maximum nodes and idle time before shutdown. Understanding autoscaling behavior is important when coordinating multiple job submissions.

### Instance count
The number of compute nodes allocated to a single job, directly determining parallelism and wall-clock training time. More instances reduce training time but increase communication overhead and may not scale linearly—diminishing returns often kick in beyond 8–16 nodes depending on workload. Choosing the right count requires balancing speed against cost and overhead.

### Git traceability
The practice of linking every training run and model to its exact source code commit (via SHA hash) and git branch, enabling perfect reproducibility. Without commit linking, you cannot deterministically rerun a model's training pipeline, making debugging and governance difficult. Azure ML captures this when runs are submitted from a git repository.

### Commit SHA
A 40-character hexadecimal hash that uniquely identifies a specific snapshot of code at a point in git history. For ML reproducibility, the commit SHA is the gold standard identifier: given the SHA, you can retrieve the exact code, data references, and hyperparameters used. This is far better than informal descriptions like "the version on Tuesday."

### Automated ML (AutoML)
Azure's service that automatically searches over model types (regression, classification, time series) and hyperparameter choices to find a strong candidate model. AutoML is a fast way to establish a performance baseline and benchmark for a new problem, though the resulting models still require interpretation and evaluation. It works best with structured tabular data.

### Featurization
The automatic preprocessing pipeline that AutoML applies before training, including normalization, categorical encoding, and feature selection. Featurization configuration affects not just accuracy but also fairness (by changing what the model sees) and comparability across runs. Disabling featurization gives you full control but requires more manual preprocessing.

### Ensemble model
A model created by combining predictions from multiple trained base models, often weighting their outputs or using voting to produce a final prediction. Ensembles typically improve accuracy beyond any single model, but at the cost of slower inference and reduced interpretability. AutoML often produces ensemble models by default.

### Primary metric
The single metric (accuracy, AUC, RMSE, etc.) that AutoML and hyperparameter tuning use to rank candidate runs and select the "best" model. Choosing the wrong primary metric is a frequent cause of selecting technically high-scoring models that fail on actual business objectives. The choice must align with your actual problem goal.

### Metric alignment
The process of ensuring that the metric you optimize during training matches what actually represents success in your business or evaluation context. A model optimized for accuracy might fail when minority class precision is critical, or a model optimized for RMSE might be useless if the error distribution is skewed. Misalignment often goes unnoticed until deployment.

### Goal direction
Whether the primary metric should be maximized or minimized during tuning. Setting this incorrectly inverts the entire search—maximizing when you should minimize will select the worst candidates. Azure ML requires you to specify this explicitly to prevent this class of error.

### Learning rate
The step size parameter controlling how aggressively weights are updated during gradient-based optimization. A learning rate that's too high causes the training loss to diverge or oscillate wildly, while one that's too low can cause training to stall with minimal progress. Scheduling the learning rate (reducing it over time) is a common advanced technique.

### Trial budget
The maximum number of AutoML or hyperparameter tuning trials allowed, or the maximum wall-clock time for search. Setting a sufficient budget ensures the search explores promising regions, but insufficient budget forces compromise between exploration and cost. This is a direct lever for controlling time and expense.

### Accuracy
The fraction of total predictions that are correct, calculated as (true positives + true negatives) / total predictions. While intuitive, accuracy can be misleading when classes are imbalanced: a model predicting everyone as negative might achieve 95% accuracy in a dataset with 95% negative examples, while completely failing for the positive class. For imbalanced problems, use precision, recall, or F1 instead.

### Precision
The fraction of predicted positive instances that were actually positive: TP / (TP + FP). Precision is the right metric when false positives are costly—for example, in fraud detection where false alarms waste investigation resources. High precision means when the model predicts positive, it's usually right.

### Recall
The fraction of actual positive instances that the model successfully identified: TP / (TP + FN). Recall is critical when missing positives is dangerous—for example, in disease screening where missing a positive case harms the patient. High recall means the model catches most positives, though it may have false positives.

### F1 score
The harmonic mean of precision and recall (2 × precision × recall / (precision + recall)), providing a single metric that balances both concerns. F1 is more informative than accuracy for imbalanced classification and is often more aligned with real objectives than either precision or recall alone. It's a standard choice when you care about both false positives and false negatives.

### AUC (ROC-AUC)
The area under the receiver operating characteristic curve, measuring ranking quality across all possible classification decision thresholds from 0 to 1. AUC is particularly valuable for imbalanced datasets because it's unaffected by class distribution, and ranges from 0.5 (random) to 1.0 (perfect ranking). It's one of the most robust ways to compare classifiers.

### MSE
Mean squared error (average of squared differences between predictions and actual values), commonly used as a regression loss function and evaluation metric. MSE penalizes large errors heavily due to the squaring, making it sensitive to outliers—a single large error can dominate the metric. It's the standard loss for many algorithms but not always the best for business evaluation.

### RMSE
Root mean squared error, which is the square root of MSE expressed in the original target units, making it easier to interpret. If your target is house prices in dollars, RMSE of 50,000 means predictions are off by about $50K on average. RMSE is preferred over MSE for communicating error magnitude to non-technical stakeholders.

### MAE
Mean absolute error (average absolute difference between predictions and actuals), more robust to outliers than MSE because it doesn't square errors. A single extreme outlier has less influence on MAE, making it useful when your data contains occasional legitimate extremes. MAE is directly interpretable as the average prediction error in original units.

### R²
The coefficient of determination, expressing what fraction of target variance the model explains: 1 - (residual SS / total SS). R² ranges from 0 to 1 (or can be negative for very poor models), with 1.0 meaning perfect fit and 0 meaning the model is no better than predicting the mean. It's a quick sanity check but shouldn't be used as an optimization target without care.

### MAPE (and sMAPE)
Mean Absolute Percentage Error: the average of absolute percentage deviations between predictions and actual values. MAPE is natural for business forecasting where relative error matters more than absolute error—a 10% error looks the same whether the value is 100 or 1,000,000. Symmetric MAPE (sMAPE) addresses MAPE's asymmetry around zero.

### mAP
Mean Average Precision, the standard metric for object detection and retrieval ranking tasks, averaging precision at different recall levels. mAP@0.5 (strict IoU threshold) is stricter than mAP@0.75, and these different thresholds often appear in detection benchmarks. Understanding which threshold is used is critical when comparing model results.

### Validation strategy
The overall approach for evaluating model quality during development: how you partition data, how many times you validate, and whether you resplit between trials. A poor strategy (e.g., validating on the test set repeatedly) leads to overoptimistic performance estimates that don't generalize. Good strategy goes beyond simple train/test split.

### Cross-validation
A technique that repeatedly partitions data into train/validation fold pairs, training on K-1 folds and validating on the remaining fold, then averaging results. Cross-validation increases robustness when data is limited or naturally noisy, though it's computationally more expensive than a single split. It's the gold standard for small datasets.

### Train/validation split
The initial division of data into a training set (used to fit the model) and a validation set (used to monitor performance and select hyperparameters). A typical split is 80/20 or 70/30, though the right ratio depends on dataset size and noise. This split is essential to detect overfit before encountering the test set.

### Validation loss trend
The sequence of validation loss values as training progresses epoch by epoch, which reveals whether the model is improving, plateauing, or starting to overfit. Validation loss that increases while training loss decreases is the classic overfitting signal. Plotting both curves together is a diagnostic essential.

### Data leakage
A failure in the training setup where information that wouldn't be available at real prediction time is accidentally used during training. Data leakage produces artificially high training and validation scores that collapse at test time or in production. Examples include using the target variable in preprocessing, or using global statistics computed on the full dataset.

### Data profiling
Quick statistical and structural checks on a dataset before modeling: distributions, null counts, cardinality, correlations, and schema validation. Data profiling catches obvious issues (100% nulls in a column, unexpected data types, extreme skew) before expensive modeling work begins. This is a critical first step that's often skipped.

### Missing-value handling
The explicit strategy for dealing with null or empty values in features: drop rows, forward-fill, impute with mean/median, or use model-based methods. Poor missing-value handling causes unstable metrics, introduces bias into models, or silently reduces effective sample size. The right strategy depends on the missingness mechanism and domain context.

### Confusion matrix
A table showing predicted vs. actual class labels for all test instances, organized as TP, FP, FN, and TN cells. A confusion matrix reveals which classes are confused with each other and by how much, exposing class-specific errors hidden by aggregate metrics like accuracy. Inspecting it is essential for understanding classifier behavior.

### Residual plot
A scatter plot of prediction errors (residuals) against predicted values or actual values in regression, used to detect systematic patterns. A good residual plot shows random scatter around zero; patterns (funnel shape, curves, clusters) signal bias, heteroscedasticity, or missing nonlinear terms. This visual inspection is a standard diagnostic step.

### Fairness
The degree to which a model performs similarly and equitably across relevant demographic groups or population segments. Fairness is a multifaceted concept in ML involving definitions like demographic parity, equalized odds, and calibration, each with different implications for real-world fairness. Responsible deployment requires proactive fairness evaluation beyond standard metrics.

### Disparity
A quantified performance gap between cohorts or groups, such as differing error rates across gender, race, or geographic region. Disparity metrics operationalize fairness concerns by converting qualitative concerns into measurable numbers. Identifying and reducing disparity is an iterative feedback loop in responsible ML development.

### Error analysis
A structured investigation into where and why a model's predictions are wrong, grouping errors by feature values, cohorts, or problem type. Rather than accepting poor overall metrics, error analysis asks "which subgroups fail?" and "what do the failures have in common?" This can lead to targeted improvements or necessary scope limitations for deployment.

### Explainability
The quality of being able to understand why a model makes a particular prediction or behaves as it does. Explainability serves multiple purposes: building user trust, debugging failures, complying with regulations (like GDPR right to explanation), and identifying biases or unreliable patterns. No single technique (SHAP, LIME, etc.) provides complete explainability for all use cases.

### Feature importance
A ranking or score indicating the relative influence of each input feature on the model's predictions. Feature importance helps with model debugging (is the model using the right signals?), stakeholder interpretation, and feature selection. Different techniques (permutation, gain-based, etc.) sometimes rank features differently, so understanding the method matters.

### SHAP value
A per-feature contribution estimate for a specific prediction, derived from cooperative game theory and indicating how much each feature pushed the prediction away from the base value. SHAP values are model-agnostic, theoretically principled, and provide both local (per-prediction) and global (per-feature) explanations. Computing SHAP values can be computationally expensive for large models.

### LIME explanation
A local surrogate explanation that fits a simple interpretable model (like linear regression) to the region around a single prediction to approximate the complex model's local behavior. LIME is fast and intuitive but approximates only locally and can be unreliable if the simple surrogate doesn't actually match the model locally. It's useful as a complementary technique to SHAP.

### Cohort analysis
A systematic comparison of model performance across defined subgroups or segments, such as by age, region, or account status. Cohort analysis reveals hidden performance variation that aggregate metrics mask, enabling targeted improvements and identifying fairness issues. It's a structured way to operationalize fairness and risk assessment.

### MLflow run
A single unit of tracked execution recorded in MLflow, capturing parameters, metrics, artifacts (outputs), and metadata. Each run is immutable and uniquely identifiable, serving as the foundation for comparing experiments and reconstructing what happened. Runs are organized into experiments for logical grouping.

### Run
A single recorded execution of a training job, data preprocessing step, or inference batch in Azure ML, logged with timestamps, metrics, outputs, and status. Runs are the atomic unit for troubleshooting (looking at logs), evaluation (checking metrics), and reproducibility (rerunning with the same parameters). The run history is your audit trail.

### Artifact
An output file logged from a run or job: a trained model, evaluation plot, report, or any other file you want to preserve. Artifacts are stored separately from metrics and logs, enabling you to associate rich outputs (images, models, data files) with runs. Artifact management is crucial for reproducibility and audit.

### Artifact path
## Shorthand
Storage location where run or job outputs are written.
Important because wrong paths break downstream step inputs and reproducibility.

## Longhand
Artifact path is the concrete filesystem or datastore location where a job writes outputs that later steps read. In Azure ML pipelines, downstream components usually expect a specific output contract, so a path mismatch causes missing-input failures even when the upstream step "completed."

Common path failures include:

- writing to a local temp folder instead of the declared output binding
- changing folder names without updating downstream references
- mixing mounted paths and URI paths inconsistently across components

When debugging, verify that the produced artifact path matches the pipeline output binding and that downstream steps consume the same resolved location.

```id="artifact-path-example"
preprocess_step -> outputs/cleaned_data/
train_step      -> inputs/cleaned_data/  (must match upstream output contract)
```

### Input binding
The mechanism that maps job or pipeline step inputs (parameters, data) into command-line arguments, environment variables, or file paths that the job script consumes. Correct input binding ensures passed values reach scripts reliably; incorrect binding causes mismatched parameter values or missing data references. This is essential for composable pipeline design.

### Job lifecycle
## Shorthand
The ordered state transitions of a submitted job (queued, running, completed, failed) that tell you where execution risk or delay is occurring.

## Longhand
Job lifecycle describes how an Azure ML job moves from submission to terminal outcome. The key value is operational diagnosis: each state implies a different control point. For example, a long queue duration usually points to compute capacity or scheduling constraints, while a `failed` state requires log and dependency triage rather than scaling changes.

Lifecycle awareness also supports governance and reproducibility. If teams cannot consistently explain state transitions for promoted runs, incident investigations become slower and release confidence drops.

Common mistake: treating all non-success runs as “model problems.” In practice, many failures are orchestration, environment, or data-access issues that are visible early through lifecycle state evidence.

### Default value
A fallback parameter value automatically used if no explicit value is provided, enabling optional configuration while keeping component interfaces stable. Defaults allow older pipelines to continue working even when new parameters are added, but can hide breaking changes if not used carefully. Well-chosen defaults are crucial for usability.

### Hyperparameter tuning
Automated search over a space of hyperparameter configurations to find settings that optimize a specified metric. Tuning discovers combinations that domain knowledge might miss, making it especially valuable for complex models or large parameter spaces. The search method (grid, random, Bayesian) and budget determine what's discoverable.

### Sampling method
The strategy used to select which hyperparameter configurations to evaluate during tuning, such as grid search, random sampling, or Bayesian optimization. The sampling method directly affects the quality of results and computational cost—random sampling is fast but inefficient, while Bayesian optimization is smart but complex. Each method has different trade-offs.

### Search space
The set of allowed parameter names, ranges, and types that the tuning optimizer can explore. A poorly defined search space (too large, includes irrelevant parameters) wastes budget on bad configurations, while too-narrow space misses good options. Defining search space requires balancing domain knowledge against computational budget.

### Early termination policy
A rule that stops unpromising trials before completion to save compute cost and time, such as bandit policy (stop if far below best) or median stopping (stop if below median). Early termination is valuable for budget efficiency but risks terminating slow-starters that would eventually improve. Evaluation frequency controls whether termination is aggressive or lenient.

### Evaluation interval
The frequency (in epochs, minutes, or iterations) at which early termination policies check performance and decide whether to stop a trial. More frequent evaluation catches failures faster but adds overhead; less frequent evaluation gives slow starters more time but misses optimization opportunities. This is a practical tuning dial.

### Bandit policy
An early termination policy that stops any trial performing below the best trial by more than a configured slack percentage or absolute amount. Bandit policy is simple to understand and often effective, though it assumes relative performance remains stable across training. It's a reasonable default when stopping criteria aren't domain-specific.

### Median stopping
An early termination policy that stops trials performing worse than the median of completed trials at the same step. Median stopping is a good default when running many parallel trials and you want to avoid outliers without strict comparison to the best. It's more aggressive than bandit but less harsh.

### Command job
## Shorthand
The standard Azure ML execution unit for running scripts with controlled inputs, parameters, environment, and compute.

## Longhand
A command job is the primary way to run reproducible training, preprocessing, and evaluation workloads in Azure ML. It binds script entry points to versioned inputs, explicit parameters, and a defined runtime environment. For example, the same command job definition can be rerun across environments while preserving comparable behavior, because compute target, dependency context, and arguments are captured as part of job metadata.

This makes command jobs central to CI/CD promotion and rollback confidence: teams can trace exactly what ran and why a result changed.

Common mistake: using ad hoc notebook-only execution for production decisions, which weakens lineage and makes controlled reruns difficult.

### Environment
## Shorthand
A versioned runtime contract (image + dependencies) that makes job execution deterministic and portable.

## Longhand
In Azure ML, an environment defines the execution context for a job: base image, package set, and runtime compatibility. It is a reproducibility control, not just a setup convenience. For example, if two training runs use the same environment version and the same inputs, observed differences are more likely to reflect true code or data changes rather than hidden dependency drift.

Environments also improve rollback reliability because you can redeploy known-good runtime versions instead of rebuilding from memory.

Common mistake: editing dependencies interactively before runs and assuming behavior is equivalent to a registered environment version. That creates mutable state and weak audit evidence.

### Environment isolation
The practice of containerizing job dependencies (Python packages, system libraries) separately from the host machine and global environment. Isolation prevents version conflicts and ensures a job runs identically whether executed locally, on shared compute, or years later. This is a cornerstone of reproducibility.

### Dependency pinning
## Shorthand
Locking exact dependency versions so repeated runs resolve to the same package graph.

## Longhand
Dependency pinning means specifying exact versions (and ideally lockfile-backed transitive resolution) in environment definitions. This prevents runtime variance caused by upstream package changes. For example, replacing `pandas>=1.0` with a pinned version and lock metadata can eliminate hard-to-debug metric drift between runs created on different days.

Pinning is especially important for promotion gates and rollback drills, where teams must prove that runtime context is stable and evidence-backed.

Common mistake: relying on “latest compatible” resolution during execution. Even small transitive updates can alter behavior, latency, or numeric outputs and undermine reproducibility claims.

### Curated environment
Pre-built, Microsoft-maintained Docker images in Azure ML registries containing common ML stacks (PyTorch, Scikit-learn, TensorFlow, etc.). Curated environments save setup time and are validated by Microsoft, reducing the risk of subtle compatibility issues. Use curated environments when available unless you need custom packages.

### Job parameter
A named, typed value passed into a job at submission time, typically exposed as a command-line argument or environment variable in the job script. Parameters enable job reuse: the same job code runs with different hyperparameters, data paths, or configurations without editing the script. Parameter typing helps catch mismatches early.

### Pipeline component
A reusable, versioned step in an Azure ML pipeline with formal inputs, outputs, and a runnable specification. Components enable modularity and shareability—once defined, a component can be versioned, reused across pipelines, and composed with other components. This supports clean orchestration and team collaboration.

### Interface contract
The formal specification of a component's inputs (names, types, descriptions) and outputs, establishing what consumers can expect. A clear contract prevents downstream failures from mismatched expectations: if the contract specifies "output_model.pkl", consumers rely on that. Contract violations break pipelines at runtime.

### Component versioning
## Shorthand
Immutable versions of reusable pipeline steps.
Important because new changes should not break pipelines that depend on older behavior.

## Longhand
Component versioning means publishing each component change as a new immutable version, instead of editing one shared mutable definition. Pipelines can pin to a known-good version while newer pipelines adopt updated versions after validation.

This protects reliability in team environments:

- `v1` remains stable for production runs
- `v2` can introduce new parameters or logic
- rollback is immediate by re-selecting the earlier version

Without versioning, a "small update" to one component can silently alter behavior across many pipelines.

```id="component-versioning-example"
feature_builder:v1 -> prod pipeline
feature_builder:v2 -> staging pipeline
```

### Pipeline
A directed acyclic workflow in Azure ML that connects components or jobs with data and control dependencies. Pipelines enable complex, repeatable workflows: data preprocessing, model training, evaluation, and deployment can be orchestrated as a single reproducible unit. Pipelines serve as the abstraction for production ML operations.

### Pipeline parameter
A configuration value (string, number, path) defined at the pipeline level and passed to one or more component steps. Pipeline parameters enable flexibility: submit the same pipeline with different data paths, model types, or hyperparameters without redefining step details. This supports parameterized data processing.

### Pipeline caching
The ability of a pipeline to reuse outputs from prior runs of unchanged steps, skipping recomputation. Caching dramatically speeds iteration during development: if you only changed downstream components, upstream computation isn't repeated. Caching requires deterministic steps and careful cache invalidation logic.

### Cache reuse
## Shorthand
Pipeline behavior that reuses prior compatible step results.
Important because great for speed, but can mask expected reruns if not understood.

## Longhand
Cache reuse occurs when Azure ML detects that a step's effective inputs and configuration have not changed, so it reuses previously produced outputs instead of executing the step again. This reduces cost and runtime for iterative workflows.

Use cache reuse deliberately:

- good for deterministic preprocessing and stable feature generation
- risky if you expected a rerun after changing data location, config, or code outside the tracked inputs

If results look stale, force recomputation by invalidating cache conditions (for example, update the input version or disable reuse for that step).

```id="cache-reuse-example"
Run 1: step_A (executes) -> output_v1
Run 2: step_A (reused)   -> output_v1
```

### MLmodel file
The metadata file (in YAML format) in an MLflow model directory that describes the model's type (flavor), entry points, and schema. The MLmodel file tells serving systems how to load and invoke the model; without it or with corrupted contents, serving systems can't load the model. It's a critical part of model packaging.

### Model signature
The formal specification in an MLflow model describing expected input fields/types and output fields/types for inference. The signature enables serving systems to validate inputs before scoring, catching mismatches (wrong columns, wrong data types) that would otherwise cause runtime errors. Signature enforcement is a critical safety feature.

### Input schema
The expected structure of data fed into a model for inference: column names, data types, and sometimes constraints. The input schema acts as a contract: if inference data doesn't match, scoring fails. Specifying and validating schema is especially important in production to catch breaking changes in data pipelines.

### Output schema
The expected structure of model predictions: column names, data types, and value ranges. Output schemas enable downstream systems to parse and validate predictions reliably. Understanding output schema is crucial when integrating model predictions into business applications.

### Feature store
A managed repository that stores pre-computed, versioned engineered features for reuse across training and inference. A feature store reduces duplication (no need to recompute features for each model), improves train/serve consistency (same features at training and serving), and enables governance. Feature stores are especially valuable in teams with many models.

### Point-in-time join
A feature retrieval technique that uses only data available at a specific moment in time to avoid future information leaking into training. Point-in-time joins are essential for time-series models to prevent look-ahead bias: a model trained with tomorrow's features would have artificially high validation metrics but fail in production. This is a technical requirement for fair evaluation.

### Feature retrieval spec
A saved specification of how features were fetched—which feature store tables, which join keys, aggregation methods, and time windows. Retrieval specs enable reproducibility: storing specs with trained models allows retraining with identical feature logic even years later. Specs also support governance and audit trails.

### Feature lineage
The complete trace from a trained model back through the features it used to the source data (tables, queries, aggregations) and transformation logic. Feature lineage is essential for impact analysis: when source data changes, you know which models are affected. It also supports debugging: if a model's performance drops, check if underlying feature logic changed.

### Model registry
A workspace-level versioned catalog of trained models with associated metadata (training parameters, metrics, lineage). The model registry is the central handoff point from training to deployment: models from the registry can be promoted to production, rolled back if issues arise, and audited for compliance. Registry organization directly impacts deployment velocity.

### Model version
A specific, immutable snapshot of a model registered under a model name, enabling safe comparison and rollout. Model versions let you maintain multiple generations in parallel (v1 in production, v2 in staging), enabling canary deployments and rollback support. Versions are the default unit of model governance.

### Promotion
The act of moving a model version from development toward production use, typically through defined stages (dev → staging → production) with criteria for each stage. Promotion workflows enforce quality gates: a model can't go to production without meeting fairness, latency, and accuracy standards. Proper promotion processes prevent hasty deployments.

### Reproducibility
## Shorthand
The ability to rerun ML workflows with controlled inputs and runtime context and obtain meaningfully comparable outcomes.

## Longhand
Reproducibility in production ML requires coordinated controls across code, data, environment, and execution metadata. It is not one setting; it is a governance posture. For example, a reproducible run should be traceable to commit SHA, versioned data references, pinned environment artifacts, and explicit job parameters so that reviewers can rerun or audit the same path later.

Strong reproducibility improves rollback safety and shortens incident triage because change causality is easier to isolate.

Common mistake: treating output similarity as enough evidence. Without lineage controls and immutable runtime definitions, “similar results” can hide untracked drift and weaken compliance confidence.

### Traceability
The capacity to connect model outputs back to the exact code revision (commit SHA), data version, hyperparameters, and environment used, forming an audit trail. Traceability is critical for compliance (regulatory audits), debugging (what changed?), and governance (is this production-safe?). Full traceability requires deliberate logging from the start.

### Prompt engineering
The process of iteratively refining instructions, examples, and context provided to an LLM to improve output quality. Prompt engineering is often the first optimization approach, requiring no model retraining and working immediately, though gains plateau and systematic methods are needed at scale. Good prompts combine clear task specification with relevant examples (few-shot prompting).

### Prompt variant
An alternative phrasing, structure, or set of examples for the same underlying task, used for A/B testing or exploration. Comparing prompt variants in controlled settings helps identify which instructions or examples improve performance. Variant comparison is a lightweight way to optimize before committing to heavier methods.

### Prompt template
A reusable prompt pattern with placeholders for dynamic values (like user input or retrieved documents), enabling consistent application of effective phrasing across many instances. Templates improve consistency and maintainability when running large numbers of inferences. Well-designed templates are a foundational practice in prompt engineering at scale.

### Prompt flow
A multi-step orchestration combining LLM calls, external tool invocations, branching logic, and data processing into a reproducible workflow. Prompt flows enable complex tasks like RAG pipelines, multi-turn reasoning, or tool-use agents to be defined, tested, and traced end-to-end. Flows make LLM applications reliable and debuggable.

### Tracing
The capture of detailed step-by-step data—inputs, outputs, and latency for each component—flowing through a prompt flow or LLM system. Tracing is essential for debugging: which node failed? where did data transform unexpectedly? Understanding latency bottlenecks also requires traces. Traces form the execution history for analysis.

### Execution trace
A chronological record of all nodes executed in a prompt flow, their inputs and outputs, and their duration. Execution traces enable post-hoc analysis: diagnosing why a flow produced an incorrect output, identifying the slow node in a latency-sensitive pipeline, or auditing what happened in a given run. Traces are the concrete event log.

### RAG (Retrieval-Augmented Generation)
An approach where an LLM answers questions by first retrieving relevant documents or snippets from external sources and then generating answers grounded in those sources. RAG reduces hallucination and enables LLMs to answer questions about domain-specific knowledge they weren't explicitly trained on. RAG is the bridge between general-purpose LLMs and specific organizational knowledge.

### Grounding
Constraining LLM outputs to be consistent with and supported by retrieved external sources of truth (documents, databases, knowledge bases). Grounding reduces fabricated information (hallucinations) by forcing the model to justify claims with evidence. Grounding is an enforcement mechanism in RAG systems.

### Groundedness
A quality metric measuring the degree to which claims in an LLM's response are supported by retrieved evidence. High groundedness means most or all statements are verifiable from the source material; low groundedness suggests hallucination. Groundedness is typically measured by human evaluation or automated checking against source documents.

### Chunking
The process of splitting source documents into smaller, retrieval-friendly segments (chunks) that are indexed and retrieved as units. Chunk size and boundaries dramatically affect retrieval quality: too-small chunks may lack context, too-large chunks may dilute relevant information with noise. Chunking strategy is a key tuning lever in RAG systems.

### Embedding
A dense numeric vector representation of text (or other data) that captures semantic meaning, enabling similarity-based retrieval. Embeddings are learned from large-scale data to cluster similar concepts in vector space. High-quality embeddings are essential for effective vector search in RAG.

### Similarity metric
A mathematical function (e.g., cosine similarity, Euclidean distance) used to measure closeness between vectors, commonly embeddings. The choice of similarity metric affects which documents are retrieved as relevant. Cosine similarity is standard for text embeddings because it's efficient and interpretable.

### ANN index
An approximate nearest-neighbor data structure (like HNSW or LSH) that enables fast retrieval of near-similar vectors without exhaustive search. ANN indexing is essential for scaling RAG to large document collections; without it, retrieval becomes quadratically expensive. ANN indices trade accuracy (approximate) for speed (sublinear).

### Vector search
The retrieval operation of finding documents whose embeddings are most similar to a query embedding, using similarity metrics. Vector search is the core mechanism powering modern RAG systems, enabling semantic retrieval beyond keyword matching. Effectiveness depends on embedding quality and corpus coverage.

### Hybrid search
A retrieval approach combining both keyword-based (lexical) and vector-based search signals, often using union or fusion methods. Hybrid search often outperforms pure vector search by handling cases where keyword matching excels (exact named entities) and vector matching excels (semantic paraphrases). Hybrid approaches are increasingly standard.

### Retrieval recall@k
The fraction of truly relevant documents that appear in the top-k retrieved results from a retriever. Retrieval recall@k is a primary diagnostic for evaluating RAG quality; if relevant documents aren't retrieved, the LLM can't use them. Improving recall often requires adjusting chunking, embedding models, or search parameters.

### Fine-tuning
The process of updating a pretrained model's weights on a task-specific training dataset, adapting the model to your problem domain. Fine-tuning is useful when prompting or RAG alone don't reach required accuracy, but is more expensive and complex than these approaches. Fine-tuning works best with sufficient labeled data (hundreds to thousands of examples).

### Base model
The starting pretrained model selected as the foundation for fine-tuning or other optimization. The base model choice determines quality ceiling, inference cost, and feasibility—not all models can be fine-tuned on consumer hardware. Smaller base models are cheaper to fine-tune but may sacrifice accuracy.

### Transfer learning
The practice of leveraging knowledge from a pretrained model (trained on broad data) and adapting it to a specific target task or domain. Transfer learning works because early layers learn general features applicable to many tasks, reducing data and time needed for the target task. Most modern ML uses transfer learning implicitly.

### Tokenization
The process of converting raw text into tokens (subword units) that a language model can process. Different tokenizers produce different token sequences from the same text, affecting context length and model behavior. Understanding your model's tokenizer is important when working with edge cases like code or special characters.

### Throughput quota
The maximum allowed request rate or total token throughput for a deployed model endpoint, governing scaling limits and production capacity. Quota enforcement ensures fair resource sharing and prevents runaway costs. Understanding quota is critical when planning production deployments.

### Deployment SKU/type
The chosen tier or configuration for a model deployment (e.g., Standard, Premium, Dedicated GPU) that determines latency, concurrency handling, and cost. Higher tiers offer better performance and capacity but at higher cost; lower tiers reduce cost but may cause throttling. SKU selection requires analyzing traffic patterns and SLA requirements.

### Deployment readiness
The state of preparedness before moving a model to production, based on evidence review: does it meet accuracy SLAs? fairness standards? latency requirements? have edge cases been tested? Deployment readiness checklists prevent hasty releases of fragile or unsafe models. Establishing clear readiness criteria is a governance best practice.

### Overfitting
The phenomenon where a model learns training-specific patterns and noise rather than generalizable signal, resulting in high training accuracy but poor generalization. Overfitting is especially risky during fine-tuning or hyperparameter tuning because you're explicitly optimizing training metrics. Detecting overfitting requires monitoring validation metrics.

### Content filter
A safety system that analyzes prompts or responses and blocks, flags, or allows them based on policies (harmful content, PII, jailbreak attempts). Content filters are essential for responsible AI deployment but require careful tuning to avoid over-censoring or under-filtering. Azure AI services have built-in content filters.

### Content filter outcomes
The categorical results a content filter can produce: allowed (text passed all checks), flagged (content is suspected but not blocked, requiring human review), or blocked (content violated policy and was prevented). Understanding filter outcomes enables robust error handling: different outcomes may trigger different downstream actions.

### Adaptation cost
The total effort and expense of implementing an optimization (like fine-tuning or RAG), including development, iteration, deployment, and ongoing maintenance. Decision frameworks should weigh adaptation cost against benefit: sometimes simpler approaches (prompt engineering) justify their lower cost despite lower ceiling. Cost-benefit analysis is essential for prioritization.

### Algorithm constraints
Rules that include or exclude specific algorithm families, model types, or parameter ranges during automated search. Constraints prevent the optimizer from wasting budget on fundamentally unsuitable approaches, focused on promising regions. Examples: forcing classification algorithms (not regression) or restricting to tree-based models (not neural networks).

### Bottleneck node
The slowest component or step in a pipeline or prompt flow that limits overall throughput and latency. Identifying the bottleneck is step one in optimization: improvements to non-bottleneck steps have no system impact until the bottleneck is relieved. Bottleneck analysis reveals where optimization effort pays off.

### Branch policy
A repository governance rule requiring code review, testing, or approval before changes merge to main branches. Branch policies enforce quality gates before training code or data logic changes reach production pipelines. Well-designed policies prevent broken models from shipping.

### Child job
## Shorthand
Step-level execution spawned by a parent pipeline run.
Important because needed for precise pipeline troubleshooting.

## Longhand
A child job is an individual step execution inside a parent pipeline run. Each child has its own logs, status, metrics, and artifacts, which makes failure analysis much more precise than treating the pipeline as one opaque unit.

In practice, child jobs let you answer:

- which exact step failed
- whether failure was environment, data, or code related
- what outputs were produced before failure

This hierarchy is critical for large pipelines because it localizes debugging and supports targeted reruns.

```id="child-job-example"
parent_pipeline_run
  |- child_job_preprocess
  |- child_job_train
  |- child_job_evaluate
```

### Controlled comparison
The practice of evaluating competing approaches (models, prompts, features) under identical setups and inputs to isolate the effect of the changed element. Controlled comparisons prevent false conclusions from confounded variables: if you change both model and hyperparameters, you can't tell which caused improvement. This is foundational to scientific ML development.

### Counterfactual insight
Understanding how a model's prediction changes when one input variable is minimally altered, simulating how the model treats different scenarios. Counterfactual analysis reveals feature importance and potential biases: does doubling the applicant's income materially change a loan approval? Counterfactuals are intuitive for interpretability and fairness analysis.

### Dependency edge
A data or control link between two pipeline steps indicating that one step's output feeds into another's input, or that sequencing is required. Dependency edges define the execution order and data flow of a pipeline. Circular dependencies (cycles) are invalid and cause pipeline failures.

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
## Shorthand
The captured code state attached to a submitted job, used to reproduce and audit exactly what was executed.

## Longhand
Source snapshot records the effective code contents at submission time so job execution can be linked to concrete implementation state. In Azure ML, this is a core traceability mechanism for post-incident review and controlled reruns. For example, when a model regression appears, investigators can compare the snapshot used in the failing run against the last known-good snapshot to identify behavioral deltas.

Source snapshots also strengthen promotion governance by reducing ambiguity around “which code actually ran.”

Common mistake: assuming branch name alone is sufficient lineage. Without an explicit snapshot or commit-linked capture, rollback and forensic debugging become slower and less defensible.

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
Stable identifier for a prompt/model variant. This is important because necessary for controlled tracking and comparison., ## Tools & Services | Tool/Service | What it is | When to use | Common confusion | | Azure Machine Learning workspace | Control plane for ML assets, runs, and governance. | Use as the primary project boundary for ML work. | It is not compute itself; it manages resources. | | Azure Machine Learning Studio | Web UI for jobs, assets, models, pipelines, endpoints. | Use for visual operations and troubleshooting. | Studio is an interface, not a separate ML engine. | | Azure ML CLI v2 (`az ml`) | Command-line automation for workspace operations. | Use for repeatable setup, jobs, pipelines, and CI/CD. | CLI does not replace model code; it orchestrates it. | | Azure ML Python SDK (`azure.ai.ml`) | Programmatic API for jobs, assets, and pipelines. | Use for code-first workflows and automation. | SDK v1 and v2 objects are different ecosystems. | | Azure ML Compute Instance | Managed VM for notebook and terminal development. | Use for interactive exploration and prototyping. | Not autoscaling; not ideal for heavy queued training. | | Azure ML Compute Cluster (AmlCompute) | Managed autoscaling cluster for job execution. | Use for training/sweep/pipeline execution at scale. | Cluster settings must fit quota and workload profile. | | Azure ML Datastores | Connection objects to Azure storage services. | Use when jobs need governed access to data sources. | A datastore is a pointer, not the data itself. | | Azure ML Data Assets | Versioned data references in workspace catalog. | Use for reproducible training and lineage tracking. | Using raw storage paths loses version guarantees. | | MLTable | Tabular schema layer over one or more files. | Use when consistent tabular ingestion is required. | It does not transform quality by itself; schema only. | | Automated ML (AutoML) | Managed service for automatic model/parameter exploration. | Use for fast baselines and candidate model discovery. | AutoML still needs correct metric and validation setup. | | Azure ML Designer | Low-code visual authoring for ML workflows. | Use for prototype pipelines with minimal coding. | It is less flexible than fully custom script pipelines. | | MLflow in Azure ML | Tracking/logging stack integrated with Azure ML runs. | Use to log params, metrics, artifacts, and models. | Missing metric name alignment breaks sweep objectives. | | Azure ML Model Registry | Versioned model catalog inside workspace/registry. | Use to promote trained models into deployment lifecycle. | Registering a model is not the same as deploying it. | | Responsible AI Dashboard | Azure tooling for fairness, explanations, and errors. | Use during model assessment before promotion. | It supports analysis; it does not auto-fix issues. | | Fairlearn | Fairness measurement/mitigation library. | Use to quantify disparities across cohorts. | Fairness metric selection depends on scenario goals. | | InterpretML / SHAP tooling | Explainability libraries for local/global feature impact. | Use to understand and communicate model behavior. | High importance is correlation, not guaranteed causation. | | Azure Synapse Spark (attached) | Distributed Spark compute attachable to Azure ML. | Use for large-scale interactive wrangling in notebooks. | Spark attachment does not replace AML job orchestration. | | Azure ML Managed Feature Store | Managed feature definitions and retrieval infrastructure. | Use for reusable, governed, train/serve-consistent features. | Feature store is not automatic feature engineering magic. | | Managed Online Endpoints | Real-time model serving endpoint type in Azure ML. | Use for low-latency synchronous inference APIs. | Endpoint creation alone does not validate payload schema. | | Batch Endpoints | Asynchronous bulk scoring endpoint type in Azure ML. | Use for high-volume scheduled/offline inference. | Not suitable for low-latency interactive chat calls. | | Azure Monitor / Log Analytics | Observability platform for metrics, logs, alerts. | Use for job/endpoint health, capacity, and alerting. | AML run logs and platform metrics are complementary. | | Azure AI Foundry | Azure portal experience for building AI apps/flows. | Use for LLM app design, model selection, and evaluation workflows. | Foundry UX unifies tools; resources still live in Azure services. | | Azure AI model catalog | Catalog of deployable foundation and partner models. | Use to shortlist candidate models by capability and constraints. | Benchmarks guide selection but are not your final validation. | | Azure OpenAI Service | Managed access to OpenAI models on Azure. | Use for chat/completions/embeddings with enterprise controls. | Deployment name is not the same as model family/version. | | Playground (Azure OpenAI/Foundry) | Interactive prompt testing interface. | Use for fast manual validation and parameter tuning. | Playground success does not equal production robustness. | | Prompt Flow SDK | Framework for defining multi-step prompt/tool chains. | Use for structured LLM orchestration and evaluation. | It organizes logic; it does not improve prompts automatically. | | Azure AI Search | Search service with lexical/semantic/vector capabilities. | Use as index store and retriever in RAG systems. | Vector index quality depends on chunking and embeddings upstream. | | Azure AI Document Intelligence | OCR/structure extraction from complex documents. | Use to convert PDFs/forms into usable text for RAG prep. | It extracts content; it does not handle retrieval ranking. | | Azure Cosmos DB with vector indexing | Operational database option supporting vector search. | Use when app data and vector retrieval should co-reside. | Not every Cosmos tier/config supports vector features equally. | | GitHub or Azure DevOps Repos | External source control systems used with Azure ML. | Use for code versioning and run-to-commit traceability. | Azure ML integrates with Git; it does not host Git natively. |.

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
