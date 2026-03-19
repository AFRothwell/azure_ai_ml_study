# Syllabus Source

# Designing, Implementing, and Operating Data Science & ML Workloads on Azure

This syllabus outlines the knowledge areas, skills, and hands-on capabilities required for designing, implementing, and operating data science and machine learning solutions on Azure. It serves as a comprehensive learning roadmap for professionals, independent of any specific exam or certification.

## Practitioner Profile

### Role Responsibilities

- Designing and creating a suitable working environment for data science workloads
- Exploring data
- Training machine learning models
- Implementing pipelines
- Running jobs to prepare for production
- Managing, deploying, and monitoring scalable machine learning solutions
- Using language models for building AI applications

### Skills and Experience

You are expected to have hands-on experience using:

- Azure Machine Learning
- MLflow
- Azure AI services (including Azure AI Search)
- Azure AI Foundry

## Section 1: Design and Prepare a Machine Learning Solution

### Practical Execution Add-ons (Lab-derived)

**Execution workflow (high-value practice):**

- Provision workspace and core dependencies in a repeatable order.
- Validate compute targets, datastores, and default assets before model work.
- Create compute instance + cluster with autoscale and quota-aware sizing.
- Register datastore/data assets and verify access using CLI or SDK.

**Code/command patterns:**

```bash
# Datastore + data asset lifecycle pattern
az ml datastore create -f datastore.yml
az ml data create -f mltable-data.yml
az ml data list --name <data_asset_name>
```

**Hands-on lab mapping:** `02-Explore-Azure-Machine-Learning`, `02-Explore-developer-tools`, `03-Make-data-available`, `04-Work-with-compute`, `04-Work-with-environments`.

**Success checks:**

- Workspace has reachable datastores and at least one ready compute target.
- Setup can be repeated from clean state using documented commands.

### Subsection 1.1: Design a machine learning solution

#### Sub-subsection 1.1.1: Identify the structure and format for datasets

**Key Knowledge, Concepts, and Tasks:**

- Distinguish between **structured data** (adheres to a fixed schema, e.g. relational tables with defined columns/types), **semi-structured data** (no rigid table structure but uses tags/metadata, e.g. JSON or XML documents), and **unstructured data** (no predefined model or schema, e.g. free text files, images, audio).
- Be familiar with common **data file formats** for machine learning datasets: **CSV/TSV** (delimited text tables), **JSON** (semi-structured text), **Parquet** (columnar binary format), etc., and know when each is appropriate (e.g. Parquet for large tabular data).
- Ensure that for **supervised ML**, the data is organized in a **tabular form** with each row as a sample, columns as features, and a designated target label column. Plan to include all relevant features and clearly identify the label or outcome column.
- Plan how to **split datasets** into training, validation, and testing sets (for example, using a hold-out test set or cross-validation) to enable model evaluation and avoid overfitting. Determine the splitting strategy early in the solution design.
- Understand the need for **data preprocessing and transformation** to prepare the dataset for modeling. Identify tasks such as cleaning missing values, normalizing or scaling features, encoding categorical variables, and feature engineering required to get the data into the right structure and format for training.

**Relevant Azure Features and Tools:**

- **Azure Machine Learning datastores and data assets:** Use datastores to connect to structured data sources (like CSV/Parquet files in Blob storage) and register data assets (tabular or file datasets) in the workspace. Azure ML **MLTable** definitions allow specifying how to parse and structure raw data into tabular form for training.
- **Azure Data Factory / Azure Synapse Pipelines:** Azure services to perform ETL/ELT processes - useful for transforming or aggregating data into the desired format before machine learning. These can be used to convert unstructured/semi-structured data into structured datasets for ML.
- **Azure Machine Learning Studio - Data labeling & transformations:** The Azure ML Studio interface provides tools for basic data profiling and dataset preview. For image or text data, Azure ML's data labeling tool can help attach labels to unstructured data, preparing it for model training.
- **Azure Open Datasets and Data Catalogs:** Azure provides sample structured datasets (in formats like CSV/Parquet) and a data catalog; these can serve as readily formatted data sources for experimentation and ensure the data is in a known structure.
- **Python libraries in Azure ML notebooks:** Tools like **pandas** for CSV/JSON parsing, **pyarrow** for Parquet, and **azureml-data** SDK for reading from Azure storage. These help in reading, exploring, and manipulating dataset format within Azure ML compute environments.

#### Sub-subsection 1.1.2: Determine the compute specifications for machine learning workloads

**Key Knowledge, Concepts, and Tasks:**

- Identify the **compute requirements** of the ML workload: consider the size of data, model complexity, and training workload to determine needed CPU cores, memory, GPU acceleration, and disk throughput. For example, deep learning or computer vision training may require GPU-enabled machines, whereas simpler jobs might use CPU VMs.
- Know the types of **Azure Machine Learning managed compute**: a **Compute Instance** (single VM for development) vs. a **Compute Cluster** (scalable multi-node cluster for jobs). Compute clusters support auto-scaling (scaling out for big training jobs and scaling in when idle). Compute instances are single-node and meant for interactive use (not auto-scaling).
- Be aware of **Azure VM SKU families** and sizes suited for ML: e.g. general-purpose vs. memory-optimized vs. compute-optimized VMs, and GPU VM series (like NC, ND series for GPU). Choose VM sizes that match the workload (e.g. GPU VMs for deep learning, high-memory VMs for large data). Understand that some specialized VM sizes (GPUs, HC/HB HPC series) may require quota increases or special availability in certain regions.
- Decide between using **dedicated VMs vs. low-priority (spot) VMs** on compute clusters for cost optimization. Low-priority nodes can significantly reduce costs for non-urgent or resilient training jobs (with the risk of eviction). Configure auto-scale settings such as minimum nodes = 0 to shut down the cluster when idle, or use **Azure ML serverless compute** to let Azure manage the scaling to zero automatically when jobs complete.
- Plan for **network and storage considerations** for the compute: ensure the compute resources can efficiently access training data (preferably in the same Azure region to minimize latency). If using secured data sources, configure the compute within a **virtual network** or with appropriate access so it can reach storage (e.g. enabling a compute cluster in a VNet with no public IP for secure data access). Account for any necessary NVMe or premium SSD requirements if the workload needs high disk I/O (for example, large data reads/writes during training).
- Consider any needed **distributed training capabilities**: if the solution requires multi-node distributed training (using frameworks like MPI, Horovod, or PyTorch DDP), ensure the chosen compute target supports inter-node communication (in Azure ML, an AmlCompute cluster can be used for multi-node jobs). Select VM sizes with fast interconnect (e.g. InfiniBand) for HPC workloads as needed.

**Relevant Azure Features and Tools:**

- **Azure Machine Learning Compute Clusters:** Managed clusters in AML that can be configured via Azure ML Studio, CLI (az ml compute create --type AmlCompute), or SDK. Key settings include VM size (SKU), min/max nodes, idle seconds before scale-down, and whether to use low-priority nodes. These clusters handle job scheduling and autoscaling for training jobs.
- **Azure Machine Learning Compute Instances:** Managed single-VM machines for development (notebook) purposes. Created via AML Studio or CLI, with selectable CPU/GPU VM sizes. They are typically used for running interactive experiments or lightweight jobs and come preconfigured with common ML environments.
- **Azure VM SKUs and Quota Management:** Use Azure's VM documentation or az ml compute list-sizes to find available VM sizes for AML in a region. Use Azure's quota management (via the Portal or CLI) to request more cores or specific GPU family quota if the project demands large or many VMs.
- **Virtual Network integration for compute:** Azure ML allows compute clusters/instances to be created inside a virtual network (using no-public-IP mode). In the AML Studio "Compute" creation UI or in CLI YAML, you can specify a subnet for the compute. Azure also offers a **Managed VNet** feature for the workspace to automatically isolate all computes. Tools: Azure Portal or CLI for network configuration.
- **Azure Monitor for compute utilization**: To optimize specifications, use Azure Monitor or AML metrics to observe compute utilization during runs. This can inform if the chosen VM size is under or over-provisioned (e.g., GPU utilization metrics, memory usage), enabling adjustments to the compute specification.

#### Sub-subsection 1.1.3: Select the development approach to train a model

**Key Knowledge, Concepts, and Tasks:**

- Choose between a **code-first development approach** versus a **low-code/no-code approach** for model training based on project requirements and team expertise. For instance, decide if you will write custom training scripts (using Python notebooks or the SDK) or leverage Azure ML's no-code solutions like Automated ML or the visual Designer.
- Understand **Automated Machine Learning (AutoML)** as an option: it automatically iterates over algorithms and hyperparameters to find the best model, requiring no code. AutoML is suitable when you want quick baseline models or have limited coding expertise. Be able to identify scenarios (e.g. tabular classification/regression, time-series forecasting) where AutoML can be applied, and know its limitations (e.g. primarily supervised learning, limited customization of modeling).
- Understand the **Azure ML Designer** (visual interface) as a low-code solution: it allows building ML pipelines by dragging/dropping modules (data prep, training, etc.) on a canvas. This approach is useful for prototyping or when a graphical representation of the ML process is desired. Recognize that Designer has pre-built components but might be less flexible for very complex or custom training logic.
- Plan for a **custom code development** approach when needed: using **Azure ML Notebooks** or a local IDE with the Azure ML SDK to write Python code for data prep, model training, and evaluation. This approach gives full flexibility (you can use any ML library, custom algorithms, etc.). For example, using Jupyter notebooks on an AML Compute Instance provides a managed environment to run interactive experiments with all the power of cloud compute.
- Consider using the **Azure ML Python SDK or CLI for job submissions**: In a production scenario or for reproducibility, you might develop training code in a Python script and then use az ml job submit (CLI) or the SDK's MLClient to submit that training job to run on a remote compute cluster. This script-driven approach (often packaged as pipeline components or standalone jobs) is suited for advanced workflows and MLOps integration.
- Align the development approach with collaboration and version control practices. For example, if multiple data scientists are collaborating, using a code-first approach with a Git repository (and possibly a DevOps pipeline) might be preferable. Alternatively, for quick experiments or citizen data scientists, AutoML or Designer could be more appropriate.
- Evaluate if leveraging **prebuilt models or transfer learning** fits the scenario: In Azure, this could mean using Azure Cognitive Services or pre-trained models (like those in the Azure ML model registry or Hugging Face models) rather than training from scratch. Selecting this approach can drastically shorten development time for well-known tasks, though it may require custom fine-tuning code (which falls under code-first development).

**Relevant Azure Features and Tools:**

- **Azure ML Studio - Automated ML UI:** A guided tool in Azure ML Studio that lets you configure an AutoML experiment (select dataset, target column, task type, compute resources) entirely through the web interface. It automatically trains multiple models and provides a leaderboard of results. Also accessible via the Python SDK (azure.ai.ml.automl APIs for AutoML).
- **Azure ML Studio - Designer:** The drag-and-drop **Machine Learning Designer** in Azure ML Studio, containing modules for data input, data transformation, model training (with algorithms like linear regression, decision trees, etc.), model evaluation, and deployment. You connect these modules into a pipeline graph. It requires minimal coding (you can optionally insert custom Python/R script modules if needed).
- **Jupyter Notebooks in Azure ML:** The Azure ML Studio comes with an integrated Jupyter Notebook environment tied to Compute Instances. This allows writing and running code in Python (or R) notebooks with direct access to the workspace's datastores and compute. Data scientists can develop and iterate in these notebooks, then possibly convert them to scripts for automation.
- **Azure ML CLI v2 and Python SDK:** These tools support a code-centric workflow. For example, the CLI (az ml) can run YAML job definitions or execute Python scripts as jobs on remote compute. The Python SDK (azure.ai.ml) allows programmatically creating experiments, environments, and submitting jobs or pipelines. Both are crucial for implementing CI/CD or MLOps pipelines (e.g., integrating with Azure DevOps or GitHub Actions to retrain models automatically).
- **Visual Studio Code with Azure ML extension:** Provides an interface to work on Azure ML projects locally or connect to remote compute. VS Code can be used to author training scripts, then use the Azure ML extension to submit runs or create pipelines. It also has built-in Git integration, which is useful for version-controlling code.
- **Azure Databricks or Synapse Spark (if chosen):** In some solutions, the development approach might involve big data platforms. Azure ML can integrate with Azure Databricks (via attached compute) or Synapse Spark pools for data exploration and model development on large-scale data using PySpark or Spark MLlib. This is an alternate approach when dealing with massive datasets that require distributed data processing alongside model training.

### Subsection 1.2: Create and manage resources in an Azure Machine Learning workspace

#### Sub-subsection 1.2.1: Create and manage a workspace

**Key Knowledge, Concepts, and Tasks:**

- Understand that an **Azure Machine Learning workspace** is the fundamental container for all Azure ML resources (experiments, runs, models, datasets, etc.). It is a **logical resource in Azure that organizes and tracks all machine learning artifacts and processes**. Creating a workspace establishes a centralized place to manage ML assets and their history (including logged metrics, code snapshots, and outputs from training runs).
- Know the **workspace dependencies**: when you create an AML workspace, Azure will either create or require associated resources, such as a **Storage Account** (for data and artifact storage), a **Key Vault** (to store secrets like datastore credentials), an **Application Insights** instance (for logging, optional in newer workspaces), and an **Azure Container Registry** (for docker images, often optional/created on first model deployment). Each workspace has a default storage account and related **default datastores** (e.g., workspaceblobstore for blob storage, and workspacefilestore for file storage) that are automatically available.
- Be able to **create a new workspace** using different methods: via the Azure Portal (using the UI to specify workspace name, resource group, region, etc.), via the Azure CLI (az ml workspace create --name ...), or via Python SDK (for example, using Workspace.create() in the older SDK or deploying a Resource Manager template/Bicep). Recognize what inputs are needed: subscription, resource group, workspace name, region, and associated resource identifiers if reusing existing storage or key vault.
- Manage **access and security** for the workspace: understand Azure RBAC roles for Azure ML (e.g., **Workspace Owner, Contributor, Reader**, and specific roles like **AzureML Data Scientist** or **AzureML Engineer**). Assign roles to users or service principals to control who can access or modify the workspace and its resources. Also, know that workspaces can be secured via **virtual networks and private endpoints** - for instance, enabling a private link on the workspace and its storage to restrict access.
- Manage **workspace configuration** and lifecycle: tasks include updating workspace settings (like attaching an Azure Container Registry or changing the default datastore), monitoring workspace quota usage (e.g., how many cores are in use relative to limits), and deleting or moving workspaces if needed. Ensure you know how to retrieve workspace details (through AML Studio or CLI az ml workspace show) and how to **get a workspace handle in code** (e.g., using MLClient or a config JSON file) to programmatically interact with it.
- Plan for **multiple workspaces** usage if applicable: e.g., using separate workspaces for dev/test/prod environments or for different teams. Understand how you might export or import assets between workspaces (using registries or by re-registering models) and that workspaces are isolated from each other by design (each has its own set of resources).

**Relevant Azure Features and Tools:**

- **Azure Portal**: Can be used to create and configure Azure ML workspaces (through the "Machine Learning" resource creation blade). In Portal you set the workspace's resource group, region, and which storage/key vault to use or create. Also used for viewing access control (IAM) to manage roles on the workspace.
- **Azure Machine Learning Studio**: The web interface for an AML workspace. While the Studio is primarily for working _inside_ a workspace (managing experiments, models, etc.), it also provides some workspace-level management features, such as viewing the workspace properties, connected Azure resources, and user permissions. It's the primary UI for interacting with workspace content once the workspace is created.
- **Azure CLI (ML extension)**: The CLI tool (az ml workspace ...) allows scriptable workspace management. For example, az ml workspace create to create, az ml workspace update to attach additional resources like a container registry or enable encryption, and az ml workspace delete to remove a workspace. Use az ml workspace list or show to enumerate or get details of existing workspaces.
- **Azure ML Python SDK (v2)**: Using the Azure ML Python SDK, you can programmatically manage workspaces. For instance, MLClient.from_config() can connect to a workspace given a config file (containing subscription, resource group, workspace name). In SDK v1 (azureml-core), the Workspace.get() or Workspace.create() methods were used. This is useful for automation and integration in Python-based tooling.
- **Infrastructure as Code tools**: Azure ML workspace is an Azure resource, so it can be managed with ARM templates, **Bicep**, or **Terraform**. For example, there are ARM template schemas for deploying a workspace and associated storage/keyvault. This is relevant for enterprises that want to version-control workspace setup or include it in environment provisioning.
- **Azure Resource Manager and Monitoring**: The workspace resource can be monitored via Azure Monitor (for example, tracking Azure ML metrics or logs, which might go to Log Analytics if configured). Additionally, the **Azure ML SDK/CLI** allows enabling diagnostic settings on the workspace to send metrics and logs to Log Analytics or storage for audit purposes.

#### Sub-subsection 1.2.2: Create and manage datastores

**Key Knowledge, Concepts, and Tasks:**

