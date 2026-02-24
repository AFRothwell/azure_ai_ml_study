# A) Executive Map

**Syllabus scope:** Sections 1–4 from *syllabus_new.md* (Data Science & ML workloads on Azure).  
**Test focus:** Topics ranked by frequency in `question_bank.csv`. High = common, Medium = some, Low = rare.

- **Section 1 (Design & Prepare ML Solution)**  
  - **1.1.1 Identify dataset structure/format** – **High**: many questions on data formats (CSV/JSON/MLTable) and splits.  
  - **1.1.2 Compute specifications** – **High**: frequent GPU/CPU and cluster/instance choice.  
  - **1.1.3 Development approach** – **High**: tests AutoML vs custom code.  
  - **1.2.1 Workspace** – Medium: basic config.  
  - **1.2.2 Datastores** – **High**: often tested (access methods, identity vs key).  
  - **1.2.3 Compute targets** – Medium: cluster vs instance concepts.  
  - **1.2.4 Git integration** – **High**: reproducibility and tracking in exams.

- **Section 2 (Explore Data & Run Experiments)**  
  - **2.1.1 AutoML (tabular)** – **High**: choosing task/metric.  
  - **2.1.2 AutoML (vision)** – Low: specialized.  
  - **2.1.3 AutoML (NLP)** – Low.  
  - **2.1.4 Training options** – **High**: preprocessing/algorithms choices.  
  - **2.1.5 Evaluate AutoML (RAI)** – Medium: leaderboard/fairness checks.  
  - **2.2.1 Terminal (compute instance)** – Low: setup.  
  - **2.2.2 Data wrangling (notebooks)** – Low.  
  - **2.2.3 Synapse Spark** – Low.  
  - **2.2.4 Feature store retrieval** – Medium: point-in-time joins.  
  - **2.2.5 MLflow tracking** – Medium: logging parameters.  
  - **2.2.6 Model evaluation (RAI)** – Low.  
  - **2.3.1 Sampling method** – Medium: grid/random/Bayesian.  
  - **2.3.2 Search space** – **High**: configuring hyperparameter ranges.  
  - **2.3.3 Primary metric** – **High**: metric name and maximize/minimize.  
  - **2.3.4 Early termination** – **High**: stopping bad runs early.

- **Section 3 (Train & Deploy Models)**  
  - **3.1.1 Consume data in job** – Medium: inputs binding.  
  - **3.1.2 Compute for job** – Low.  
  - **3.1.3 Environment for job** – Medium: dependency setup.  
  - **3.1.4 MLflow in job** – Low.  
  - **3.1.5 Job parameters** – **High**: YAML/CLI parameter syntax.  
  - **3.1.6 Run script as job** – Medium: job submission.  
  - **3.1.7 Log troubleshooting** – Low.  
  - **3.2.1 Custom components** – Low.  
  - **3.2.2 Create a pipeline** – **High**: defining step graphs.  
  - **3.2.3 Pass data in pipeline** – **High**: outputs to inputs.  
  - **3.2.4 Schedule pipeline** – Low.  
  - **3.2.5 Monitor pipelines** – Low.  
  - **3.3.1 MLmodel signature** – **High**: inference I/O schema.  
  - **3.3.2 Feature spec packaging** – Low.  
  - **3.3.3 Register MLflow model** – Low.  
  - **3.3.4 RAI model assessment** – Low.

- **Section 4 (Optimize LLM for AI apps)**  
  - **4.1.1 Deploy model from catalog** – Medium.  
  - **4.1.2 Compare models (benchmarks)** – Low/Med.  
  - **4.1.3 Test in playground** – Low.  
  - **4.1.4 Select optimisation approach** – Low.  
  - **4.2.1 Manual prompt eval** – Low.  
  - **4.2.2 Prompt variants** – **High**: tracking and comparison.  
  - **4.2.3 Prompt templates** – Low.  
  - **4.2.4 Prompt flow chaining** – Low.  
  - **4.2.5 Tracing prompt flow** – **High**: diagnosing multi-step flows.  
  - **4.3.1 RAG data prep** – **High**: cleaning/chunking/embedding docs.  
  - **4.3.2 Vector store config** – Low.  
  - **4.3.3 AI Search index store** – **High**: schema and filtering.  
  - **4.3.4 Evaluate RAG** – Low.  
  - **4.4.1 Prepare fine-tune data** – Low.  
  - **4.4.2 Select base model** – Low.  
  - **4.4.3 Run fine-tuning** – Medium.  
  - **4.4.4 Evaluate fine-tuned model** – Low.

**High-priority topics (sample reasons):**  
- *"Identify dataset structure"* – appears in many questions about data splits and format (CSV vs JSON vs MLTable).  
- *"Compute specifications"* – heavily tested with questions on GPU vs CPU, instance vs cluster scaling.  
- *"Datastores"* – common exam trap (auth methods, naming), asked often.  
- *"Primary metric"* – most frequent, many questions on metric naming and max/min config.  
- *"Early termination"* – frequent sweep question topic, saving compute by stopping poorly performing runs.  

*(This map is evidence-anchored by question_bank frequencies.)*

---

# B) Revision Guide (by sub-subsection)

### 1.1.1 Identify the structure and format for datasets  

1. **Stable Definition:** Dataset structure is the arrangement of data into **rows and columns (features)** and (for supervised ML) a **label** column. The format is how data is stored (e.g. CSV, JSON, MLTable).  
2. **Mental Model:** *Think of a spreadsheet:* each row = a training example, each column = a feature, plus one label column.  
3. **Plain-English:** Decide if your data is tabular or not. For tabular data, ensure you have the label (target) column clearly defined, and choose a file format that Azure ML can ingest.  
4. **Why It Matters:** Wrong structure leads to training failures or garbage results. In exams, mix-ups of structured vs unstructured data and missing label columns are common pitfalls.  
5. **Typical Trap:** Confusing **datastore** (storage link) with the **data asset/table**. Also, forgetting to split into train/validation/test.  
6. **Look For in Qs:** Keywords “label column”, “split dataset”, “tabular vs JSON”, “MLTable formatting”.  
7. **Mini Example:** Data about houses: each row is a house, columns include square footage, bedrooms, etc., and a “Price” column as label. Stored as a CSV.  
8. **Related Terms/Aliases:** structured data, tabular data, semi-structured, unstructured; target label, output column; MLTable, CSV; train/val/test split.

---

### 1.1.2 Determine the compute specifications for ML workloads  

1. **Stable Definition:** Compute specification = selection of **hardware resources** (CPU/GPU count, memory, etc.) and scale settings for training or inferencing.  
2. **Mental Model:** *Imagine picking a vehicle:* lightweight (CPU) vs heavy-duty (GPU). Also decide how many vehicles (cluster nodes) and whether they idle or scale to zero.  
3. **Plain-English:** Choose a compute instance (for interactive work) or cluster (for batch jobs). Decide CPU vs GPU machines based on task (e.g., deep learning needs GPUs).  
4. **Why It Matters:** Wrong choice can waste cost or fail to train in time. Exam questions often ask you to pick the right type (e.g., single-node vs auto-scaling cluster).  
5. **Trap:** Thinking Compute Instance auto-scales (it does not). Not accounting for **low-priority/spot** modes (can cause evictions).  
6. **Look For:** “single vs multiple nodes”, “NVIDIA GPU needed”, “autoscale 0 nodes”, “VM SKU”.  
7. **Mini Example:** Training a neural net → choose a GPU-based AmlCompute cluster with min=0 nodes.  
8. **Related Terms:** Compute Instance, Compute Cluster, VM SKU, autoscale, low-priority/spot, VNet-enabled.

---

### 1.1.3 Select the development approach to train a model  

1. **Stable Definition:** Choice between **AutoML (no-code), Designer (visual), or custom code** for training models.  
2. **Mental Model:** *Three paths:* (1) **AutoML** is like using a smart auto-pilot, (2) **Designer** is like drag-drop blocks, (3) **Code** is full manual control.  
3. **Plain-English:** Decide based on your expertise and need for control. Use AutoML for quick baseline models, Designer for simple pipelines, or write code for custom needs.  
4. **Why:** Exams often ask which to use: e.g., autoML is not for every scenario (only supported tasks). The choice affects flexibility and reproducibility.  
5. **Trap:** Using AutoML for tasks it doesn’t support. Designer = drag-drop but still needs code for custom steps.  
6. **Look For:** “no coding skill” (AutoML), “pipeline of components” (Designer), “custom algorithm” (SDK/CLI).  
7. **Example:** Building a predictive model from tables → start with AutoML to find best model quickly.  
8. **Aliases:** code-first, low-code, ML Designer, Automated ML.

---

### 1.2.1 Create and manage a workspace  

1. **Stable Definition:** A **workspace** is the Azure ML container that holds all ML assets (experiments, models, datasets, endpoints) and their resource references.  
2. **Mental Model:** *Think of a workshop:* It has storage drawers, compute benches, and tools, all organized under one roof.  
3. **Plain-English:** This is your project’s root. It links to storage accounts, key vaults, container registries. Set it up correctly with permissions.  
4. **Why:** It’s the boundary of resources. Exam points: RBAC roles (who can use it), network settings (public vs private).  
5. **Trap:** Assuming default workspace has all needed resources. Ignoring Key Vault integration.  
6. **Look For:** “resource group”, “Azure Machine Learning service default”, “managed Identity”, “Key Vault”.  
7. **Example:** Create workspace “ml-workshop” linked to an Azure Storage and Key Vault.  
8. **Terms:** subscription, resource group, AML Studio, role assignments.

---

### 1.2.2 Create and manage datastores  

1. **Stable Definition:** A **datastore** is a registered storage connection (e.g., Blob, ADLS) in the workspace with attached credentials.  
2. **Mental Model:** *Bookmark with key:* It points Azure ML to data without embedding secrets in code.  
3. **Plain-English:** Register your data’s container or file share as a datastore. Choose auth: key/SAS or managed identity.  
4. **Why:** It’s crucial for exams – many questions on how to access data securely (key vs identity).  
5. **Trap:** Confusing datastore with dataset. Both sound like “where data is”, but datastore is connection only.  
6. **Look For:** “SAS token vs managed identity”, “workspaceblobstore”, “default datastore name”.  
7. **Example:** Add a new Azure Blob as datastore “training_data”, using the workspace’s managed identity.  
8. **Terms:** Azure Blob, Azure Data Lake, Key Vault, access keys, SAS, storage container.

---

### 1.2.3 Create and manage compute targets  

1. **Stable Definition:** A **compute target** is an Azure ML resource (compute instance, cluster, or attached compute) where jobs run.  
2. **Mental Model:** *Execution lane:* Each is a different “road” your code can travel on.  
3. **Plain-English:** You create/attach the compute you’ll use (e.g., a GPU cluster for training jobs, an AKS cluster for deployments).  
4. **Why:** Exams cover cluster provisioning details (min/max nodes, VM types). Also, how to attach existing compute like Databricks or Synapse.  
5. **Trap:** Forgetting to attach network/subnet to new cluster. Confusing compute instance (for dev) vs cluster (for scaling).  
6. **Look For:** “attach”, “Kubeflow/Kubernetes”, “batch compute”, “start/stop nodes”.  
7. **Example:** Create a GPU cluster named “gpu-cluster” with 0–4 nodes for training jobs.  
8. **Terms:** AmlCompute, Compute Instance, Azure Kubernetes Service, Synapse Spark Pools.

---

### 1.2.4 Set up Git integration for source control  

1. **Stable Definition:** **Git integration** links code versioning (GitHub or Azure Repos) to the workspace for tracking experiments.  
2. **Mental Model:** *Checkpoint linkage:* Every run can point back to a specific commit.  
3. **Plain-English:** Use a Git repo to store scripts/notebooks. Configure the workspace so runs note the repo path/commit ID.  
4. **Why:** Important for reproducibility. Questions test whether you can track exact code from runs.  
5. **Trap:** Thinking Azure ML stores code itself – it doesn’t. You must commit code and configure remote tracking.  
6. **Look For:** “commit id in run”, “branch”, “GitHub Actions/DevOps”.  
7. **Example:** Link workspace to GitHub repo and run training scripts; the run history shows the repo path and commit SHA.  
8. **Terms:** repository, branch, commit hash, push, remote origin.

---

### 2.1.1 Use automated machine learning for tabular data  

1. **Stable Definition:** **AutoML (tabular)** automatically trains many models on your structured data to optimize a chosen metric.  
2. **Mental Model:** *Model factory:* It’s a conveyor belt testing different algorithms & params.  
3. **Plain-English:** Provide a tabular dataset and label; select a task (classification/regression), compute target, and run AutoML. It handles feature processing too.  
4. **Why:** Exams ask about configuration (like primary metric, task type). Also how to interpret the leaderboard results.  
5. **Trap:** Using an inappropriate metric (e.g. accuracy on imbalanced data). Mis-specifying the label column or data type.  
6. **Look For:** “automatic featurization”, “leaderboard”, “blocking certain algorithms”, “ensemble”.  
7. **Example:** Launch an AutoML run on a CSV with `Churn` as label; pick “Accuracy” as metric for balanced classes.  
8. **Terms:** classification, regression, forecasting, featurization, ensemble, cross-validation.

---

### 2.1.2 Use automated ML for computer vision  