- Understand that an **Azure ML datastore** is a configuration that **links the workspace to an Azure storage location**. It does not actually store data itself, but holds connection info (like a reference and credentials) to connect to a storage service (e.g. Azure Blob Storage, Azure Data Lake, etc.). By using datastores, you can give experiments and pipelines a convenient alias to access data without hard-coding storage connection strings.
- Know the **supported datastore types** and how to choose among them. Azure Machine Learning datastores can reference: **Azure Blob Storage containers**, **Azure Data Lake Storage Gen1 or Gen2** filesystems, **Azure File Shares**, and other Azure storage endpoints. Each datastore is of a specific type (e.g. azure_blob, azure_data_lake_gen2, etc.) depending on the backend. Ensure you select the correct type for your data source (for example, use Azure Data Lake Gen2 type for ADLS Gen2 so you can leverage hierarchical namespace if needed).
- Handle **authentication for datastores** securely. Azure ML datastores support two main auth approaches: **credential-based** (you provide secrets like account keys, SAS tokens, or service principal credentials which AML stores securely in Key Vault) and **identity-based** (using the workspace's managed identity or your Azure AD identity to access data). Be able to set up a datastore with service principal creds or with the workspace's managed identity having appropriate access to the storage.
- Tasks for **creating a datastore**: Provide necessary parameters like the datastore name, storage account name/URL, container or file system name, and credentials (if not using identity). This can be done via AML Studio UI (Datastores section, "New Datastore"), via CLI (az ml datastore create --type ...) or SDK (ml_client.datastores.create_or_update() in v2, or Datastore.register() in SDK v1). Verify the connection by testing data access (e.g., listing files) after creation.
- Manage **default datastore** and listing/updating datastores: know how to retrieve datastore details (for example, list datastores in the workspace to find what connections already exist), change the **default datastore** (the one used implicitly for dataset uploads - by default workspaceblobstore), or update credentials if they rotate. Also, know how to delete a datastore if no longer needed.
- Ensure **data accessibility and performance**: If the datastore references a secure storage (like a blob container with firewall), configure the workspace or compute with appropriate networking so it can access it (via VNet or enabling workspace-managed identity and granting it access). Additionally, consider data locality - using a datastore pointing to data in the same region as the compute for faster data movement.

**Relevant Azure Features and Tools:**

- **Azure ML Studio - Datastores UI:** Provides a graphical interface to create and manage datastores. You can select storage type, input credentials or choose identity-based access, and test the connection. It's useful for quick setup without coding.
- **Azure ML CLI v2 - Datastore commands:** az ml datastore create allows creating datastores via YAML specifications. For example, you can write a YAML with datastore details (name, type, container, account name, credentials) and run az ml datastore create --file datastore.yaml. There are also az ml datastore show/list commands to inspect them. This is useful for scripting setup of datastores or including them in infrastructure-as-code pipelines.
- **Azure ML Python SDK (v2)**: The SDK provides Datastore and data abstraction classes to manage datastores in code. For instance, ml_client.datastores.get("&lt;name&gt;") to fetch, or create_or_update to register new ones. In SDK v1, azureml.core.Datastore had methods like register_azure_blob_container or register_azure_data_lake_gen2 for specific types.
- **Azure Storage Explorer / Azure Portal**: While not an AML feature, these tools are helpful to verify that the storage accounts/containers referenced by datastores are accessible and to inspect data. Azure Portal also manages access control (e.g., Shared Access Signatures or Access keys) which may be used in datastore configurations.
- **Azure ML integration with Azure Key Vault**: When using credential-based auth for datastores, Azure ML stores secrets (like storage keys) in the Key Vault associated with the workspace. Understanding this helps in troubleshooting issues (like expired credentials or vault access problems).

#### Sub-subsection 1.2.3: Create and manage compute targets

**Key Knowledge, Concepts, and Tasks:**

- Distinguish between compute target types in Azure ML: **Compute Instances** (for interactive use, one VM per instance), **Compute Clusters (AmlCompute)** for on-demand scalable training, **attached computes** (like attaching Azure Databricks, Azure Synapse Spark pools for big data, or virtual machines/Kubernetes like Azure Arc or HDInsight). Know when to use each type (e.g., clusters for training jobs, instances for development notebooks).
- **Create a Compute Instance**: specify a VM size (CPU or GPU), name, and optionally a compute environment (like an Ubuntu DSVM image). Compute Instances are typically used by individual users for running Jupyter notebooks or light jobs. Understand that compute instances have an OS and come preloaded with Azure ML SDK and common ML packages, and they can be stopped/started to manage costs.
- **Create a Compute Cluster (AmlCompute)**: define the cluster name, VM SKU, min and max nodes, and idle time before scale-down. Clusters are used for submitting jobs (training, batch inference, etc.). They will auto-scale within the specified min-max range. Understand how to monitor cluster status (how many nodes are up, running, idle) and adjust scaling settings or manually scale if needed.
- **Attach existing computes**: Azure ML can attach external compute targets. For example, attach an **Azure Databricks cluster**, an **HDInsight cluster**, or a **remote VM** as a compute target. This is configured via CLI/SDK (az ml compute attach) and allows leveraging those for training jobs when appropriate. Also, attach **Azure Kubernetes Service (AKS)** clusters for inference serving or **Azure Arc** for on-premises scenarios. Know that attaching requires network connectivity and proper authentication credentials to the external resource.
- Manage **compute lifecycle**: know how to start/stop compute instances (to save cost when not in use), resize or update compute clusters (change min/max nodes, or VM size by creating a new cluster if needed). Understand scheduling options, e.g., using Azure Automation or scripts to shut down computes after hours if policy requires.
- **Monitor and troubleshoot computes**: Check activity on a compute cluster to ensure jobs are running as expected. For example, if a cluster is not scaling up, verify that there are available quota and that the cluster's settings allow scaling. If nodes fail to start (enter an error state), check Azure ML error messages or underlying Azure VM statuses.
- Consider **cost and utilization**: track how often clusters are at maximum vs idle. For infrequently used compute, keep min nodes at 0 to avoid idle costs. For critical, frequent jobs, consider keeping some nodes warm (min > 0) to reduce startup latency.
- Use **tags or naming conventions** for compute targets to identify their purpose (e.g., "dev-cluster", "prod-inference-aks") and assign cost responsibility.

**Relevant Azure Features and Tools:**

- **Azure ML Studio (Compute section)** - GUI to create and manage compute targets. Here you can create new Compute Instances or Clusters with a guided form (select VM size, etc.), view their status (running, stopped, scaling, errors), and perform actions like start/stop (for CIs), or scale and delete. It also shows attached computes and endpoints for managed online endpoints in separate tabs.
- **Azure CLI - Compute commands:** az ml compute allows creating and managing computes via CLI. For example, you can create a cluster with a YAML definition (az ml compute create -f cluster.yml specifying properties like vm_size, min_instances, max_instances). Other commands: az ml compute list, show, update, and delete. There are also subcommands for special attachments (e.g., az ml compute attach --type aks for attaching an AKS cluster).
- **Python SDK:** The azure.ai.ml SDK provides an interface to define compute targets in code (though many compute operations are more commonly done via CLI or portal). For instance, you might use ml_client.compute.begin_create_or_update(compute) where compute is an AmlCompute object configured with size and scaling. In SDK v1, ComputeTarget.create(workspace, name, provisioning_config) was used. SDK also allows attaching computes via appropriate config classes.
- **Azure Resource Management for compute:** Each Compute Instance or Cluster is backed by actual Azure resources (VMs, Virtual Machine Scale Sets for clusters, etc.). While Azure ML manages them, you can view these in the Azure Portal (they appear in the workspace's resource group). This means standard Azure tools like Azure Monitor can be used to set up alerts on CPU usage or to track costs per VM. Additionally, if you need to apply specific customizations (like custom VM extensions), you'd do that at the Azure resource level (with caution, as AML expects to control the lifecycle).
- **Integration with VS Code and Notebooks:** For compute instances, Azure ML allows an "open in VS Code" or Jupyter, which leverages the compute instance as a remote server. The **VS Code Azure ML extension** can connect to a compute instance's Jupyter server for an improved editing experience. This tool is relevant to manage and utilize compute instances effectively during development.
- **Auto-scaling and auto-pausing tools:** Azure ML automatically handles scaling based on jobs in queue for AmlCompute. There aren't direct user-facing tools to trigger scaling aside from submitting jobs (which request nodes) or adjusting min/max. However, one can use the Azure CLI or SDK to manually scale out a cluster (by temporarily upping min nodes) if needed. Azure Monitor can be used to monitor how often the cluster scales to max (to consider increasing max nodes) or stays idle (to maybe reduce max or use smaller VMs).
- **Quotas and regions interface:** Use the Azure Portal's **Usage + quotas** for Machine Learning to check available quota for CPU/GPU cores per region and request increases if needed. This is an important administrative tool to ensure your chosen compute target can actually spin up the desired number of VMs.

#### Sub-subsection 1.2.4: Set up Git integration for source control

**Key Knowledge, Concepts, and Tasks:**

- Understand how **Git integration in Azure ML** works: Azure ML doesn't host a git repository itself, but it can integrate with external Git services (like GitHub or Azure DevOps Repos) to version-control your code. This integration can track the repository state (commit hash, branch) for each experiment run, enabling reproducibility by knowing exactly which code version produced a given model.
- Know how to **enable Git for your workspace's development environment**. Commonly, you would clone your Git repository into the Azure ML Compute Instance or use the integrated terminal to initialize a repo. Azure ML Studio's notebook interface supports Git operations (you can link a GitHub account to easily push/pull). A typical setup: open a terminal on a Compute Instance, run git clone &lt;repo URL&gt; (with authentication via PAT or SSH), and work within that folder. Alternatively, use VS Code to clone the repo directly to the compute.
- Manage **authentication for Git**: If using GitHub, you might use SSH keys (Azure ML terminal can generate an SSH key, which you add to GitHub) or personal access tokens for HTTPS. If using Azure DevOps, you might use a PAT or configure the credentials in the Git credential manager on the compute instance. It's important to store these securely (Azure ML doesn't store Git creds by itself; you manage them like on any VM via Git configuration).
- Ensure that **collaboration workflow** is established: e.g., multiple users can work on the same repository by cloning it on their compute instances. Each can push/pull changes to the remote. Git integration means you should practice normal Git workflows (branches, commits, merges). Azure ML doesn't impose a specific branching model, but you might have a dev branch for experiments and a main branch for production code, etc., depending on team conventions.
- Understand that when you **submit a training job via Azure ML SDK or CLI**, if your code is in a local Git repo, Azure ML will log the repo information with the run metadata (commit ID, etc.). This is automatic if the directory is a git repo. This helps with traceability. However, Azure ML will _not_ automatically push your code changes to remote - that's still a manual Git operation you must do.
- Know how to **associate a Git repository with Azure ML Studio** for notebooks. In the AML Studio notebook UI, there is an option to link a GitHub account so that you can directly save notebooks to a GitHub repo. Setting this up involves authorizing GitHub and choosing a repository. This is particularly useful for versioning Jupyter notebooks.
- Troubleshoot Git integration issues: for example, dealing with large files (you might need Git LFS if you accidentally commit data), or handling credentials (if Git operations fail due to auth, you may need to reconfigure PAT/SSH). Also, ensure that .gitignore is used to avoid committing Azure ML config files or output data.

**Relevant Azure Features and Tools:**

- **Azure ML Studio - Notebook Git integration**: In the notebook interface, there are features to connect to Git. For instance, you can link your GitHub identity and then perform commits from the UI. The interface may show the current branch and allow syncing. This is found in the top toolbar of the notebook editor (look for the Git icon).
- **Compute Instance Terminal / Git CLI**: The full power of Git is available via the command-line on a compute instance. Using the terminal, you can run standard Git commands (git init, git clone, git add/commit, etc.). This is a primary method to integrate source control. Since the compute instance runs Linux, you have open-source Git installed and can configure SSH keys (using ssh-keygen, as documented, to set up SSH auth).
- **Visual Studio Code + Remote connection**: The Azure ML extension for VS Code allows connecting to your AML compute instance. Once connected, you can use VS Code's built-in source control panel for Git. This provides a familiar GUI to stage changes, commit, push, pull, and create branches. It's an effective way to work with code on Azure ML while using Git as if you were local.
- **GitHub Actions / Azure DevOps Pipelines**: While not part of Azure ML directly, know that you can integrate Azure ML with CI/CD workflows that pull from Git. For example, a GitHub Actions workflow could trigger on a push to main branch and use Azure ML CLI/SDK to run training or deploy a model. Similarly, Azure DevOps pipelines can be set to automate ML workflows using code from repos. Azure ML provides action templates or examples for these integrations (e.g., published MLOps pipeline examples).

## Section 2: Explore Data and Run Experiments

### Practical Execution Add-ons (Lab-derived)

**Execution workflow (high-value practice):**

- Run a full AutoML tabular cycle from dataset setup to leaderboard interpretation.
- Track experiments with MLflow using consistent metrics and artifacts.
- Submit sweep jobs with explicit objective, search space, and early termination.
- Execute pipeline jobs with component handoff and validate logs/outputs.

**Code/command patterns:**

```python
# Sweep + objective pattern
from azure.ai.ml import command, sweep
from azure.ai.ml.sweep import Choice, Uniform

train_job = command(
  code="./src",
  command="python train.py --lr ${{inputs.lr}} --max_depth ${{inputs.max_depth}}",
  inputs={"lr": 0.01, "max_depth": 5},
  compute="azureml:<cluster>",
  environment="azureml:<env>:<version>",
)

sweep_job = sweep(
  train_job,
  sampling_algorithm="random",
  primary_metric="accuracy",
  goal="Maximize",
  search_space={"lr": Uniform(min_value=0.0001, max_value=0.1), "max_depth": Choice([3, 5, 7, 9])},
)
```

**Hands-on lab mapping:** `06-AutoML-classification-model`, `07-Notebooks-mlflow-tracking`, `09-Hyperparameter-tuning`, `09-Run-pipelines`.

**Success checks:**

- AutoML winner selection and metric rationale are documented.
- MLflow captures comparable parameters, metrics, and artifacts per run.
- Sweep and pipeline definitions are reproducible from saved specs.

### Subsection 2.1: Use automated machine learning to explore optimal models

#### Sub-subsection 2.1.1: Use automated machine learning for tabular data

**Key Knowledge, Concepts, and Tasks:**

- Identify supported tabular AutoML task types, including **classification**, **regression**, and **time-series forecasting** (with appropriate time column and forecast horizon settings for forecasting).
- Prepare and input tabular datasets for AutoML (e.g. register data assets or datastores in Azure ML, specify the **label (target) column** for the prediction task).
- Configure an AutoML experiment for tabular data with parameters such as **experiment name**, **compute target (cluster)**, **max run time** or iteration count, and the **primary metric** to optimize (for regression tasks, the default primary metric is normalized root mean squared error (NRMSE) in Azure AutoML)[\[1\]](https://techcommunity.microsoft.com/blog/fasttrackforazureblog/predicting-stock-price-using-azure-automated-machine-learning-automl-in-few-clic/3630490#:~:text=b,down%20menu).
- Select the appropriate ML task in the AutoML settings (e.g. choose classification vs. regression based on the label data type) and let AutoML automatically handle model training for that task.
- Allow AutoML to perform **automatic featurization/preprocessing** on tabular data (handling missing values, normalization, categorical encoding, feature generation) unless custom preprocessing is done prior.
- Leverage AutoML to automatically explore **multiple algorithms and hyperparameter combinations** for tabular data (e.g. tree-based models, ensembles, linear models, etc.) and rank models by performance.
- Understand that AutoML for tabular data can optionally utilize **deep learning** models or advanced techniques if enabled, and can automatically do **ensemble modeling** (like voting/stacked ensembles) to improve the best model.

**Relevant Azure Features and Tools:**

- **Azure Machine Learning Studio** - Automated ML UI for tabular data (supports classification, regression, and forecasting experiments with guided setup).
- **Azure ML Python SDK v2** - AutoML job classes for tabular tasks (e.g. TabularClassificationJob, TabularRegressionJob or configuration of AutoML via the azure.ai.ml SDK).
- **Azure ML CLI v2** - YAML specification for AutoML jobs (allowing definition of experiment settings, data inputs, and task type for tabular AutoML via command-line).
- **Azure ML Compute Clusters** - Compute target (CPU or GPU cluster as needed) on which AutoML tabular training runs are executed.
- **Azure ML Datastores and Data Assets** - Used to provide training data to AutoML (e.g. linking to Azure Blob Storage or ADLS data; registered datasets that AutoML can directly consume).

#### Sub-subsection 2.1.2: Use automated machine learning for computer vision

**Key Knowledge, Concepts, and Tasks:**

- Recognize that Azure AutoML can automate model training for **computer vision** tasks on image data, including **image classification** (multi-class or multi-label), **object detection**, and **image segmentation**.
- Provide image data in the required format for AutoML (such as an MLTable or structured folder layout with labels/annotations for images) and specify the vision task type (classification vs. detection, etc.) in the AutoML configuration.
- Configure the AutoML experiment for vision by selecting parameters like the **compute target with GPU support**, the number of iterations or training time, and the **primary metric** (e.g. mAP for object detection, accuracy for classification).
- Allow AutoML to perform **transfer learning** on vision tasks: it will automatically choose and fine-tune pre-trained CNN model architectures (e.g. ResNet variants, etc.) on the provided image dataset.
- Understand that AutoML for vision will try multiple model architectures and hyperparameters and output a **ranked leaderboard** of vision models, selecting the best model based on the chosen metric.
- Ensure the compute environment has necessary libraries (AutoML will handle installing computer vision specific frameworks like PyTorch/TensorFlow as needed) and be aware that vision AutoML training can be computationally intensive (utilizes GPU acceleration).

**Relevant Azure Features and Tools:**

- **Azure Machine Learning Studio** - Automated ML (Vision) UI for configuring image classification or object detection experiments without code.
- **Azure ML Python SDK v2** - Support for AutoML computer vision tasks (classes or YAML config for image classification and object detection jobs, including MLTable definitions for image data).
- **Azure ML CLI v2** - Command-line support to submit AutoML vision jobs (with YAML specifying task type, data location, and settings for image experiments).
- **Azure ML Compute (GPU)** - GPU-enabled compute clusters (e.g. NC-series VMs) required to run AutoML training for computer vision tasks efficiently.
- **Azure Storage (Blob/Data Lake) Datastores** - Used to store and access large image datasets for AutoML (images and annotation files stored in Azure Blob/ADLS, referenced by Azure ML datastores).

#### Sub-subsection 2.1.3: Use automated machine learning for natural language processing

**Key Knowledge, Concepts, and Tasks:**

- Understand that Azure AutoML can be applied to **natural language processing (NLP)** tasks, primarily **text classification** (single-label or multi-label classification) and **possibly named entity recognition (NER)** tasks.
- Prepare text data for AutoML (for example, a labeled text dataset in tabular form, with text passages and associated labels or annotations) and specify the NLP task type in the AutoML configuration.
- Configure the AutoML experiment for NLP by selecting relevant settings such as the **NLP task (classification or NER)**, the language (if needed), the compute target (GPU recommended for large transformer models), and the optimization metric (e.g. accuracy or F1 score for classification).
- AutoML will perform automatic **text preprocessing** (tokenization, text normalization, vectorization or embeddings) on the input data as needed, before training models.
- AutoML for NLP will explore both traditional algorithms (e.g. logistic regression or Naive Bayes with TF-IDF features) and modern **transformer-based models** (like BERT fine-tuning) to find the best performing NLP model.
- Recognize that NLP AutoML experiments may require significant compute, especially if transformer models are used; GPU compute can accelerate training of these deep NLP models.
- Review the AutoML results which will include the **best NLP model** and its performance metrics (e.g. accuracy, precision/recall, etc.), and ensure that the chosen model meets the scenario requirements.

**Relevant Azure Features and Tools:**

- **Azure Machine Learning Studio** - Automated ML (NLP) UI for text classification tasks. The interface allows uploading text data and configuring experiment settings without writing code.
- **Azure ML Python SDK v2** - Provides capabilities for AutoML on NLP tasks (configurations for text classification and NER). The SDK allows specifying data in the required format (often an MLTable pointing to a CSV or Parquet with text and label columns).
- **Azure ML CLI v2** - Enables submission of AutoML NLP jobs via YAML, similar to other tasks. Define the task type (text_classification or text_classification_multilabel or ner), data inputs, and compute.
- **Azure ML Compute (GPU)** - Use GPU clusters for NLP tasks especially when transformers are involved, as they significantly speed up training. Azure ML's curated environments for NLP include necessary frameworks (PyTorch, Hugging Face, etc.).
- **Text Data Storage** - Store text data in a **CSV/Parquet** in Azure Blob Storage or Data Lake and register it as a Data asset. Using Azure ML's datastores ensures AutoML can fetch the text data efficiently.

#### Sub-subsection 2.1.4: Select and understand training options, including preprocessing and algorithms

**Key Knowledge, Concepts, and Tasks:**

- Be aware of the **configuration options** in an AutoML run that affect training: for example, enabling or disabling featurization (automated preprocessing), setting blocked or allowed algorithms, and early termination settings.
- **Featurization**: know that Azure AutoML by default will attempt to preprocess data (clean missing values, encode categorical features, scale numeric features) when featurization is enabled. You can customize this by enabling/disabling certain transformers or by doing manual preprocessing beforehand and telling AutoML to not do it.
- **Algorithms selection**: AutoML has a set of algorithms it considers for each task. Understand how to restrict algorithms if needed (for example, you might exclude some models due to interpretability or latency concerns). By default, AutoML tries a broad range of models appropriate to the task (like LightGBM, XGBoost, RandomForest for classification/regression, Prophet/ARIMA for forecasting, etc.).
- **Ensemble settings**: AutoML can create ensemble models (like voting ensembles from the best performing models). Recognize that enabling/disabling ensembling or stacking and configuring how many models to ensemble can affect results. Azure AutoML often does an **Ensemble** step at the end to combine top models.
- **Hyperparameter sweeping in AutoML**: AutoML will internally tune hyperparameters of algorithms, but you can adjust how aggressive this is via settings like experiment timeout, iteration count, or even a specific metric threshold to achieve. AutoML might not exhaustively tune every model due to time constraints, but it will use smart search strategies.
- **Cross-validation and training/validation splits**: AutoML by default might apply cross-validation (especially for smaller datasets) or train/validation splits. It's important to check what validation strategy AutoML used and understand you can override it (e.g., specify a custom validation set or use cross-validation with a specific number of folds).
- If dealing with **time-series forecasting**, understand additional settings like setting the time column, forecast horizon, and optionally lags or target aggregate functions. AutoML will perform specialized preprocessing for time-series (like generating lag features) if forecasting task is chosen.
- **Target metric and optimization**: verify that the primary metric chosen aligns with business goals (e.g., Accuracy vs F1 for classification). AutoML will optimize for that metric; ensure any class imbalance is considered (AutoML might apply class weighting or stratified sampling if it detects imbalance).
- Understand how **AutoML logs and stores** intermediate results: each algorithm tested is a child run with its own metrics and logs (accessible via Azure ML Studio or SDK). Monitoring these can provide insight into which models were tried and how they performed, even before the run completes.

**Relevant Azure Features and Tools:**

- **Azure ML Studio - AutoML Job Configuration UI:** The interface provides fields and toggles for many of these options. For example, you can turn on/off featurization, enable deep learning, select "CV" for cross-validation or "Validation set" for validation approach, and choose the optimization metric. It also allows you to blacklist algorithms via the UI's "algorithms" pane.
- **Azure ML SDK AutoML Configurations:** In SDK v1, AutoMLConfig class allowed setting parameters like featurization="auto", enable_early_stopping=True, enable_ensembling=True, iteration_count etc. In SDK v2, configuration is often via YAML. Knowing these options in code is useful for advanced automation.
- **AutoML Logs and Outputs:** Azure ML stores AutoML outputs in the experiment run logs (metrics for each run, a JSON or pickle of the best model, etc.). The **Job details** in Studio shows a real-time view of models being tried. The **outputs** include the best model's ONNX or pickle file and a **definition of the pipeline** (if applicable).
- **Responsible AI integrations:** If enabled, AutoML can also produce model explainability artifacts (like feature importance charts) for each model. Tools like **Fairlearn** or **InterpretML** might be automatically used on the best model if the option is selected (in UI, a checkbox "Explain best model").
- **Time-series specific tools:** If forecasting, Azure ML's AutoML may use **Seasonality detection** and **holiday calendars** if the data hints at seasonal patterns. There are parameters to control these (like setting country/region for holiday feature engineering).

#### Sub-subsection 2.1.5: Evaluate an automated machine learning run, including responsible AI guidelines

**Key Knowledge, Concepts, and Tasks:**

- Review the **AutoML run results** via the experiment's output: examine the leaderboard of all model candidates tried, with their performance metrics, to identify the top model and other high-performing contenders.
- Identify the **best model** selected by AutoML (based on the primary metric) and understand its details - e.g. algorithm type, hyperparameters - as provided in the run summary.
- Evaluate the best model's performance more deeply: inspect detailed metrics and evaluation outputs AutoML provides (such as confusion matrix for classification or residual plots for regression if available) to ensure the model meets requirements.
- Utilize **model explanation** artifacts from AutoML: AutoML can generate feature importance for the best model (global feature importance values) - use these to understand which features most strongly influence the model's predictions.
- Apply **responsible AI principles** in assessing the AutoML model: check for **fairness** by evaluating model performance across different demographic or key groups (to detect any disparate impact or bias), and ensure the model's decisions can be **explained** (transparency in how features affect outcomes).
- If necessary, perform additional validation of the best model on an independent test dataset (outside of AutoML's training/validation process) to confirm generalization and to compute any metrics of interest not directly provided by AutoML.
- Consider the **ethical implications** of the model before deployment: if the AutoML-chosen model is complex (e.g. an ensemble), ensure you have tools to interpret it; if any bias is detected in subgroup performance, plan mitigation steps - this aligns with responsible AI guidelines for model evaluation.

**Relevant Azure Features and Tools:**

- **Azure ML Studio - AutoML Run Details**: The UI in Azure ML Studio to inspect an AutoML experiment run, showing the list of child runs (models) with metrics, and details on the best model including charts and metrics.
- **Azure ML Model Explanation (Interpretability)**: Built-in support for model explanations (e.g. feature importance using SHAP) for AutoML runs - accessible via Azure ML Studio or generated artifacts that can be downloaded.
- **Azure ML Responsible AI Toolbox**: Tools such as the **Fairlearn** dashboard for fairness analysis and **InterpretML** (or Responsible AI Dashboard) for feature importance and what-if analysis can be applied to the best model after AutoML to fulfill Responsible AI evaluation (these may be used outside of the AutoML UI using the model artifact).
- **Fairlearn (Fairness Assessment)**: An open-source library integrated with Azure ML that can be used to evaluate model fairness on various slices of data; useful for checking responsible AI aspects of the AutoML model.
- **Azure ML Experiment Tracking**: The experiment records in Azure ML (accessible via SDK/CLI or Studio) store all AutoML run information - these can be used to programmatically retrieve the best model, its metrics, and any attached explanation data for further evaluation.
- **Azure ML Model Registry**: (Post-evaluation) Register the best model to the workspace's model registry for versioning - while not part of evaluation itself, it ensures the evaluated model (along with metadata like metrics and explanations) is stored for the next stages of the ML lifecycle, maintaining the lineage and responsible AI documentation.

### Subsection 2.2: Use notebooks for custom model training

#### Sub-subsection 2.2.1: Use the terminal to configure a compute instance

**Key Knowledge, Concepts, and Tasks:**

- Access and utilize the **integrated terminal** on an Azure Machine Learning compute instance to perform setup and administrative tasks on the VM (the compute instance acts as a development environment).
- Install required system packages or dependencies via command-line on the compute instance (e.g. using apt-get for Linux packages or yum if applicable, to install OS-level libraries, drivers, or languages needed for experiments).
- Use Python environment tools (pip or conda) in the terminal to install additional Python libraries or upgrade existing packages on the compute instance (for example, installing specific data science libraries not already present, or updating the Azure ML SDK/CLI to the latest version).
- Configure new **kernels or languages** for notebooks through the terminal: e.g. install R and the IRKernel to add an **R kernel** to Jupyter, or install .NET (C#) kernel or other language support if needed for the project.
- Manage **conda environments** or virtual environments on the compute instance via terminal commands: create or activate environments to isolate project dependencies, ensuring the notebook uses the correct Python/R environment.
- Perform system configuration tasks such as setting environment variables, attaching volumes, or enabling GPU drivers (if custom configuration is needed beyond the default; e.g. ensure CUDA/cuDNN versions are correct for deep learning).
- Utilize the terminal for **source control integration** and other development tasks: e.g. use Git commands to clone repositories into the compute instance, install private packages, or push code changes - enabling robust development within Azure ML's compute environment.

**Relevant Azure Features and Tools:**

- **Azure Machine Learning Compute Instance** - A managed VM with Jupyter and terminal access, used for running notebooks; the terminal is accessed via Azure ML Studio or Jupyter interface.
- **Azure ML Studio - Compute Instances UI**: Provides a way to open JupyterLab or Jupyter Notebook interface and an integrated terminal for the compute instance, as well as start/stop/restart controls for the instance.
- **Command-line Tools on Compute Instance**: Standard tools available in the compute instance environment, such as **apt (Advanced Package Tool)** for Ubuntu package management, **Conda** (Anaconda/Miniconda for environment and package management), **pip** (Python package installer), which are used to configure the instance.
- **Azure ML CLI**: The Azure ML CLI v2 (az ml commands) can be installed in the compute instance environment via terminal (e.g. using pip) and used to interact with Azure ML resources directly from the terminal.
- **Azure ML Python SDK**: Pre-installed on compute instances (or upgradable via terminal) - ensures the instance has the necessary Azure ML Python libraries; terminal may be used to update the SDK to a specific version as required.
- **Integrated Development Tools**: Git (for version control) is typically available in the compute instance and can be used via terminal to manage code; also, the terminal can be used to run tools like **Node.js NPM**, **R** (if installed), **dotnet** CLI, or other language-specific package managers as needed for the project.

#### Sub-subsection 2.2.2: Access and wrangle data in notebooks

**Key Knowledge, Concepts, and Tasks:**

- Use the Azure ML workspace's **datastores and data assets** within a notebook to access data. For example, use the SDK to retrieve a dataset (ml_client.data.get("&lt;name&gt;") in v2 or Dataset.get_by_name in v1) and load it into a pandas DataFrame for exploration.
- Mount or download data from datastores in a notebook environment. The Azure ML SDK v1 had Dataset.mount(), and in SDK v2, using ml_client.data to either load into memory or specify as input to jobs. Recognize when to mount vs download vs stream data depending on size (mounting streams data on-demand).
- Perform typical **data wrangling** tasks in the notebook: filtering rows, selecting columns, joining tables, handling missing values, etc., using libraries like **pandas**, **PySpark**, or others. The compute instance environment allows using these libraries interactively to prepare data.
- Visualize data distributions and statistics in the notebook to inform feature engineering. Use plotting libraries (matplotlib, seaborn) or Azure ML's integrated data profiler if available to understand the dataset (e.g., value counts, histogram of target, etc.).
- If working with large data that doesn't fit in memory, utilize Azure ML's integration with **Azure Synapse Spark pools** or **Azure Databricks**: for example, attach a Synapse Spark pool to the workspace and connect to it in the notebook (in Studio, one can attach a Spark compute and use PySpark for distributed data processing). Know how to switch a notebook's compute to a Spark context (in AML Studio, selecting an attached Spark pool).
- Use **SQL or Spark** in notebooks when appropriate: e.g., if data is in a SQL database, use Python ODBC or Azure SQL SDK to query it; if using Spark, use Spark DataFrame API to manipulate data at scale.
- Document and keep track of data transformations applied in notebooks, especially if they will later be moved to pipelines or scripts. This ensures that the same steps can be reproduced in automated jobs.
- Ensure the environment has the necessary libraries for data access: e.g., if accessing Azure Data Lake Gen2 via PySpark, ensure the correct Spark config with OAuth or SAS is set; if reading data from Azure SQL, ensure pyodbc and drivers are installed.

**Relevant Azure Features and Tools:**

- **Azure ML Data Assets (Datasets)**: In Azure ML v1, datasets could be Tabular or File; in v2, Data assets represent data and can be passed to jobs. They can be used directly in notebooks via SDK to get a path or a pandas dataframe.
- **Azure ML Studio Notebook**: The built-in notebooks in Azure ML Studio have direct access to the workspace context. For example, they come with preloaded environment variables or configs that make connecting to workspace resources easier (like ws = Workspace.from_config() pre-setup in v1 notebooks).
- **Attached Synapse Spark pools**: If a Spark pool from Azure Synapse is attached to AML, in notebooks you can use a magic command or Azure ML integration to run Spark code. The Synapse pool provides distributed computing for big data transformation directly from AML notebooks【18†】.
- **Azure Open Datasets**: A collection of sample datasets provided by Azure (e.g., NYC Taxi data, weather data). These can be accessed via Python (azureml.opendatasets in SDK v1) and are useful for practice and demos in notebooks.
- **pandas, PySpark, Koalas**: Common Python libraries for data wrangling. The compute instance has pandas installed; if using Spark, the environment likely has PySpark or you can install it. Koalas (pandas-like API on Spark) can also be used if installed, bridging the gap between small and large data handling.
- **Databricks connect (optional)**: While not directly in AML, one could use Databricks Connect to remotely execute Spark code on an Azure Databricks cluster from an AML notebook. However, more common is to simply attach the Databricks as an external compute and run notebooks there or use Synapse Spark.

#### Sub-subsection 2.2.3: Wrangle data interactively with attached Synapse Spark pools and serverless Spark compute

**Key Knowledge, Concepts, and Tasks:**

- Understand how to attach an **Azure Synapse Analytics Spark pool** to Azure ML as a compute. This allows Azure ML notebooks to offload large-scale data processing to the Spark cluster. Know that the Spark pool must be in the same subscription and you provide details like Synapse workspace, pool name, etc., when attaching.
- Once a Spark compute is attached, know how to start an **interactive session** from the AML notebook. This might involve selecting the Spark compute in the notebook's toolbar or using a specific magic or library (like %%spark or the pyspark kernel).
- Use Spark in the notebook to **load data from data lakes or blob storage**. For example, read a large Parquet or CSV file using Spark (spark.read.parquet("path")) which might be too large for pandas. Leverage Spark's distributed computing to perform joins, aggregations, and feature engineering on big data.
- Take advantage of **Serverless Spark** (if available via Synapse) which allows scaling without managing the cluster. Recognize that starting a session may have some latency to spin up Spark executors, and plan accordingly.
- Mix **Spark code and local code** as needed: e.g., use Spark to filter and aggregate a massive dataset down to a summary, then collect results into a pandas DataFrame for quick plotting in the notebook. Understand the spark.collect() and converting Spark DataFrame to pandas (with caution on data size).
- Use **Spark MLlib or SynapseML** if appropriate for distributed machine learning tasks. For example, if data is huge and doesn't fit in memory, Spark's MLlib can train models in a distributed way. Azure's SynapseML (formerly MMLSpark) integrates with Azure Cognitive Services and other distributed ML within Spark.
- Be aware of **Spark-specific considerations**: e.g., partitioning data for performance, caching DataFrames in memory when reused, and writing out results to avoid running out of memory. Monitor the Spark UI for tasks progress if possible (Synapse provides a monitor).
- Explore data using Spark SQL as well - sometimes writing SQL queries via Spark's API (spark.sql("SELECT ...")) can be an accessible way to wrangle data for those comfortable with SQL.

**Relevant Azure Features and Tools:**

- **Azure Synapse Analytics Spark Pools**: A service providing Spark clusters that can auto-scale and handle big data. When attached to Azure ML, it appears as a compute target that notebooks can use. Synapse Spark pools can be **serverless** (auto-provision per job) or dedicated.
- **Azure ML Notebook Spark magic**: Azure ML might have integrated magics (like %spark or a separate PySpark kernel). In Synapse integration, typically you use a specific kernel named "PySpark - &lt;poolname&gt;" which routes your commands to the Spark pool.
- **SynapseML library**: Useful in Spark on Azure; integrates with Azure ML, Cognitive Services, and other distributed ML tasks. For example, SynapseML can be used to featurize text or images in a distributed manner, or to score millions of rows with a deployed model.
- **Azure Data Lake (ADLS) and Blob connectors**: Spark on Azure can easily connect to ADLS Gen2 (which is typically where data is stored if using Azure ML datastores). Knowledge of ABFS path (abfss://container@account.dfs.core.windows.net/path) and credentials (usually managed via linked service or using account keys/AD creds through the attached compute's integration) is useful.
- **Serverless Apache Spark in Synapse**: This is a specific offering where you don't need to pre-provision resources; Azure manages execution. It's beneficial for sporadic workloads and scales automatically.
- **Jupyter Notebook interface for Spark**: Within Azure ML, when using a Spark compute, the Jupyter experience remains, but the code execution happens on Spark. Understanding that some libraries may need to be available on the Spark nodes (so use %pip install within Spark context if needed) ensures your code runs smoothly.

#### Sub-subsection 2.2.4: Retrieve features from a feature store to train a model

**Key Knowledge, Concepts, and Tasks:**

- Connect to an Azure Machine Learning **Feature Store** to leverage pre-engineered features for model training. This involves identifying the feature store resource (which may be a dedicated feature store workspace or a feature store within the current workspace) that contains the features you need.
- Discover and select features from the feature store: browse or query the available feature sets (collections of features) and choose specific features (by name) that should be included in your training dataset. Understand the context of these features (what entity they relate to, data update frequency, etc.).
- Use the feature store SDK or Azure ML interface to **retrieve offline feature data**. Typically, you will have an **observation dataset** (e.g. a table of entities with a timestamp and label) and you use the feature store to join features to this dataset. This may involve creating a **feature retrieval specification** that lists the desired feature set and join keys, and then executing a feature retrieval job.
- Perform a **point-in-time join** through the feature store to avoid data leakage: when retrieving features for training, ensure that for each training example (observation) you only get feature values up to the time of that observation. The feature store handles this by requiring timestamp information and ensuring the lookup doesn't pull in future data.
- Check the results of the feature store retrieval. The result will be a dataset (for example, a pandas DataFrame, Spark DataFrame, or a file in storage) that contains the label (target) and all the requested feature columns, ready for model training.
- Validate the correctness and freshness of the features retrieved - ensure that the values make sense and correspond to what you expect (especially important when dealing with time-windowed features or aggregations).
- (Advanced) **Maintain feature lineage**: understand that the feature store can track which features were used to train a model. It's a best practice to package the feature retrieval specification with the trained model artifact when registering the model. This allows Azure ML to record lineage between the model and the features, improving reproducibility.

**Relevant Azure Features and Tools:**

- **Azure ML Managed Feature Store** - A service that stores feature sets; it can be a separate Azure ML workspace designated to hold features (and can serve multiple project workspaces). This is the source from which features are fetched.
- **Feature Store SDK (Azure ML)** - The Python SDK interfaces for interacting with the feature store. Key classes/functions include FeatureStoreClient (to connect to a feature store workspace), methods to **resolve feature URIs** or feature names, and get_offline_features() to perform the feature retrieval join, returning data for training. In some cases, YAML/JSON specs may define the retrieval.
- **Azure ML Studio - Feature Store UI**: In the Azure ML Studio, the **Features** section (if enabled) allows users to browse feature stores, feature sets, and feature definitions. This UI helps in discovering which features are available and viewing their metadata.
- **Azure Data Storage for Feature Store**: The feature store uses underlying storage (like Azure Data Lake Storage) to store offline feature data. When retrieving features, the data may be read from these stores. It's useful to be aware of the storage connection - e.g. ensuring the compute doing retrieval has access to the feature store's offline storage.
- **Azure ML Feature Store Example Notebooks**: Microsoft provides sample notebooks demonstrating how to create feature sets, backfill data, and retrieve features. These can be a guide on using the APIs properly (e.g., using pandas vs Spark for retrieval depending on data size).
- **Azure AI Feature Store Online Endpoint** (for completeness, though related to inference): After training, if online inference is needed, features can be served via an online feature store endpoint. While training mainly uses offline features, knowing that an online store exists for real-time scoring is part of feature store usage (not directly used to _train_ but relevant to deployment scenarios).

#### Sub-subsection 2.2.5: Track model training by using MLflow

**Key Knowledge, Concepts, and Tasks:**

- Understand that **MLflow** is integrated with Azure ML as the experiment tracking mechanism (in Azure ML v2, all metrics logged via MLflow are captured; in v1, Azure ML had its own logging APIs but MLflow can be used as well). MLflow allows logging of metrics, parameters, artifacts, and models in a consistent way.
- Use MLflow in notebooks or scripts to **log training metrics**: for example, after each epoch or at the end of training, call mlflow.log_metric("accuracy", value) or mlflow.log_param("learning_rate", lr). Azure ML will capture these logs and display them in the run record.
- Log **artifacts** (files) from training using MLflow, such as model files, confusion matrices, or any output. Functions like mlflow.log_artifact("local/path/to/file") will upload that file to the run's storage, making it available later.
- Utilize MLflow **autologging** when appropriate. MLflow has autologging for certain ML libraries (like TensorFlow, PyTorch Lightning, scikit-learn) which automatically logs metrics and parameters. Know how to enable it (mlflow.autolog()) and that Azure ML will pick up these logs.
- Manage **MLflow experiments and runs**: by default, in Azure ML, if you use MLflow without specifying an experiment, it logs under the current Azure ML run. You can also use MLflow's experiment APIs to group runs logically. Understand that in Azure ML, the workspace and run context often handle this for you (e.g., if running in Azure ML managed run, mlflow.start_run() is handled by the environment).
- Retrieve past runs' metrics with MLflow APIs. For example, after training multiple models, you might use mlflow.search_runs(experiment_ids=\[...\], filter_string="metrics.accuracy > 0.8") to query results. Azure ML's integration means MLflow is pointing to the Azure ML tracking URI by default (which is the workspace).
- Register models via MLflow in Azure ML: if you log a model with mlflow.log_model(model_object, "model"), Azure ML can detect the output and you can use mlflow.register_model() to register it in the workspace's model registry (or you might register via Azure ML SDK/CLI).
- Be familiar with how MLflow stores the **MLmodel** file for each model (specifies flavors and dependencies). This becomes relevant when deploying the model, as Azure ML can use that file to know how to load the model for inference.

**Relevant Azure Features and Tools:**

- **MLflow Tracking URI in Azure ML**: When running inside Azure ML (like a ScriptRunConfig or in a Notebook in a compute instance attached to a run), the MLflow tracking URI is automatically set to the Azure ML workspace's tracking service. This means mlflow.log_metric sends data to Azure ML run history.
- **Azure ML CLI/SDK integration with MLflow**: The Azure ML CLI v2 az ml job create for custom jobs can pick up MLflow outputs. SDK v2's MLClient run methods also do this. There is also an azureml-mlflow package that ensures MLflow is configured for Azure ML.
- **MLflow UI**: Although Azure ML Studio provides a UI for runs, one can also use the MLflow UI (if you set up an MLflow tracking server or via Azure ML's hosted service with some effort). Typically, Azure ML users stick to Azure ML Studio UI for viewing metrics, but knowledge of MLflow UI can be useful if migrating or integrating with other MLflow tracking servers.
- **MLflow Model Registry**: Azure ML has its own model registry, but MLflow also has a concept of a model registry. In Azure ML's case, registering via MLflow actually calls Azure ML's model registration under the hood (if properly configured). Azure ML's Model Registry can version models and store metadata, and MLflow is one route to get models into it.
- **Azure ML Metrics & Monitoring**: Azure ML experiments use MLflow under the hood, so any MLflow-compatible tools or the Azure ML UI can be used to monitor training progress in near real-time. For example, if you log metrics in a long-running training script, you can see them updating live in Azure ML Studio's run details.

#### Sub-subsection 2.2.6: Evaluate a model, including responsible AI guidelines

**Key Knowledge, Concepts, and Tasks:**

- After training a custom model (for example, via a notebook or script), thoroughly evaluate its performance on a **test dataset** that was not used in training. Compute relevant metrics (accuracy, F1, RMSE, etc. as appropriate) to quantify how well the model is doing.
- Use **visualizations** to interpret model performance: e.g., plot a confusion matrix for classification to see class-wise errors, or residual plots for regression to see if errors have patterns. This helps in diagnosing issues like systematic bias or heteroscedasticity.
- Perform **cross-validation** if possible to ensure the model's performance is consistent across different subsets of data. Even if a single train-test split was used, cross-validate during development to gauge variance in model estimates.
- Apply **Responsible AI principles**: check for **fairness** by slicing model performance across groups (e.g., does accuracy differ by demographic?), ensure **explainability** by applying model interpretability techniques (such as SHAP values or feature importance via Azure ML's Responsible AI tools or libraries like SHAP, LIME).
- Assess **causality and bias** if relevant: for instance, use tools to detect if the model's decisions are relying on sensitive attributes. If you find biases, consider techniques to mitigate them (re-balancing training data, fairness constraints, etc.).
- Validate the model's behavior on **edge cases and domain-specific scenarios**: e.g., if an image model, try some images with odd conditions; if a language model, try tricky inputs. This manual "stress testing" can reveal weaknesses not obvious from aggregate metrics.
- Document the model's limitations and ethical considerations as part of the evaluation. Responsible AI guidelines suggest being transparent about cases where the model might not perform well or where it should be used with caution.
- Ensure any **regulatory requirements** for model evaluation are met (for example, if working in healthcare or finance, certain metrics or validations might be legally required).

**Relevant Azure Features and Tools:**

- **Azure ML Studio - Model Evaluation notebooks**: Azure ML often provides sample notebooks or automated "Evaluate Model" modules (in Designer) that can be used to evaluate models. In Designer, an Evaluate Model module will compute metrics given a model and a test dataset.
- **Fairlearn and Responsible AI Dashboard**: Azure provides the Responsible AI Dashboard which can incorporate Fairlearn for fairness assessment and InterpretML for global/local explanations. This can be launched for a given model and dataset, providing a UI to explore performance across cohorts and individual explanations.
- **Azure ML Responsible AI Tracker**: (If available) Azure ML might allow logging Responsible AI metrics as part of a model's registration or evaluation. For example, you could log disparity metrics (difference in accuracy between groups) as custom metrics in a run.
- **MLflow metrics/artifacts**: Use MLflow to record evaluation metrics and artifacts (like an HTML report of model performance or the raw predictions vs actuals). Storing these in the experiment run (or linking them to the model in registry) helps in later review.
- **Azure Databricks/Spark**: If large-scale evaluation is needed (massive test set), using Spark (possibly in Databricks or Synapse) might be appropriate to distribute the scoring of the model. SynapseML even has methods to apply certain models in parallel. Azure ML can orchestrate this by either leveraging an Apache Spark compute or by exporting the model for use in Databricks.
- **ONNX and OpenVINO**: In cases where you want to evaluate performance (throughput/latency) in addition to accuracy, consider converting the model to ONNX and using tools like ONNX Runtime to measure inference speed. This might be part of evaluation if deployment constraints are tight (ensuring the model meets latency requirements).

### Subsection 2.3: Automate hyperparameter tuning

#### Sub-subsection 2.3.1: Select a sampling method

**Key Knowledge, Concepts, and Tasks:**

- Understand the different hyperparameter sampling strategies: **Grid sampling** (exhaustive search over a grid of discrete values), **Random sampling** (randomly pick combinations, which can cover the space more efficiently if constrained by budget), and **Bayesian optimization** (smart guided search that uses past results to choose next samples). Azure ML supports these methods via HyperDrive (v1) or Sweep jobs (v2).
- Identify which sampling method is appropriate given the scenario: e.g., if you have very few parameters with small discrete sets, grid might be fine; if you have many parameters or continuous ranges, random or Bayesian is better. Bayesian optimization is helpful when training is expensive since it tries to find the optimum in fewer runs.
- Recognize the trade-offs: Grid search ensures you check all combinations in a defined grid but can explode combinatorially. Random search can accidentally miss some areas but generally is more practical in high dimensions. Bayesian takes more overhead (and might get stuck in local optima if not configured well or if objective is noisy) but can converge faster to a good region.
- Know how to configure these in Azure ML: in SDK v1 HyperDrive, you'd specify GridParameterSampling, RandomParameterSampling, or Bayesian via BayesianParameterSampling along with the search space; in SDK v2, in a SweepJob's YAML, you specify sampling_algorithm: random|grid|bayesian.
- Consider **reproducibility**: Random and Bayesian have stochastic elements - set a seed if you need reproducible results for random search. Bayesian will also not be exactly reproducible across runs because it depends on the sequence of evaluated jobs (unless you fix the seed of its random acquisition function if any).
- Understand **Parallelism** implications: Grid search can be embarrassingly parallel (all combinations known up front). Random can also generate all combinations up front if you fix a budget of samples. Bayesian optimization is sequential by nature, but Azure ML's implementation can do some level of parallelism (n jobs at a time, but results feed into next suggestion). The sampling method chosen affects how you can parallelize the tuning (Bayesian usually slower if strictly sequential).
- Consider **prior knowledge**: If you suspect certain values (e.g., a specific range) is promising, you might center your sampling around that. Azure ML's Bayesian search allows setting priors or starting points implicitly by the search space definition and any early random runs. Grid search allows you to explicitly set those values.

**Relevant Azure Features and Tools:**

- **Azure ML HyperDrive (SDK v1)** - Azure ML's original hyperparameter tuning feature. It allows specifying the sampling method as one of its classes and uses multiple compute nodes to evaluate trials.
- **Azure ML Sweep Job (SDK/CLI v2)** - The updated hyperparameter tuning in AML v2. In YAML, you specify the search space and sampling algorithm. It supports random, grid, and Bayesian.
- **Azure ML Studio UI (Hyperparameter Tuning in Designer)** - If using the visual interface, the module will often default to random sampling, but might allow grid for small searches. The UI in the training component (like for AutoML or specific built-in modules) sometimes lets you choose a strategy.
- **Tune libraries** (Alternative, not Azure ML built-in): Sometimes people use libraries like Hyperopt, Optuna, or Ray Tune within notebooks. If not using Azure ML's native hyperparameter tuning, these can be run manually, but Azure ML's built-in support is generally easier for parallel tuning on cloud.
- **Bayesian Optimization specifics**: Azure ML's Bayesian implementation might be based on algorithms like Gaussian Process or Tree-structured Parzen Estimator (TPE). While you may not need to know the internal math, understanding that it tries more in promising regions is key. If Azure ML's documentation mentions, note if it uses TPE (which is used in Hyperopt) for continuous search.

#### Sub-subsection 2.3.2: Define the search space

**Key Knowledge, Concepts, and Tasks:**

- Define appropriate ranges or distributions for each hyperparameter: Decide which hyperparameters to tune and set a reasonable range or set of values for each. For continuous parameters (like learning rate), you might define a log-uniform range (e.g., 0.0001 to 0.1) if the parameter spans orders of magnitude. For discrete parameters (like batch size or number of layers), you might list specific values.
- Use parameter sampling distributions in Azure ML: know the syntax for uniform, loguniform, choice, normal distributions, etc. For example, uniform(0.0, 1.0) or choice(\[16, 32, 64\]). Azure ML v1 HyperDrive used a ParameterSampling dict, and v2 uses a YAML or dictionary with each parameter's distribution.
- Avoid overly broad search spaces that are unlikely to produce useful results within given budget. If you cast too wide a net (e.g., learning_rate from 1e-10 to 1e+1), the tuner might waste time. Narrow down based on domain knowledge if possible.
- Conversely, ensure the search space is not too narrow such that the optimal might lie outside it. You might do a quick manual test or consult literature (e.g., common values for certain algorithms) to guide the space.
- If certain parameters are **conditional** (e.g., an algorithm choice parameter that only matters if another parameter = specific algorithm), Azure ML's hyperparameter tuning does not natively support conditional spaces. In such cases, you may either: treat algorithm as a parameter and let the code ignore irrelevant ones, or run separate tuning jobs per algorithm.
- Represent categorical parameters properly: use choice for strings or discrete options (like optimizer = {sgd, adam, rmsprop}). Azure ML will treat each choice as distinct with no ordering.
- If using grid search, ensure the Cartesian product of all options is feasible in count. If the grid is too large, consider switching to random or narrowing each dimension.
- Document the search space decisions in your experiment notes, because when reviewing results, it helps to recall what ranges were considered (Azure ML does show the space in the run metadata too).

**Relevant Azure Features and Tools:**

- **Azure ML CLI/SDK v2 - Sweep Job definition**: In YAML, it looks like:  

- search_space:  
    learning_rate: uniform(0.0001, 0.1)  
    batch_size: choice(16, 32, 64)  
    optimizer: choice("sgd", "adam", "adamax")
- The CLI/SDK will interpret that accordingly.
- **Azure ML SDK v1 - ParameterSampler**: Classes like uniform from azureml.train.hyperdrive to define spaces. If writing in Python, you might pass a dict like {"lr": uniform(0.0001, 0.1), "batch_size": choice(\[16,32,64\])} to HyperDriveConfig.
- **Azure ML Studio UI**: The UI for hyperparameter tuning (if using Designer or AutoML) might not allow custom code for distributions, but if using the Python SDK inside a notebook, you have full control to define as above.
- **No direct UI for search space outside Designer**: Outside of the code context, Azure ML's main Studio doesn't have a separate screen to enter custom search space for a script (you do it via code or CLI). The Designer's module might have a limited interface. Keep in mind most of this is done in code or YAML.
- **Hyperparameter tuning best practices**: Azure ML documentation often provides guidelines (like log scale for certain parameters). For instance, learning rate typically use loguniform. Recognize these from the docs or experience.
- **Validation of Search Space**: Azure ML will validate the search space on submission. If something is mis-specified (like a syntax error in a distribution or an unsupported type), it will throw an error. Testing the search space definition with the SDK (e.g. printing or dry-run) is a practice but not a tool per se; however, the Azure ML service is robust in reading these definitions.

#### Sub-subsection 2.3.3: Define the primary metric

**Key Knowledge, Concepts, and Tasks:**

- Choose the **primary metric** that the hyperparameter tuning process will optimize. This metric should reflect the objective of your model and is typically one of the evaluation metrics computed during model training.
- For a given ML task, identify an appropriate metric:
  - Classification examples: **Accuracy**, **AUC (Area Under ROC Curve)**, **F1-score**, **Precision**, **Recall**, etc., depending on what aspect of performance is most important (e.g., use AUC for imbalanced binary classification to focus on ranking quality, or F1 to balance precision/recall in certain contexts).
  - Regression examples: **MSE (Mean Squared Error)** or RMSE, **MAE (Mean Absolute Error)**, **R² (Coefficient of Determination)**, etc.
  - Forecasting examples: maybe **MAPE** or **sMAPE**, or they might reduce to MSE depending on implementation.
  - The metric must be one that your training script can compute and log for each run.
- Modify the training script or pipeline to **log the chosen metric** consistently:
  - Ensure that at the end of each training run (or during it), the code outputs the primary metric value using Azure ML's logging (e.g., run.log() in SDK v1 or MLflow logging in SDK v2). The name you log this metric under must match what you declare as the primary metric in the tuning configuration.
  - For example, if your primary metric is accuracy, make sure your script logs accuracy (exact naming) so that HyperDrive/Sweep can pick it up.
- Specify the **optimization goal** for the primary metric in the hyperparameter tuning configuration:
  - Metrics like accuracy, F1, AUC should be **maximized** (higher is better).
  - Metrics like error (MSE, MAE) should be **minimized** (lower is better).
  - Azure ML needs to know this to compare runs properly. Typically, you provide both the metric name and whether to maximize or minimize.
- Understand that the hyperparameter tuning service will use the primary metric to **rank runs and decide the best run** (and also to make decisions for early termination if that's used). Only one primary metric is allowed for the optimization process, although you can log others for analysis.
- Verify that the **scale of the metric** is appropriate for comparison:
  - For example, if using a custom metric, ensure it's something where "higher vs lower is better" is clearly set.
  - If using cross-validation inside the training script, perhaps the script should log the mean metric as the primary value for that run.
- (If applicable) be aware of how often the metric is evaluated in a single run:
  - For shorter runs that produce one final metric, it's straightforward (one final value).
  - For longer training processes (say training for many epochs), you might log intermediate metrics per epoch. Azure ML hyperparameter tuning will, however, look at the final metric by default for each run (unless an early termination policy monitors intermediate values).
  - If early termination is used, Azure ML might look at intermediate metrics (e.g., every N epochs) - in such cases, ensure that intermediate logging of the primary metric happens so the service has data points to work with.
- Document which metric was primary in experiment results: later, when reviewing experiments, it's important to remember what metric was optimized. This helps interpret why a particular hyperparameter set was chosen as best (it might not be "best" on another metric that wasn't optimized, which is fine but should be understood).

**Relevant Azure Features and Tools:**

- **Azure ML HyperDriveConfig (v1)** - has parameters like primary_metric_name and primary_metric_goal (where goal is "maximize" or "minimize"). For example: primary_metric_name="accuracy", primary_metric_goal=PrimaryMetricGoal.MAXIMIZE.
- **Azure ML SweepJob (v2)** - in the job specification, the objective is defined typically as:  

- objective:  
    primary_metric: &lt;metric_name&gt;  
    goal: &lt;Maximize/Minimize&gt;
- or programmatically via something like objective=Objective(primary_metric_name="accuracy", goal=ObjectiveGoal.MAXIMIZE) in SDK.
- **Azure ML CLI v2** - YAML configuration for hyperparameter tuning includes the primary metric definition in the objective section. The user must fill in metric name and goal.
- **Azure ML Studio** - when viewing hyperparameter tuning results, the Studio UI will highlight the primary metric for each run (and likely you can sort by it). If you forgot the goal, the UI might implicitly assume typical direction (or you explicitly set it in config).
- **Run logs and metrics** - Azure ML will capture all metrics logged. Ensuring the primary metric is logged under a consistent name is crucial. Tools like TensorBoard (for deep learning) log many metrics, but Azure ML can only use what you tell it as the primary.
- **Custom metrics** - If you have a very custom evaluation (e.g., a business-specific cost function), you might implement it in code and log it. Azure ML doesn't need to know how it's computed, just needs the final number. But ensure it's a single scalar per run and deterministic for comparison.

#### Sub-subsection 2.3.4: Define early termination options

**Key Knowledge, Concepts, and Tasks:**

- Understand the purpose of **early termination (early stopping) policies** in hyperparameter tuning: to abandon poorly performing runs early and free resources for others, thus saving time and cost. Azure ML offers policies like **Bandit**, **Median stopping**, or **Truncation selection**.
- **Median stopping rule**: terminates runs that are worse than the median performance of running jobs at a given checkpoint. For example, after a certain number of epochs or a time interval, any run whose metric is below the median of completed runs at that point is stopped[\[2\]](https://learn.microsoft.com/en-us/azure/machine-learning/concept-model-monitoring?view=azureml-api-2#:~:text=integration%2Fcontinuous%20delivery%20,Grid%20and%20take%20action%20programmatically).
- **Bandit policy**: stops runs that are not within a certain margin of the best run. For instance, a bandit with 20% slack will kill any run whose primary metric is worse than 0.8 \* (best metric so far) at the checkpoint. You configure slack and evaluation interval.
- **Truncation selection**: cancels a fraction of runs at each evaluation interval. For example, truncate the bottom 20% of runs periodically (meaning only top 80% continue).
- Know how to configure these in Azure ML: In SDK v1 HyperDrive, you would specify an EarlyTerminationPolicy (BanditPolicy, MedianStoppingPolicy, etc.) with parameters like evaluation_interval and delay_evaluation (to avoid stopping too early). In SDK/CLI v2, similar settings in the Sweep job YAML under early_termination: type and values.
- **Evaluation interval**: understand this is how often (in terms of number of iterations or time) the service checks to apply the policy. If set to 1 (for epochs, e.g.), it checks every epoch after an initial delay. Setting it too frequent might cut off runs before they have a chance to improve, too infrequent might waste resources.
- **Delay evaluation**: often you don't want to consider stopping very early in the run. E.g., ignore the first few epochs or first few minutes. This ensures every run gets a fair start. Azure ML policies allow specifying a delay (like don't evaluate until at least 5 iterations are done).
- Be mindful of **overhead**: if runs are very short anyway, early stopping may not yield big savings. It shines when runs are long (like deep learning training) and you can notice early if a configuration is bad.
- Recognize scenarios where not to use early stopping: e.g., if the metric is noisy or doesn't improve monotonically, early stopping could terminate runs that might have eventually become good. Or if each run is cheap, might as well let them finish.
- Monitor the hyperparameter tuning process: see how many runs got terminated early vs completed. Azure ML will mark stopped runs accordingly. Ensure the policy is not too aggressive or too lenient by possibly experimenting with policy parameters.

**Relevant Azure Features and Tools:**

- **Azure ML BanditPolicy / MedianStoppingPolicy**: Classes in SDK v1. For example, BanditPolicy(evaluation_interval=1, slack_factor=0.2) or MedianStoppingPolicy(delay_evaluation=5, evaluation_interval=1). Slack factor vs slack amount: factor is a ratio, amount is an absolute number difference.
- **Azure ML CLI/SDK v2 Sweep**: In YAML, an early termination might look like:  

- early_termination:  
    type: MedianStopping  
    delay_evaluation: 5  
    evaluation_interval: 1
- or Bandit with slack_factor or slack_amount.
- **Azure ML Studio**: The UI likely shows which runs were stopped early. It might not allow enabling/disabling early termination from the UI for custom jobs (AutoML does use early termination by default sometimes).
- **Monitoring via Studio**: While tuning, you can watch runs being cancelled. Azure ML might also provide aggregate info like how many were completed vs canceled.
- **No early termination**: Optionally, know that you can opt not to use any policy (especially if each run is quick or you want every run's result). In YAML, you'd either omit the early_termination or explicitly set None.
- **Parallel vs sequential**: Early stopping works with parallel runs. Even if many runs start, those with bad early metrics will be terminated as their data comes in. Ensure your code logs metrics regularly (like per epoch) so the policy has intermediate data. If your script only logs at the end, early stopping can't work because it has no intermediate signal.
- **Heuristic nature**: These policies aren't perfect - they use heuristics. Azure ML's median stopping, for example, assumes runs that start off worse than the median of others likely won't catch up (which is often but not always true).

## Section 3: Train and Deploy Models

### Practical Execution Add-ons (Lab-derived)

**Execution workflow (high-value practice):**

- Convert training scripts into command jobs with explicit inputs/outputs.
- Pin environment + compute per run and validate via logs.
- Track runs in MLflow and register versioned models with lineage metadata.
- Deploy and smoke-test both online and batch endpoints.

**Code/command patterns:**

```python
# Command job + model registration pattern
from azure.ai.ml import command
import mlflow

job = command(
  code="./src",
  command="python train.py --training_data ${{inputs.training_data}}",
  inputs={"training_data": "azureml:<data_asset>:<version>"},
  compute="azureml:<cluster>",
  environment="azureml:<env>:<version>",
)

# register MLflow model pattern (after run)
mlflow.register_model("runs:/<run_id>/model", "<registered_model_name>")
```

**Hands-on lab mapping:** `08-Script-command-job`, `08-Script-mlflow-tracking`, `10-Log-mlflow-models`, `11-Deploy-online-endpoint`, `11-Deploy-batch-endpoint`.

**Success checks:**

- Command jobs complete with reproducible inputs, environment, and artifacts.
- Registered model versions link to run IDs and training context.
- Online and batch endpoints pass smoke tests with expected payload schema.

### Subsection 3.1: Run model training scripts

#### Sub-subsection 3.1.1: Consume data in a job

**Key Knowledge, Concepts, and Tasks:**

- Prepare the training script to **consume input data** from Azure ML's provided sources. In Azure ML, when you submit a job and specify data inputs (like a Data asset or datastore path), those are made available in the job's compute environment (often by mounting or downloading to a path). Understand how to access that in the script (e.g., via environment variable or known mount path).
- Use **Azure ML input dataset** in a training script: If using SDK v2, you might define inputs in a command or job YAML, and in the script access them either via parsed arguments (if you set it up that way) or via the MLClient's run context. In SDK v1, use Dataset.get_by_name() or pass a dataset as an argument to ScriptRunConfig.
- Handle both **File datasets** (where you get a folder of files) and **Tabular datasets** (where you can directly read into pandas/Spark). Know how to mount or download file datasets in script if needed, e.g., dataset = Dataset.get_by_name(ws, name); mount_context = dataset.mount(); mount_context.start(); data_path = mount_context.mount_point. In SDK v2, if you specify an Input with type: uri_folder, Azure ML might mount it to /mnt/inputs/&lt;name&gt;/ by default.
- Accept data paths as **arguments**: A common pattern is to write your script to take a --data-dir argument. Azure ML's job submission can then pass the mounted path of a dataset to that argument. (In YAML: inputs: my_data: path: &lt;datastore/path&gt;, and command python train.py --data-dir \${{inputs.my_data}}).
- Ensure **data compatibility**: If training code expects a certain structure (e.g., images in subfolders by class), arrange or document the dataset accordingly. Azure ML's **MLTable** (for TabularDataset in v2) can define how raw files map to tabular data; consuming that yields a pandas DataFrame in the script if using SDK to read.
- Manage **streaming vs loading** for large data: If dataset is huge, maybe stream in batches (for example, using Azure ML's file datastream or reading in chunks). Recognize that not all data needs to be loaded fully in memory in the script - you can use data generators or frameworks like TensorFlow's data API to read from files on disk.
- Validate that the job **sees the data**: common mistakes include forgetting to attach the dataset in the job config, or path mismatches. Good practice: in the script, maybe print out os.listdir(data_dir) or number of files to confirm the data is present.
- Consider **distributed data access**: In multi-node training, if using a shared file system (like the default Blob mount), all nodes can read the data from that mount. If using a different approach (like each node downloading data separately), ensure your code handles that to avoid duplicated massive downloads. Azure ML default is to mount once accessible to all nodes.

**Relevant Azure Features and Tools:**

- **Azure ML Inputs (SDK v2)**: The Input class or YAML specification of inputs. For example, Input(type='uri_file', path='workspaceblobstore/train.csv') or uri_folder. When the job runs, these appear in the environment and you reference them as arguments.
- **Azure ML Dataset (SDK v1)**: azureml.data.Dataset for Tabular or File. In a ScriptRunConfig, you could do script_run = ScriptRunConfig(source_directory, script='train.py', arguments=\['--data-folder', dataset.as_mount()\]) - the as_mount() gives a path string to mount point.
- **Environment Variables**: Azure ML sets some environment variables like AZUREML_DATAREFERENCE_&lt;name&gt; for data references in v1 (for example, the path where the data is mounted or downloaded). In v2, if using command components, you largely rely on argument substitution.
- **Azure ML CLI**: Allows you to specify --input in az ml job create. E.g., az ml job create -f job.yaml --web and in YAML you have inputs: my_data: datastore: workspaceblobstore path: data/ which the CLI resolves to an actual path.
- **Data asset vs Datastore path**: If you registered a data asset (say a versioned dataset), using it ensures reproducibility and often it will mount that exact version snapshot. If you use a raw datastore path, it will grab whatever is at that path at runtime. Understand the difference.
- **Local vs Remote mode**: If you are testing the script locally (say with az ml job create --local or using a local run config in v1), data reference might behave differently (could just use local path). But in remote, it's often via mounted file share or downloaded blob.
- **Troubleshooting**: Use Azure ML's portal to check if data was in the snapshot or output. Also, the job's Logs/azureml/dataprep section sometimes logs dataset mount info.

#### Sub-subsection 3.1.2: Configure compute for a job run

**Key Knowledge, Concepts, and Tasks:**

- Select an appropriate **compute target** for running a training job. This could be an existing **Compute Cluster** for batch training or a **Compute Instance** for lightweight jobs, or even an **attached compute** like Databricks. In Azure ML job config, specify the compute target by name.
- Ensure the compute has the necessary **resources** (GPU/CPU, memory) for the job. For deep learning, pick a GPU-enabled compute cluster (e.g., Standard_NC6 for one GPU per node, or multi-GPU nodes like ND series). For simpler tasks, CPU nodes suffice.
- Decide on **single-node vs multi-node**: If the training script supports distributed training (e.g., via MPI, PyTorch DDP, TensorFlow MirroredStrategy), you can configure the job to use multiple nodes on the compute cluster. Azure ML requires setting the instance_count (in v2 YAML) or using MpiConfiguration for ScriptRun (v1).
- If multi-node, ensure your code is aware: e.g., use TorchDistributor or MPI settings provided by Azure ML SDK v2, or in v1 use the MpiConfiguration or NodeRank env variables. Without this, multiple nodes might just do redundant work instead of distributed work.
- Understand **Compute target startup**: When you submit a job, if the cluster nodes are not already up, Azure ML will provision them (adds some latency). If autoscale is on, it might take a couple of minutes to get the nodes ready. This is normal; plan for it in timing.
- If the compute is in a **different region or network**: Ideally, use a compute in the same region as data for speed. If in a VNet, ensure all needed access (to storage, etc.) is setup.
- Manage **job timeouts**: You can set a max run duration for the job, especially if using shared compute to prevent runaway jobs. If your job often runs close to limits, consider increasing or optimizing code.
- If using **specialized compute** (like ND40rs with InfiniBand for multi-node training), ensure your job config requests that specific SKU. Quotas might limit this; you may need to request a quota increase.
- Use **Compute-specific capabilities**: For example, if your cluster has custom Docker or certain drivers (like NVIDIA drivers for GPUs), Azure ML's curated environments typically match them. But if not, ensure your environment has the right CUDA version to match the GPU driver on the compute.

**Relevant Azure Features and Tools:**

- **Azure ML Compute Clusters**: Pre-created in the workspace. They have names you reference in job submissions. E.g., in YAML: compute: azureml:gpu-cluster or via SDK: job.compute = "gpu-cluster".
- **Azure ML Managed Compute**: If you don't specify an existing target in SDK v2, Azure ML can create a temporary compute target (especially if using the new CLI with instance_type fields). However, usually you attach a named compute.
- **Instance count and distribution**: In SDK v2, resources.instance_count and optionally distribution (with type: pytorch or mpi etc). In SDK v1, ScriptRunConfig(distributed_job_config=MpiConfiguration(node_count=4)).
- **Azure ML Studio UI**: If running an experiment through Studio's classic interface (like in Designer or Automated ML), you choose a compute from a dropdown. For custom jobs, it's mostly code-driven now.
- **Quotas**: Each region has quotas for cores. If a job fails to start with a quota error, you may need to reduce nodes or request more. Azure ML will show the error in job status if quota is an issue.
- **Attached computes** (Databricks, etc.): To use an attached Databricks compute, the job configuration differs (you might use an AzureML step that launches on Databricks via integration). This is advanced - normally, for training, you'd use AML compute directly.
- **Parallel vs distributed**: differentiate between running N trials in parallel vs one training across N nodes. Azure ML can do both (parallel jobs vs distributed training). Here we mean distributed training, and you must ensure your script is capable (e.g., uses Horovod or PyTorch DDP).
- **Resource files**: If your training script needs to invoke something like mpirun, Azure ML's backend typically handles launching processes on each node for you when using MpiConfiguration. Use provided env vars like NODE_RANK, WORLD_SIZE.

#### Sub-subsection 3.1.3: Configure an environment for a job run

**Key Knowledge, Concepts, and Tasks:**

- Choose or create an **environment** (software environment) that the training job will run in. In Azure ML terms, an Environment typically means a Docker image plus a conda/pip environment specification.
- For common scenarios, use Azure ML's **curated environments** (pre-built images with popular frameworks). For example, AzureML-TensorFlow-2.9-CPU or AzureML-PyTorch-1.12-GPU environments exist. Using these by name is convenient and ensures compatibility with Azure ML compute.
- If custom packages are needed, define an environment YAML (conda YAML or pip requirements) and attach it to the job. In SDK v2, you might do Environment(conda_file="env.yaml", image="mcr.microsoft.com/azureml/base:latest") or specify conda dependencies inline in YAML.
- Manage environment **versioning**: Azure ML can register environments in the workspace. If you reuse environment definitions across jobs, register and refer to them by name:version. Otherwise, Azure ML will build a new image each time if not cached, which takes time.
- Understand environment **build process**: If you supply a conda file or Dockerfile, Azure ML will create an image (this might take several minutes). Subsequent uses may be cached if the environment definition is identical. Breaking changes or using latest tags might force rebuilds.
- Ensure **compatibility**: If using GPU compute, need a base image with appropriate CUDA drivers or at least not conflicting with the VM's drivers. Azure's curated GPU images usually handle this. If custom, maybe use an official NVIDIA CUDA base if doing something advanced.
- Consider **size of environment**: Large images take longer to download on the compute nodes. Try to keep only needed libraries. E.g., don't include dev tools in production environment.
- Handle **private packages**: If you need to install packages from a private repo or feed (like a private wheel or enterprise PyPI), provide credentials or use a wheel in the code bundle. Azure ML environments can use pip indexes or custom docker build steps to include these.
- Use **Dockerfile** for full control if needed: You can specify a custom Dockerfile if conda/pip isn't enough (like to apt-get system libraries). Azure ML will build it. But then ensure you still install azureml-defaults or azureml-core in container so it can communicate status.
- Remember to set environment variables if needed for your code inside the container (e.g., proxy settings, special flags). Azure ML allows specifying env vars in the job that the container will have.

**Relevant Azure Features and Tools:**

- **Azure ML Curated Environments**: Maintained by Microsoft, available in workspace by default (no need to build). Names like AzureML-sklearn-1.0-ubuntu20.04-py38-cpu etc. Check MS docs for list. Use them when possible.
- **Environment class (SDK v2)**: e.g., env = Environment(image="mcr.microsoft.com/azureml/pytorch:1.12-ubuntu20.04-py38", conda_file="env.yml"). Or just Environment(conda_file="env.yml") to build from base.
- **azureml.core.Environment (SDK v1)**: similar concept. You could do env = Environment.from_conda_specification(name="myenv", file_path="conda.yml").
- **Docker**: If you set env.docker.enabled = True and provide docker.base_image or base_dockerfile (in v1), that controlled image. In v2, specifying an image uses that as base and additionally installs conda deps if provided.
- **Azure ML Studio - Environment UI**: There's a section to manually create and manage environment definitions (gives you option to pick base image and add conda/pip lines). Useful if not using code to manage.
- **Package versions**: Ensure the environment's packages (like torch, sklearn) match what your code expects. Also ensure azureml-defaults (for run logging) is included if you want to use Azure ML logging inside the script (curated envs include it).
- **Reproducibility**: By pinning versions in the conda file, you can later re-run the job with same env and expect same behavior. Azure ML environment versioning helps freeze that.
- **Dataprep dependencies**: If you use Azure ML Datasets (v1) or Data asset consumption that requires certain libs (like pyarrow, azureml-dataprep), curated envs usually have them. If custom, ensure to include those if needed to read data.

#### Sub-subsection 3.1.4: Track model training with MLflow in a job run

**Key Knowledge, Concepts, and Tasks:**

- Use **MLflow** inside your training script (which is running as an Azure ML job) to log metrics, parameters, and artifacts. Azure ML automatically integrates with MLflow, so all MLflow logs will be tracked under the run in Azure ML.
- Ensure that the **MLflow tracking URI** is set to Azure ML's context. When running in Azure ML, the environment is configured so that mlflow logs to the workspace. (In a script, if you imported azureml.core.Run, it used to be that you log via Run. In MLflow, just calling mlflow.log_metric should suffice in v2 if azureml-mlflow package is present).
- Call mlflow.start_run() if needed, but usually, in an Azure ML job environment, a run is already started for you. If you do explicitly start a run, you might create a nested run; typically not needed.
- Log key **hyperparameters** via mlflow.log_param. For instance, if your script has learning_rate and epochs, log those at the start.
- Log **metrics** as training progresses and at the end. E.g., after each epoch mlflow.log_metric("loss", epoch_loss, step=epoch). Logging with a step allows viewing charts over epochs in Azure ML UI.
- Log the final **performance metrics** (accuracy on test, etc.) at the end as well.
- Log **artifacts**: e.g., save a plot (matplotlib figure) to a file and then mlflow.log_artifact("confusion_matrix.png"). Save the trained model (say model.pkl or a whole directory with model files) and log that as an artifact or use mlflow.pytorch.log_model / mlflow.sklearn.log_model which also registers a model flavor.
- Use MLflow's autologging where possible for convenience. For example, mlflow.tensorflow.autolog() will automatically log metrics and model for a tf.keras training. Similarly for sklearn, mlflow.sklearn.autolog(). Be aware what it logs by default and whether you need additional logging.
- Know how to **end the run** properly if you started it (mlflow.end_run), although if Azure ML manages it, just exit script gracefully.
- Consider logging a **model signature** if using MLflow Model: ensure that if you log a model, you provide schema of inputs/outputs (MLflow can infer some signatures or you can specify). This helps later when deploying to know the expected input format.

**Relevant Azure Features and Tools:**

- **azureml-mlflow** package: This is a connector ensuring MLflow is pointed at Azure ML tracking. In curated envs, it's usually included. If environment is custom, make sure to pip install azureml-mlflow or at least azureml-defaults which includes it, so that MLflow logs go to Azure ML.
- **Azure ML Run context vs MLflow**: In SDK v1, one might use Run.get_context() and then run.log() and run.upload_file() to track metrics and artifacts. In SDK v2, MLflow is the recommended way, as Azure ML v2 jobs automatically use MLflow. It's good to know both approaches if maintaining older code.
- **MLflow UI in Azure ML**: The Azure ML studio Run Details page will show metrics (including charts if step values logged), parameters, and artifacts. Those come from MLflow logs.
- **Logging code and environment**: Azure ML automatically snapshots your code (unless disabled) and stores environment details. You don't manually log those via MLflow (though MLflow does allow logging the conda env, etc., Azure ML handles environment capture externally).
- **Nested runs**: If doing hyperparameter tuning, Azure ML might run multiple child runs. Each training run is separate. Focus on logging within each. The HyperDrive or Sweep itself might aggregate metrics or you can see them in UI.
- **Integration with Model registry**: After the job, you can choose to register the model artifact. Azure ML CLI/SDK can do it after job or you could call mlflow.register_model in script (but usually you'd do that outside, on the best model).
- **Real-time tracking**: If you log metrics during training, you can refresh Azure ML run UI and see them updating. Also, you can use az ml job stream -n &lt;job_id&gt; to see logs in terminal (but that shows console logs, not metrics).

#### Sub-subsection 3.1.5: Define parameters for a job

**Key Knowledge, Concepts, and Tasks:**

- Design your training script to accept **parameters** (hyperparameters or settings) via command-line arguments or environment variables, so that you can easily vary them between job runs without modifying code.
- Use an argument parsing library (like Python's argparse) to define expected arguments (learning rate, batch size, etc.). This makes your script flexible and reusable.
- In Azure ML (especially SDK v2), you can define these arguments in the job YAML or in the command field, using placeholders for inputs or custom parameters. For example: command: python train.py --lr \${{inputs.learning_rate}} --epochs \${{inputs.num_epochs}}.
- When creating a job via SDK, you can often set command=\["--lr", str(lr), "--epochs", str(n)\] or use command_string formatting. In HyperDrive v1, you define a parameter space and Azure ML automatically inserts values for those arguments when launching each run (like --argname=value).
- Ensure the names match: if Azure ML expects to pass --learning_rate, your script should have an arg --learning_rate.
- Set **default values** in your script for parameters, in case they aren't supplied. But typically, Azure ML will always supply if configured.
- Document what each parameter does, and consider ranges. This ties into hyperparameter tuning: if integrated with Sweep, those parameters feed the search.
- Understand the difference between **job pipeline parameters** (for Pipeline jobs) and script parameters: in a pipeline, you can have pipeline-level parameters that propagate into component inputs. At the component (training job) level, those become the arguments to the script.
- If using **structured config** (like YAML config file for hyperparams), you might not need command args. However, passing them via arguments often simpler for Azure ML to vary.
- Consider using Azure ML's **Parameter sweeping** for multiple runs. In SDK v1, HyperDrive allowed specifying arguments to sweep. In CLI v2, you might just embed parameter references in command and use a sweep job.

**Relevant Azure Features and Tools:**

- **Argparse** (or click, etc.): Common Python library to handle --param value inputs. Azure ML just sees your script's interface as any command-line program.
- **Azure ML SDK v1 HyperDrive**: You define a ParameterSampling (like choice or uniform) and Azure ML will launch runs adding those as --arg=value. For example, if you set BatchSize parameter sampling, you use an arguments=\['--batch-size', BatchSize\] and Azure ML replaces BatchSize with actual number per run.
- **Azure ML Component (v2)**: If you define a component YAML for training, you specify inputs: including type: number or string etc. Those become command-line arguments in the actual execution (Azure ML handles mapping them).
- **Azure CLI**: az ml job create --set parameters.learning_rate=0.01 can override a default in the YAML for pipeline jobs. But for a single command job, you usually put in command.
- **Defaults vs Required**: In pipeline components, you can mark parameters optional with default in YAML. In scripts, just handle if none given.
- **Parameter Context**: If launching via a notebook, you might use the SDK to set arguments dynamically. This is straightforward: e.g., command = f"python train.py --lr {lr}".
- **Tracking parameters**: If you use MLflow or Run to log the parameter values, they'll appear in run's metadata. Azure ML might auto-capture certain parameters from HyperDrive context, but explicitly logging them is always good.
- **Complex parameters**: If you need to pass something like a list or a JSON, you may need to escape or wrap it properly. For example, passing a list as a string argument and then parse in script.

#### Sub-subsection 3.1.6: Run a script as a job

**Key Knowledge, Concepts, and Tasks:**

- Understand how to take a local training script and execute it on Azure ML as a job. This involves packaging the script (and dependent files) and sending it to the compute target for execution.
- In Azure ML SDK v1, this was done via ScriptRunConfig (specifying source_directory, script name, compute target, environment, arguments). Submitting that config (with Experiment.submit) runs the job.
- In SDK/CLI v2, you define a **Command** job (either via a YAML or Python SDK command function). For example, YAML fields: code: ./src, command: python train.py --data \${{inputs.data}} ..., then az ml job create -f job.yml.
- Ensure that **code dependencies** are either in the same directory or referenced. Azure ML will snapshot the source_directory (all files under it, unless excluded by .amlignore or .gitignore). Keep this minimal to avoid large uploads.
- If your script relies on certain project structure (say a module), you might need an \__init_\_.py or to specify that the directory is added to PYTHONPATH. Azure ML by default will execute inside the source_directory so imports relative should work if structured as a package.
- Manage **outputs**: by default, anything the script writes to ./outputs directory will be uploaded back to Azure ML as job outputs (artifact). So instruct your script to save results or models to outputs/. Also, returning exit code 0 vs 1 for success/failure (if script throws exception, Azure ML marks job failed).
- Monitor the job once running: use az ml job stream to see console output (or in Studio UI, view logs). Good practice to have your script print progress, so you know it's alive and see errors if any.
- Know that Azure ML by default will create some additional files in run, like \__run.py or environment setup scripts; but you usually don't worry about that.
- After job completes, you can **download artifacts** or register models. Either via CLI (az ml job download -n &lt;jobid&gt;) or from Studio UI or programmatically via SDK.
- Consider **job naming and tagging**: You can give a display name to the job in YAML/SDK (display_name) and tags (key-value metadata). This helps search for runs later.
- Familiarize with **job lifecycle**: queued -> starting -> running -> completed/failed. If something goes wrong (e.g., script error), it ends as Failed and you can check error log (user_logs or 70_driver_log for v2).
- For iterative development, use **local runs** or small test runs: e.g., test script on small data locally or with az ml job create --local (runs in your environment, if possible) to catch errors before full cluster run.

**Relevant Azure Features and Tools:**

- **Python SDK v1**: Experiment(workspace, "expname").submit(script_run_config). The ScriptRunConfig included all the details.
- **Python SDK v2**: ml_client.create_or_update(job) where job is a command job object. Or ml_client.jobs.create_or_update(command) (which returns a job object and you can wait for completion).
- **Azure CLI**: az ml job create -f job.yaml. If you want to run again with changes, edit YAML and re-run command (each job gets new ID).
- **Logging**: Azure ML automatically captures STDOUT/STDERR to files under user_logs/. It also captures the logging module output if azureml-mlflow is in env (sends to Azure ML as well). So you can rely on normal print or logging.
- **Parallel vs single job**: If you want to run multiple scripts in parallel, that's a different scenario (like using a Pipeline or parallel job). For one script, one job is typical.
- **DevOps Integration**: You can integrate job submission in CI/CD pipeline (like GitHub Actions, Azure DevOps). They essentially call CLI/SDK as above.
- **Cleaning up compute**: If using a persistent compute cluster, after job it stays allocated (unless idle time triggers scale-down). Manage cost by adjusting min nodes.

#### Sub-subsection 3.1.7: Use logs to troubleshoot job run errors

**Key Knowledge, Concepts, and Tasks:**

- When a training job fails or has issues, gather the **logs** that Azure ML provides to diagnose the problem. The primary logs include the **driver log** (for the main script output) and possibly **worker logs** if distributed, plus setup logs.
- Check the **driver log** (70_driver_log.txt in job artifacts for SDK v2 jobs, or azureml-logs/70_driver_log.txt for SDK v1) first. This typically contains your script's stdout/stderr. Most Python errors or printouts will appear here. If there's a stack trace, it shows why the script crashed (e.g., file not found, argument error, etc.).
- Check the **scheduler or setup logs** if the job didn't even get to running your code. For instance, 20_image_build_log.txt if environment build failed (shows conda/pip errors), or 55_batchai_execution.txt for some infrastructure issues, or 65_job_prep.txt for data prep and environment prep logs. In SDK v1 runs, these are in azureml-logs as well.
- Look at **error messages** Azure ML surfaces in Studio: often, the "Error" tab or job details page will show the last lines of the error. Azure ML might also categorize some errors (like Out of Memory or file missing).
- Use **az ml job stream -n &lt;job_id&gt;** to see live output as the job runs. If the job is hanging or slow, this can provide insight (maybe waiting on data, or stuck in a loop). If nothing is coming, perhaps the script is not printing or is stuck before it starts (maybe environment solving?).
- Common issues and logs:
  - **Import errors** (module not found): likely environment didn't have a package. Check environment build log or simply the driver log which will show ImportError. Solution: add to pip/conda dependencies.
  - **Data path not found**: maybe the input dataset wasn't correctly referenced. The error might show path doesn't exist. Fix input definitions or adjust script to use correct path (maybe printing the input argument to see what was passed).
  - **Script argument issues**: e.g., unrecognized argument, means mismatch between what you passed and what argparse expects. Adjust either side.
  - **Permission or network issues**: if in a VNet and data store not accessible, logs might show a hang or specific error accessing storage. Might need datastore authentication or managed identity setup.
  - **Out of Memory (OOM)**: If training on too large batch or data, might crash without clear Python exception, sometimes you'll see a killed worker or a CUDA OOM message in driver log. Solution might be to reduce batch or use bigger compute.
  - **Segfaults or C++ errors**: possibly from deep learning frameworks, see if there's a message in driver log. Could indicate compatibility issues (e.g., GPU driver vs CUDA version mismatch), check environment and VM drivers.
- Understand that **Azure ML doesn't automatically retry** your job on failure (unless you implement logic). You have to resubmit after fixing.
- Use **logging inside the script** to create more detailed logs. E.g., write intermediate progress to stdout or a file artifact for deeper introspection.
- Leverage **Application Insights** if enabled for online endpoints or for jobs (jobs usually not use App Insights, but just mention for completeness).

**Relevant Azure Features and Tools:**

- **Azure ML Studio**: Go to the job, there's a "Outputs + logs" section with a list of log files. You can view them in browser or download.
- **Azure CLI**: az ml job download -n &lt;jobID&gt; --logs will fetch all logs to your local machine for inspection in your IDE.
- **Logging frameworks**: If you use Python's logging, configure it to log to stdout, Azure ML captures that too. Might include timestamps, etc., which can help.
- **Troubleshooting docs**: Microsoft Learn has guides for common job failure reasons (like image build failure often due to conda conflict, suggests using mcr base image or fixing version pins).
- **Support for rerun**: If after addressing the issue you want to rerun the exact same job definition, you can do so (just resubmit job YAML or ScriptRunConfig). Azure ML will treat it as new run, but you can compare with previous in UI or with az ml job list filtering by name.
- **Exit codes**: If your script calls sys.exit(n), Azure ML will mark run failed if n != 0. Sometimes main thread exit and child thread hang can cause run to never end - ensure all threads/processes terminate on failure. Azure ML eventually times out but that can delay feedback.

### Subsection 3.2: Implement training pipelines

#### Sub-subsection 3.2.1: Create custom components

**Key Knowledge, Concepts, and Tasks:**

- Break down the machine learning workflow into modular **components** (steps) - e.g., data preparation, training, evaluation - which can be developed and run independently. In Azure ML pipelines (especially SDK v2), these components are self-contained pieces of code with defined inputs/outputs.
- Define a **component** (Azure ML v2) by creating a specification (YAML or Python function) that describes its interface (inputs, outputs, environment) and the command to execute. Custom components can be Python scripts, command-line programs, etc.
- Ensure each component has a clear purpose and is reusable. For instance, a component for data prep might take raw data and output cleaned data; a training component might take cleaned data and hyperparameters, output a model.
- Use the Azure ML CLI/SDK to register components if you want to reuse them easily. For example, az ml component create -f train_component.yml registers it in the workspace so it can be versioned and used in pipelines by name.
- Develop components **locally first** to make sure they work. Each component is like a smaller script, which you can test by running with sample inputs. Then integrate into pipeline.
- If using SDK v2 with Python, you can create a component via the decorator @dsl.component or function command_component. This can directly embed the logic or point to a code directory.
- Manage **component inputs/outputs** types: e.g., uri_folder, uri_file, mltable, integer, etc. Azure ML uses these to automatically handle data transfer. For instance, if component input is a Data asset, the pipeline will ensure that data is present in the component's execution environment at runtime.
- Include necessary **environment** in the component spec (or use a default). Each component can have its own environment; or multiple components can share one if they need similar dependencies.
- Understand that custom components can themselves call Azure ML functionality or any code - they're just running in Azure ML context as jobs.
- Version your components when you update them. Azure ML allows multiple versions (with different interfaces or code). This helps not breaking old pipelines that use older version.
- Note: In SDK v1 (pre-components pipelines), one would write Pipeline steps directly (like PythonScriptStep). Components in v2 are the new abstraction replacing that, but conceptually similar idea of modular steps.

**Relevant Azure Features and Tools:**

- **Component YAML structure**: It includes name, version, inputs, outputs, command, environment, etc. Example:  

- name: TrainModel  
    version: 1  
    inputs:  
    training_data: uri_file  
    learning_rate: number  
    outputs:  
    model_output: uri_folder  
    environment: azureml:AzureML-sklearn-1.0-ubuntu20.04-py38-cpu:1  
    command: >  
    python train.py --data \${{inputs.training_data}} --lr \${{inputs.learning_rate}} --model \${{outputs.model_output}}  
    code: ./train_src
- **az ml component create**: registers the component from YAML and associated code. Then in pipeline YAML or Python DSL, you can reference it like component: TrainModel:1 with inputs mapping.
- **Python SDK v2 DSL**: @component from azure.ai.ml allows writing a Python function that describes what the component does (with input/output annotations), which Azure ML will convert to a component behind the scenes.
- **Azure ML Studio**: Has a Components section where you can see registered components, their interface, and even the code if provided. Also a visual pipeline editor where you can drag components (especially if using Designer in new version).
- **Testing components**: You can do az ml job create -f component.yml --inputs ... to run a component standalone (since it essentially is a job). Or when building pipeline in SDK, you can run pipeline and see each component run as a job.
- **Data passing**: If one component outputs a Data (like a file path), connecting it to next component's input will handle data movement. Under the hood, Azure ML might copy data from one step's output to the next input storage, or mount a shared storage.
- **Parallel vs sequential**: Components can run in parallel if they don't depend on each other. Azure ML pipelines will schedule accordingly. Designing components lets you exploit that (e.g., two preprocessing steps for different data can run simultaneously).
- **Pipeline vs single job**: Use components/pipeline when there is benefit in separation, reuse, or orchestrating multiple steps with dependencies (and possibly different compute environments).

#### Sub-subsection 3.2.2: Create a pipeline

**Key Knowledge, Concepts, and Tasks:**

- Combine multiple components or steps into an **Azure ML Pipeline** to orchestrate an end-to-end machine learning workflow. A pipeline defines the sequence (and possible parallelism) of steps and how data flows between them.
- Use Azure ML's pipeline definition tools: in SDK v2, you can define a @dsl.pipeline function or use YAML with pipeline job that references components. The pipeline has its own inputs (which can feed into component inputs) and outputs (often from component outputs).
- Establish **dependencies** between steps by linking outputs to inputs. E.g., step1 outputs preprocessed data, step2 (training) consumes it. Azure ML ensures step1 runs before step2 and passes the data location.
- Specify for each step which **compute** it runs on. Perhaps data prep on a small CPU cluster, training on a GPU cluster, evaluation on CPU, etc. This optimizes resource usage.
- Pass **parameters** through the pipeline: e.g., a pipeline might have a parameter for training_data_path or learning_rate which it then passes to the training component. This allows pipelines to be generic (like templates) that can be reused with different data or hyperparams without editing the pipeline definition.
- Understand **data caching**: by default, Azure ML might cache step results so if pipeline is re-run with same inputs, it can skip re-running a step. Know you can enable/disable caching. For iterative experiments, caching can save time (e.g., don't preprocess again if data hasn't changed). But if code changes, cache is invalidated.
- Publish or register the pipeline if needed for reuse or scheduling. In v2, pipelines are just jobs and can be run directly via CLI/SDK. For recurring or CI/CD usage, you might store pipeline definition or build it programmatically each time.
- If using SDK v1, pipelines were created using Pipeline and Step classes and then published as PipelineEndpoint. In v2, it's more straightforward jobs that can be triggered.
- Test pipeline on a small scale (maybe with sample data) to ensure each step integrates properly, before running on full data.
- Consider pipeline **output artifacts**: you might want the final trained model as a pipeline output so that Azure ML knows to keep it readily (and perhaps register it). In YAML, pipeline outputs can map from a step's output.
- Recognize the pipeline's **graph** structure: aside from linear sequences, you can branch (one step's output goes to two different next steps), and join (two outputs could be merged if a later step needs both). Ensure all needed dependencies are explicitly connected.

**Relevant Azure Features and Tools:**

- **Python DSL (v2)**: e.g.,  

- @dsl.pipeline(  
    compute='cpu-cluster',  
    description='Example pipeline'  
    )  
    def my_pipeline(data_path, learning_rate):  
    prep_step = prep_component(input_data=data_path) # returns component object  
    train_step = train_component(training_data=prep_step.outputs.output_data, lr=learning_rate)  
    eval_step = eval_component(model=train_step.outputs.trained_model)  
    return {"evaluation_report": eval_step.outputs.report}
- Then calling pipeline_job = my_pipeline(data_path="blob:...", learning_rate=0.01) gives a PipelineJob object to submit.
- **Pipeline YAML** (also possible): You can write a job YAML that has jobs: listing each step and using type: pipeline or type: command for each, referencing component definitions. This is a bit verbose but decouples pipeline definition from code.
- **azureml-pipeline (SDK v1)**: older method was to create a Pipeline from steps and use experiment.submit(pipeline). For context, it's replaced by above method in v2.
- **Scheduling**: Azure ML has pipeline endpoints or you can schedule jobs via external means (like Azure DevOps triggering daily run, or using Azure ML schedules). If pipeline is registered as a job, you could use az ml job create on a schedule via Azure Logic Apps or others.
- **Pipeline endpoints (v1)**: allowed publishing pipeline as REST endpoint to trigger with new parameters. In v2, not exactly the same, but you can use ML Pipeline endpoint (Preview as of early versions) or simply call jobs via Azure ML REST API.
- **Azure ML Studio**: Provides a UI to view pipeline graph after submission (or if using the visual designer, to compose pipeline). In the graph view, you can see each component box and data links.
- **Debugging pipelines**: If a pipeline fails, look into the specific step's logs (just like a standalone job) to find the issue. The pipeline run log might not have details aside from "step failed".
- **Parallel pipeline steps**: Azure ML can run multiple components concurrently if they don't depend on each other. For example, hyperparameter sweep can be implemented either via parallel job or by launching multiple train components in parallel fed by different params. There's also a ParallelComponent for data parallel processing.

#### Sub-subsection 3.2.3: Pass data between steps in a pipeline

**Key Knowledge, Concepts, and Tasks:**

- Design pipeline steps with clear **inputs and outputs** so data can flow between them. One step's output (e.g., a data file, a directory of processed data, a model file) can be fed as an input to another step.
- Azure ML handles data movement between steps under the hood. If both steps run on the same compute, it might just reference the same storage path; if on different computes, it ensures the data is available (likely all in blob storage or a shared filesystem).
- Use the outputs in code by writing to the designated output directory. For instance, if a component declares an output processed_data of type uri_folder, and you in that component's code write files to the path given by os.environ\['AZUREML_OUTPUT_processed_data'\] or the argument path if passed (Azure ML v2 passes output as an arg value), those files will be captured as that output.
- In the subsequent step, the input argument corresponding to that output will be a path (likely an Azure Blob URL or mounted path) where those files can be read.
- Ensure that the data format expected matches. E.g., if step1 outputs a CSV file, step2 should know to read a CSV. If output is a folder with multiple files, ensure step2 knows the pattern or location of data.
- Manage **data sizes**: passing large data between steps is fine as long as storage can handle it (Azure Blob can handle huge data). But it will affect pipeline execution time due to data transfer if not on same cluster. If steps share a compute and you output to a shared path, it can be faster (in Azure ML, outputs actually go to storage by default; there's no direct ephemeral share except within a single pipeline step).
- Use **MLTable** for passing tabular data in pipelines if convenient. MLTable is Azure ML's way to define a set of files as a table. One step can output an MLTable (with data in parquets, say), the next can consume it easily as tabular input.
- Understand that outputs usually get a unique path with run ID or step ID in it. Azure ML will create e.g., a folder in blob like azureml/&lt;pipeline_run_id&gt;/step_name/outputs/processed_data/. The next step gets that full path.
- If using SDK v1 pipelines: you had OutputFileDatasetConfig and InputDataset objects to link data between steps. In v2, it's more straightforward linking of component outputs to inputs as variables.
- Optionally, use **data stores** or intermediate data registration if needed. But typically, you rely on pipeline-managed storage.
- Remember that all intermediate data in pipeline is stored (could incur cost if very large and kept long-term). Clean up or use expire_after settings if needed to drop data after some time.

**Relevant Azure Features and Tools:**

- **Outputs in YAML**: A component might specify an output, e.g. outputs: processed_data: type: uri_folder. When running, Azure ML injects an argument like --processed_data ./outputs/processed_data (for Python code) which is the path to write to (e.g., /mnt/azureml/{random}/outputs/processed_data). After step finishes, it will upload that folder to blob.
- **Pipeline DSL**: If you have step1 = comp1(), step2 = comp2(input_data=step1.outputs.output_data), behind scenes it knows to wait and feed that. At runtime, step2's argument will be a path (e.g., azureml://datastores/workspaceblobstore/paths/pipeline/&lt;runid&gt;/step1/output_data).
- **Data Types**: uri_folder vs uri_file vs mltable vs others. For example, if output is a single file, you might declare type uri_file. If multiple, uri_folder. MLTable is treated specially (folder with an MLTable definition file).
- **Large data optimization**: If using a big dataset in multiple steps, sometimes it's efficient to not output it multiple times. You could have step1 and step2 both read from original source (but then step1 processing might not be reused). Another approach is do heavy processing in one step even if conceptually multiple, to avoid re-saving huge intermediate. Trade-offs between modularity and performance.
- **Azure ML pipeline data movement**: Under the hood uses the Data transfer mechanism (like a built-in copy from the outputs location to the next input location which is often same since default store is same, so it's essentially just a reference). In the same workspace and default datastore, Azure ML likely doesn't physically copy bits, just references same file in blob. (Hence naming consistency azureml blob path usage).
- **Debugging output**: If a step didn't produce expected output files, the next step might get empty data or fail to find a file. Check step logs to ensure it wrote files to the correct outputs path.

#### Sub-subsection 3.2.4: Run and schedule a pipeline

**Key Knowledge, Concepts, and Tasks:**

- Once a pipeline is defined (via SDK or YAML), **submit it as a job** to Azure ML. This initiates execution of all steps on the appropriate computes, managing dependencies.
- For one-off runs: use Azure ML CLI (az ml job create -f pipeline-job.yml) or SDK (ml_client.jobs.create_or_update(pipeline_job)). Each run gets a unique pipeline run ID.
- Monitor pipeline execution via Azure ML Studio's pipeline graph view or CLI. You can see which steps are running, completed, or failed. Each step is itself a job (with its own logs, etc.), accessible through the pipeline run context.
- Handle failures: if a pipeline step fails, the pipeline fails (unless you have some continue-on-failure logic, which Azure ML doesn't support natively as of now except you could catch errors within steps). Debug the step, then perhaps you can re-run pipeline (no partial re-run out-of-box, except if caching enabled it might skip already successful steps next time).
- **Schedule** a pipeline for repeated runs (e.g., nightly retraining). In Azure ML, you can use **Schedule** (in SDK v2 or CLI) which ties a pipeline job definition to a schedule trigger (time-based or data-based). For example, run every day at 1 AM.
- Alternatively, use external orchestrators like Azure Data Factory, Logic Apps, or GitHub Actions to trigger pipeline runs on a schedule or when new data arrives. They would call Azure ML job submission via REST/CLI.
- If scheduling, ensure pipeline parameters can be overridden (like date range, data path for new data, etc. could be passed in). A schedule might pass different values each run (like a dynamic date or simply always latest data).
- Consider creating a **Pipeline endpoint** (v1 concept) if you want a persistent REST endpoint to trigger the pipeline with different inputs. In v2, direct job submission with parameters is straightforward, so an endpoint isn't strictly necessary.
- When scheduling, manage **resource conflicts**: e.g., if pipeline uses a certain compute exclusively and schedule triggers another run while one is in progress, it will queue or potentially use more cluster nodes if available. Ensure cluster has enough capacity or that runs don't overlap if that's an issue.
- Use scheduling to implement **MLOps** patterns: e.g., schedule a pipeline weekly to retrain model on latest data and register a new model if performance is better, etc.

**Relevant Azure Features and Tools:**

- **Azure ML Schedules (Preview)**: For SDK v2, there's a Schedule class or CLI commands to create a schedule. You specify an existing pipeline job (or pipeline component) and a cron expression or event. For example,  

- trigger:  
    type: Recurrence  
    expression: "0 0 \* \* \*"  
    pipeline_job: &lt;reference to pipeline yaml or job to run&gt;
- Then az ml schedule create -f schedule.yml.
- **Data-based triggers**: Azure ML can trigger on data drift events (via Event Grid, etc.) or on new data in a datastore (via Event Grid from storage). It requires hooking up those events to a schedule/pipeline. Possibly via Azure ML's Schedule with type DataPathTrigger (in SDK v1 it existed; v2 might still support).
- **Azure ML Studio UI**: Might show schedules and allow enabling/disabling them. Also any failed or successful runs triggered by schedule will appear in job history as normal.
- **Pipelines endpoints (v1)**: If using v1 pipelines, one could do published_pipeline = PipelineEndpoint.publish(...) and then call published_pipeline.submit or via REST endpoint with an authentication. In v2, more likely to just directly call or use schedule.
- **Integration with Azure DevOps**: One can also schedule pipelines in Azure DevOps (not Azure ML pipeline but an orchestrator pipeline) to call Azure ML. Or if new code is pushed, trigger an Azure ML pipeline run.
- **Periodic retraining**: A common scenario - schedule pipeline monthly. It fetches new data, trains model, evaluates. Possibly include conditional step if not better, don't register. Azure ML pipelines don't have built-in conditional logic easily (no if-step out of the box in v2; could simulate by always running and making the register model step do nothing if not improved).
- **Cost and scheduling**: ensure shutting down computes when idle. If a schedule triggers rarely, no need to keep cluster nodes up 24/7. Rely on auto-scale.

#### Sub-subsection 3.2.5: Monitor and troubleshoot pipeline runs

**Key Knowledge, Concepts, and Tasks:**

- Continuously **monitor pipeline run progress** through Azure ML Studio or CLI to ensure each step is executing as expected. The pipeline graph view shows live status (running, completed, failed) of each step.
- If a pipeline is stuck (no progress for long time on a step): check if the step was queued due to lack of resources (maybe cluster at max capacity), or if it's running but no output (maybe hung code). Use az ml job stream -n &lt;job_id&gt; on that step's job to see live logs.
- If a step fails: identify which step (the UI will flag it). Click into that step's run and inspect logs similarly to a standalone job. Determine the cause (code error, data issue, environment, etc.). Then fix either the component code or pipeline logic and resubmit pipeline.
- Use **Azure ML's run metrics**: each step might log metrics (like accuracy, etc.). You can view metrics per step. If needed, propagate metrics to pipeline level by explicitly outputting or logging at pipeline level.
- For long pipelines, ensure no steps have crashed unnoticed. Azure ML should mark them as failed if so, but if step runs a subprocess that hangs, it might appear running indefinitely. You might set a timeout on steps if that's a concern (in component YAML you can specify timeoutMinutes).
- If you have caching enabled and a step is unexpectedly not running (skipped due to cache though you expected to run), verify if cache is incorrectly reusing old result. You might need to disable cache for that step or force refresh by changing an input or version.
- **Compare pipeline runs**: In Azure ML Studio, you can compare two pipeline runs (especially in v1, there's a compare feature for metrics; in v2 likely by retrieving metrics via CLI/SDK and comparing manually or in code). This is useful for experiments (e.g., pipeline run with hyperparam A vs B).
- Log **custom status or progress** from within steps: e.g., if step is a long training, it logs "epoch 1/10 done" etc. That way if a pipeline appears slow, you can check in logs that it is making progress versus frozen.
- Use **alerts** or notifications: There's no built-in to email on pipeline fail, but you can integrate with Azure Monitor or custom script to check run status and notify. For mission-critical pipelines, set up such monitoring.
- **Troubleshooting end-to-end**: Some issues might not be obvious within a single step but in how data flows. E.g., step2 fails because it got no data from step1 (maybe step1 succeeded but output was empty due to logic). That's a logical error - you might need to double-check step1's output content. This is beyond logs: you might have to examine the actual data artifact (download from storage) to see if it's as expected.
- Keep an eye on **resource utilization** for pipelines: if they run regularly, track if any step takes longer over time (maybe data growing, need to scale up compute or code optimization). Azure ML doesn't show resource metrics in pipeline UI, but you can use Azure Monitor metrics (like CPU usage on the cluster, etc.) to infer if jobs are consistently maxing out resources.

**Relevant Azure Features and Tools:**

- **Azure ML Studio - Pipeline Graph**: Great for visual status. You can click each node to see logs and outputs.
- **Azure ML CLI**: az ml job show -n &lt;pipeline_job_id&gt; --query status can show pipeline overall status. Listing child jobs: possibly az ml job list --parent-id &lt;pipeline_job_id&gt;. This can retrieve statuses programmatically (for custom monitoring scripts).
- **SDK**: You can use ml_client.jobs.get(pipeline_job_id) to get job object and check .status. Similarly, you can programmatically loop through job.children if available.
- **Azure Monitor**: If using Azure Monitor Log Analytics, you might send Azure ML job telemetry to it (via Diagnostic Settings). Then one could write Kusto queries to detect failures or long runs.
- **Pipeline cancellation**: If you see it's going to fail or waste time, you can cancel pipeline run which will cancel all active steps. This can be done in UI or CLI (az ml job cancel -n &lt;id&gt;).
- **Retriable errors**: Azure ML by default doesn't auto-retry steps, but you might implement idempotency and manual re-run. If a pipeline fails due to transient issue (like network glitch), often rerunning pipeline is easiest way, though you might re-run just that step's component if logically possible.
- **Pipeline run lineage**: Azure ML keeps track that pipeline outputs came from which run. If investigating issues, check if perhaps it accidentally used an old artifact (shouldn't unless caching or manual reuse).
- **Cleaning up**: After verifying pipeline run outputs and finishing, you might want to clean intermediate data from storage if it's large (unless needed). Azure ML doesn't auto-delete pipeline run artifacts (unless you set retention policy). Manage storage to avoid clutter.

### Subsection 3.3: Manage models

#### Sub-subsection 3.3.1: Define the signature in the MLmodel file

**Key Knowledge, Concepts, and Tasks:**

- Understand that when using MLflow to log models, the model artifact includes an **MLmodel** file (in YAML/text format) that describes the model's flavors and metadata, including an optional **signature** (input and output schema) and **example**. The signature defines what inputs the model expects (types, shapes) and what it returns.
- Capturing a model signature is important for clarity and for certain deployment tools to validate inputs. For example, if you have a scikit-learn model that expects a dataframe with specific columns, you can log a signature that includes those column names and types.
- MLflow can often **infer** a signature automatically when logging if you provide a sample input or if the model has a known schema (some libraries integrate with MLflow's infer_signature function). Use mlflow.models.infer_signature(data_sample, prediction_sample) to generate a signature, then pass it to mlflow.sklearn.log_model(..., signature=signature).
- Alternatively, manually construct a signature if needed (less common; usually infer_signature covers it). The signature will list input columns (name and type, e.g., float64) and output (like a single float or array etc.).
- Ensure the MLmodel file contains the signature and an input example (MLflow can also save a sample input as input_example for reference). These pieces help later during deployment or interactive scoring (for instance, Azure ML can show the example input format).
- Recognize how the signature is used later: during deployment, some serving environments (like MLflow's model serving or Azure ML's online endpoints for MLflow models) can use the signature to validate incoming request or to automatically generate API schema (though Azure ML doesn't fully automate swagger from it currently, it's mostly for user reference).
- If no signature is provided, still possible to deploy, but one might have to rely on out-of-band knowledge of input format. So whenever possible, capture it.
- The MLmodel file also contains **flavors** (like python_function, sklearn, etc.) and **dependencies** references, but signature is specifically for input/output.
- When registering an MLflow model in Azure ML (like via mlflow.register_model or through job output), Azure ML will carry that MLmodel file along. Azure ML's model registry UI might display some of that info (for instance, it may list the model's framework and maybe an example input if given).

**Relevant Azure Features and Tools:**

- **mlflow.models.ModelSignature**: The class representing signature. You usually get it via infer_signature. It captures schema as Schema(input_cols, output_cols).
- **Data example**: MLflow's log_model can take an input_example. This is typically a small JSON-serializable example input (like a single record or a small batch). It is stored in the model artifact folder as well.
- **Azure ML and MLflow**: If using Azure ML CLI/SDK to deploy an MLflow model, you might not explicitly see signature being used. But for example, if you call mlflow models serve -m model_path, it will validate inputs if signature is present (I think mlflow's serving can do this).
- **Azure ML designer or UI**: currently doesn't auto extract signature to form input UI. It's more for you or any custom code.
- **Manual inspection**: The MLmodel file is human-readable. After logging a model, you can open it (in artifacts or if you download the model). It's good to verify it contains the signature fields.
- **Edge cases**: If model has multiple inputs (like a tuple of arrays or image plus text), MLflow signature can represent some but might have limitations. For complex cases you might skip signature or use a custom format (like instruct that the input should be a JSON with certain keys).
- **Examples in MLflow doc**: For instance, a signature might look like:  

- signature:  
    inputs: '\[{"name": "age", "type": "long"}, {"name": "income", "type": "double"}\]'  
    outputs: '\[{"type": "double"}\]'
- This means model expects one integer and one double input, returns a double[\[3\]](file://file_00000000e4c871f492c704d9e881d3e4#:~:text=,how%20to%20load%20the%20model).
- **Ensuring consistency**: If you later load model with mlflow and use predict, the signature doesn't enforce anything in code - it's more metadata. It's up to developer or deployment to use it.

#### Sub-subsection 3.3.2: Package a feature retrieval specification with the model artifact

**Key Knowledge, Concepts, and Tasks:**

- When using an **Azure ML Feature Store** to retrieve features for training, it's a best practice to save a **feature retrieval specification** along with the model. This spec describes exactly which features and how they were retrieved (which feature store, feature set names, join keys, timestamp settings, etc.).
- The feature retrieval spec can be a file (often YAML or JSON) that the feature store SDK can use to fetch the same features given new data. For example, Azure ML's feature store might allow you to generate a spec via something like FeatureStoreClient.generate_feature_retrieval_spec(feature_list, settings) which you can save.
- Including this spec in the model artifact ensures lineage: you know which features (and their versions) contributed to the model. Azure ML can track that the model is linked to certain feature set versions.
- At inference time, if you need to get the same features for new data, you can use this spec with the feature store (possibly via an **online feature store** or offline in batch) to fetch data in the same way training did, ensuring consistency.
- If the model is deployed as a service, it might directly call an online feature store using this spec to get features for each request (this is one pattern for serving - the service gets only entity IDs or raw minimal data, then fetches full feature vector).
- The spec also helps in **model documentation**: It enumerates which features (like "avg_purchase_last_30d", etc.) were used. If a feature gets updated or decommissioned, one can find which models depend on it via the spec.
- In Azure ML, you might store this spec file in the model's folder and perhaps add a path to it in MLmodel (some custom log). But primarily it's just a known artifact file.
- Azure ML's lineage graph will then link the model to feature store datasets if properly recorded. For example, model lineage might show it was derived from dataset 'feature_x_v1', etc.
- Ensure the spec is versioned or timestamped: if your feature definitions evolve, the spec should ideally refer to specific versions of feature sets or a point in time (so you can reproduce the training with same feature definitions).

**Relevant Azure Features and Tools:**

- **Feature Store SDK**: has methods to generate retrieval spec. For instance, feature_client.get_feature_selector() and then selector.to_yaml("spec.yaml"). Or if retrieval was done via a pipeline step, that step can output the spec file.
- **Format of spec**: Possibly a YAML listing feature sets and keys. E.g.,  

- feature_lookups:  
    \- table_name: "customer_features"  
    feature_names: \["age", "income", "avg_purchase_30d"\]  
    lookup_key: "customer_id"  
    lookup_time: "event_time"
- (This is hypothetical, actual format depends on Azure ML implementation).
- **Model Registration**: When registering model, ensure to include the spec file. If using mlflow, you might log it as an artifact. If using job output, just ensure it's present in outputs that get registered as model. Possibly, tag the model with a link to feature store (some metadata).
- **Lineage tracking**: Azure ML can auto-capture lineage if you register the output of a pipeline that consumed feature store data. It might then show feature store data as an input. But the spec gives detail on how exactly.
- **Using spec at inference**: If doing batch scoring in a pipeline, you can have a step that uses FeatureStoreClient.resolve_feature_retrieval_spec(spec, new_observations) to get a DataFrame for scoring. For online, if using custom deployment, code can similarly use spec to query an online feature store API for each request.
- **Documentation**: Keep spec with model as part of model card or documentation, so future maintainers know what data was used and how to get it.
- **Impact of not packaging spec**: Without it, one might struggle to recall which exact features the model expects, leading to potential mistakes (like using slightly different features or calculations at inference).

#### Sub-subsection 3.3.3: Register an MLflow model

**Key Knowledge, Concepts, and Tasks:**

- After training and logging a model with MLflow (or even if not using MLflow for logging, you have model files), **register the model** to Azure ML's Model Registry for versioning and easier deployment.
- In MLflow, one can call mlflow.register_model("runs:/&lt;run_id&gt;/model_path", "ModelName"), which creates a new model version under the specified name in the MLflow Model Registry (which Azure ML integrates with its own registry). If Azure ML workspace is the tracking server, this actually registers in Azure ML's registry.
- Alternatively, use Azure ML SDK/CLI: e.g., az ml model create --name ModelName --path path/to/model or in SDK v2 ml_client.models.create_or_update(azureml_model). When using job outputs, an easy way is to mark a job output as mode: upload so it persists, then use CLI/Studio to register that as a model.
- Provide metadata on registration: e.g., description, tags (like run_id, metrics). If using MLflow, you can specify tags in register_model or afterwards add them. Azure ML Studio will show those tags (commonly, people tag models with accuracy or data info).
- Understand model **naming and versioning**: Each time you register, if using same name, you get version 1,2,3... You can also have multiple named models for different purposes. Ensure your naming convention is clear (e.g., "customer_churn_model").
- The registry entry contains not just the model file but any artifacts in the model directory (like MLmodel, conda env, etc.). If you logged with mlflow, all that travels. If manually registering, you might need to supply an environment file or specify environment separately when deploying. But with mlflow model, the conda environment info is in the MLmodel file (under "conda_env") and Azure ML can use that for inference if deploying as MLflow model.
- Use the registered model for **deployment or inference**: Azure ML endpoints can directly reference model by name:version. Or if running batch scoring, you can retrieve model artifact via ml_client.models.download(name, version) or use it in a pipeline step input.
- Track model lineages: if you register via job output, Azure ML automatically links the model to the run and dataset lineage. If you register manually with mlflow (outside of a pipeline run context), consider linking back via tags (like saving the run_id or data version as a tag).
- Manage model lifecycle: new versions as you improve, and possibly transitions like marking a model as Production vs Archived (Azure ML has a concept of "promoting" to registry if using MLOps integration, or you manage with tags).
- Possibly integrate with CI/CD: e.g., a training pipeline registers a model; then a separate pipeline or trigger sees a new model and deploys it to test. This relies on model registry to fetch the latest version etc.

**Relevant Azure Features and Tools:**

- **Azure ML Model Registry**: Found under "Models" in Studio. Shows list of models, each with versions. Can manually register new version in UI as well (upload files or point to run).
- **mlflow.register_model**: requires mlflow tracking URI set to AML workspace, which azureml-mlflow does if in run. If run outside, you might do mlflow.set_tracking_uri(&lt;workspace URI&gt;) or use MLflow CLI. Simpler: Azure ML CLI or SDK.
- **az ml model create**: can take a local path or a run ID reference (like --path azureml://jobs/&lt;jobid&gt;/outputs/model). If model was output of pipeline, you can directly register from that path.
- **Properties vs Tags**: Azure ML allows key-value metadata called tags (good for custom info). Properties is an older concept, not as used now.
- **Evaluation metrics**: You might store main metric in tags (e.g. accuracy=0.912). Then in UI, easy to see which version is best.
- **Model packaging**: if deploying in certain way (like to ONNX), you might register an ONNX model file separately. Or if using custom container, maybe you skip AML registry. But generally for AML endpoints, best to use registry for version control.
- **Access Control**: Models can have role-based access in registry. By default, anyone with contributor on workspace can register and use. But know in multi-team scenario if needed to restrict.
- **Integration with MLflow Model Registry UI**: If using MLflow's own UI (not typical for Azure ML scenario, since Azure ML doesn't expose MLflow UI), in MLflow you'd see experiments and registered models. In Azure ML, the Models page is analogous to MLflow model registry.
- **Programmatically load model**: mlflow.pyfunc.load_model("models:/ModelName/Latest") would fetch from registry if tracking URI set. Or Azure ML SDK ml_client.models.get("ModelName", version) to get metadata and then download or deploy.

#### Sub-subsection 3.3.4: Assess a model by using responsible AI principles

**Key Knowledge, Concepts, and Tasks:**

- Beyond basic performance metrics, evaluate the trained model for **fairness**, **explainability**, **reliability**, and **ethical considerations** (the pillars of Responsible AI). This ensures the model is not just accurate, but also safe and unbiased for deployment.
- Fairness: Check if model performance (accuracy, error rates) is consistent across different demographic or relevant groups (e.g., gender, age groups, locations). Use tools like **Fairlearn** to compute disparity metrics (like demographic parity, equalized odds, etc.) and to visualize performance by subgroup[\[4\]\[5\]](file://file_00000000e4c871f492c704d9e881d3e4#:~:text=,in%20how%20features%20affect%20outcomes). If significant bias is found (one group consistently gets worse predictions), consider mitigation strategies (rebalancing training data, introducing fairness constraints, or post-processing adjustments).
- Explainability: Use interpretability techniques to understand how the model makes decisions. **SHAP (Shapley Additive Explanations)** or **LIME** can provide feature importance for individual predictions or overall. For tree ensembles or linear models, global feature importance is readily available. Tools like **Azure ML InterpretML** or the **Responsible AI Dashboard** integrate multiple interpretability techniques (SHAP, counterfactuals, etc.) to help explain model behavior[\[6\]](file://file_00000000e4c871f492c704d9e881d3e4#:~:text=,artifacts%20that%20can%20be%20downloaded).
- Causality and Counterfactuals: If applicable, consider if model might be relying on spurious correlations. Use **counterfactual analysis** (e.g., how would prediction change if we alter certain input slightly) to detect sensitivity or potential unfair treatment. Azure's Responsible AI Toolbox includes Counterfactual explanations to see minimal changes needed for a different outcome, which can highlight if certain features unduly influence results.
- Reliability: Test the model on edge cases and adversarial examples. Check how model handles missing data or out-of-range values. Assess model uncertainty if possible (some frameworks yield probability or confidence). If model is uncertain or data is out of training distribution, how do you handle that? E.g., you might set thresholds to abstain or trigger human review.
- Privacy: Consider if any features used might leak personal data or if model memorized any sensitive information (especially for models on text, etc.). Techniques like differential privacy or removing certain signals might be needed.
- Transparency: Document the model's intended use, limitations, and how it works at a high level. Include explanations for stakeholders that are not just raw SHAP values. Possibly create a **model card** summarizing all these aspects.
- Tools: Azure's **Responsible AI Dashboard** allows uploading model, test dataset, and sensitive feature tags, then interactively analyzing fairness (via Fairlearn), explanations (via SHAP), error analysis (looking at where model performs worst), and counterfactuals. It's a one-stop for many RAI checks. Use it to generate a report.
- Based on Responsible AI assessment, decide if model is ready to deploy or if you need to refine (e.g., address a bias, add some documentation or guardrails).

**Relevant Azure Features and Tools:**

- **Fairlearn**: Python library. Integration: you can use fairlearn.widget.FairlearnDashboard in a notebook, or just use metrics from fairlearn.metrics.MetricFrame to compute per-group metrics and disparities. Azure's RAI Dashboard uses Fairlearn under the hood for the Fairness tab[\[4\]\[5\]](file://file_00000000e4c871f492c704d9e881d3e4#:~:text=,in%20how%20features%20affect%20outcomes).
- **InterpretML**: Has **EBM (Explainable Boosting Machine)** as an inherently interpretable model. If you need a high transparency model, consider EBM. Also has tools for post-hoc explanations.
- **SHAP**: Often used via shap.Explainer. For large models, be cautious of compute cost. But global SHAP summary can be done on sample data.
- **Azure ML Responsible AI components**: If using Azure ML Designer or automated tools, there are components for error analysis, fairness, etc., which can be part of pipeline or run after training to produce interactive insights.
- **Error Analysis**: Another aspect (like which features correlate with high error). The RAI Dashboard's Error Analysis module builds a decision tree to find cohorts with high error. This can highlight scenarios where model underperforms.
- **Counterfactuals**: RAI has Counterfactual Seekers (e.g., find how to change input slightly for a different output). It uses libraries to solve for nearest counterfactual. Useful for understanding decision boundaries.
- **Model Card generation**: Azure provides a Model Card template to fill (covering all RAI aspects and more). Some parts can be auto-filled (like metrics), but bias and explanation findings should be summarized here.
- **Regulatory compliance**: If in regulated industry, ensure these RAI assessments align with compliance (e.g., EU AI guidelines, or specific sectors might require proving fairness or transparency).
- **Continuous monitoring for RAI**: After deployment, plan to monitor model performance on real data for drift or bias shift. Possibly incorporate that in MLOps (which ties to earlier model monitoring discussion in 3.4.7).

## Section 4: Optimize language models for AI applications

### Practical Execution Add-ons (Lab-derived)

**Execution workflow (high-value practice):**

- Create Foundry hub/project and validate deployment readiness.
- Select and deploy catalog models based on scenario, latency, and cost fit.
- Build prompt flows with retrieval grounding and traceable evaluation.
- Run fine-tuning and content-safety checks before promotion.

**Code/command patterns:**

```python
# Grounded prompt assembly pattern
def build_grounded_prompt(query: str, retriever, top_k: int = 5) -> str:
  chunks = retriever.retrieve(query, top_k=top_k)
  context = "\n\n".join(c["text"] for c in chunks)
  return (
    "You are an assistant that must answer using only the provided context.\n"
    f"Context:\n{context}\n\n"
    f"Question: {query}\n"
    "If context is insufficient, say so explicitly."
  )
```

**Hands-on lab mapping:** `01-Explore-ai-studio`, `02-Explore-model-catalog`, `02a-AI-foundry-sdk`, `03-Use-prompt-flow-chat`, `04-Use-own-data`, `05-Finetune-model`, `06-Explore-content-filters`, `07-Evaluate-prompt-flow`.

**Success checks:**

- Prompt flow variants are traceable and comparable across evaluations.
- RAG responses stay grounded in indexed sources with measurable retrieval quality.
- Fine-tuning and safety controls are validated before production promotion.

### Subsection 4.1: Prepare for model optimization

#### Sub-subsection 4.1.1: Select and deploy a language model from the model catalog

**Key Knowledge, Concepts, and Tasks:**

- Understand the Azure AI model catalog as a repository of pre-trained language models (including Azure OpenAI models and partner/open-source models). This catalog provides many models (LLMs and smaller) that you can choose from for your use case.
- Identify suitable models for a given task by reviewing model cards (capabilities, size, modalities, benchmark scores, etc.) and filtering the catalog by criteria (provider, task type, deployment availability). For example, if you need a chat-based LLM for Q&A, you might look at OpenAI's ChatGPT variants or other instruct models. If you need text embedding model, look at embedding model category.
- Consider factors such as model size, training data, strengths (some models are better at code, some at reasoning, etc.), and any licenses or usage restrictions (some open models might have restrictions, Azure OpenAI models require application to use, etc.).
- Choose appropriate deployment options: e.g., a **standard** serverless endpoint vs. **managed compute** deployment (or "bring your own compute"). For Azure OpenAI or Foundry models, a **Global Standard** deployment provides a serverless, multi-region endpoint with high throughput by default[\[7\]](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-models/concepts/deployment-types?view=foundry-classic#:~:text=Global%20deployments%20are%20available%20in,load%20balance%20across%20multiple%20resources), while a managed compute deployment runs the model on dedicated resources in a specific region (which might be needed for certain custom models or if you want more control). Base the decision on latency, throughput, and cost requirements. Global deployments use Azure's global infrastructure to dynamically route requests to the best available region for low latency and high availability[\[8\]](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-models/concepts/deployment-types?view=foundry-classic#:~:text=Global%20deployments%20use%20the%20global,using%20our%20provisioned%20deployment%20types). Managed compute might be chosen if you need a model or region not supported in serverless, or if you want to attach custom hardware.
- Deploy the selected model to an endpoint in Azure (e.g., an **online endpoint** in Azure Machine Learning or via Azure OpenAI Service). If it's an Azure OpenAI model, you would create a deployment in your Azure OpenAI resource (with an assigned name and model SKU). If it's a model from Azure ML model catalog (like a Hugging Face transformer), you would use Azure ML to deploy it to a managed online endpoint (Azure ML handles containerizing the model).
- Allocate necessary compute resources or throughput quota for the deployment and configure scaling or capacity settings as needed. For Azure OpenAI **serverless** deployments, capacity is managed for you but you have throughput quotas and can request more if needed. For managed deployments (like an Azure ML endpoint on AKS or AML compute cluster), choose an appropriate instance type (CPU vs GPU) and instance count. E.g., large LLMs often require GPU (like A100) and lots of memory. Ensure you have quota for that VM size in the region.
- Verify that the deployed model endpoint is running and accessible (e.g., by checking deployment status and health after deployment). In Azure ML endpoints, wait for endpoint to reach status "Succeeded" and test a sample query. In Azure OpenAI, ensure deployment status is "Succeeded" and use the Test console or SDK to do a quick prompt to verify it returns expected output.

**Relevant Azure Features and Tools:**

- **Azure AI (Foundry) Model Catalog** - Web portal interface to browse and select foundation models (Azure Machine Learning Studio's model catalog or Azure AI portal). It includes models from OpenAI, Microsoft, and other providers, with filters for type and tasks.
- **Azure Machine Learning Studio - Endpoints** - UI to deploy selected models to managed online endpoints. Azure ML can deploy models from the registry or open source by creating an endpoint (gives a REST URL) and handling the container environment (like pulling a Docker image with the model).
- **Azure OpenAI Service** - Provides access to Microsoft-hosted OpenAI models (GPT-3, Codex, ChatGPT, etc. depending on what's available). Requires creating a deployment of a chosen model (like "text-davinci-003") in your OpenAI resource before use. This is separate from AML endpoints but often used in parallel.
- **Azure CLI / Azure ML Python SDK** - Command-line (az ml model deploy or az ml online-endpoint create etc.) or programmatic tools (Azure ML MLClient) to deploy models from the catalog or registry. For example, az ml online-endpoint create -f endpoint.yml and az ml online-deployment create -f deploy.yml to set up an endpoint and deploy a model to it. For Azure OpenAI, az openai deployment create to deploy a model version.
- **Managed Online Endpoints** - Azure ML managed inferencing infrastructure for custom model deployments (automates provisioning of VMs/containers for the model). This offers autoscaling, authentication, monitoring etc. When deploying a large model via AML, under the hood it uses Azure Container Instances or AKS with the specified compute.
- **Azure AI Foundry portal** (if using preview Foundry Models) - This might allow one-click deployment options (like "Deploy to endpoint" from catalog). For example, deploying a model with "Global Standard" SKU in Foundry from the portal.

#### Sub-subsection 4.1.2: Compare language models using benchmarks

**Key Knowledge, Concepts, and Tasks:**

- Use model **benchmark metrics** and leaderboards to evaluate and compare the performance of different language models. Benchmarks test models on standardized tasks (e.g., question answering, coding, reasoning puzzles, etc.) enabling objective comparison. For example, quality metrics like accuracy on QA, or code generation success rate, etc., and other axes like safety or speed.
- Interpret benchmark results provided in model cards or the model catalog. Model cards often report scores on well-known datasets (like SQuAD for QA, GLUE for NLU, HumanEval for code, etc.). Use these to inform model selection: e.g., if one model scores higher on math reasoning tasks and that's your use case, it might be preferable.
- Perform side-by-side evaluation of candidate models on sample tasks or data. Possibly using the model catalog's "Compare Models" functionality or through manual tests. Azure AI Foundry's portal has model leaderboards (preview) that show models ranked by quality, cost, throughput, etc.[\[9\]](https://learn.microsoft.com/en-us/azure/ai-foundry/concepts/model-benchmarks?view=foundry-classic#:~:text=,leaderboards%20that%20suite%20your%20scenario). From the model leaderboards section, you can compare available models via: **Quality, safety, cost, and performance leaderboards** (single metric focus to quickly identify top models for each metric), **Trade-off charts** (e.g., quality vs cost), and **Leaderboards by scenario** (specific use-case aggregated scores)[\[9\]](https://learn.microsoft.com/en-us/azure/ai-foundry/concepts/model-benchmarks?view=foundry-classic#:~:text=,leaderboards%20that%20suite%20your%20scenario). Use these tools to find the best model for your scenario effectively.
- Understand common evaluation criteria for language models: correctness of outputs (are answers right?), coherence (logical and fluent text), relevance (answer addresses the question), factual accuracy (especially for generative models, do they make up info?), safety (avoid toxic or biased output), and other domain-specific metrics (like BLEU for translation, ROUGE for summarization).
- Consider model size and cost trade-offs when comparing models. Larger models (with more parameters) often yield higher quality outputs but with higher latency and cost (usage of more compute per token). Smaller models might be cheaper/faster but less capable. If a smaller fine-tuned model can meet requirements, prefer it over a massive general model for efficiency.
- If needed, conduct custom benchmarking by running multiple models on the same input dataset and measuring key metrics (manual or programmatic evaluation). For example, feed some representative queries to GPT-4, GPT-3.5, and a local model, then have humans rate the answers or use automatic metrics if you have ground truth. This helps validate performance on your specific data, beyond general benchmarks.
- Pay attention to **categories in leaderboards**: Foundry leaderboards also present scenario-specific comparisons (like best models for summarization or coding). These can be useful: e.g., "categories in the leaderboard" show which models rank highest for a given scenario category, giving a quick way to pick the best candidate for that category[\[10\]](file://file-JJiYpSRyouEEyc8Ki74g7q#:~:text=f68c50cfc92ef89742f24a27ce242cab899a08f356046e810%2CYou%20require%20a%20new%20language,The%20leaderboard%20provides%20a)[\[9\]](https://learn.microsoft.com/en-us/azure/ai-foundry/concepts/model-benchmarks?view=foundry-classic#:~:text=,leaderboards%20that%20suite%20your%20scenario).

**Relevant Azure Features and Tools:**

- **Azure AI Foundry model comparison** - Built-in "Compare Models" feature and performance leaderboards in the model catalog for side-by-side evaluation. The Foundry portal (preview) displays model leaderboards along metrics: e.g., quality index, safety index, etc., where you can filter by scenario and see which model leads[\[9\]](https://learn.microsoft.com/en-us/azure/ai-foundry/concepts/model-benchmarks?view=foundry-classic#:~:text=,leaderboards%20that%20suite%20your%20scenario).
- **Model card Benchmark tab** - Part of the Azure ML model catalog UI showing standardized benchmark results for select models. For example, a model card for GPT-3 might show its performance on SuperGLUE or coding tasks.
- **Azure Machine Learning Notebooks** - For running custom evaluation scripts on multiple models using Azure ML compute or endpoints. E.g., write a script that calls each model's endpoint with a set of test prompts and collects outputs and metrics. You can orchestrate this in a pipeline or interactive notebook.
- **Hugging Face Evaluate integration** (via Azure ML) - Azure ML allows using Hugging Face datasets/metrics within its ecosystem. For open models, you can use HF's evaluate library to compute metrics (like BLEU, ROUGE, etc.) by feeding model outputs vs references. If the model is accessible (either via pipeline or transformers pipeline), this can be done in AML as part of an evaluation job.
- **Azure OpenAI Usage Metrics** - Monitor token usage and response times for different deployed models to compare efficiency in real scenarios. The Azure OpenAI Studio shows per-model usage. If one model is significantly slower or more expensive per call, that factors into comparison beyond just quality.

#### Sub-subsection 4.1.3: Test a deployed language model in the playground

**Key Knowledge, Concepts, and Tasks:**

- Validate a newly deployed model by sending test queries/prompts and observing the responses in an interactive environment (a "playground"). This helps ensure the model is functional and tuned appropriately (e.g., correct temperature or system prompts) before integrating into applications.
- Use an AI **playground** or testing console to manually input prompts and examine outputs for correctness, completeness, tone, and formatting. For Azure OpenAI deployments, Azure OpenAI Studio provides a Playground where you can select your deployment and try prompts in either text completion or chat modes. For Azure ML endpoints, you might not have a fancy UI by default, but you can simulate a playground by using a notebook or the Azure ML Studio endpoint test tab if available (it provides a simple JSON input/response tester for REST endpoints).
- Adjust generation parameters (e.g., **temperature** for randomness, **max tokens** for output length, **top_p** nucleus sampling, **frequency/presence penalties**) in the playground to see their effect on the model's output. This manual tinkering is useful to find a good default configuration (like making output more deterministic vs more creative).
- Ensure the model responds as expected for representative inputs, including typical cases and edge cases. If building a Q&A bot, test straightforward factual question, a tricky ambiguous question, an off-topic query, etc., to see how it handles them. If any immediate issues (like refusal to answer when it should, or giving obviously wrong answers, or policy non-compliance for sensitive queries) appear, note them for further optimization steps.
- Identify any immediate issues with the deployment while testing: latency (is it responding slow?), errors (any timeouts or exceptions?), content filtering triggers (for Azure OpenAI, if prompt triggers the content filter, you'll get a specific type of response or error). Check for those and ensure either the prompt approach is adjusted or you plan accordingly (like handle content filter events in code).
- If the model is a chat model, test multi-turn conversation in the playground to ensure it maintains context as expected. If it's completion model, test prompt formatting (like ensuring if you expect a JSON answer, the prompt instructs that and see if model follows format).
- Record or save successful prompt-output examples from the playground for reference in further development or optimization steps. These can serve as baseline when you start prompt engineering or evaluating improvements. Sometimes known as "golden prompts" to measure changes.

**Relevant Azure Features and Tools:**

- **Azure OpenAI Studio - Playground** - Web-based prompt testing interface for Azure OpenAI deployments (supports both text completion and chat completions). It allows choosing your model deployment, adjusting parameters via sliders, and includes examples. Great for quick experiments.
- **Azure AI Studio (Foundry) Playground** - Integrated testing UI in Azure Machine Learning for deployed foundation models (if using Azure ML's managed endpoints for models, the new UI might have a way to chat with model). In preview, Azure AI Studio might unify these experiences.
- **Azure ML Endpoint Test pane** - In Azure ML Studio, the "Test" tab of an online endpoint to submit sample requests and see responses (it presents a simple form where you input JSON request and it shows JSON response). For a language model, you'd format input as per your deployment's schema (maybe just a prompt string). It's not as friendly as the OpenAI playground but useful to test connectivity and basic functionality.
- **REST API testing tools** - Alternatively, use tools like cURL, Postman, or the Azure CLI (az rest) to call the endpoint's REST URL with a test payload. This is closer to what your application will do, so it's an important step too. This also tests authentication (ensure your token or key is set up properly), and output parsing.
- **Azure Monitor logs** (for deployed service) - Check logs or Application Insights (if configured) while testing in the playground to monitor model response times or errors. E.g., Azure OpenAI logs requests; for Azure ML endpoint, you can enable App Insights and see request/response metadata or any logging your code does. This helps verify that behind the scenes things are smooth (like no internal errors, the right number of tokens consumed, etc.).

#### Sub-subsection 4.1.4: Select an optimization approach

**Key Knowledge, Concepts, and Tasks:**

- Understand the **optimization options** for improving a language model's performance for a task: primarily **prompt engineering**, **retrieval augmented generation (RAG)**, and **fine-tuning**. These are complementary approaches to adapt and enhance model output without or with minimal changes to model weights.
- Identify scenario requirements (data availability, knowledge domain, performance needs, cost constraints) to decide among approaches:
  - When to use **prompt engineering**: If you cannot or prefer not to alter the model (no additional training), and the base model has sufficient knowledge, you can craft better prompts or few-shot examples to get desired outputs. It's quick to iterate and no extra cost except runtime tokens. Good if you just need to steer style or clarify instructions.
  - When to use **RAG**: If you need the model to incorporate external knowledge (especially proprietary or updated info not in model's training data) without changing model weights. RAG fetches relevant data (from a vector store or search index) and provides it in context to the model. Great for question answering over a knowledge base, ensures factual accuracy if sources are reliable, and avoids needing model to memorize data. Also helpful for reducing model hallucination by grounding it.
  - When to use **fine-tuning**: If you have a significant amount of domain-specific training examples or need the model to produce specialized outputs or vocabulary consistently. Fine-tuning customizes the model parameters to better fit your task. It can improve performance and efficiency (model learns patterns, so prompts can be shorter), but requires training pipeline and might risk overfitting or model drift. It's appropriate if prompt engineering isn't enough or if you want a smaller model to perform a narrow task well (targeted fine-tune). Some models (like ChatGPT) might not even need fine-tuning because they're so capable with prompting, but fine-tuning could help with consistent style or formatting.
- Consider trade-offs of each approach:
  - Prompt engineering has low cost and no deployment changes but might hit limits of the base model's knowledge or consistency, and complex logic in prompts can be hard to maintain. Also prompt tokens add to each request cost.
  - RAG requires building and maintaining a document index, but keeps data external and can leverage smaller models effectively (because they don't need to hold all knowledge). However, the retrieval step adds complexity and potential points of failure (needs robust search). It also requires up-to-date data management (keeping index fresh).
  - Fine-tuning can achieve better accuracy and efficiency for specific tasks, but involves training overhead, potential model drift (losing some original capabilities if not careful), and ongoing hosting costs (a fine-tuned model might need its own deployment and possibly can't be globally served like OpenAI's base models). It also usually requires more data and time.
- Evaluate if combinations of approaches are beneficial: e.g., prompt engineering in conjunction with RAG (you still need to prompt the model properly with retrieved info), or fine-tuning plus RAG for highly specialized systems (fine-tune model to better use retrieved data format). Another example: fine-tune a model to follow instructions better and then still use prompt techniques.
- Ensure compliance and feasibility: e.g., check if fine-tuning is allowed for the chosen model (Azure OpenAI might allow fine-tuning on some models like Davinci, but not on ChatGPT models as of writing), or if data confidentiality favors RAG (where data isn't submitted to model training, just retrieved at runtime, which could be more secure/controllable). Also consider maintenance: fine-tuning requires re-doing if base model has new version, whereas RAG means you can update data without retraining.

**Relevant Azure Features and Tools:**

- **Azure OpenAI Service** - Using out-of-the-box models with prompt engineering (no additional training required, just API usage and prompt design). Also provides fine-tuning API for certain models (e.g., Ada, Babbage, Curie, Davinci fine-tuning). Fine-tuning in Azure OpenAI is a managed process (you upload data, it tunes, produces a new model identifier you can deploy).
- **Azure Cognitive Search** - Core component for RAG implementations, providing indexing and vector search over external data to ground model outputs. Azure Cognitive Search can do keyword or semantic search, and with the **Vector Store (Preview)** or integration with OpenAI embeddings for vector similarity. It's often combined with Azure OpenAI in solutions (like using the Vector Search + OpenAI approach).
- **Azure Machine Learning Prompt Flow** - Orchestration tool to implement complex prompt strategies or RAG pipelines without modifying model weights (facilitates prompt engineering and retrieval chaining). Azure ML Prompt Flow allows designing multi-step flows where you can have a retrieval step, a prompt step, conditional logic, etc., and evaluate them systematically. Great for managing prompt variants and flows in a more software-like way.
- **Azure Machine Learning Fine-tuning pipelines** - Tools to perform custom model fine-tuning on Azure (either via Azure OpenAI fine-tuning or using Azure ML training jobs for open-source models). If using open-source (like Hugging Face Transformers), Azure ML can run distributed training on GPU clusters to fine-tune an LLM or smaller model. If using Azure OpenAI, Azure ML can manage the data prep and API calls to fine-tune.
- **Cost and usage analytics** (Azure Cost Management, Azure OpenAI usage charts) - Helps in deciding approach by comparing costs of heavy prompting vs. maintaining indexes vs. training jobs. For example, if each prompt requires thousands of tokens of context vs storing those documents externally and retrieving only the relevant bits, one might be cheaper. Cost Management can show how usage (and cost) would scale.

### Subsection 4.2: Optimize through prompt engineering and prompt flow

#### Sub-subsection 4.2.1: Test prompts with manual evaluation

**Key Knowledge, Concepts, and Tasks:**

- Iteratively **craft and refine prompts** by manually observing model outputs and judging their quality. Start with a baseline prompt (e.g., an instruction or question) and see how the model responds; note shortcomings (maybe it's too verbose, or misses certain details). Then adjust the wording, add constraints or context, and test again.
- Use a systematic approach to prompt testing: vary wording, context provided, and instructions to see how the model's responses change. For example, try different phrasings like "Explain in simple terms..." vs "Give a detailed technical explanation...", or try adding role-playing context "You are an expert in X..." vs not adding it, etc. This helps gauge sensitivity and find effective patterns.
- Manually evaluate each prompt's output against desired criteria (accuracy of content, completeness, coherence, following instructions, correct format, tone, etc.). This is subjective but crucial-e.g., did the model answer all parts of the question? Did it stay within scope? If formatting is required (like JSON output), did it produce valid JSON?
- Document the outcomes of different prompts - noting which formulations lead to better results or avoid certain errors. Keep a table or list: Prompt version A -> good at aspect1, bad at aspect2; Prompt B -> vice versa. This helps track progress and maybe combine the best of both.
- Identify failure cases or unwanted behaviors through testing and adjust the prompt strategy to address them (e.g., adding constraints or examples to handle them). If the model tends to give an irrelevant preamble, maybe instruct "Do not provide any information not asked." If it sometimes refuses legitimately allowed queries (perhaps mis-triggering safety), maybe adjust phrasing to be clearer.
- Recognize the limitations of manual evaluation (subjectivity, small sample sizes) and ensure a diverse set of test queries is used to cover different aspects of the task. E.g., if building a chatbot, test factual Qs, opinion Qs, inappropriate Qs (to see if it responds safely), etc. You won't test everything but cover main axes.

**Relevant Azure Features and Tools:**

- **Azure OpenAI Studio Playground (Chat/Completion)** - Interactive tool to quickly try out prompt variations and view the model's responses in real time. It's beneficial for doing this manual iteration, as you can tweak prompt text and parameters easily between runs.
- **Azure AI Foundry prompt testing** - Azure ML Studio interface allowing one-off prompt executions (e.g., run a prompt flow node individually to see result). If using Prompt Flow in Azure ML, you can test run a single prompt step or chain on sample input to see output.
- **Jupyter Notebooks with Azure ML** - Use Python SDK or REST calls in a notebook to test prompts programmatically, while manually reviewing outputs inline. This is good if you want to try a batch of prompts in one go. You might create a small script to print model outputs for a list of test prompts for side-by-side comparison.
- **Version control for prompts (manual)** - Maintain a log or spreadsheet of prompt variants tested, along with notes on their performance (to track which prompt is current best). This can be as simple as a Word/OneNote doc or a Google Sheet where each row is a prompt iteration and columns for "changes made" and "observations."
- **Team review (process)** - Optionally involve domain experts to manually rate or review outputs for important prompts (ensuring evaluation is thorough for critical tasks). For example, if making a medical advice bot, have a doctor look at outputs. This isn't a tool but a best practice to incorporate multiple human perspectives in evaluation.

#### Sub-subsection 4.2.2: Define and track prompt variants

**Key Knowledge, Concepts, and Tasks:**

- Create multiple **prompt variants** for the same task to experiment with different phrasings, context order, or instructions. For example, one variant might explicitly number output steps, another might provide an example in the prompt; one might use formal tone, another casual. The idea is to see which approach yields best results.
- Assign identifiers or names to each prompt variant to track them easily (especially when running experiments or sharing with team members). E.g., "Prompt_v1_structured", "Prompt_v2_casual", etc. So you can refer to them unambiguously.
- Keep a structured record of prompt variants, the changes made in each, and the rationale. For example: Variant B: added an example to prompt, or changed order of instructions, because variant A missed some context. Document "Variant B: adds a step-by-step example because previous output lacked detail in steps 3 and 4."
- Track the performance of each variant on a set of evaluation queries or criteria. Perhaps do small "scorecards" - e.g., on 10 test questions, variant A answered 7 fully and 3 partially, variant B answered 9 fully (so B is better). If you have qualitative measures (like style correctness), note those too.
- Use consistent test conditions when comparing variants (same model, parameters, and inputs) to ensure fairness. If you change two things at once (e.g., variant B uses a higher temperature _and_ different wording), you won't know which change made difference - so ideally isolate changes or, if combined, be aware you're testing that combo.
- Continuously update and prune variants based on results - focus on the most promising versions and iterate further on those. It's like A/B testing: drop the worst performers gradually and refine the best until improvements plateau or requirement is met.

**Relevant Azure Features and Tools:**

- **Azure Machine Learning Prompt Flow** - Can be used to manage experiments with multiple prompts (e.g., create parallel flows or branches for each prompt variant). Prompt Flow lets you define different prompt nodes and run them on the same inputs to compare outputs conveniently. It's especially helpful for scaling this process or including in pipelines.
- **Prompt Flow evaluation flows** - Special flows that can automate comparing outputs from different prompt versions against reference answers or evaluation metrics. For instance, you can set up a flow that runs multiple prompt variants and then uses an automatic metric or a simple Python eval function to score them, effectively giving a quantitative comparison.
- **MLflow tracking (Azure ML integration)** - Utilize MLflow or Azure ML Experiments to log each prompt variant as an "experiment run" with parameters (like prompt text version id) and outcomes (maybe manually scored quality). While MLflow is usually for numeric metrics, you can log a custom metric or just use it to organize runs.
- **Azure DevOps or Git for prompt files** - Store prompt templates or configurations in a repository to version control changes over time. This is useful if prompts become complex or if multiple team members are editing. It ensures you can revert to a known good prompt if a new change made things worse.
- **Documentation/Excel for prompt tests** - Simple tools like tables to record each variant and its qualitative/quantitative results. If you don't have a fancy tracking system, even a spreadsheet can work to tally scores for each variant, or note observations. The key is making sure knowledge is not lost.

#### Sub-subsection 4.2.3: Create prompt templates

**Key Knowledge, Concepts, and Tasks:**

- Develop **prompt templates** that include placeholders for dynamic content. This ensures consistency in how you structure prompts while allowing injection of user-specific or context-specific data. For example, a template might be: "You are a helpful assistant. Using the following context: {retrieved_docs}, answer the question: {user_question}". Here {retrieved_docs} and {user_question} are slots to be filled.
- Templates help maintain a standard prompt format across an application. Instead of building full prompt strings in code ad-hoc (which can lead to inconsistencies or errors), having a template (maybe stored as a file or constant) clarifies structure.
- Consider using a templating system or format (like f-strings in Python, or Jinja2 templates, etc.) to manage these placeholders. Azure's Prompt Flow might have its own templating support, or you simply keep Python code to replace placeholders.
- Ensure that templates incorporate any necessary system instructions or few-shot examples around the dynamic parts properly. E.g., a template might always start with a system role message if using Chat format.
- If you have multiple types of interactions, you might have multiple templates. E.g., one template for Q&A, another for summarization tasks. Each should be optimized for its need.
- Document what each template expects as inputs (so the part of code that calls it provides the right data). E.g., if the template expects a variable user_name to personalize the greeting, ensure calling code always supplies it (or if not, template should handle missing gracefully).
- Version control templates. As you refine prompts, update templates. It helps you can compare older vs new templates if needed.

**Relevant Azure Features and Tools:**

- **Azure ML Prompt Flow** - It inherently deals with prompt templates (you define prompts with variables and Prompt Flow handles injecting values when running flows). It likely uses a JSON or similar format to define these templates with placeholders.
- **Prompt Flow variables** - In the Prompt Flow SDK or UI, you can define input variables to a prompt step, and it will substitute them. This is how you would implement templates in that environment, rather than manual string concat.
- **Jinja2 or other template engines** - If doing it in code, a library like Jinja2 can be nice to manage prompt text with placeholders and even conditional logic. For example, maybe include an example in prompt only if example text is provided, etc.
- **OpenAI Function calling format or Chat markup** - If using advanced prompting (like the OpenAI's function calling or system/assistant roles), templates might include those structural parts. E.g., always produce answer in JSON so template might wrap answer content in code block or JSON braces.
- **File storage for templates** - Storing templates in files (like .txt or .tmpl) separate from code might be beneficial. Then non-developers could tweak them if needed, or you can load at runtime allowing changes without redeploying code. Tools like GitHub or DevOps become the way to update them.
- **Testing templates** - After creating a template, test it with sample data to ensure placeholders are replaced correctly and the resulting prompt reads well (no missing spaces or weird formatting).
- **Reusability** - A good template might be reused across projects if similar pattern (for example, a generic template for instructing model to answer from given context). Consider abstracting such useful templates.

#### Sub-subsection 4.2.4: Define chaining logic with the prompt flow SDK

**Key Knowledge, Concepts, and Tasks:**

- When solving complex tasks, break them into a **chain of prompt steps** rather than one giant prompt. For example, a chain might first use a prompt to analyze a query, then another to retrieve info (via a tool use), then another to formulate final answer. This approach can improve results by structuring the problem for the model.
- Use the **Prompt Flow SDK** or pipeline to define such multi-step interactions programmatically. The SDK likely allows you to specify a sequence where output of one step becomes input to the next. For instance, Step1: classify the user's request type; Step2 (conditional on type): if math, call a calculator tool, if knowledge, perform RAG; Step3: generate answer using results from step2.
- The prompt flow can include calls to external APIs or functions (like search engines, calculators, databases) in between LLM steps. Designing these "tools" and how the LLM is instructed to use them is part of chaining logic. Eg., one step prompt might output a JSON command like {"action": "search", "query": "something"}, then your code sees that and actually performs search, then next prompt gets search results.
- In Prompt Flow, you can define custom **Tool nodes** which the LLM can call, and define how those outputs route back. (Ref: the prompt flow concept of tool from question bank, where they configured node as a tool with defined inputs/outputs[\[11\]](file://file-JJiYpSRyouEEyc8Ki74g7q#:~:text=language%20model%20%28LLM%29,tool%20node%20is%20used%20to)[\[12\]](file://file-JJiYpSRyouEEyc8Ki74g7q#:~:text=,LLM%20interactions%20rather%20than%20algorithmic)).
- Make sure to handle the data passing carefully: like if step1 produces some text, ensure step2 prompt includes it properly. If multiple branches, ensure merging logic if needed.
- The SDK may allow conditional flows or loops. Understand how to represent those if necessary (or if not directly, maybe have the model itself decide, which is less controlled).
- Use chaining to enforce intermediate reasoning: e.g., some flows make the model produce a reasoning trace separate from final answer (like "Let's think step by step" then answer). The chain might isolate that so the final answer is clean but you captured reasoning.
- Evaluate chain performance as a whole - each step might introduce error or noise, so test end-to-end. Sometimes a chain can amplify errors if not well-designed (like if step1 misclassifies, the wrong branch executed). Adjust chain logic or add guardrails (like fallback branch if outcome uncertain).

**Relevant Azure Features and Tools:**

- **Prompt flow SDK** - It allows constructing flows in code or configuration (maybe YAML or JSON). For example, define nodes: promptNode1, toolNodeSearch, promptNode2, and connections. The SDK probably has classes like PromptStep, FunctionStep, etc., or a DSL to assemble them.
- **LangChain** (though not Microsoft's, it's a popular Python library for chaining). Azure's prompt flow concept is similar; if not using Azure's, LangChain is alternative to define sequences of LLM calls and tool invocations.
- **Azure ML Pipeline vs Prompt Flow** - The prompt flow is at a conceptual level above a normal ML pipeline since it deals with LLM's reasoning steps. Azure ML might implement prompt flow steps as pipeline components behind the scenes or as a runtime orchestrator. Knowing that, one could also orchestrate via plain code (though losing some UI/monitoring ease).
- **Tool Integration** - Tools like Azure Cognitive Search or calculators would be implemented as either separate code steps or via the function calling feature of OpenAI (which now allows the model to output a JSON which you then route to a function). The prompt flow SDK might have convenience for this pattern.
- **Chaining reliability** - Use features like the prompt flow's debugging or logging to see each step's output. Azure's upcoming prompt flow dashboard could let you monitor multi-step conversation flows.
- **Parameter passing in flow** - Ensure you define what global context or memory passes through chain (like user question will likely be needed in final step as well, etc.). The SDK likely handles linking outputs to future step inputs via some variable mapping.

#### Sub-subsection 4.2.5: Use tracing to evaluate your flow

**Key Knowledge, Concepts, and Tasks:**

- Enable **tracing** in your prompt flow to record the intermediate states, inputs, outputs, and decisions at each step of the chain. This trace is essentially a log of how a particular input was processed through the flow. It's invaluable for debugging complex multi-step flows, as you can pinpoint where something went wrong or could be improved.
- Tracing might involve capturing model outputs at each step, the chosen branch in conditional logic, tool outputs, and time taken at each node. Azure's prompt flow likely provides a mechanism to produce a trace either as a structured log or visual representation.
- Use this trace to evaluate if the flow is behaving as expected: e.g., Did the model call the right tool when it was supposed to? Did it follow the format? Was the intermediate reasoning correct?
- Look for inefficiencies or errors via traces: maybe the model loops or calls a tool twice unnecessarily, or maybe a piece of info got lost between steps. Tracing helps identify these so you can refine instructions or chain structure.
- For evaluation, run a set of test queries through the flow with tracing on. Then analyze traces to see success/failure modes. For example, on a certain query, the trace might show the model tried a search query that was too broad (leading to irrelevant results). With that knowledge, you might adjust how it formulates search queries.
- Also consider using traces to accumulate metrics like average number of steps taken, or distribution of which branch used - these give insight into flow usage patterns (like if one branch never triggers, maybe criteria too strict or unnecessary branch).
- In a team context or iterative dev, use traces as evidence when proposing changes (like "As you see in trace, the agent often misunderstand instruction at step3, so we'll add a clarifying prompt before that step").

**Relevant Azure Features and Tools:**

- **Azure ML Prompt Flow trace view** - If the tool has a UI, it likely shows a graph with nodes and highlights path taken and outputs on each connection for a given run. This is similar to how some orchestrators show execution flow.
- **Logging via SDK** - The prompt flow SDK might allow hooking into a logger or returning detailed results programmatically. Possibly a FlowRunner that returns an object containing all step outputs.
- **App Insights / Logging** - If deploying such a flow, consider logging traces of real user queries too (with appropriate privacy considerations). This helps evaluate real usage. Might integrate with App Insights or custom logging for each component's input/output for production monitoring.
- **Comparison of flows** - If you modify flow logic, run same inputs and compare traces side-by-side to verify improvements (like maybe previously step X was called 3 times, now only 1 time after fix, etc.).
- **Unit test flows** - Using traces, you could write tests expecting certain intermediate output given an input. Not straightforward since LLM outputs can vary, but for example, if a flow should call a tool with specific format, you could assert that format on trace. Or if using function calling, you can ensure the function was indeed called.
- **Performance debugging** - Tracing also helps see if a particular step is slow. If you see in trace that one node consistently takes much longer (maybe it's making an external API call), you might try to optimize that (e.g., caching results from a search for repeated queries or parallelizing if possible).
- **User context** - If flows incorporate user memory (like previous conversation in chat), the trace should show how that memory was applied. Check it to ensure relevant context is included and irrelevant context isn't polluting responses.

### Subsection 4.3: Optimize through Retrieval Augmented Generation (RAG)

#### Sub-subsection 4.3.1: Prepare data for RAG, including cleaning, chunking, and embedding

**Key Knowledge, Concepts, and Tasks:**

- Gather and preprocess the domain data that will be used to ground the language model (documents, knowledge base articles, PDFs, etc.). Identify what text sources contain information the model might need to answer questions or provide context that the base model might not have.
- **Clean the data**: remove irrelevant sections, boilerplate, or sensitive content; normalize text (fix encoding issues, remove superfluous whitespace, strip HTML tags or markdown if necessary) to improve quality. The aim is to have clean, plain text that represents knowledge. For example, remove navigational menus from a webpage text dump or script injection from logs.
- **Chunk the data** into manageable pieces for embedding:
  - Determine optimal chunk size (by characters or tokens) that balances context completeness with prompt token limits. If chunks are too large, they may not fit well with query in prompt; too small and may lose context or require retrieving many pieces. Often ~500 tokens (~400 words) is a common chunk size, but depends on content and model context window.
  - Use overlapping windows or paragraph/sentence boundaries as needed to preserve context and improve retrieval results. Overlap (like 20% overlap) helps ensure info that spans boundary isn't lost. Or chunk by semantic boundaries (like ensure not to cut a sentence in half).
  - Assign unique identifiers or metadata to each chunk (e.g., document ID, section headings, source reference) to trace answers back to sources. This is crucial for attribution or debugging which document a retrieval came from.
- Generate **embeddings** for each chunk using a chosen embedding model:
  - Use a consistent embedding model across all data (to ensure vectors are comparable). For instance, if using Azure OpenAI embedding like "text-embedding-ada-002", use the same for all.
  - Batch process the text chunks to obtain vector representations (each vector capturing the semantic content of the chunk). Use available APIs (Azure OpenAI has embedding endpoint which accepts up to e.g. 16 texts per request for ada-002). Batching speeds up processing.
  - Store relevant metadata alongside the vector (e.g., original text snippet, source reference, chunk index, etc.) for use at retrieval time (to provide context or return full text).
- Ensure the embedding process covers all data and handle updates:
  - If new or updated documents arrive, repeat the cleaning, chunking, and embedding for those entries and update the store. Plan a pipeline for incremental update if needed (like re-embed only the changed doc, not everything).
  - Verify that embeddings are of expected dimension and normalized if required by the retrieval algorithm (some vector DBs expect normalized vectors for cosine similarity, others store as is and use inner product). If using an index requiring normalization, apply that.
- Prepare any necessary supporting data structures (e.g., a mapping from chunk IDs to full document or to page number) that will be used when presenting the retrieved context to the LLM. This allows the system to not only give LLM the snippet but also know where it came from for user reference.

**Relevant Azure Features and Tools:**

- **Azure Cognitive Search Indexers and Skillset** - Can be used to automate data ingestion: built-in skills to extract text from files (PDFs, Office docs) and custom skills to perform cleaning or text splitting. One approach: use Cognitive Search with "Semantic Search" or vector search. ACS can break documents by pages or set rules. The skillset can include steps like OCR for scanned PDFs or language detection if needed.
- **Azure Cognitive Search "Splitter" skill** - (If available) a skill for splitting documents into chunks by paragraphs, sentences, or regex delimiters during indexing. This automates chunking within ACS pipeline. If not, you'd write a custom skill or pre-split content before pushing to index.
- **Azure OpenAI Embeddings API** - Service to generate embeddings using models like _text-embedding-ada-002_ or Azure AI Studio's embedding models (returns high-dimensional vector for each input text). Use Azure OpenAI for consistency with Azure environment. Monitor usage as it consumes tokens (embedding cost).
- **Azure AI Foundry embedding models** - Pre-trained embedding models (from Azure OpenAI or others) accessible via Azure ML model catalog for computing vector representations. Possibly use them offline via batch inference (Azure ML endpoint or local inference if downloaded model).
- **Python libraries (NLTK, TextSplit, etc.)** - Used in Azure ML notebooks or functions to custom-clean and chunk text data prior to embedding if not using automated pipeline. For example, NLTK or spaCy for sentence tokenization, or a library like textwrap or tiktoken for splitting by token count.
- **Azure AI Document Intelligence** (formerly Form Recognizer) - Useful for extracting raw text from complex documents (OCR for scanned images, form/table parsing), which can then feed into the RAG preparation process. E.g., use Document Intelligence to get text + structure from PDFs, then embed that text.

#### Sub-subsection 4.3.2: Configure a vector store

**Key Knowledge, Concepts, and Tasks:**

- Choose an appropriate **vector storage solution** for holding embeddings and enabling similarity search (consider scale of data and performance requirements). Options include specialized vector databases (like Pinecone, Weaviate, etc.), or adding vector capabilities to existing DBs (like Postgres with pgvector, or using Azure Cognitive Search vector feature, or Azure Cosmos DB's preview vector index). The right choice depends on data volume, query latency needs, integration ease with Azure.
- Set up the vector store with the correct schema or structure:
  - Define how each vector and its metadata will be stored (e.g., as records in a database, with fields for the vector and associated text or IDs). If using a vector DB, usually you create a collection with vector field and some metadata fields (like chunk_id, source_id).
  - Ensure the store can handle the vector dimensionality and supports the similarity metric needed (cosine similarity, Euclidean, etc.). For example, if using 1536-dim Ada embeddings, ensure the index is configured for 1536-dim. Also some DBs let you choose metric type at index creation.
- Populate the vector store with all embedding vectors generated from the data:
  - Insert vectors in bulk if possible, and verify the number of stored vectors matches the number of chunks. It's better to use batch load APIs if available (Cognitive Search has indexing pipeline; others have bulk import).
  - Index the vectors for efficient similarity search (e.g., create approximate nearest neighbor indices if supported to speed up queries). Many vector DBs support HNSW or IVF indexes; enabling those can dramatically improve query time at slight cost to recall.
- Configure any indexing parameters relevant to performance:
  - For large datasets, use indexing techniques or clustering to optimize search (e.g., IVF (Inverted File Index) parameters like number of centroids, or HNSW parameters like M (edges per node) and ef (search vs build). These might be configurable via the DB or through vector library like FAISS if self-managed).
  - Tune recall vs. speed settings if available (some DB queries allow adjusting search accuracy by searching more candidate vectors). E.g., in HNSW, a higher ef_search yields higher recall but slower.
- Implement vector similarity query functionality:
  - Ensure you can query the store with a new embedding (from a user's question) and retrieve top-K similar vectors (the relevant chunks). Test this pipeline end-to-end: given a sample question, embed it, query the store, verify results make sense (they should be on-topic, relevant).
  - Test the retrieval with sample queries to confirm it returns relevant results from the stored data. If it doesn't, consider adjusting chunking or cleaning or using different embedding model.
- Plan for maintenance of the vector store:
  - If data changes, update or remove corresponding vectors to keep the store in sync (i.e., implement an update pipeline for new documents: embed and upsert; for deleted docs: remove vectors).
  - Monitor size and memory usage; if using in-memory store ensure persistence or rebuilding strategy on service restarts. If using a managed service like ACS or Cosmos, they handle persistence. But if you run your own e.g., in-memory FAISS index in an API, you need to reload on reboot from saved state.

**Relevant Azure Features and Tools:**

- **Azure Cosmos DB (NoSQL) with Vector Index** - Azure Cosmos DB now offers integrated vector search capabilities (preview) allowing indexing vectors and querying by similarity. This is a native Azure solution where you can store items with a vector field and then do similarity queries with TOP k of items by vector similarity.
- **Azure Cache for Redis (Vector Similarity)** - Redis Enterprise with vector data type and similarity search module for real-time vector retrieval in memory. Suitable for smaller or latency-critical use cases. But requires Redis Enterprise (or open source module with limited support).
- **FAISS (Facebook AI Similarity Search)** - Common library used within Azure ML or custom services to build and query vector indices for large datasets. If you wanted to, you could maintain your own FAISS index (maybe as part of a custom web service). Azure ML pipelines could help build it offline.
- **Hnswlib / Annoy** - Other vector indexing libraries that can be used in a Python environment to configure approximate nearest neighbor search. These can be simpler to set up for smaller data sets (just load in memory and query).
- **Third-party Vector DB services** - Solutions like Pinecone, Weaviate, or Qdrant (can be used alongside Azure via API) if a managed specialized vector database is preferred. They are not Azure native but can run on Azure or accessible via internet. Evaluate cost, complexity vs using Azure's offerings.
- **LangChain or SDK integration** - Developer libraries (LangChain has integration classes for various vector stores and retrieval routines) that abstract vector store operations and can interface with Azure Cognitive Search or custom vector stores for RAG implementations. This can speed up development of the retrieval component.

#### Sub-subsection 4.3.3: Configure an Azure AI Search-based index store

**Key Knowledge, Concepts, and Tasks:**

- Set up an **Azure Cognitive Search index** to use as the document store for RAG (with optional vector search enabled). Cognitive Search can serve both as a text search engine and a vector database if configured with semantic/vector capabilities.
- Define the index schema including fields for content, metadata (titles, ids, source, etc.), and if using vector search, a field for the vector. For example, fields: id (key), content (retrievable text), embedding (Edm.SingleCollection for vector), source_url, etc. Mark which fields are searchable/filterable, etc.
- Decide whether to use pure vector search or hybrid (vector + keyword). ACS supports combining vector similarity with a BM25 fallback or filters. Often, a hybrid approach can yield better precision (ensuring relevant docs that also contain certain terms).
- Ingest documents: Use ACS data ingestion pipelines or push data via SDK/REST. If using ACS skillset, you might feed raw docs (PDFs, etc.) and let cognitive skills do OCR, etc., then push to index in chunks. Or if you have pre-chunked data and embeddings (maybe computed outside), you can push those directly to the index.
- **Vector search configuration**:
  - If using semantic ranking (like Azure's built-in semantic search), consider enabling that for initial retrieval, then re-rank or use in addition to vector results.
  - If using vector fields, ACS currently (in preview) requires using the special vector query syntax. Ensure the service is of appropriate tier (some lower tiers might not support vector).
- Implement queries: e.g., given a user query, compute its embedding (using same model as index), then call ACS using vector query against the embedding field to get top K. Also possibly add a filter (like within certain category) if needed.
- Manage ACS scaling: Choose the appropriate tier and replicas/partitions for your data size and query load. Vector search is more CPU intensive than regular search, so might need more compute if heavy usage.
- _Index refresh_: If using incremental indexing (like data might come from an Azure Blob container and indexer runs periodically), ensure schedule is frequent enough for your needs. If immediate updates needed, might call index upload programmatically.
- Benefits of ACS: integrated security filtering (if you need per-user content filtering, can attach ACLs), the ability to do also keyword search fallback, and a simple integration with other Azure services (like Azure OpenAI or Bot Framework).

**Relevant Azure Features and Tools:**

- **Azure Cognitive Search portal** - UI to create index, skillset, data source and to monitor indexing. Use it to set up prototypes. There's also a sample knowledge base integration called "Azure Cognitive Search + OpenAI demo" (aka ChatGPT + enterprise data) that shows RAG pipeline with ACS.
- **Search REST API / SDK** - Use the search REST endpoints to query vector fields. For example, the REST body might look like:  

- {  
    "vector": {  
    "value": \[0.1, 0.2, ...\],  
    "fields": "embedding",  
    "k": 5  
    },  
    "filter": "category eq 'Finance'"  
    }
- when you POST to indexes/{indexName}/docs/search?api-version=2021-...-preview. The .NET/Python SDKs likely have similar methods.
- **Cognitive Search Skillset** - If needed, use built-in OCR (for image PDFs), text extraction, or custom skills (Azure Function) to preprocess docs. Could even embed via a skill (call OpenAI embedding in an Azure Function skill), but that may be slow at indexing time. Many pipeline patterns: either pre-embed and attach vector, or embed at query time.
- **Azure OpenAI integration** - There's a feature where cognitive search can incorporate results directly in an OpenAI prompt using an azure search index knowledge connector. But if doing manually: once you get docs from search, feed them into the prompt for OpenAI.
- **Tuning** - If results from ACS vector search are not good, consider: more data cleaning, using a different embedding model that suits domain, or using hybrid search (like require some keyword overlap).
- **Diagnostics** - ACS index statistics can be checked, and the portal has search explorer to test queries by vector (though no UI for vector queries yet maybe; likely you have to use REST or SDK in a scratch notebook).

#### Sub-subsection 4.3.4: Evaluate your RAG solution

**Key Knowledge, Concepts, and Tasks:**

- Test the end-to-end RAG pipeline: given a query, the system retrieves documents and the LLM produces an answer. Evaluate the answers for correctness and completeness, and whether they correctly use the retrieved evidence. Check that the model doesn't hallucinate beyond provided content, and that if it does, consider adjustments (like provide more relevant content or refine prompt to "only answer from given text").
- Validate the hybrid approach: Are relevant documents being retrieved? If not, evaluate retrieval part separately. Possibly the query isn't generating a good embedding (maybe domain mismatch, try different embedding model or add synonyms to query by hybrid). Or chunking might cause context to be split in a way retrieval fetches pieces that are incomplete. Adjust retrieval pipeline as needed (maybe retrieve more chunks and let model read them all, or refine search query with some keywords).
- Check the latency: RAG adds overhead (search + embedding + context injection). Ensure it's within acceptable range for your scenario. If too slow, where is bottleneck? (embedding call? search query? model with longer input?) Perhaps reduce number of retrieved docs or length of each (at cost of maybe some quality). Or scale out search service.
- Evaluate how the system handles queries that have no answer in the data: Does it appropriately say "I don't know" or something? Ideally yes; if not, incorporate that logic (maybe if retrieved docs have low similarity score or none, have model respond with fallback).
- Evaluate the citations or references: If your solution is meant to provide source citations (common in RAG QA systems), ensure they are accurate (point to the doc that truly supports the statement). If model is to output them, check prompt: often instruct model: "Answer... If you reference the info, cite the source by title." See if it does correctly. If not consistent, you might enforce via structured output.
- Possibly do user testing: have some domain experts or target users try queries and give feedback. They might identify missing data or confusing responses that automated tests wouldn't.
- Use metrics if possible: If you have a set of question-answer pairs (ground truth), you can automatically measure answer correctness (though model's answer might be free-text and not exactly match ground truth phrasing). Could use semantic similarity between answer and reference answer to score. Or manually grade a sample.
- Monitor and handle feedback: Put in place a method to collect user feedback on answer quality once live (like a thumbs up/down). Incorporate that into iterative improvements (maybe adjusting which sources included or fine-tuning model on good behavior if needed).

**Relevant Azure Features and Tools:**

- **Retrieval Augmented Generation (RAG) in Azure** - Not a single product, but there are reference architectures and samples (like the Azure OpenAI ChatGPT + ACS sample, which has some evaluation guidelines).
- **Azure ML for evaluation** - You could use Azure ML to systematically evaluate, by creating a pipeline that runs a bunch of queries through the RAG system (if the system is accessible via endpoint) and compares outputs with expected answers (if available). Possibly using some text similarity or even using GPT-4 as an evaluator (like using prompting "given question, reference answer, and model answer, grade it").
- **Application Insights** - If you instrument the app, you can track queries, which resources were used in answers, etc. Use this to see distribution of queries and maybe tune index accordingly (like if some category of questions often fails, maybe missing content for that category).
- **Logging in ACS** - ACS logs can tell you if search queries frequently returned zero results or low scoring results (meaning might need synonyms or indexing more fields).
- **Azure OpenAI content filters** - Did any query or resulting prompt hit content filters unexpectedly? (Check logs/telemetry). If yes and it's legitimate content, might need to apply for that to be allowed or use your own filtering approach.
- **Scaling evaluation** - For broad domain data, continuous evaluation is key (data changes, model changes). Consider scheduling periodic re-indexing and evaluation runs to ensure everything remains in sync and performance doesn't degrade.
- **Documentation** - Document the limitations found and how you addressed them. E.g., if model still sometimes answers from prior knowledge not given in docs, note that risk. Usually, chain-of-thought techniques or strict prompting can reduce that, but not 100%.

### Subsection 4.4: Optimize through fine-tuning

#### Sub-subsection 4.4.1: Prepare data for fine-tuning

**Key Knowledge, Concepts, and Tasks:**

- Collect and format a dataset for fine-tuning that captures the task or style you want the model to learn. This could be labeled examples (prompt and desired completion) for a supervised fine-tune, or just examples of target style if doing unsupervised domain adaptation. For instruction tuning, you'd have prompt + expected response pairs.
- **Clean and preprocess the data**: ensure input text is cleaned (no unwanted tokens, consistent casing if needed, remove any personally identifiable info if not allowed to be in training due to compliance). Check that outputs don't contain things you don't want model to learn (like a specific company's internal code words if model shouldn't expose them). Essentially, fine-tuning will teach the model patterns from this data, so the data quality and appropriateness are crucial.
- Format data in the structure required by the fine-tuning process. For Azure OpenAI fine-tuning (for example on GPT-3 base models), they expect a JSONL with lines like {"prompt": "...", "completion": "..."} or similar format. For open-source models via Hugging Face, typically prepare a training file or use HF datasets. Ensure that the completion text includes any special tokens if needed (like end-of-sequence or stop tokens if needed).
- If doing classification or some structured output fine-tune, decide how to represent that in prompt/completion or use appropriate training scripts. E.g., treat classification as prompt: "Review: ... Sentiment?" completion: " Positive".
- Split data into training and validation sets. Fine-tuning can overfit, so having a held-out validation set to monitor performance is needed. Possibly also a test set if doing thorough evaluation.
- If the dataset is small (< few hundred examples), fine-tuning might not be effective - consider augmentation or few-shot prompting instead. If moderate (a few thousand), fine-tune might help but carefully. Very large? Fine-tune might need more epochs or a different approach (maybe LoRA).
- Check licensing and usage of data: if using user data or web-scraped data for fine-tuning, ensure it's allowed (OpenAI has policies on data you fine-tune on, e.g., no sensitive personal data etc., and you effectively give OpenAI a copy of it to tune model).
- Document what knowledge or style the fine-tuning data contains, as future analysis of model behavior might need to trace it to training data.
- Optionally, do a small experiment on a subset to see if fine-tuning is trending positively (like fine-tune on 10% data and see val set improvement or not, before full run).

**Relevant Azure Features and Tools:**

- **Azure OpenAI fine-tuning data prep** - There's documentation that fine-tuning expects no sequences longer than e.g., 2048 tokens for GPT-3, and each prompt/completion pair counts together (with some formatting tokens in between possibly). They also have a tool (openai tools fine_tunes.prepare_data) to help validate and clean fine-tuning data (e.g., remove prompts that appear in completions, ensure proper whitespace, etc.). Use it to avoid common mistakes.
- **Azure ML data labeling** - If you needed to create supervised fine-tune data (like classify these 1000 sentences for sentiment), you could use Azure ML's labeling tool to get them labeled. But often fine-tune data might come from existing sources (like logs of correct responses from support agents, etc.).
- **Hugging Face Datasets** - If fine-tuning open models in Azure ML, you can use HF datasets library to load common datasets or your JSON/CSV. It handles tokenization potentially and splitting.
- **Azure Storage** - Put your training data file in a blob or local and ensure the fine-tune process (if using Azure OpenAI, likely you upload via API or provide SAS to it). For open source on AML, you'll mount or copy into compute.
- **Data example**: For Azure OpenAI, an example line might be: {"prompt": "&lt;|startoftext|&gt;The answer to life:", "completion": " 42&lt;|endoftext|&gt;"} including special tokens. But the prepare_data tool can add those for you.
- **Responsible AI**: Even though fine-tune, you still should ensure the fine-tuned model is safe. The base model has some safety features, fine-tune might alter them if not careful (e.g., if your completions include some biased language, model might learn that). So check data for bias etc.

#### Sub-subsection 4.4.2: Select an appropriate base model

**Key Knowledge, Concepts, and Tasks:**

- Choose which pre-trained model to fine-tune as the starting point. Consider the model's size, capabilities, and alignment with your task:
  - If your task requires a lot of knowledge or context, a larger model might perform better fine-tuned. But larger means more costly to train and deploy.
  - If latency or cost is a concern, try a smaller model that still can learn your task well. Maybe a medium-sized model (like Curie 6B vs GPT-3 175B scale).
  - Check if the model supports fine-tuning: e.g., OpenAI allows fine-tune on some models (Ada, Babbage, Curie, Davinci of the GPT-3 series) but not on others like GPT-4 or ChatGPT instruct models currently. For open source, some models might have gating (like some Llama variants might require license compliance).
- Consider a model that's already somewhat aligned to your domain or style if available. For example, if doing code generation, maybe start with a code model (like Codex) rather than plain Davinci. If doing chat-style, maybe an instruct model or chat model if fine-tunable.
- Evaluate base model performance on your task with prompting first - sometimes you might realize it already does decently with few-shot prompting. Fine-tuning should give a significant boost or it might not be worth it.
- Check model license/terms: open source ones might have restrictions for commercial use (e.g., some require attribution or only non-commercial). OpenAI ones require usage within Azure OpenAI's terms.
- Look into parameter count vs data size: It's said you generally want a certain volume of fine-tune data relative to model complexity to effectively fine-tune. If you have small data, maybe fine-tune a smaller model to avoid overfit or waste.
- If multiple languages: ensure base model is multilingual if needed. Fine-tuning won't magically teach it a new language if base doesn't have it.
- Possibly use smaller model to prototype because cheaper/faster training, then if needed fine-tune bigger.

**Relevant Azure Features and Tools:**

- **Azure OpenAI Model Catalog** - Shows which models can be fine-tuned (like you'll see "fine-tunable" tag next to certain engines). Right now (as of 2023), Ada, Babbage, Curie, Davinci are fine-tunable. Also, they introduced fine-tuning for GPT-3.5-turbo on OpenAI side (not sure if Azure integrated yet). Keep an eye on Azure updates for more base models open to fine-tune.
- **Azure ML Model Zoo** - Has many open source models. If you have an open source model like Bloom or GPT-J, you can bring it to AML and fine-tune with Hugging Face scripts. The "base" selection is basically which checkpoint you load. Azure ML examples cover fine-tuning e.g., Bert for classification, GPT2, etc.
- **Parameter-efficient fine-tuning** - If the base model is huge and you have limited compute, consider LoRA or Adapters. Azure ML can run LoRA training via custom scripts. E.g., using Hugging Face Transformers with peft (parameter efficient fine-tuning). That way, you fine-tune small number of additional parameters (making it cheaper and not needing to host entire new model weights, just deltas).
- **Model versions** - If base model gets updated (like new version of Davinci), consider if retuning on new base yields improvements. It might. But also potentially once fine-tuned, base updates might not be needed if your domain is stable.
- **Compute selection** - Larger base model needs more VRAM to fine-tune. So, select appropriate compute in Azure ML (like multiple A100 80GB for a 65B model, etc.). Plan costs.

#### Sub-subsection 4.4.3: Run a fine-tuning job

**Key Knowledge, Concepts, and Tasks:**

- Execute the fine-tuning process on the prepared dataset and base model. For Azure OpenAI, this means calling the fine-tuning REST API or using Azure CLI/Studio to submit a fine-tune job (which runs on OpenAI's side with the data you provide). For custom models in Azure ML, it means launching a training script on Azure ML compute (like a distributed PyTorch job if needed).
- Monitor the fine-tuning job progress:
  - Azure OpenAI fine-tune: the API will allow checking status (Uploaded -> Running -> Succeeded) and will provide partial logs via events (like how many steps, what loss if they output it). Monitor for any warnings (like if learning rate too high causing divergence, maybe the logs show loss exploding or the job might fail).
  - Azure ML custom: you can log metrics (loss per epoch, etc.) to Azure ML run and watch them in real-time. Use these to decide if early stopping needed or any issues.
- Adjust hyperparameters if needed: e.g., learning rate, batch size, number of epochs. Often recommended to start with a low learning rate for fine-tuning to not overwrite the base model knowledge too quickly. If you see loss not decreasing, maybe increase LR or bigger model capacity. If overfitting (train loss << val loss), maybe fewer epochs or regularization.
- Use the validation set to pick when to stop (if val loss starts rising, stop early). Azure OpenAI might do early stopping automatically if no improvement for some steps (OpenAI's fine-tune sometimes uses a default 4-class cross-entropy and stops at convergence). With custom, implement early stopping callback if appropriate.
- After training, the fine-tuned model is typically saved as either a new model file (for custom) or a model name (for OpenAI you'll get a new model endpoint ID in your resource). Ensure you save it and perhaps register in registry if custom (persist and version it).
- Possibly run evaluation tasks on the fine-tuned model to quantify improvement vs base. E.g., test on some prompts and measure accuracy, or get domain experts to review output differences.
- Fine-tuning can sometimes degrade performance on tasks outside the fine-tuned domain (the model "forgets"). If your use case only needs that domain, fine. If you need broad ability + specialization, maybe use prompt to switch mode or fine-tune carefully (like instruct models or multi-task fine-tune).

**Relevant Azure Features and Tools:**

- **Azure OpenAI Fine-tuning API** - As of now, fine-tuning on Azure can be done via REST/CLI. Eg., az openai fine-tune create -m curie --training-file &lt;file-id&gt; etc., then track job with az openai fine-tune show. When done, you'll get a model id like "curie:ft-your-org:some-hash". You then deploy it to use it.
- **Azure ML** - If doing open-source, use Azure ML to orchestrate training. Possibly use distributed training if model is big (DeepSpeed, FSDP could be needed). Azure ML examples, like fine-tuning GPT2 or BERT classification, provide templates. Use AML Data for dataset, AML Compute clusters with GPUs.
- **DeepSpeed on AML** - For very large models, integrating DeepSpeed (which Azure co-developed) can help memory and speed. AML has some envs that come with DeepSpeed or you pip install in environment.
- **Logging** - In AML, ensure to log mlflow.log_metric("train_loss", loss) or such each epoch. It helps a ton to see the curve. For OpenAI, you'll rely on their partial info (they provide e.g., training loss periodically and final training/validation loss).
- **Output model** - For custom, you'll get model weights (like a HuggingFace model dir). Register it with ml_client.models.create_or_update(). For OpenAI, the model is accessible through their API, not as downloadable weights (they manage it).
- **Cost** - Fine-tuning OpenAI models costs tokens. For example, Davinci fine-tune might be pricey. AML custom cost is compute hours. Use spot instances on AML if possible to save costs (with checkpointing in case of eviction).

#### Sub-subsection 4.4.4: Evaluate your fine-tuned model

**Key Knowledge, Concepts, and Tasks:**

- After fine-tuning, thoroughly evaluate the resulting model to ensure it meets objectives and hasn't introduced issues. Use both quantitative metrics and qualitative assessment.
- For classification or tasks with ground truth, measure metrics like accuracy, F1, etc., on a test set that was not seen in training or validation. Compare to base model performance or initial targets to confirm improvement.
- For generative tasks, you might need to do human evaluation or use proxies (like BLEU for translation, ROUGE for summarization, etc.). Possibly use GPT-4 as an evaluator with prompting if needed to score outputs (as some do to approximate human eval).
- Check for overfitting signs: Does the model just parrot training examples? e.g., if you had specific phrases in training, does it reuse them even when context is different? If so, might have memorized. Use prompts outside fine-tune domain to see if it still performs reasonably on general tasks (if that matters).
- Evaluate model behavior on corner cases and safe usage: Fine-tuning could have altered its compliance with certain instructions (some say fine-tuning on custom data can reduce model's adherence to safety/instructions). Test that it still refuses disallowed requests appropriately (for OpenAI, some base moderation might still apply, but fine-tune might respond differently to certain triggers).
- If fine-tuned for style or tone, check consistency of that style across varied inputs. If some break the style, might need more fine-tune data or adjust prompting at inference still.
- Possibly run a side-by-side user study: Show users outputs of base model vs fine-tuned (blind which is which) and have them pick which is better for the task. If fine-tune is good, majority should prefer it.
- If fine-tuning only added minor benefit, consider whether cost/complexity is justified or if prompt engineering could have sufficed. Conversely, if major improvement, ensure to propagate usage of new model in production (like update endpoints).
- Once satisfied, deploy the fine-tuned model (if not already for evaluation) to production environment. For OpenAI, means create a deployment for fine-tuned model. For AML custom, means create an endpoint with that model.
- Monitor the fine-tuned model in production for any drift or performance changes on new data. Fine-tuned models might need retraining if underlying data patterns change (like new slang in customer queries not present in training data).

**Relevant Azure Features and Tools:**

- **Azure OpenAI fine-tuning results.csv** - File attached to each fine-tune job containing per-step metrics (training/validation loss, token accuracy) which can be downloaded and reviewed. Use it to confirm training convergence and final losses.
- **Azure AI Studio - Fine-tune job details** - Visual charts in the portal plotting loss and accuracy over time for training vs validation data, helping to spot overfitting or anomalies. If available in Azure OpenAI portal or Azure ML, use that to quickly gauge if more training was needed or if it overtrained.
- **Playground testing of fine-tuned model** - After deployment, use the Azure OpenAI Studio Playground or curl/SDK calls to test the new model on various prompts and compare against expected results (like do the queries you had issues with on base model now work better?).
- **Prompt Flow for evaluation** - Construct an evaluation pipeline in prompt flow to automatically test the fine-tuned model on a set of queries and measure results (perhaps comparing to baseline). You can have one branch call base model, another call fine-tuned, and then a step to compare answers or check if fine-tuned contains specific improvements (like mentions certain keywords more often as desired, etc.).
- **A/B testing frameworks** - If deploying alongside the base model, route some queries to each and compare user satisfaction or success metrics. This can be done via application logic or experimentation frameworks in Azure (though Azure doesn't have a built-in A/B for endpoints, you can implement in app or use something like Application Insights events and analysis).
- **Azure Monitor / App Insights** - In production, track metrics for the fine-tuned model's usage, such as error rates or user feedback ratings, to ensure it performs well and consistently over time[\[13\]](file://file_00000000e4c871f492c704d9e881d3e4#:~:text=,or%20experimentation%20frameworks%20in%20Azure). If any new issues pop up (like maybe fine-tuned model is more verbose and hitting length limits more, etc.), adjust accordingly (maybe slight prompt adjustments or fine-tune more).