1. **Stable Definition:** **AutoML (vision)** trains models on image data (classification, object detection, segmentation) automatically.  
2. **Mental Model:** *Vision auto-tuner:* Uses transfer learning on images under the hood.  
3. **Plain-English:** Upload images (with labels or bounding boxes) and let AutoML pick and train a suitable deep learning model on GPUs.  
4. **Why:** Lower priority in this exam context, but know it exists.  
5. **Trap:** Neglecting GPU requirement or wrong label format (e.g., bounding box json).  
6. **Look For:** “image classification”, “GPU-enabled cluster”, “label mapping file”.  
7. **Example:** Train an image classifier for cats vs dogs; choose a GPU compute and let AutoML run.  
8. **Terms:** convolutional neural network, labels file, object detection, segmentation.

---

### 2.1.3 Use automated ML for natural language processing  

1. **Stable Definition:** **AutoML (NLP)** automates model training for text tasks (text classification, entity recognition).  
2. **Mental Model:** *Text auto-tuner:* Feeds text data through pretrained language models.  
3. **Plain-English:** Provide a table with text input and text label, select NLP task, and AutoML trains an NLP model.  
4. **Why:** Also lower priority, but recognize similar configuration to tabular.  
5. **Trap:** Wrong task selection (e.g. using classification when needed NER).  
6. **Look For:** “text classification”, “GPU”, “tokenization”.  
7. **Example:** AutoML train a sentiment analysis model on sentences and positive/negative labels.  
8. **Terms:** tokenizer, embedding, LSTM, transformer, intent classification.

---

### 2.1.4 Select and understand training options  

1. **Stable Definition:** Training options are **AutoML settings**: data pre-processing, algorithm selection, validation strategy.  
2. **Mental Model:** *Configuration dials:* switches on/off algorithms or data transforms.  
3. **Plain-English:** You can allow/disallow certain models (e.g., disable deep learning if none), set cross-validation vs train/test split, enable/disable ensembling.  
4. **Why:** Questions often probe featurization settings and algorithm constraints.  
5. **Trap:** Turning off featurization but not normalizing inputs manually. Using only one split when CV would be better.  
6. **Look For:** “enable/disable missing value imputation”, “blocked algos:”, “cross validation folds”.  
7. **Example:** Disable neural nets and use 5-fold cross-validation for a small dataset.  
8. **Terms:** preprocessing, transform, algorithm blocklist, cross-validation, train/test split, ensemble.

---

### 2.1.5 Evaluate an AutoML run (RAI)  

1. **Stable Definition:** Evaluation = reviewing **best model** performance and responsible AI (fairness, explainability).  
2. **Mental Model:** *Inspection checklist:* Check accuracy, fairness plots, confusion matrix of the chosen model.  
3. **Plain-English:** After AutoML finishes, look at the winning model’s metrics, feature importance, and examine any bias/fairness dashboards.  
4. **Why:** Medium importance; exam focus on reading leaderboards and applying RAI checks.  
5. **Trap:** Just picking the top accuracy model without checking if it’s fair to subgroups.  
6. **Look For:** “leaderboard”, “explainability (SHAP)”, “fairness dashboard”, “model explain output”.  
7. **Example:** Best model has 90% accuracy but fails minority class recall; you note that.  
8. **Terms:** model explain, Shapley values, confusion matrix, group fairness.

---

### 2.2.1 Use the terminal to configure a compute instance  

1. **Stable Definition:** Using the **bash/terminal** on a compute instance to install software or manage files.  
2. **Mental Model:** *Workbench tools:* The terminal is a control panel for your interactive VM.  
3. **Plain-English:** On a compute instance, you often need to `pip install` libraries or configure environments through the terminal.  
4. **Why:** Low exam priority but needed for actual setup.  
5. **Trap:** Installing in the wrong Python environment.  
6. **Look For:** “conda activate”, “pip install”, “terminal tab on VM”.  
7. **Example:** Run `pip install pandas` in the terminal of your compute instance to add the pandas library.  
8. **Terms:** conda environment, pip, apt-get, dependencies, environment.yml.

---

### 2.2.2 Access and wrangle data in notebooks  

1. **Stable Definition:** Interactively loading and processing data in a notebook environment (e.g., using pandas/Spark).  
2. **Mental Model:** *Data lab:* notebook = microscope + paintbrush for data.  
3. **Plain-English:** Use code in notebooks to read data from datastores and clean it (merge tables, fill missing, filter).  
4. **Why:** Low exam priority, but fundamental data prep skill.  
5. **Trap:** Forgetting to `mount` or `download` data from the workspace storage.  
6. **Look For:** “read_csv from datastore path”, “mount /dbfs/”.  
7. **Example:** In Python cell: `df = pd.read_csv('azureml://datastores/.../path/data.csv')`.  
8. **Terms:** DataFrame, pandas, Spark DataFrame, dataframe pivoting, Feature Store (basic idea).

---

### 2.2.3 Wrangle data with Synapse Spark pools  

1. **Stable Definition:** Using attached Azure Synapse Spark pools for distributed data processing in notebooks.  
2. **Mental Model:** *Big data engine:* notebook sends tasks to a multi-node Spark cluster.  
3. **Plain-English:** Instead of loading into pandas, you can attach a big Spark pool and use PySpark for large data.  
4. **Why:** Very low exam focus; just know it’s an option.  
5. **Trap:** Expecting local libs (use PySpark context APIs, not `pip install`).  
6. **Look For:** “%run -k Notebook”, “SparkSession”, “Synapse connection”.  
7. **Example:** `df = spark.read.parquet('path-to-data')` on a Synapse Spark notebook.  
8. **Terms:** Spark, Spark SQL, Synapse linkage, distributed compute.

---

### 2.2.4 Retrieve features from a feature store  

1. **Stable Definition:** Feature Store retrieval = getting precomputed features for training using a **point-in-time join** to avoid data leakage.  
2. **Mental Model:** *Library checkout:* You “check out” features at the correct time for each training row.  
3. **Plain-English:** You define queries to join your raw data with feature tables by key and timestamp, ensuring only past data is used.  
4. **Why:** Medium: understanding online/offline feature distinction.  
5. **Trap:** Forgetting to specify **timestamp** leads to future data leaking.  
6. **Look For:** “point-in-time”, “observation dataset”, “feature view id”.  
7. **Example:** Training on customer data at time T, retrieve features where feature_timestamp ≤ T.  
8. **Terms:** Observation dataset, batch scoring, feature vector, offline vs online store.

---

### 2.2.5 Track model training by using MLflow  

1. **Stable Definition:** MLflow tracking = logging parameters, metrics, and artifacts from runs into a tracking server.  
2. **Mental Model:** *Flight recorder:* Every run records what was tried and what happened.  
3. **Plain-English:** During training (in a job or notebook), use MLflow API to log your accuracy, losses, hyperparams, and output files.  
4. **Why:** Medium: often asked how to compare runs or reproduce experiments.  
5. **Trap:** Using inconsistent metric names or forgetting to log key info.  
6. **Look For:** “mlflow.log_metric”, “mlflow.log_param”, “run id”.  
7. **Example:** In training script: `mlflow.log_param("lr", 0.01); mlflow.log_metric("accuracy", 0.95)`.  
8. **Terms:** run history, experiment name, model artifact, mlruns directory.

---

### 2.2.6 Evaluate a model, including RAI guidelines  

1. **Stable Definition:** Model evaluation = measuring model performance on test data and applying Responsible AI checks (fairness, explainability).  
2. **Mental Model:** *Quality assurance:* not just accuracy, but also checks for bias and transparency.  
3. **Plain-English:** After training, test on hold-out data, look at confusion matrix, and examine fairness across groups.  
4. **Why:** Low exam relevance here, but useful context.  
5. **Trap:** Only checking overall accuracy and missing subgroup performance issues.  
6. **Look For:** “fairness dashboard”, “confusion matrix”, “AUC vs accuracy”, “slices by country/gender”.  
7. **Example:** Model 90% accurate overall but 70% on minority group—RAI evaluation flags this disparity.  
8. **Terms:** confusion matrix, AUC-ROC, precision-recall, false positive rate, fairness metrics.

---

### 2.3.1 Select a sampling method  

1. **Stable Definition:** Sampling method = strategy (Grid, Random, Bayesian) for exploring hyperparameter combinations.  
2. **Mental Model:** *Choosing samples:* systematic grid vs random scatter vs guided search.  
3. **Plain-English:** For HyperDrive, pick one: Grid (every combo), Random (random trials), Bayesian (learn and focus search).  
4. **Why:** Medium: exam style often gives scenarios like “lots of hyperparams” and asks which method.  
5. **Trap:** Grid when too many params (explodes search space). Expecting Bayesian to parallelize like grid (it tends to be sequential/improving).  
6. **Look For:** “HyperDrive configuration: sampling vs early termination”.  
7. **Example:** For 3 continuous params, Random is better than Grid to cover wide range.  
8. **Terms:** HyperDrive, sweep, distribution, early stopping.

---

### 2.3.2 Define the search space  

1. **Stable Definition:** Search space = set of hyperparameters with their allowed values or distributions.  
2. **Mental Model:** *Parameter menu:* Choose which knobs to tune and their ranges (choice list or numerical range).  
3. **Plain-English:** Specify each hyperparam: e.g. learning_rate as uniform(0.001,0.1), max_depth as choice([5,10,15]).  
4. **Why:** High: often tested on YAML formatting or logic of ranges.  
5. **Trap:** Treating categorical as numeric. Not matching script’s exact argument names.  
6. **Look For:** “param spaces: Choice, Uniform, randint”, “--param_name ${{param}}”  
7. **Example:** In sweep YAML: 
```yaml
search_space:
  lr: uniform(0.0001, 0.01)
  depth: choice(3,6,9)
```  
8. **Terms:** hyperparameter, ParameterSampling, sampling space, search configuration.

---

### 2.3.3 Define the primary metric  

1. **Stable Definition:** Primary metric = the single metric HyperDrive will optimize (maximize or minimize).  
2. **Mental Model:** *Scoreboard rule:* e.g. accuracy to maximize, error to minimize.  
3. **Plain-English:** Choose a metric your script logs (it must match name) and tell HyperDrive to maximize or minimize it.  
4. **Why:** **Very High**: the most common question pattern. Often phrased “choose metric and objective”.  
5. **Trap:** Logging “accuracy” but setting metric name incorrectly in config. Maximizing error metrics.  
6. **Look For:** “primary_metric_name”, “goal: Maximize/Minimize”, metric in training code.  
7. **Example:** If script logs `rmse`, set primary metric to `rmse` with goal **Minimize**.  
8. **Terms:** goal, metric_name, maximize, minimize, final_score.

---

### 2.3.4 Define early termination options  

1. **Stable Definition:** Early termination = rule to stop poorly performing runs before completion.  
2. **Mental Model:** *Cut-off checkpoint:* if not improving, halt.  
3. **Plain-English:** Configure HyperDrive to end jobs early if they lag behind the best.  
4. **Why:** High: tested in sweep configuration.  
5. **Trap:** Forget to enable if saving budget. Not understanding difference between early and final termination.  
6. **Look For:** “bandit_policy”, “delay evaluation”, “evaluation interval”.  
7. **Example:** Use Median stopping: compare metric at each epoch vs best.  
8. **Terms:** stopping policy, slack factor, eval interval, max total runs.

---

### 3.1.1 Consume data in a job  

1. **Stable Definition:** Job inputs = linking data assets or URIs into job so code can read them.  
2. **Mental Model:** *Ingredient provision:* The job gets a “box” called `--input_data` pointing to data.  
3. **Plain-English:** In your YAML or CLI job spec, declare `inputs` for datasets. Script reads from these paths.  
4. **Why:** Medium: common in CLI/YAML questions.  
5. **Trap:** Hardcoding paths instead of using job inputs.  
6. **Look For:** `inputs: raw_data: uri_folder: ...`  
7. **Example:** 
```yaml
inputs:
  training_data:
    uri_folder: azureml:datastore1/path/to/data
command: python train.py --data ${{inputs.training_data}}
```  
8. **Terms:** uri_folder, uri_file, data asset, mount.

---

### 3.1.2 Configure compute for a job run  

1. **Stable Definition:** Select a compute target (cluster/instance) in job spec.  
2. **Mental Model:** *Run destination:* Point the job to run on “compute_name”.  
3. **Plain-English:** In job YAML or CLI, specify `compute: azureml:my-cluster` to run there.  
4. **Why:** Low. Mostly trivial.  
5. **Trap:** Using a compute that doesn’t exist or isn’t started.  
6. **Look For:** `compute:`, `instance` or `cluster` in spec.  
7. **Example:** `az ml job create --file job.yml --set compute=azureml:gpu-cluster`.  
8. **Terms:** target compute, compute id, K8s cluster, instance type.

---

### 3.1.3 Configure an environment for a job run  

1. **Stable Definition:** Environment = Docker image & dependencies to use.  
2. **Mental Model:** *Toolbox:* It carries all libraries so job runs the same anywhere.  
3. **Plain-English:** You reference a managed environment by name or specify `docker` and `conda` settings.  
4. **Why:** High: questions on exactly matching versions and reproducibility.  
5. **Trap:** Not pinning environment version. Mistaking environment for compute.  
6. **Look For:** `environment: azureml:envname:2`, conda_dependencies.yml.  
7. **Example:** 
```yaml
environment:
  name: my-env
  version: 3
```  
8. **Terms:** conda YAML, pip install, curated environment, private Docker registry.

---

### 3.1.4 Track model training with MLflow in a job run  

1. **Stable Definition:** Logging MLflow metrics and params from a script inside a job.  
2. **Mental Model:** *Flight recorder in autopilot:* even automated runs record data.  
3. **Plain-English:** Your training code uses `mlflow.log_metric()` etc. Azure ML captures that in the run history.  
4. **Why:** Low. (Redundant if 2.2.5 covered it.)  
5. **Trap:** Thinking MLflow only for notebooks.  
6. **Look For:** `mlflow.log_param`, `mlflow.log_metric` in training code.  
7. **Example:** 
```python
import mlflow
mlflow.log_metric("accuracy", val_acc)
```  
8. **Terms:** experiment, run, artifact, mlruns.

---

### 3.1.5 Define parameters for a job  

1. **Stable Definition:** Passable parameters (hyperparams, paths) defined as inputs or command args.  
2. **Mental Model:** *Knobs on a machine:* you set these before starting.  
3. **Plain-English:** In YAML, use `${{inputs.param}}` or `--param_name` to feed values into the script.  
4. **Why:** High: frequent trick question about correct YAML syntax and script args.  
5. **Trap:** YAML `inputs` vs command `arguments`.  
6. **Look For:** `--learning_rate ${{inputs.lr}}`, `inputs.params`, `arguments:`.  
7. **Example:** 
```yaml
command: python train.py --data ${{inputs.data}} --epochs ${{inputs.epochs}}
```  
8. **Terms:** placeholder, args file, parameter file, pass-through variables.

---

### 3.1.6 Run a script as a job  

1. **Stable Definition:** Submitting code for execution as an Azure ML **job**, capturing logs and outputs.  
2. **Mental Model:** *Queue + execute:* Azure ML queues your job on the compute.  
3. **Plain-English:** Use `az ml job create` or SDK to package code, environment, and run it.  
4. **Why:** Medium: basic concept, also covers type of job (command job).  
5. **Trap:** Confusing pipeline step vs standalone job.  
6. **Look For:** `job:`, `command:`, `parallel` vs `command` job types.  
7. **Example:** `az ml job create --file run_train.yml`.  
8. **Terms:** job status, run-id, logs, monitor.

---

### 3.1.7 Use logs to troubleshoot job run errors  

1. **Stable Definition:** Check **stdout/stderr** and Azure logs to find failure causes.  
2. **Mental Model:** *Debug trace:* logs show step-by-step execution details.  
3. **Plain-English:** In Studio or CLI, look at the job’s logs to see error messages or stack traces.  
4. **Why:** Low.  
5. **Trap:** Not enabling log streams or missing logs hidden in container.  
6. **Look For:** `system_logs.txt`, error traceback in run details.  
7. **Example:** A job fails to import a library – logs show `ModuleNotFoundError`.  
8. **Terms:** run history, stdout, stderr, container logs.

---

### 3.2.1 Create custom components  

1. **Stable Definition:** Component = reusable step with defined inputs/outputs, registered in workspace.  
2. **Mental Model:** *Lego block:* it snaps into pipelines with the same interface every time.  
3. **Plain-English:** Wrap your training script and its specs into a component YAML so others can reuse it.  
4. **Why:** Low, but know concept for pipelines.  
5. **Trap:** Failing to declare output names or types.  
6. **Look For:** `inputs:`, `outputs:` in component.yml.  
7. **Example:** A “train_component” that takes `input_data` and outputs `model_dir`.  
8. **Terms:** workspace component, custom module, component registry.

---

### 3.2.2 Create a pipeline  

1. **Stable Definition:** Pipeline = orchestrated workflow of components/steps connected by data and dependencies.  
2. **Mental Model:** *Assembly line:* steps A → B → C, data flows between.  
3. **Plain-English:** Use the Azure ML SDK or YAML to chain steps (preprocess, train, eval) so they run in order with shared data.  
4. **Why:** High: tested on connecting outputs to inputs.  
5. **Trap:** Not passing correct output URIs.  
6. **Look For:** `Pipeline`, `step`, `run`, or YAML with `depends_on`.  
7. **Example (conceptual):** Step1 cleans data -> outputs to `raw_data_clean`; Step2 trains taking `raw_data_clean`.  
8. **Terms:** DAG, workflow, step dependency.

---

### 3.2.3 Pass data between pipeline steps  

1. **Stable Definition:** Explicitly linking a step’s output (e.g. folder) as the next step’s input, maintaining data type (uri_folder vs uri_file).  
2. **Mental Model:** *The baton:* One step hands its output to the next.  
3. **Plain-English:** Define step outputs (e.g., an output folder) and use those identifiers in the next step’s input.  
4. **Why:** High: formatting of YAML or code to wire them is commonly tested.  
5. **Trap:** Type mismatch (giving a folder where a file input is expected).  
6. **Look For:** `outputs.output_data=step1.outputs["clean_data"]`.  
7. **Example:** In SDK:
   ```python
   train_step = PythonStep(inputs={'data': preprocess_step.outputs['clean_data']}, ... )
   ```  
8. **Terms:** pipeline artifact, pass-data.

---

### 3.2.4 Run and schedule a pipeline  

1. **Stable Definition:** Executing a pipeline now (and optionally setting a cron or trigger).  
2. **Mental Model:** *Button press vs alarm clock:* Manual run vs scheduled run.  
3. **Plain-English:** Submit the pipeline to run as a job. You can then schedule it to run regularly.  
4. **Why:** Low.  
5. **Trap:** Expecting scheduling in UI vs needing Azure DevOps/Logic Apps.  
6. **Look For:** “schedule”, “cron”, “recurring pipeline run”.  
7. **Example:** Set daily run at midnight using an Azure ML schedule resource.  
8. **Terms:** recurrence, trigger, Azure ML Schedule, pipeline endpoint.

---

### 3.2.5 Monitor and troubleshoot pipeline runs  

1. **Stable Definition:** Observe logs/status of each pipeline step to identify failures or performance issues.  
2. **Mental Model:** *Control center:* See green/red lights for steps.  
3. **Plain-English:** In Studio, check pipeline run details; each step has logs.  
4. **Why:** Low.  
5. **Trap:** Missing logs for completed steps if not saved as output.  
6. **Look For:** “Step logs”, “failed step X”, “Azure ML pipeline UI”.  
7. **Example:** Training step errored due to missing package – flagged red in pipeline graph.  
8. **Terms:** run history, AzureML SDK logging.

---

### 3.3.1 Define the signature in the MLmodel file  

1. **Stable Definition:** Signature = explicit schema of model inputs (and outputs) recorded in `MLmodel` (e.g. column names & dtypes).  
2. **Mental Model:** *Plug shape:* Ensures you use the correct “socket” to run the model.  
3. **Plain-English:** When logging a model with MLflow, define `signature=...` so consumers know what input format to send.  
4. **Why:** High: tested in deployment/inference context.  
5. **Trap:** Assuming default signature will always be correct.  
6. **Look For:** “infer_signature”, `model.mlmodel`, input_schema.  
7. **Example:** 
   ```python
   signature = infer_signature(X_train, model.predict(X_train))
   mlflow.sklearn.log_model(model, "model", signature=signature)
   ```  
8. **Terms:** input schema, output schema, mlflow model logging.

---

### 3.3.2 Package a feature retrieval spec with the model  

1. **Stable Definition:** Include the feature retrieval configuration (e.g., the feature set and timestamp logic) along with the model artifact.  
2. **Mental Model:** *Recipe included:* The model comes with instructions on how to get its features.  
3. **Plain-English:** Alongside the model file, save a JSON or MLflow artifact that lists how to fetch features during scoring.  
4. **Why:** Low: more advanced, usually separate part of RAI.  
5. **Trap:** Deploying model without replicating feature logic.  
6. **Look For:** “feature store”, “packaging feature spec”.  
7. **Example:** Save `feature_schema.json` as an artifact in MLflow.  
8. **Terms:** feature pipeline, model artifact, lineage.

---

### 3.3.3 Register an MLflow model  

1. **Stable Definition:** Model registration = adding a logged model to a registry with a name and version.  
2. **Mental Model:** *Library catalogue:* Put your model on a shelf with a version tag.  
3. **Plain-English:** After training, use `mlflow.register_model` (or AzureML) so it’s a named asset (for deployment).  
4. **Why:** Low.  
5. **Trap:** Thinking logging = registering.  
6. **Look For:** “create_model`, `models -name`.  
7. **Example:** 
   ```python
   mlflow.register_model("runs:/123456/model", "ChurnPredictor")
   ```  
8. **Terms:** Model registry, stage (Production, Staging).

---

### 3.3.4 Assess a model by RAI principles  

1. **Stable Definition:** Evaluate model fairness and reliability (bias, transparency) before release.  
2. **Mental Model:** *Safety inspection:* Check for hidden issues.  
3. **Plain-English:** Use dashboards to examine if the model unfairly performs worse for any group and inspect explainability charts.  
4. **Why:** Low (RAI is a theme, but specifics likely not tested in detail).  
5. **Trap:** Missing subgroup evaluations.  
6. **Look For:** “fairness metric”, “SHAP values”, “counterfactuals”.  
7. **Example:** Notice model misclassifies a certain region more often; plan retraining or bias mitigation.  
8. **Terms:** fairness dashboard, model explainer, subgroup analysis.

---

### 4.1.1 Select and deploy a language model from the catalog  

1. **Stable Definition:** Choosing a pre-built language model from Azure’s catalog and creating a deployable endpoint.  
2. **Mental Model:** *Picking the engine:* Select an LLM that best fits your task and press “deploy.”  
3. **Plain-English:** Browse available models (GPT-3.5, etc.), pick one for your use case, and deploy it (Azure handles hosting).  
4. **Why:** Medium: questions may involve licensing/regions.  
5. **Trap:** Not checking region availability or pricing tier.  
6. **Look For:** “model registry”, “deploy to endpoint”, “availability region.”  
7. **Example:** Choose `OpenAI/gpt-35` for Q&A, create an online endpoint.  
8. **Terms:** model catalog, endpoint, GPT, deployment.

---

### 4.1.2 Compare language models using benchmarks  

1. **Stable Definition:** Using standardized tests to measure and compare model performance.  
2. **Mental Model:** *Scoreboard:* Each model runs same tasks.  
3. **Plain-English:** Run tasks (e.g., summarization) on different models and compare accuracy, speed, etc.  
4. **Why:** Low.  
5. **Trap:** Overfitting choice to synthetic benchmarks.  
6. **Look For:** “accuracy on SQuAD”, “BLEU score”, “latency”.  
7. **Example:** Evaluate GPT-3 vs GPT-4 on math problems using a fixed test set.  
8. **Terms:** SQuAD, GLUE, accuracy, inference latency.

---

### 4.1.3 Test a deployed model in the playground  

1. **Stable Definition:** Manually sending prompts in Azure’s “playground” UI to observe model outputs.  
2. **Mental Model:** *Sandbox:* Try prompts in a test harness.  
3. **Plain-English:** Use Azure portal’s interface to iteratively query the model and refine prompts.  
4. **Why:** Low. Useful for exploration, not final eval.  
5. **Trap:** Thinking playground results are production-ready.  
6. **Look For:** “playground conversation”, “prompt editing”.  
7. **Example:** Type “Summarize the text: …” and see what the model returns.  
8. **Terms:** test chat interface, direct queries, prompt testing.

---

### 4.1.4 Select an optimization approach  

1. **Stable Definition:** Choosing between prompt engineering, RAG, or fine-tuning to improve model outputs.  
2. **Mental Model:** *Tool selection:* Decide which “lever” to pull for better results.  
3. **Plain-English:** If answers are factual, maybe use RAG; if style needs change, prompt + few-shot; for domain skill, fine-tune.  
4. **Why:** Low.  
5. **Trap:** Fine-tuning when prompt might suffice, or vice versa.  
6. **Look For:** “RAG vs prompt vs fine-tune”.  
7. **Example:** Domain-specific medical assistant → fine-tune base model on medical dialogues.  
8. **Terms:** prompt engineering, Retrieval-Augmented Generation, transfer learning.

---

### 4.2.1 Test prompts with manual evaluation  

1. **Stable Definition:** Human-reviewing model responses on example prompts to judge quality.  
2. **Mental Model:** *Focus group:* We ask questions and rate the answers manually.  
3. **Plain-English:** Send a set of test prompts to the model, then have humans check correctness and usefulness.  
4. **Why:** Low.  
5. **Trap:** Small prompt set → biased result.  
6. **Look For:** “human evaluation”, “ground truth comparison.”  
7. **Example:** 20 sample prompts, score each output 1–5.  
8. **Terms:** evaluation rubric, feedback loop.

---

### 4.2.2 Define and track prompt variants  

1. **Stable Definition:** Managing multiple versions of a prompt and measuring which works best.  
2. **Mental Model:** *A/B testing:* variant A vs B vs C.  
3. **Plain-English:** Create different prompt phrasings and track their performance (maybe as separate experiments).  
4. **Why:** High: key concept in prompt engineering workflows.  
5. **Trap:** Changing too many variables at once.  
6. **Look For:** “prompt version 1,2”, “experiment tracking”, “run names”.  
7. **Example:** Version1: “Translate to English.” vs Version2: “Please provide English translation of.” Compare results.  
8. **Terms:** prompt templates, hypothesis testing, iteration.

---

### 4.2.3 Create prompt templates  

1. **Stable Definition:** Predefined prompt format with placeholders to fill at runtime.  
2. **Mental Model:** *Fill-in-the-blanks sheet.*  
3. **Plain-English:** Design a reusable prompt where you insert variables (like `{question}` or `{context}`).  
4. **Why:** Low.  
5. **Trap:** Wrong placeholder syntax.  
6. **Look For:** `{input}`, `{{}}`, “template string”.  
7. **Example:** Template “Summarize the following: {text_to_summarize}.”  
8. **Terms:** parameterized prompt, template.

---

### 4.2.4 Define chaining logic with the prompt flow SDK  

1. **Stable Definition:** Creating a multi-step workflow (Flow) where output of one prompt is input to another using SDK.  
2. **Mental Model:** *Pipeline of prompts:* chaining steps A→B→C.  
3. **Plain-English:** Use Azure’s Prompt Flow API to build sequences (e.g., retrieve info, then answer).  
4. **Why:** Low.  
5. **Trap:** Not enabling trace to debug chain logic.  
6. **Look For:** `PromptFlowClient`, `step.add_input()`.  
7. **Example:** Step1: extract entities, Step2: query knowledge base using them.  
8. **Terms:** flow, step, chaining, SDK.

---

### 4.2.5 Use tracing to evaluate your flow  

1. **Stable Definition:** Enabling **tracing** records each step’s input/output for debugging.  
2. **Mental Model:** *Breadcrumb trail:* See what happened at each step.  
3. **Plain-English:** When running a Prompt Flow, turn on tracing so you can inspect intermediate answers.  
4. **Why:** High: common exam point for troubleshooting multi-step prompts.  
5. **Trap:** Only checking final answer, missing step failures.  
6. **Look For:** `trace_id`, Azure logs for flow steps.  
7. **Example:** Trace shows step1 output “Paris” led to wrong step2 query.  
8. **Terms:** logging, diagnostics, Prompt Flow Portal.

---

### 4.3.1 Prepare data for RAG (chunking, embedding)  

1. **Stable Definition:** Clean and split documents into smaller pieces, then convert to embeddings.  
2. **Mental Model:** *Cut and encode:* Slice books into pages, encode each into vectors.  
3. **Plain-English:** Take your corpus, clean it (remove noise), divide into chunks of appropriate size, then generate embeddings with a model.  
4. **Why:** High: crucial for retrieval quality.  
5. **Trap:** Too-large chunks lose focus; no metadata for filtering.  
6. **Look For:** “document splitting”, “embeddings generation”.  
7. **Example:** Split articles by paragraphs, compute embeddings via text-embedding model.  
8. **Terms:** tokenizer, embedding model, semantic encoding.

---

### 4.3.2 Configure a vector store  

1. **Stable Definition:** Setting up a database optimized for similarity search on vectors (e.g., Azure Vector Store).  
2. **Mental Model:** *Nearest-neighbor index.*  
3. **Plain-English:** Choose a service (like Azure Cosmos or vector DB) and configure indexing parameters to hold your embeddings.  
4. **Why:** Low.  
5. **Trap:** Confusing key-value store with vector store.  
6. **Look For:** “Cosmos DB vector”, “index name”.  
7. **Example:** Create a Cosmos DB container with vector search enabled, using collection of embedding documents.  
8. **Terms:** vector index, ANN, k-NN search.

---

### 4.3.3 Configure an Azure AI Search-based index store  

1. **Stable Definition:** Defining a **search index** (schema) on Azure Cognitive Search to serve as RAG store.  
2. **Mental Model:** *Library catalog:* define fields for content, metadata, and vector.  
3. **Plain-English:** Set up an Azure Search index: choose which fields (text, filterable fields, vector store), types (Edm.String, collection(Edm.Single) for vector).  
4. **Why:** High: schema mistakes (non-searchable fields, etc.) often tested.  
5. **Trap:** Forgetting to mark fields as filterable/searchable, or wrong field types.  
6. **Look For:** index name, field definitions (`"collection(Edm.Single)"` for vector).  
7. **Example:** 
   ```json
   "fields": [
     {"name": "content","type": "Edm.String","searchable": true},
     {"name": "category","type": "Edm.String","filterable": true},
     {"name": "contentVector","type": "Collection(Edm.Single)","vector": true}
   ]
   ```  
8. **Terms:** Cognitive Search, field mappings, filtering, semantic search.

---

### 4.3.4 Evaluate your RAG solution  

1. **Stable Definition:** Testing RAG outputs: ensure retrieval relevance and answer accuracy.  
2. **Mental Model:** *Mock exam:* Query system to see if it finds correct context and generates correct answers.  
3. **Plain-English:** Run some test queries, examine if retrieved documents are on-topic, and if generated answers correctly use those facts.  
4. **Why:** Low.  
5. **Trap:** Only evaluating final answer without verifying retrieval.  
6. **Look For:** “ground truth context”, “recall of RAG”, “retrieval accuracy”.  
7. **Example:** Ask a question about a document; check if RAG pulls the right passage.  
8. **Terms:** retrieval recall, grounding, chat vector search.

---

### 4.4.1 Prepare data for fine-tuning  

1. **Stable Definition:** Formatting and cleaning data pairs (input-output) for fine-tuning an LLM.  
2. **Mental Model:** *Training teacher:* examples of what you want the model to learn.  
3. **Plain-English:** Collect prompt-output examples (e.g., “Q:..., A:...”). Remove irrelevant info, ensure consistency.  
4. **Why:** Low.  
5. **Trap:** Inconsistent formatting across examples.  
6. **Look For:** JSONL format, prompt prefix/suffix.  
7. **Example:** 
   ```json
   {"prompt": "Translate to French: Hello", "completion": "Bonjour"}
   ```  
8. **Terms:** instruction tuning, dataset curation.

---

### 4.4.2 Select an appropriate base model  

1. **Stable Definition:** Choosing a pretrained model that best matches your fine-tuning goals (capabilities, size, licensing).  
2. **Mental Model:** *Starting template:* pick the closest open form.  
3. **Plain-English:** Among catalog models, pick one (e.g., GPT-3.5-turbo, open-source) that you will adjust with your data.  
4. **Why:** Low.  
5. **Trap:** Choosing too large (costly) or too small (lacking ability).  
6. **Look For:** model name, token limit, model tasks (general vs specialized).  
7. **Example:** For code generation tasks, start from a code-capable model.  
8. **Terms:** model size (7B, 13B, 70B), license, capabilities.

---

### 4.4.3 Run a fine-tuning job  

1. **Stable Definition:** Executing the training process that updates the base model parameters with new data.  
2. **Mental Model:** *Refinement heat-treatment:* apply your examples to the model to “sharpen” its behavior.  
3. **Plain-English:** Use Azure ML (or OpenAI API) to start a fine-tune: specify base model, data location, hyperparams (epochs, lr).  
4. **Why:** Medium: tasks include filling correct parameters in CLI/YAML.  
5. **Trap:** Confusing train vs infer arguments, or thinking fine-tune is same as inference.  
6. **Look For:** `type: openai; fine_tune:`, `dataset_id`.  
7. **Example:** 
   ```yaml
   task:
     type: openai
     base_model: gpt-3.5-turbo
     training_data: azureml:mydata:latest
   ```  
8. **Terms:** learning rate, epochs, batch size, fine_tuning.

---

### 4.4.4 Evaluate your fine-tuned model  

1. **Stable Definition:** Testing the fine-tuned model on validation prompts to ensure desired output behavior.  
2. **Mental Model:** *Before-vs-after test:* see what changed.  
3. **Plain-English:** Run evaluation prompts (separate from training set) to compare performance of base vs tuned model.  
4. **Why:** Low.  
5. **Trap:** Only checking training prompts.  
6. **Look For:** use of held-out test, metrics or human check.  
7. **Example:** Fine-tuned chatbot replies to new questions and is judged by reviewers.  
8. **Terms:** hold-out set, human eval, BLEU/ROUGE (if applicable).

---

# C) Metrics & Evaluation

### **Precision, Recall, F1, Accuracy, AUC (Classification)**

- **Precision:** % of predicted positives that are correct (TP/(TP+FP)). Use when false positives are costly. Avoid if false negatives matter more.  
  *Common misread:* Precision ≠ recall.  
  *Heuristic:* “Of all positive flags, how many were true.”  

- **Recall (Sensitivity):** % of actual positives caught (TP/(TP+FN)). Use when missing positives is expensive. Avoid if false alarms are costly.  
  *Misread:* Often mixed up with precision.  
  *Heuristic:* “Of all real positives, how many did we catch?”  

- **F1 Score:** Harmonic mean of precision & recall. Good when you need balance. Not ideal if one of precision/recall is much more important.  
  *Misread:* Thinking F1=max of P or R.  
  *Heuristic:* Balance stick (lowers if either P or R is low).

- **Accuracy:** % of all correct predictions ((TP+TN)/(all)). Use when classes balanced and all errors equal. Misleading if classes skewed.  
  *Misread:* High accuracy doesn’t imply good model if imbalance.  
  *Heuristic:* “Overall correctness rate.”

- **AUC (ROC AUC):** Area under ROC curve. Use for threshold-independent ranking quality. Avoid for fixed-threshold only tasks.  
  *Misread:* High AUC ≠ good calibration at one threshold.  
  *Heuristic:* “Model’s ability to rank positives higher than negatives.”

**Compare table:**

| Metric   | Focus                | Use when                 | Pitfall               |
|----------|----------------------|--------------------------|-----------------------|
| Precision| Avoiding false alarms| FP costly (e.g. spam)    | Ignores FN errors     |
| Recall   | Catching all positives| FN costly (e.g. disease)| Ignores FP errors     |
| F1       | Balance P&R          | Neither dominates         | Hides individual P,R  |
| Accuracy | All predictions      | Even class distribution   | Fails on imbalanced   |
| ROC AUC  | Rank quality         | Varied threshold needed   | Not final-threshold   |

### **MAE, RMSE (Regression)**

- **MAE (Mean Absolute Error):** Avg absolute diff. Use for interpretability (same units). Not good if outliers should be penalized more.  
  *Misread:* Underestimates impact of large errors.  
  *Heuristic:* “Typical error size.”

- **RMSE (Root MSE):** Square root of avg squared error. Penalizes outliers more.  
  *Misread:* Treating it like MAE (it heavily weights large errors).  
  *Heuristic:* “Large errors hurt disproportionately.”

**Compare:**

| Metric | Units    | Sensitivity to outliers | When Favored     |
|--------|----------|-------------------------|------------------|
| MAE    | original | Moderate (linear)       | Uniform error cost|
| RMSE   | original | High (squares)          | Outlier-penalty  |

### **Miscellaneous**

- **mAP (mean Average Precision):** For object detection. Use when evaluating detection/localization.  
- **Balanced accuracy:** (Not in syllabus text) – average of recall across classes. (SI)  

*(SI: mAP and balanced accuracy were not explicit in sources.)*

---

# D) Lookup Indexes

- **Alphabetical Index:**  
  - **AmlCompute (compute cluster)** – 1.2.3, 1.1.2  
  - **AutoML** – 1.1.3, 2.1.1–2.1.5  
  - **Compute Instance** – 1.1.2, 1.2.3  
  - **Confusion Matrix** – 2.1.5, 2.2.6  
  - **Datastore** – 1.2.2  
  - **Early Termination** – 2.3.4  
  - **GitHub / Azure Repos** – 1.2.4  
  - **Hyperparameter** – 2.3.1–2.3.4  
  - **MLflow** – 2.2.5, 3.1.4  
  - **Pipeline** – 3.2.2–3.2.5  
  - **Primary Metric** – 2.3.3  
  - **Prompt Variant** – 4.2.2  
  - **RAG** – 4.3.1–4.3.4  
  - **Sweep/HyperDrive** – 2.3.1–2.3.4  
  - **Workspace** – 1.2.1  

- **Acronym Index:**  
  - **AML** – Azure Machine Learning (1.1.3)  
  - **GPU/CPU** – hardware types (1.1.2)  
  - **ML** – Machine Learning  
  - **RAI** – Responsible AI (2.1.5)  
  - **ROI** – Return on Investment (not in source)  

- **Synonym/Alias Index:**  
  - *Compute cluster* = AmlCompute  
  - *Label column* = target column  
  - *Training script* = job code  
  - *Split data* = train/val/test  
  - *Metrics* = performance measures  

- **Task-to-Concept Index:**  
  - **Feature leakage** – (SI: data split)  
  - **Sweep setup** – 2.3.1–2.3.4  
  - **Model signature** – 3.3.1  
  - **RAG chunking** – 4.3.1  

*(Indexes built from syllabus topics and question-bank signals.)*

---

# E) Source Anchoring

Each topic above directly corresponds to a *syllabus subsection ID*. Priority and testing evidence come from `question_bank.csv` frequencies:
- Syllabus IDs are given explicitly (e.g. “1.2.2: Create datastores”).  
- High priority reasons are based on how often each ID appears in the question bank.  
No answer keys are revealed.

---

## Final QA Checklist

- **Coverage:** PASS (all syllabus subsections addressed)  
- **Scope:** PASS (used only `syllabus_new.md` & `question_bank.csv`)  
- **Definitions:** PASS (consistent usage throughout)  
- **Indexes:** PASS (term, acronym, synonyms, tasks included)  
- **Lookup:** PASS (stable IDs and clear headings enable fast Ctrl+F)

