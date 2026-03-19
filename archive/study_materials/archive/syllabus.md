# Section 1: Design and Prepare a Machine Learning Solution
=========================================================

## Subsection 1.1: Design a machine learning solution
--------------------------------------------------

### Sub-subsection 1.1.1: Identify the structure and format for datasets

**Key Knowledge, Concepts, and Tasks:**

*   Distinguish between **structured data** (adheres to a fixed schema, e.g. relational tables with defined columns/types), **semi-structured data** (no rigid table structure but uses tags/metadata, e.g. JSON or XML documents), and **unstructured data** (no predefined model or schema, e.g. free text files, images, audio).
    
*   Be familiar with common **data file formats** for machine learning datasets: **CSV/TSV** (delimited text tables), **JSON** (semi-structured text), **Parquet** (columnar binary format), etc., and know when each is appropriate (e.g. Parquet for large tabular data).
    
*   Ensure that for **supervised ML**, the data is organized in a **tabular form** with each row as a sample, columns as features, and a designated target label column. Plan to include all relevant features and clearly identify the label or outcome column.
    
*   Plan how to **split datasets** into training, validation, and testing sets (for example, using a hold-out test set or cross-validation) to enable model evaluation and avoid overfitting. Determine the splitting strategy early in the solution design.
    
*   Understand the need for **data preprocessing and transformation** to prepare the dataset for modeling. Identify tasks such as cleaning missing values, normalizing or scaling features, encoding categorical variables, and feature engineering required to get the data into the right structure and format for training.
    

**Relevant Azure Features and Tools:**

*   **Azure Machine Learning datastores and data assets:** Use datastores to connect to structured data sources (like CSV/Parquet files in Blob storage) and register data assets (tabular or file datasets) in the workspace. Azure ML **MLTable** definitions allow specifying how to parse and structure raw data into tabular form for training.
    
*   **Azure Data Factory / Azure Synapse Pipelines:** Azure services to perform ETL/ELT processes – useful for transforming or aggregating data into the desired format before machine learning. These can be used to convert unstructured/semi-structured data into structured datasets for ML.
    
*   **Azure Machine Learning Studio – Data labeling & transformations:** The Azure ML Studio interface provides tools for basic data profiling and dataset preview. For image or text data, Azure ML’s data labeling tool can help attach labels to unstructured data, preparing it for model training.
    
*   **Azure Open Datasets and Data Catalogs:** Azure provides sample structured datasets (in formats like CSV/Parquet) and a data catalog; these can serve as readily formatted data sources for experimentation and ensure the data is in a known structure.
    
*   **Python libraries in Azure ML notebooks:** Tools like **pandas** for CSV/JSON parsing, **pyarrow** for Parquet, and **azureml-data** SDK for reading from Azure storage. These help in reading, exploring, and manipulating dataset format within Azure ML compute environments.
    

* * *

### Sub-subsection 1.1.2: Determine the compute specifications for machine learning workloads

**Key Knowledge, Concepts, and Tasks:**

*   Identify the **compute requirements** of the ML workload: consider the size of data, model complexity, and training workload to determine needed CPU cores, memory, GPU acceleration, and disk throughput. For example, deep learning or computer vision training may require GPU-enabled machines, whereas simpler jobs might use CPU VMs.
    
*   Know the types of **Azure Machine Learning managed compute**: a **Compute Instance** (single VM for development) vs. a **Compute Cluster** (scalable multi-node cluster for jobs). Compute clusters support auto-scaling (scaling out for big training jobs and scaling in when idle). Compute instances are single-node and meant for interactive use (not auto-scaling).
    
*   Be aware of **Azure VM SKU families** and sizes suited for ML: e.g. general-purpose vs. memory-optimized vs. compute-optimized VMs, and GPU VM series (like NC, ND series for GPU). Choose VM sizes that match the workload (e.g. GPU VMs for deep learning, high-memory VMs for large data). Understand that some specialized VM sizes (GPUs, HC/HB HPC series) may require quota increases or special availability in certain regions.
    
*   Decide between using **dedicated VMs vs. low-priority (spot) VMs** on compute clusters for cost optimization. Low-priority nodes can significantly reduce costs for non-urgent or resilient training jobs (with the risk of eviction). Configure auto-scale settings such as minimum nodes = 0 to shut down cluster when idle, or use **Azure ML serverless compute** to let Azure manage the scaling to zero automatically when jobs complete.
    
*   Plan for **network and storage considerations** for the compute: ensure the compute resources can efficiently access training data (preferably in the same Azure region to minimize latency). If using secured data sources, configure the compute within a **virtual network** or with appropriate access so it can reach storage (e.g. enabling a compute cluster in a VNet with no public IP for secure data access). Account for any necessary NVMe or premium SSD requirements if the workload needs high disk I/O (for example, large data reads/writes during training).
    
*   Consider any needed **distributed training capabilities**: if the solution requires multi-node distributed training (using frameworks like MPI, Horovod, or PyTorch DDP), ensure the chosen compute target supports inter-node communication (in Azure ML, an AmlCompute cluster can be used for multi-node jobs). Select VM sizes with fast interconnect (e.g. InfiniBand) for HPC workloads as needed.
    

**Relevant Azure Features and Tools:**

*   **Azure Machine Learning Compute Clusters:** Managed clusters in AML that can be configured via Azure ML Studio, CLI (`az ml compute create --type AmlCompute`), or SDK. Key settings include VM size (SKU), min/max nodes, idle seconds before scale-down, and whether to use low-priority nodes. These clusters handle job scheduling and autoscaling for training jobs.
    
*   **Azure Machine Learning Compute Instances:** Managed single-VM machines for development (notebook) purposes. Created via AML Studio or CLI, with selectable CPU/GPU VM sizes. They are typically used for running interactive experiments or lightweight jobs and come preconfigured with common ML environments.
    
*   **Azure VM SKUs and Quota Management:** Use Azure’s VM documentation or `az ml compute list-sizes` to find available VM sizes for AML in a region. Use Azure’s quota management (via the Portal or CLI) to request more cores or specific GPU family quota if the project demands large or many VMs.
    
*   **Virtual Network integration for compute:** Azure ML allows compute clusters/instances to be created inside a virtual network (using no-public-IP mode). In the AML Studio “Compute” creation UI or in CLI YAML, you can specify a subnet for the compute. Azure also offers a **Managed VNet** feature for the workspace to automatically isolate all computes. Tools: Azure Portal or templates to ensure the compute and needed resources (storage, etc.) are in the same VNet for secure access.
    
*   **Azure Batch or Attached Compute**: If using custom compute infrastructure, Azure ML can attach external compute targets. For example, attach an **Azure Databricks cluster**, an **HDInsight cluster**, or a **remote VM** as a compute target. This is configured via CLI/SDK (`az ml compute attach`) and allows leveraging those for training jobs when appropriate.
    
*   **Azure GPU Workstations and ND/NV series**: For development that needs GPUs (like model debugging with small data), consider using an **Azure Data Science VM** or AML Compute Instance with GPU (N-series) SKU. These provide pre-configured environments with deep learning frameworks and can be managed through AML as well.
    
*   **Azure Monitor for compute utilization**: To optimize specifications, use Azure Monitor or AML metrics to observe compute utilization during runs. This can inform if the chosen VM size is under or over-provisioned (e.g., GPU utilization metrics, memory usage), enabling adjustments to the compute specification.
    

* * *

### Sub-subsection 1.1.3: Select the development approach to train a model

**Key Knowledge, Concepts, and Tasks:**

*   Choose between a **code-first development approach** versus a **low-code/no-code approach** for model training based on project requirements and team expertise. For instance, decide if you will write custom training scripts (using Python notebooks or the SDK) or leverage Azure ML’s no-code solutions like Automated ML or the visual Designer.
    
*   Understand **Automated Machine Learning (AutoML)** as an option: it automatically iterates over algorithms and hyperparameters to find the best model, requiring no code. AutoML is suitable when you want quick baseline models or have limited coding expertise. Be able to identify scenarios (e.g. tabular classification/regression, time-series forecasting) where AutoML can be applied, and know its limitations (e.g. primarily supervised learning, limited customization of modeling).
    
*   Understand the **Azure ML Designer** (visual interface) as a low-code solution: it allows building ML pipelines by dragging/dropping modules (data prep, training, etc.) on a canvas. This approach is useful for prototyping or when a graphical representation of the ML process is desired. Recognize that Designer has pre-built components but might be less flexible for very complex or custom training logic.
    
*   Plan for a **custom code development** approach when needed: using **Azure ML Notebooks** or local IDE with the Azure ML SDK to write Python code for data prep, model training, and evaluation. This approach gives full flexibility (you can use any ML library, custom algorithms, etc.). For example, using Jupyter notebooks on an AML Compute Instance provides a managed environment to run interactive experiments with all the power of cloud compute.
    
*   Consider using the **Azure ML Python SDK or CLI for job submissions**: In a production scenario or for reproducibility, you might develop training code in a Python script and then use `az ml job submit` (CLI) or the SDK’s MLClient to submit that training job to run on a remote compute cluster. This script-driven approach (often packaged as pipeline components or standalone jobs) is suited for advanced workflows and MLOps integration.
    
*   Align the development approach with collaboration and version control practices. For example, if multiple data scientists are collaborating, using a code-first approach with a Git repository (and possibly a DevOps pipeline) might be preferable. Alternatively, for quick experiments or citizen data scientists, AutoML or Designer could be more appropriate.
    
*   Evaluate if leveraging **prebuilt models or transfer learning** fits the scenario: In Azure, this could mean using Azure Cognitive Services or pre-trained models (like those in the Azure ML model registry or Hugging Face models) rather than training from scratch. Selecting this approach can drastically shorten development time for well-known tasks, though it may require custom fine-tuning code (which falls under code-first development).
    

**Relevant Azure Features and Tools:**

*   **Azure ML Studio – Automated ML UI:** A guided tool in Azure ML Studio that lets you configure an AutoML experiment (select dataset, target column, task type, compute resources) entirely through the web interface. It automatically trains multiple models and provides a leaderboard of results. Also accessible via the Python SDK (`azure.ai.ml.automm` APIs for AutoML).
    
*   **Azure ML Studio – Designer:** The drag-and-drop **Machine Learning Designer** in Azure ML Studio, containing modules for data input, data transformation, model training (with algorithms like linear regression, decision trees, etc.), model evaluation, and deployment. You connect these modules into a pipeline graph. It requires minimal coding (you can optionally insert custom Python/R script modules if needed).
    
*   **Jupyter Notebooks in Azure ML:** The Azure ML Studio comes with an integrated Jupyter Notebook environment tied to Compute Instances. This allows writing and running code in Python (or R) notebooks with direct access to the workspace’s datastores and compute. Data scientists can develop and iterate in these notebooks, then possibly convert them to scripts for automation.
    
*   **Azure ML CLI v2 and Python SDK:** These tools support a code-centric workflow. For example, the CLI (`az ml`) can run YAML job definitions or execute Python scripts as jobs on remote compute. The Python SDK (`azure.ai.ml`) allows programmatically creating experiments, environments, and submitting jobs or pipelines. Both are crucial for implementing CI/CD or MLOps pipelines (e.g., integrating with Azure DevOps or GitHub Actions to retrain models automatically).
    
*   **Visual Studio Code with Azure ML extension:** Provides an interface to work on Azure ML projects locally or connect to remote compute. VS Code can be used to author training scripts, then use the Azure ML extension to submit runs or create pipelines. It also has built-in Git integration, which is useful for version-controlling code.
    
*   **Azure Databricks or Synapse Spark (if chosen):** In some solutions, the development approach might involve big data platforms. Azure ML can integrate with Azure Databricks (via attached compute) or Synapse Spark pools for data exploration and model development on large-scale data using PySpark or Spark MLlib. This is an alternate approach when dealing with massive datasets that require distributed data processing alongside model training.
    

* * *

## Subsection 1.2: Create and manage resources in an Azure Machine Learning workspace
----------------------------------------------------------------------------------

### Sub-subsection 1.2.1: Create and manage a workspace

**Key Knowledge, Concepts, and Tasks:**

*   Understand that an **Azure Machine Learning workspace** is the fundamental container for all Azure ML resources (experiments, runs, models, datasets, etc.). It is a **logical resource in Azure that organizes and tracks all machine learning artifacts and processes**. Creating a workspace establishes a centralized place to manage ML assets and their history (including logged metrics, code snapshots, and outputs from training runs).
    
*   Know the **workspace dependencies**: when you create an AML workspace, Azure will either create or require associated resources, such as a **Storage Account** (for data and artifact storage), a **Key Vault** (to store secrets like datastore credentials), an **Application Insights** instance (for logging, optional in newer workspaces), and an **Azure Container Registry** (for docker images, often optional/created on first model deployment). Each workspace has a default storage account and related **default datastores** (e.g., `workspaceblobstore` for blob storage, and `workspacefilestore` for file storage) that are automatically available.
    
*   Be able to **create a new workspace** using different methods: via the Azure Portal (using the UI to specify workspace name, resource group, region, etc.), via the Azure CLI (`az ml workspace create --name ...`), or via Python SDK (for example, using `Workspace.create()` in the older SDK or deploying a Resource Manager template/Bicep). Recognize what inputs are needed: subscription, resource group, workspace name, region, and associated resource identifiers if reusing existing storage or key vault.
    
*   Manage **access and security** for the workspace: understand Azure RBAC roles for Azure ML (e.g., **Workspace Owner, Contributor, Reader**, and specific roles like **AzureML Data Scientist** or **AzureML Engineer**). Assign roles to users or service principals to control who can access or modify the workspace and its resources. Also, know that workspaces can be secured via **virtual networks and private endpoints** – for instance, enabling a private link on the workspace and its storage to restrict access.
    
*   Manage **workspace configuration** and lifecycle: tasks include updating workspace settings (like attaching an Azure Container Registry or changing the default datastore), monitoring workspace quota usage (e.g., how many cores are in use relative to limits), and deleting or moving workspaces if needed. Ensure you know how to retrieve workspace details (through AML Studio or CLI `az ml workspace show`) and how to **get a workspace handle in code** (e.g., using `MLClient` or a config JSON file) to programmatically interact with it.
    
*   Plan for **multiple workspaces** usage if applicable: e.g., using separate workspaces for dev/test/prod environments or for different teams. Understand how you might export or import assets between workspaces (using registries or by re-registering models) and that workspaces are isolated from each other by design (each has its own set of resources).
    

**Relevant Azure Features and Tools:**

*   **Azure Portal**: Can be used to create and configure Azure ML workspaces (through the “Machine Learning” resource creation blade). In Portal you set the workspace’s resource group, region, and which storage/key vault to use or create. Also used for viewing access control (IAM) to manage roles on the workspace.
    
*   **Azure Machine Learning Studio**: The web interface for an AML workspace. While the Studio is primarily for working _inside_ a workspace (managing experiments, models, etc.), it also provides some workspace-level management features, such as viewing the workspace properties, connected Azure resources, and user permissions. It’s the primary UI for interacting with workspace content once the workspace is created.
    
*   **Azure CLI (ML extension)**: The CLI tool (`az ml workspace ...`) allows scriptable workspace management. For example, `az ml workspace create` to create, `az ml workspace update` to attach additional resources like a container registry or enable encryption, and `az ml workspace delete` to remove a workspace. Use `az ml workspace list` or `show` to enumerate or get details of existing workspaces.
    
*   **Python SDK (v2)**: Using the Azure ML Python SDK, you can programmatically manage workspaces. For instance, `MLClient.from_config()` can connect to a workspace given a config file (containing subscription, resource group, workspace name). In SDK v1 (`azureml-core`), the `Workspace.get()` or `Workspace.create()` methods were used. This is useful for automation and integration in Python-based tooling.
    
*   **Infrastructure as Code tools**: Azure ML workspace is an Azure resource, so it can be managed with ARM templates, **Bicep**, or **Terraform**. For example, there are ARM template schemas for deploying a workspace and associated storage/keyvault. This is relevant for enterprises that want to version-control workspace setup or include it in environment provisioning.
    
*   **Azure Resource Manager and Monitoring**: The workspace resource can be monitored via Azure Monitor (for example, tracking Azure ML metrics or logs, which might go to Log Analytics if configured). Additionally, the **Azure ML SDK/CLI** allows enabling diagnostic settings on the workspace to send metrics and logs to Log Analytics or storage for audit purposes.
    

* * *

### Sub-subsection 1.2.2: Create and manage datastores

**Key Knowledge, Concepts, and Tasks:**

*   Understand that an **Azure ML datastore** is a configuration that **links the workspace to an Azure storage location**. It does not actually store data itself, but holds connection info (like a reference and credentials) to connect to a storage service (e.g. Azure Blob Storage, Azure Data Lake, etc.). By using datastores, you can give experiments and pipelines a convenient alias to access data without hard-coding storage connection strings.
    
*   Know the **supported datastore types** and how to choose among them. Azure Machine Learning datastores can reference: **Azure Blob Storage containers**, **Azure Data Lake Storage Gen1 or Gen2** filesystems, **Azure File Shares**, and other Azure storage endpoints. Each datastore is of a specific type (e.g. `azure_blob`, `azure_data_lake_gen2`, etc.) depending on the backend. Ensure you select the correct type for your data source (for example, use Azure Data Lake Gen2 type for ADLS Gen2 so you can leverage hierarchical namespace if needed).
    
*   Handle **authentication for datastores** securely. Azure ML datastores support two main auth approaches: **credential-based** (you provide secrets like account keys, SAS tokens, or service principal credentials which AML stores securely in Key Vault) and **identity-based** (using the workspace’s managed identity or your Azure AD identity to access data). Be able to set up a datastore with service principal creds or with the workspace’s managed identity having appropriate access to the storage.
    
*   Tasks for **creating a datastore**: Provide necessary parameters like the datastore name, storage account name/URL, container or file system name, and credentials (if not using identity). This can be done via AML Studio UI (Datastores section, “New Datastore”), via CLI (`az ml datastore create --type ...` with a YAML file specifying details), or via SDK (e.g. `AzureBlobDatastore` object in `azure.ai.ml.entities`).
    
*   **Manage datastores**: Know how to retrieve and update datastores. For example, list datastores in the workspace (to find what connections already exist), change the **default datastore** (the one used implicitly for dataset uploads – by default `workspaceblobstore`), or update credentials if they rotate. Also, know how to delete a datastore if no longer needed.
    
*   Use datastores effectively in experiments: e.g., registering a datastore and then creating a dataset (data asset) that points to a path on that datastore (using URLs like `azureml://datastores/<name>/paths/...`). Understand that using datastores abstracts away direct SAS tokens or keys in code – the workspace will inject credentials at runtime so your training scripts can simply read the data path. This improves security by **not hard-coding secrets** (the secrets are kept in Key Vault behind the scenes).
    
*   Recognize that datastores are not strictly required if you have direct access to data (you can use direct URIs in code), but they provide convenience and central management of data connections. In a secure environment, using datastores with managed identity is a best practice to avoid embedding credentials.
    

**Relevant Azure Features and Tools:**

*   **Azure ML Studio – Datastores UI:** The Studio interface has a section for Datastores where you can view all datastores in the workspace, see their types (Blob, ADLS Gen2, etc.), test the connection, and create new ones. When creating via UI, you choose the storage type and input required fields (with options for Azure AD auth vs. key/SAS).
    
*   **Azure CLI (ML extension) – Datastore commands:** The CLI allows managing datastores via YAML specifications. For example, you can write a YAML with datastore details (name, type, container, account name, credentials) and run `az ml datastore create --file datastore.yaml`. There are also `az ml datastore show/list` to inspect them. This is useful for scripting setup of datastores or automating changes (like rotating keys).
    
*   **Python SDK:** In code, datastores can be managed using the `azure.ai.ml` SDK or the older `azureml.core`. In SDK v2, one would create e.g. an `AzureBlobDatastore` or use `MLClient.datastores` to get/set datastores. In SDK v1, `Datastore.register_blob_container()` or similar methods were used. This is often used in Python scripts when you need to ensure a datastore exists or to programmatically mount data (though mounting is typically done via datasets).
    
*   **Azure Storage Explorer / Azure Portal for Storage:** While not part of AML directly, knowing Azure’s storage tooling is helpful. For instance, after registering a datastore, you might use Azure Storage Explorer or the Azure Portal to verify the data location and set the appropriate permissions (e.g. assign the workspace’s managed identity the Storage Blob Data Reader role on a container for identity-based access).
    
*   **Key Vault (for credential-based secrets):** Azure ML uses the workspace’s Key Vault to store secrets for datastores (like storage account keys, SAS tokens, or service principal secrets). While you don’t manage this directly in AML, awareness is useful – e.g. if a secret is updated externally, you might need to re-register or update the datastore. Tools: Azure Portal’s Key Vault UI to see saved secrets (they’ll have names like datastore credential keys).
    
*   **Default datastore setting:** In AML Studio or via code, you can specify which datastore is the default (used for dataset uploads and outputs). For example, using `az ml workspace update --default-datastore-name <datastore>` via CLI, or in Studio by marking a datastore as default. This is relevant when you have multiple datastores and want to change where new data uploads go by default.
    

* * *

### Sub-subsection 1.2.3: Create and manage compute targets

**Key Knowledge, Concepts, and Tasks:**

*   Be familiar with the types of **compute targets** you can create in Azure ML and their purposes. The main managed compute types are: **Compute Instance (CI)** – a single-user VM for development, and **Compute Cluster (AmlCompute)** – a scalable cluster for running training/inference jobs. There is also **serverless compute** (for automated scaling without user managing the cluster nodes) and the ability to **attach existing computes** (like AKS for inferencing or Databricks for training).
    
*   Know how to **create a Compute Instance**: you specify a VM size (CPU or GPU enabled), give it a name, and optionally assign it to a virtual network. Compute Instances are typically used for interactive work (notably, they integrate with the Notebook UI) and each CI is dedicated to a single user (owner). Tasks include starting/stopping the instance (to control costs when not in use), resizing if needed, and deleting it when done.
    
*   Know how to **create a Compute Cluster**: key parameters include VM size, minimum and maximum number of nodes, idle time before scale down, and whether to use spot instances. The cluster will provision nodes on-demand to run jobs and auto-scale within the specified min-max range. Understand how to monitor cluster status (how many nodes are up, running, idle) and adjust scaling settings or manually scale if needed.
    
*   Manage **compute target operations** such as: viewing details (e.g. current nodes, running jobs on it), updating (e.g. changing min/max nodes or enabling SSH access for debugging), and deleting the compute if it’s no longer needed. Also handle quotas: if a cluster fails to spin up due to cores quota, know to request a quota increase or choose a smaller VM family.
    
*   Understand how compute targets are used when submitting jobs: e.g., when you define a job (via SDK or AML Studio), you specify the compute target by name. The job scheduler will schedule the run onto that compute. If it’s a cluster, it may spin up the required number of nodes (scaling out), and if it’s a single compute instance and it’s idle, it will just run there.
    
*   Recognize the concept of **unmanaged (attached) compute**: Azure ML allows attaching external computes like an existing **Azure Kubernetes Service (AKS)** cluster for inference, an **Azure Databricks** cluster for training, or even a **local compute environment** for development. Attaching requires providing credentials or endpoints for the external resource. Managing these involves ensuring connectivity and updating when external resource changes (e.g. attaching a new databricks cluster if the old one is terminated).
    
*   Networking and security for compute: If needed, configure the compute targets to operate in a secure environment. For instance, create compute in a **virtual network** (no public IP) for compliance, as noted. Also, each compute cluster/instance can be assigned a **User-Assigned Managed Identity** if it needs to directly access other Azure resources.
    
*   Troubleshoot and monitor compute: know how to check compute target logs or events (for example, in AML Studio, viewing the node status and any errors if a node fails to start). Also understand usage metrics (utilization, cost) for compute – possibly through Azure Cost Management or metrics in AML – to ensure the compute resources match the workload needs.
    

**Relevant Azure Features and Tools:**

*   **Azure ML Studio – Compute section:** A dedicated section to manage compute targets. Here you can create new Compute Instances or Clusters with a guided form (select VM size, etc.), view their status (running, stopped, scaling, errors), and perform actions like start/stop (for CIs), or scale and delete. It also shows attached computes and endpoints for managed online endpoints in separate tabs.
    
*   **Azure CLI – Compute commands:** `az ml compute` allows creating and managing computes via CLI. For example, you can create a cluster with a YAML definition (`az ml compute create -f cluster.yml` specifying properties like vm\_size, min\_instances, max\_instances). Other commands: `az ml compute list`, `show`, `update`, and `delete`. There are also subcommands for special attachments (e.g., `az ml compute attach --type aks` for attaching an AKS cluster).
    
*   **Python SDK:** The `azure.ai.ml` SDK provides an interface to define compute targets in code (though many compute operations are more commonly done via CLI or portal). For instance, you might use `ml_client.compute.begin_create_or_update(compute)` where `compute` is an AmlCompute object configured with size and scaling. In SDK v1, `ComputeTarget.create(workspace, name, provisioning_config)` was used. SDK also allows attaching computes via appropriate config classes.
    
*   **Azure Resource Management for compute:** Each Compute Instance or Cluster is backed by actual Azure resources (VMs, Virtual Machine Scale Sets for clusters, etc.). While Azure ML manages them, you can view these in the Azure Portal (they appear in the workspace’s resource group). This means standard Azure tools like Azure Monitor can be used to set up alerts on CPU usage or to track costs per VM. Additionally, if you need to apply specific customizations (like custom VM extensions), you’d do that at the Azure resource level (with caution, as AML expects to control the lifecycle).
    
*   **Integration with VS Code and Notebooks:** For compute instances, Azure ML allows an “open in VS Code” or Jupyter, which leverages the compute instance as a remote server. The **VS Code Azure ML extension** can connect to a compute instance’s Jupyter server for an improved editing experience. This tool is relevant to manage and utilize compute instances effectively during development.
    
*   **Auto-scaling and auto-pausing tools:** Azure ML automatically handles scaling based on jobs in queue for AmlCompute. There aren’t direct user-facing tools to trigger scaling aside from submitting jobs (which request nodes) or adjusting min/max. However, one can use the Azure CLI or SDK to manually scale out a cluster (by temporarily upping min nodes) if needed. Azure Monitor can be used to monitor how often the cluster scales to max (to consider increasing max nodes) or stays idle (to maybe reduce max or use smaller VMs).
    
*   **Quotas and regions interface:** Use the Azure Portal’s **Usage + quotas** for Machine Learning to check available quota for CPU/GPU cores per region and request increases if needed. This is an important administrative tool to ensure your chosen compute target can actually spin up the desired number of VMs.
    

* * *

### Sub-subsection 1.2.4: Set up Git integration for source control

**Key Knowledge, Concepts, and Tasks:**

*   Understand how **Git integration in Azure ML** works: Azure ML doesn’t host a git repository itself, but it can integrate with external Git services (like GitHub or Azure DevOps Repos) to version-control your code. This integration can track the repository state (commit hash, branch) for each experiment run, enabling reproducibility by knowing exactly which code version produced a given model.
    
*   Know how to **enable Git for your workspace’s development environment**. Commonly, you would clone your Git repository into the Azure ML Compute Instance or use the integrated terminal to initialize a repo. Azure ML Studio’s notebook interface supports Git operations (you can link a GitHub account to easily push/pull). A typical setup: open a terminal on a Compute Instance, run `git clone <repo URL>` (with authentication via PAT or SSH), and work within that folder. Alternatively, use VS Code to clone the repo directly to the compute.
    
*   Manage **authentication for Git**: If using GitHub, you might use SSH keys (Azure ML terminal can generate an SSH key, which you add to GitHub) or personal access tokens for HTTPS. If using Azure DevOps, you might use a PAT or configure the credentials in the Git credential manager on the compute instance. It’s important to store these securely (Azure ML doesn’t store Git creds by itself; you manage them like on any VM via Git configuration).
    
*   Ensure that **collaboration workflow** is established: e.g., multiple users can work on the same repository by cloning it on their compute instances. Each can push/pull changes to the remote. Git integration means you should practice normal Git workflows (branches, commits, merges). Azure ML doesn’t impose a specific branching model, but you might have a dev branch for experiments and a main branch for production code, etc., depending on team conventions.
    
*   Understand that when you **submit a training job via Azure ML SDK or CLI**, if your code is in a local Git repo, Azure ML will log the repo information with the run metadata (commit ID, etc.). This is automatic if the directory is a git repo. This helps with traceability. However, Azure ML will _not_ automatically push your code changes to remote – that’s still a manual Git operation you must do.
    
*   Know how to **associate a Git repository with Azure ML Studio** for notebooks. In the AML Studio notebook UI, there is an option to link a GitHub account so that you can directly save notebooks to a GitHub repo. Setting this up involves authorizing GitHub and choosing a repository. This is particularly useful for versioning Jupyter notebooks.
    
*   Troubleshoot Git integration issues: for example, dealing with large files (you might need Git LFS if you accidentally commit data), or handling credentials (if Git operations fail due to auth, you may need to reconfigure PAT/SSH). Also, ensure that `.gitignore` is used to avoid committing Azure ML config files or output data.
    

**Relevant Azure Features and Tools:**

*   **Azure ML Studio – Notebook Git integration**: In the notebook interface, there are features to connect to Git. For instance, you can link your GitHub identity and then perform commits from the UI. The interface may show the current branch and allow syncing. This is found in the top toolbar of the notebook editor (look for the Git icon).
    
*   **Compute Instance Terminal / Git CLI**: The full power of Git is available via the command-line on a compute instance. Using the terminal, you can run standard Git commands (`git init`, `git clone`, `git add/commit`, etc.). This is a primary method to integrate source control. Since the compute instance runs Linux, you have open-source Git installed and can configure SSH keys (using `ssh-keygen`, as documented, to set up SSH auth).
    
*   **Visual Studio Code + Remote connection**: The Azure ML extension for VS Code allows connecting to your AML compute instance. Once connected, you can use VS Code’s built-in source control panel for Git. This provides a familiar GUI to stage changes, commit, push, pull, and create branches. It’s an effective way to work with code on Azure ML while using Git as if you were local.
    
*   **Azure DevOps Repos integration**: If your code is on Azure DevOps Git, you can similarly clone those repositories. Azure DevOps can also be part of an MLOps pipeline: e.g., a DevOps pipeline can trigger training on Azure ML and pull from a Git repo at execution. Tools like the Azure CLI can be used in Azure DevOps YAML pipelines to integrate source control, but this is an advanced scenario beyond basic setup.
    
*   **GitHub Actions for Azure ML**: For completeness, note that Git integration enables using CI/CD tools. GitHub Actions can listen to pushes on the repository and then use Azure ML CLI to run training or deployment. This implies your repository (with training code, environment config, etc.) is the source of truth, and the integration is achieved by the CI pipeline. While not directly a feature of Azure ML workspace, it’s an important tool in source-controlled ML projects.
    
*   **Run History with Git info**: In Azure ML Studio under experiment runs, for each run you can see metadata including the Git commit (if detected). This can be accessed via the UI or via `ml_client.jobs.stream()` logs. It’s more of an informational feature, but it ties into source control by showing which code version produced each result, which is valuable for debugging and audit.
    

* * *

## Subsection 1.3: Create and manage assets in an Azure Machine Learning workspace
-------------------------------------------------------------------------------

### Sub-subsection 1.3.1: Create and manage data assets

**Key Knowledge, Concepts, and Tasks:**

*   Understand what **data assets** are in Azure ML (sometimes referred to as datasets in older terminology). A data asset is a versioned reference to a specific data source or dataset, registered in the workspace for convenient reuse and tracking. Once registered, a data asset can be easily referred to by name and version in experiments, and it provides metadata about the data (schema, source location, etc.).
    
*   Know the **types of data assets** Azure ML supports and when to use each:
    
    *   **File** (URI\_FILE): points to a single file in storage (any format, e.g. a CSV or a single image). Use this for small datasets or when you have one file to reference.
        
    *   **Folder** (URI\_FOLDER): points to a folder (directory) of files in storage. This is suitable for a collection of files, such as a dataset spread across multiple CSVs or a set of image files in a directory structure. In training, this folder can be mounted or downloaded, and you can iterate through the files.
        
    *   **ML Table** (MLTABLE): defines a tabular view over data, potentially across multiple files or locations, with a schema. Use MLTable when you need to apply transformations or when dealing with complex or partitioned data (for example, a Parquet dataset partitioned by date, or a JSONlines file with specific parsing). MLTable is required for certain scenarios like AutoML, which expects a tabular dataset.
        
*   **Creating a data asset**: You typically specify a path (could be an `azureml://datastores/...` URI, a cloud path, or a local path to upload) and a type. You may also provide additional metadata like a schema or an MLTable definition (YAML file) for table type. Creation can be done via CLI (`az ml data create -f data.yml` where YAML defines name, version, type, path) or via SDK (using `ml_client.data.create_or_update(data_asset)`). In Studio, if you click “Create dataset” or upload data through the UI, it will register a data asset behind the scenes.
    
*   Manage **data asset versions**: Each data asset in Azure ML can have multiple versions (immutable once created). Be able to create a new version when data changes (for instance, if you have new training data, you might register it as version 2 of the same data asset name). Understand how to specify a version in code (`azureml:<data_name>:<version>` URI or via SDK). Also, know that you can promote a specific version as the “default” or reference by a tag/label (like “latest”).
    
*   Manage data assets lifecycle: tasks include listing assets (`az ml data list` or via Studio Data menu), viewing details (schema, sample, source location), updating description or tags (to add context), and deleting data asset versions that are no longer needed (note deletion doesn’t remove the actual data in storage, just the reference in AML). Also, if data is confidential, ensure proper access control on the underlying datastore because data asset registration does not copy the data (unless you specifically uploaded it during creation) – it just references it.
    
*   **Consume data assets in training**: know how to use data assets in jobs. For example, in a job YAML you might have `inputs: my_training_data: dataset: { name: <asset_name>, version: <version> }`. Or in Python, using the SDK, you can do `MLClient.data.get(name, version)` to retrieve it, or mount it in a ScriptRunConfig in SDK v1. When the job runs, Azure ML will either mount or download the data to the compute (depending on mode). Key concept: using data assets ensures the data used for a run is tracked (lineage is recorded between the run and the data asset version).
    
*   Understand the difference between using raw paths vs. data assets: raw paths (like directly pointing to blob storage) are quick, but you lose the automatic versioning and lineage tracking. Data assets add a layer of reproducibility. Also, by registering a data asset, team members can easily find and reuse data by name without needing the full path or credentials.
    

**Relevant Azure Features and Tools:**

*   **Azure ML Studio – Data page:** Provides a UI to create and explore data assets. You can register new data (from local files or from connected datastores), and it will guide you through specifying format and schema (especially if you choose to create an MLTable, there’s a schema inference step). The Data page also shows all datasets, with filtering by type (tabular vs file), and allows viewing profiles of tabular data (basic statistics if computed).
    
*   **Azure CLI – Data commands:** `az ml data create` for creating data assets (using a YAML spec that includes name, version, type, path, etc.), `az ml data list/show` to find assets, and `az ml data delete` to remove them. You can also use `az ml data profile` in some cases to compute profile on a tabular data asset. The CLI is very useful for registering data as part of an automated pipeline (for example, a data preparation step in Azure DevOps could upload new data and register it via CLI).
    
*   **Python SDK – Data operations:** The SDK allows programmatic control. For instance, using `DataAsset` class or `MLClient.data` methods to register and retrieve data. In SDK v1, there were `Dataset` classes (`TabularDataset`, `FileDataset`) and one could do `Dataset.Tabular.from_delimited_files(path=datastore_path)` and register it. In SDK v2, you use `Data` entities and MLTable definitions. For reading data in experiments, the SDK provides convenient methods to load into pandas or Spark (e.g. `TabularDataset.to_pandas_dataframe()` in v1). In v2, if you have an MLTable asset, you can use the `mltable` package to read it in a notebook.
    
*   **MLTable (YAML) definitions:** A key tool for advanced data asset use. An MLTable file (usually named `MLTable`) can be placed alongside data in storage to define how to read it (file format, delimiters, column types, transformations like filter or add columns). Azure ML uses this to create the Table data asset. You might write this YAML manually or let the UI auto-generate one. This is particularly relevant when dealing with parquet or JSON data, or when you need to combine data from multiple files/patterns.
    
*   **Data asset versioning and lineage in Studio:** Azure ML Studio’s data asset detail page shows the list of versions and for each version, you can see which experiments or pipelines used that version (lineage graph). It also shows who created it and when. This is a helpful feature for governance. There are also APIs (through Azure ML’s Microsoft.Graph maybe) to fetch lineage if needed.
    
*   **Integration with Azure Data Lake / Blob**: Data assets often live in ADLS or Blob, so Azure ML’s integration (through datastores) means if you want to update a dataset, you might place new files in storage and then create a new data asset version pointing to them. Tools like Storage Explorer or azcopy can be used to manage the actual data content in between asset version registrations.
    

* * *

### Sub-subsection 1.3.2: Create and manage environments

**Key Knowledge, Concepts, and Tasks:**

*   Understand that an **Azure ML Environment** encapsulates the software dependencies needed to execute your ML training or inference code. It includes packages, Python version, and even the underlying operating system or container base image. When you submit a job or deploy a model, the environment ensures the correct libraries and runtime are available. Azure ML uses the environment spec to build a Docker container for the job.
    
*   Know the two broad types of environments: **Curated environments** and **Custom environments**.
    
    *   **Curated environments** are provided by Azure ML out-of-the-box. They come pre-configured with popular frameworks (such as PyTorch, TensorFlow, Scikit-learn, etc.) and are maintained by Azure (updated with security patches, framework updates). They are identified by names like “AzureML-TensorFlow-2.7-CPU” or similar, and have cached Docker images in Azure to speed up startup. Using a curated env can save time if it meets your needs because it avoids building a new image.
        
    *   **Custom environments** are created by users to specify exact dependencies. You might create one if the curated ones don’t have the packages you need or if you need a specific version. You can define a custom environment from either (a) a **Conda specification** (YAML listing conda and pip packages, plus a base Docker image), (b) a **Docker image** (you provide a ready-to-use image URI), or (c) a **Docker build context** (Dockerfile and files to build an image). Azure ML will register this environment in the workspace with a name and version.
        
*   **Creating an environment**: If using a Conda YAML, you list packages and channels. Azure ML will use a base image (you can specify one or use a default like an official Azure ML base image) and then install those packages into it. If specifying a Docker image directly, Azure ML will use that image as-is (make sure it has all needed libs, and note that to use AzureML’s MLflow tracking inside, certain dependencies may be required). Through CLI, you can create an environment via an `environment.yml` or a Docker context tar. Through SDK, you can define an Environment object.
    
*   Manage **environment versions**: Just like data, environments are versioned. When you update the environment (say add a new library or upgrade a version), you register it as a new version under the same name. You should not mutate an existing version for reproducibility reasons. Understand how to refer to a specific environment version in jobs (name:version). You might also use labels (like “latest”) to mark a preferred version.
    
*   **Using environments in training/deployment**: For training jobs, you attach an environment (e.g., in a job YAML: `environment: azureml:<env_name>:<version>`). The job scheduling will either find an existing cached image or build a new one for that environment. Building can take time if a lot of packages need to be resolved/downloaded. For real-time inference deployments, you also specify an environment for the inference container. Often you use the same or similar environment as training to avoid discrepancies.
    
*   Optimize environment usage: reuse environments when possible (to avoid rebuilding images). Also, you can register an environment once and have multiple jobs use it. Azure ML will cache the Docker image built for that environment on the compute cluster nodes for some time, so subsequent jobs start faster. If using a curated env, they are cached by Azure globally, leading to very fast startup.
    
*   Manage **environment content**: be aware that environment definitions can include large Docker layers. Avoid installing unnecessary packages to keep the image size small. Also note that Azure ML environments have limits (conda environment solve might fail if too many conflicts). One task might be troubleshooting environment build failures – e.g., if a package isn’t available or conflicts, you might need to adjust versions or channels.
    
*   **Sharing environments**: If multiple workspaces or team members need the same environment, you can export the environment definition (conda YAML or Dockerfile) and re-create it in another workspace. Or use the new Azure ML Registry feature to share it across workspaces (see next section) instead of duplicating.
    

**Relevant Azure Features and Tools:**

*   **Azure ML Studio – Environments section:** In the AML Studio UI, you can view curated environments (usually listed under a separate tab or with AzureML prefix) and your custom environments. You can create a new environment via UI by providing a Conda YAML or selecting a curated base and adding packages. You can also inspect an environment’s Dockerfile (Studio can show you the resolved Dockerfile that was built).
    
*   **Azure CLI – Environment commands:** You can create an environment with `az ml environment create -f env.yml` (for Conda-based) or with a Docker context. The YAML for an environment could include `conda_file: conda.yml` and a base image, or just an `image: <Docker image>` field. CLI also allows updating and listing environments (`az ml environment list` to see all, including curated when `--registry` is used to list AzureML curated ones).
    
*   **Python SDK:** In code, you might use the `Environment` class from `azure.ai.ml.entities`. For example, `Environment(name="myenv", conda_file="env.yml", image="mcr.microsoft.com/azureml/base:latest")`. Then use `ml_client.environments.create_or_update(env)`. In SDK v1, there was an `Environment` class as well (from azureml.core) with similar usage. The SDK also allows retrieving an environment to use in ScriptRunConfig or in pipeline Component definitions.
    
*   **Conda and Pip**: Tools to actually define environments. Often you’ll create a `environment.yml` (conda environment file) that includes pip dependencies under `pip:` section as well. Understanding conda environment syntax is useful. Azure ML will use Conda under the hood to solve the environment. Also, knowledge of channels (like `defaults`, `conda-forge`) and how to manage channel priority can be relevant when troubleshooting.
    
*   **Docker:** If you are using custom Docker images, familiarity with Docker CLI or Dockerfiles is important. You might build an image locally and push to Azure Container Registry, then reference it in Azure ML environment. Azure ML itself can also build the image from a context (it uses the workspace’s ACR). Knowing how to optimize Dockerfiles (using cache layers, etc.) can speed up environment preparation.
    
*   **Azure ML Public Registry (for curated env):** The curated environments are stored in the AzureML registry. You can reference them without explicitly registering in your workspace. For example, in job YAML: `environment: azureml:AzureML-sklearn-1.0-ubuntu20.04-py38-cpu:1`. Azure ML will fetch it from the registry. The Studio UI already lists them for convenience.
    
*   **Environment build logs:** When Azure ML builds an environment (image), it outputs logs (accessible via the run or via CLI if you trigger build). These logs show package installation progress or errors. Tools: Azure ML Studio (it shows environment build failure messages in the job if environment fails) and CLI (`az ml job stream` will also show if an environment is being built as part of a job submission). Monitoring these helps diagnose environment issues.
    

* * *

### Sub-subsection 1.3.3: Share assets across workspaces by using registries

**Key Knowledge, Concepts, and Tasks:**

*   Understand the concept of an **Azure ML Registry**: It is a top-level, organization-wide store for ML assets that is not tied to a single workspace. A registry allows you to **collaborate across multiple workspaces** by publishing models, environments, components, and data to a centralized location. Workspaces can then pull or reference these assets from the registry as needed. Essentially, think of it as a company-wide gallery of ML assets, promoting reuse and consistency.
    
*   Recognize typical **use cases for registries**: for example, a common scenario is MLOps with dev/test/prod workspaces – you train a model in the dev workspace, register it to the registry, and then your prod workspace can deploy that model from the registry. This maintains lineage (the registry model is linked back to the training run in dev) and avoids copying models via download/upload. Another scenario is sharing a curated environment or component that all data scientists should use (published once in registry, rather than each workspace having its own copy).
    
*   Know the **asset types that can be stored in a registry**: **Models**, **Environments**, **Components** (pipeline components), and **Data assets** are all supported in registries. Each of these, when in a registry, is identified by a global name and version (and an optional label). The interface is similar to workspace assets, but at a registry scope.
    
*   **Creating or registering assets to a registry**: You can either create assets directly in a registry or promote (copy) existing workspace assets to a registry. For example, using CLI: `az ml model create --registry-name <reg-name> -f model.yml` will register a model in the registry. Or `az ml model share` (if such command exists) might take a workspace model to registry. In SDK, you might use an MLClient with `registry_name` set to point to the registry and then call create on it. The tasks involve ensuring the asset has all needed info (for a model: the files, for a data asset: the source data reference, etc.), since the registry may physically copy some assets.
    
*   **Using registry assets in a workspace**: learn how to reference registry assets from a workspace. This could be done via AML Studio (browsing the registry and “importing” an asset to your workspace or using it directly) or via direct URIs (for instance: `azureml://registries/<registry-name>/...` URIs). When you deploy or run a job, you can specify an environment from a registry by giving its fully qualified identifier. Azure ML will fetch it behind the scenes if the workspace has permission.
    
*   Manage **permissions and scope**: An Azure ML Registry is an Azure resource, and you can assign RBAC roles to it (like Registry Reader, Contributor). Workspaces do not automatically get access to a registry unless granted (except the built-in public registry which is open to all Azure ML users for reading). In an enterprise, you might restrict who can publish to the registry (only a few ML engineers) while many can consume from it. Understand that assets in a registry are globally visible to those who have access – you cannot partially hide assets in a single registry. For sensitive or segregated content, you’d use separate registries or just keep assets in separate workspaces.
    
*   Note specifics for **data assets in registries**: Unlike models/env/components which are metadata + files, a data asset might be very large. When you put a data asset in a registry, **Azure ML will make a copy of the data** into storage managed by the registry. This allows it to be available across regions (if the registry is in region X, it can serve data to workspaces in other regions by replication). Because of this copying, using a registry for huge datasets might incur costs and duplication; hence this method is recommended for broadly useful, mostly static datasets that many will use, not for extremely large or rapidly changing data that’s better accessed in place.
    
*   **Workflow changes when using registries**: incorporate registry usage into your ML lifecycle. For instance, when a new version of a model is ready from training, ensure your process publishes it to the registry (perhaps via a CI pipeline). Then have deployment pipelines pull from the registry. Similarly, maintain version consistency: e.g., if a model depends on an environment, publish that environment to registry and reference it so that all workspaces use the same exact environment version for running that model.
    
*   Understand that the Azure ML **public registry (“AzureML”)** contains many pre-built assets (like foundation models, curated environments, components). You can use these as a starting point instead of creating from scratch. For example, if you need a certain model architecture provided by MS, you might find it in the public registry. This highlights how registries facilitate model and component reuse at a global scale.
    

**Relevant Azure Features and Tools:**

*   **Azure ML Studio – Registry (Preview) UI:** Azure ML Studio has the ability to switch context between a workspace and a registry (if you have access). In the top menu or so, you can choose a registry and browse its assets just like you would in a workspace. From there, you can view models or other assets, and you have options to “Deploy” or “Copy to workspace”. The UI provides a friendly way to share an asset to registry (e.g., a button on a workspace model “Share to Registry”) and to consume (e.g., “Open in workspace” or “Deploy from registry”).
    
*   **Azure CLI – Registry commands:** You can manage registries themselves with CLI (e.g., `az ml registry create` to create a new Registry resource, which requires specifying a subscription, resource group, region, etc.). For asset operations, most `az ml <asset> create` commands have a `--registry-name` option to direct them to a registry instead of a workspace. There are also `az ml <asset> list --registry-name` to list assets in a registry. This is crucial for automation scripts that promote assets between workspaces and registries.
    
*   **Python SDK – Registry client:** Using `MLClient(registry_name="my-registry", registry_location="...")` gives you a client to a registry. Then you can call `ml_client_registry.models.create_or_update(model)` to register a model to the registry, for example. Likewise for environments, components, data. The SDK treats registry similar to a workspace but with limited operations (no experiments or runs in registry, just asset management).
    
*   **Asset replication and region considerations:** When using a registry, note that a registry itself is created in a specific Azure region, but it is accessible globally. Azure ML will handle replicating assets (particularly container images for environments and data files for datasets) to multiple regions to serve workspaces efficiently. This is behind the scenes, but relevant if you see that first time access from a new region might be slower (until replication is done). Tools like Azure Monitor might be used by admins to monitor the storage used by a registry, for cost management.
    
*   **Azure RBAC for Registry:** Use Azure’s Access Control IAM on the registry resource to give users or service principals rights such as “AzureML Registry Reader” (which allows consuming assets) or “Registry Contributor” (allows registering new assets). This tool ensures only authorized personas publish models to the company registry. Typically done via Azure Portal (go to the Registry resource’s IAM) or via Azure CLI (`az role assignment create --scope <registry> --role ...`).
    
*   **Continuous Integration/Deployment with Registries:** As part of MLOps, tools like Azure DevOps or GitHub Actions can facilitate moving assets to registries. E.g., an Azure DevOps pipeline after training can use the CLI to register the model to the registry. Then a release pipeline in another workspace can deploy it. This highlights that registries become the bridge in automated pipelines.
    
*   **Discovery and Search:** The registry can act as a catalog. Azure ML Studio’s registry view allows searching by asset name or tags. Additionally, programmatically one can query the registry for assets. This is useful to discover if, say, a certain dataset or component already exists globally before creating a new one. In large orgs, treating the registry as a marketplace of models and datasets is a powerful practice.


# Section 2: Explore data, and run experiments
============================================

## Subsection 2.1: Use automated machine learning to explore optimal models
------------------------------------------------------------------------

### Sub-subsection 2.1.1: Use automated machine learning for tabular data

Key Knowledge, Concepts, and Tasks:

*   Identify supported tabular AutoML task types, including **classification**, **regression**, and **time-series forecasting** (with appropriate time column and forecast horizon settings for forecasting).
    
*   Prepare and input tabular datasets for AutoML (e.g. register data assets or datastores in Azure ML, specify the **label (target) column** for the prediction task).
    
*   Configure an AutoML experiment for tabular data with parameters such as **experiment name**, **compute target (cluster)**, **max run time** or iteration count, and the **primary metric** to optimize.
    
*   Select the appropriate ML task in the AutoML settings (e.g. choose classification vs. regression based on the label data type) and let AutoML automatically handle model training for that task.
    
*   Allow AutoML to perform **automatic featurization/preprocessing** on tabular data (handling missing values, normalization, categorical encoding, feature generation) unless custom preprocessing is done prior.
    
*   Leverage AutoML to automatically explore **multiple algorithms and hyperparameter combinations** for tabular data (e.g. tree-based models, ensembles, linear models, etc.) and rank models by performance.
    
*   Understand that AutoML for tabular data can optionally utilize **deep learning** models or advanced techniques if enabled, and can automatically do **ensemble modeling** (like voting/stacked ensembles) to improve the best model.
    

Relevant Azure Features and Tools:

*   **Azure Machine Learning Studio** – Automated ML UI for tabular data (supports classification, regression, and forecasting experiments with guided setup).
    
*   **Azure ML Python SDK v2** – AutoML job classes for tabular tasks (e.g. `TabularClassificationJob`, `TabularRegressionJob` or configuration of AutoML via the `azure.ai.ml` SDK).
    
*   **Azure ML CLI v2** – YAML specification for AutoML jobs (allowing definition of experiment settings, data inputs, and task type for tabular AutoML via command-line).
    
*   **Azure ML Compute Clusters** – Compute target (CPU or GPU cluster as needed) on which AutoML tabular training runs are executed.
    
*   **Azure ML Datastores and Data Assets** – Used to provide training data to AutoML (e.g. linking to Azure Blob Storage or ADLS data; registered datasets that AutoML can directly consume).
    

### Sub-subsection 2.1.2: Use automated machine learning for computer vision

Key Knowledge, Concepts, and Tasks:

*   Recognize that Azure AutoML can automate model training for **computer vision** tasks on image data, including **image classification** (multi-class or multi-label), **object detection**, and **image segmentation**.
    
*   Provide image data in the required format for AutoML (such as an MLTable or structured folder layout with labels/annotations for images) and specify the vision task type (classification vs. detection, etc.) in the AutoML configuration.
    
*   Configure the AutoML experiment for vision by selecting parameters like the **compute target with GPU support**, the number of iterations or training time, and the **primary metric** (e.g. mAP for object detection, accuracy for classification).
    
*   Allow AutoML to perform **transfer learning** on vision tasks: it will automatically choose and fine-tune pre-trained CNN model architectures (e.g. ResNet variants, etc.) on the provided image dataset.
    
*   Understand that AutoML for vision will try multiple model architectures and hyperparameters and output a **ranked leaderboard** of vision models, selecting the best model based on the chosen metric.
    
*   Ensure the compute environment has necessary libraries (AutoML will handle installing computer vision specific frameworks like PyTorch/TensorFlow as needed) and be aware that vision AutoML training can be computationally intensive (utilizes GPU acceleration).
    

Relevant Azure Features and Tools:

*   **Azure Machine Learning Studio** – Automated ML (Vision) UI for configuring image classification or object detection experiments without code.
    
*   **Azure ML Python SDK v2** – Support for AutoML computer vision tasks (classes or YAML config for image classification and object detection jobs, including MLTable definitions for image data).
    
*   **Azure ML CLI v2** – Command-line support to submit AutoML vision jobs (with YAML specifying task type, data location, and settings for image experiments).
    
*   **Azure ML Compute (GPU)** – GPU-enabled compute clusters (e.g. NC-series VMs) required to run AutoML training for computer vision tasks efficiently.
    
*   **Azure Storage (Blob/Data Lake) Datastores** – Used to store and access large image datasets for AutoML (images and annotation files stored in Azure Blob/ADLS, referenced by Azure ML datastores).
    

### Sub-subsection 2.1.3: Use automated machine learning for natural language processing

Key Knowledge, Concepts, and Tasks:

*   Understand that Azure AutoML can be applied to **natural language processing (NLP)** tasks, primarily **text classification** (single-label or multi-label classification) and **possibly named entity recognition (NER)** tasks.
    
*   Prepare text data for AutoML (for example, a labeled text dataset in tabular form, with text passages and associated labels or annotations) and specify the NLP task type in the AutoML configuration.
    
*   Configure the AutoML experiment for NLP by selecting relevant settings such as the **NLP task (classification or NER)**, the language (if needed), the compute target (GPU recommended for large transformer models), and the optimization metric (e.g. accuracy or F1 score for classification).
    
*   AutoML will perform automatic **text preprocessing** (tokenization, text normalization, vectorization or embeddings) on the input data as needed, before training models.
    
*   AutoML for NLP will explore both traditional algorithms (e.g. logistic regression or Naive Bayes with TF-IDF features) and modern **transformer-based models** (like BERT fine-tuning) to find the best performing NLP model.
    
*   Recognize that NLP AutoML experiments may require significant compute, especially if transformer models are used; GPU compute can accelerate training of these deep NLP models.
    
*   Review the AutoML results which will include the **best NLP model** and its performance metrics (e.g. accuracy, precision/recall, etc.), and ensure that the chosen model meets the task requirements.
    

Relevant Azure Features and Tools:

*   **Azure Machine Learning Studio** – AutoML interface for NLP tasks (supports configuring text classification experiments through the UI with data in MLTable format).
    
*   **Azure ML Python SDK v2** – AutoML job support for text tasks (e.g. definitions for `TextClassificationJob` or `TextNerJob` with data and configuration for NLP).
    
*   **Azure ML CLI v2** – YAML configuration for AutoML NLP jobs (specifying text data source, task type, and experiment settings for automated NLP model training).
    
*   **Azure ML Compute** – Compute resources for NLP AutoML (CPU or GPU clusters; GPU compute is often used for training large language models or embeddings in AutoML).
    
*   **Azure ML Datastores/Data Assets** – Storage of text datasets (e.g. CSV or JSON lines with text and labels) accessible to AutoML; MLTable is used to define text data inputs for AutoML jobs.
    

### Sub-subsection 2.1.4: Select and understand training options, including preprocessing and algorithms

Key Knowledge, Concepts, and Tasks:

*   Select the appropriate **AutoML settings** before running the experiment, including the machine learning **task type**, the **primary metric** to optimize, and the **compute target** to use.
    
*   Configure how AutoML should **validate models** during training: choose between **cross-validation** (specify number of CV folds), a train/validation split, or using a separate validation dataset, to accurately evaluate model performance.
    
*   Specify **experiment limits** such as the **maximum running time** for the AutoML experiment and/or the **maximum number of iterations (trials)** to explore, to control the scope of the automated search.
    
*   Adjust **parallelism/concurrency** settings (max concurrent iterations) to leverage multiple compute nodes and evaluate multiple models in parallel, speeding up the AutoML process if resources allow.
    
*   Enable or disable **automatic preprocessing (featurization)** in AutoML: when enabled, AutoML will handle data cleaning, feature encoding, normalization, and feature engineering automatically; if disabled, you assume those tasks are done manually beforehand.
    
*   Control the set of algorithms considered by AutoML: use **allowed models** to include specific algorithms or **blocked models** to exclude certain algorithms from the search (for example, restrict AutoML to only tree-based models, or exclude deep learning models if not desired).
    
*   Decide on **ensemble modeling options**: AutoML can produce ensemble models (like voting ensemble or stack ensemble of top models) – you can allow AutoML to create an ensemble for potentially better accuracy or disable ensembles if simplicity or latency is a priority.
    
*   Understand the range of **algorithm types** AutoML may try for each scenario and how preprocessing is applied: e.g. for tabular data, algorithms like XGBoost, LightGBM, Random Forest, logistic regression, neural networks, etc., with appropriate preprocessing; for vision, convolutional neural networks; for NLP, transformer models and classical text models. (Knowledge of these helps in interpreting and constraining AutoML runs.)
    

Relevant Azure Features and Tools:

*   **Azure ML Studio – AutoML Configuration UI**: Provides options to set training parameters (task type, metric, validation method, concurrency, exit criteria, enable/disable featurization, enable deep learning, etc.) in the Automated ML experiment wizard.
    
*   **Azure ML Python SDK v2 – AutoML Job Configuration**: Programmatic specification of AutoML training options (e.g. `automl.Job` configuration with properties for primary metric, `limits` for time/iteration, `featurization` settings, `allowed_models` list, `n_cross_validations`, etc.).
    
*   **Azure ML CLI v2**: YAML-based configuration of AutoML jobs, including fields for experiment timeout (`max_duration`), max trials, primary metric and goal, cross-validation settings, and featurization/algorithm constraints.
    
*   **Azure ML Supported Algorithm List**: (Reference in documentation) The catalog of algorithms AutoML can use for each task – while not a tool per se, Azure ML’s AutoML has built-in support for various algorithms (this informs what can be allowed or blocked in settings).
    
*   **Azure ML Compute Target Settings**: Configuration of the compute cluster used by AutoML, which ties into parallelism (multiple nodes for parallel trials) and the ability to use GPU vs CPU depending on algorithms (e.g. enabling deep learning might require GPUs).
    

### Sub-subsection 2.1.5: Evaluate an automated machine learning run, including responsible AI guidelines

Key Knowledge, Concepts, and Tasks:

*   Review the **AutoML run results** via the experiment's output: examine the leaderboard of all model candidates tried, with their performance metrics, to identify the top model and other high-performing contenders.
    
*   Identify the **best model** selected by AutoML (based on the primary metric) and understand its details – e.g. algorithm type, hyperparameters – as provided in the run summary.
    
*   Evaluate the best model’s performance more deeply: inspect detailed metrics and evaluation outputs AutoML provides (such as confusion matrix for classification or residual plots for regression if available) to ensure the model meets requirements.
    
*   Utilize **model explanation** artifacts from AutoML: AutoML can generate feature importance for the best model (global feature importance values) – use these to understand which features most strongly influence the model’s predictions.
    
*   Apply **responsible AI principles** in assessing the AutoML model: check for **fairness** by evaluating model performance across different demographic or key groups (to detect any disparate impact or bias), and ensure the model’s decisions can be **explained** (transparency in how features affect outcomes).
    
*   If necessary, perform additional validation of the best model on an independent test dataset (outside of AutoML’s training/validation process) to confirm generalization and to compute any metrics of interest not directly provided by AutoML.
    
*   Consider the **ethical implications** of the model before deployment: if the AutoML-chosen model is complex (e.g. an ensemble), ensure you have tools to interpret it; if any bias is detected in subgroup performance, plan mitigation steps – this aligns with responsible AI guidelines for model evaluation.
    

Relevant Azure Features and Tools:

*   **Azure ML Studio – AutoML Run Details**: The UI in Azure ML Studio to inspect an AutoML experiment run, showing the list of child runs (models) with metrics, and details on the best model including charts and metrics.
    
*   **Azure ML Model Explanation (Interpretability)**: Built-in support for model explanations (e.g. feature importance using SHAP) for AutoML runs – accessible via Azure ML Studio or generated artifacts that can be downloaded.
    
*   **Azure ML Responsible AI Toolbox**: Tools such as the **Fairlearn** dashboard for fairness analysis and **InterpretML** (or Responsible AI Dashboard) for feature importance and what-if analysis can be applied to the best model after AutoML to fulfill Responsible AI evaluation (these may be used outside of the AutoML UI using the model artifact).
    
*   **Fairlearn (Fairness Assessment)**: An open-source library integrated with Azure ML that can be used to evaluate model fairness on various slices of data; useful for checking responsible AI aspects of the AutoML model.
    
*   **Azure ML Experiment Tracking**: The experiment records in Azure ML (accessible via SDK/CLI or Studio) store all AutoML run information – these can be used to programmatically retrieve the best model, its metrics, and any attached explanation data for further evaluation.
    
*   **Azure ML Model Registry**: (Post-evaluation) Register the best model to the workspace’s model registry for versioning – while not part of evaluation itself, it ensures the evaluated model (along with metadata like metrics and explanations) is stored for the next stages of the ML lifecycle, maintaining the lineage and responsible AI documentation.
    

## Subsection 2.2: Use notebooks for custom model training
-------------------------------------------------------

### Sub-subsection 2.2.1: Use the terminal to configure a compute instance

Key Knowledge, Concepts, and Tasks:

*   Access and utilize the **integrated terminal** on an Azure Machine Learning compute instance to perform setup and administrative tasks on the VM (the compute instance acts as a development environment).
    
*   Install required system packages or dependencies via command-line on the compute instance (e.g. using `apt-get` for Linux packages or `yum` if applicable, to install OS-level libraries, drivers, or languages needed for experiments).
    
*   Use Python environment tools (pip or conda) in the terminal to install additional Python libraries or upgrade existing packages on the compute instance (for example, installing specific data science libraries not already present, or updating the Azure ML SDK/CLI to the latest version).
    
*   Configure new **kernels or languages** for notebooks through the terminal: e.g. install R and the IRKernel to add an **R kernel** to Jupyter, or install .NET (C#) kernel or other language support if needed for the project.
    
*   Manage **conda environments** or virtual environments on the compute instance via terminal commands: create or activate environments to isolate project dependencies, ensuring the notebook uses the correct Python/R environment.
    
*   Perform system configuration tasks such as setting environment variables, attaching volumes, or enabling GPU drivers (if custom configuration is needed beyond the default; e.g. ensure CUDA/cuDNN versions are correct for deep learning).
    
*   Utilize the terminal for **source control integration** and other development tasks: e.g. use Git commands to clone repositories into the compute instance, install private packages, or push code changes – enabling robust development within Azure ML’s compute environment.
    

Relevant Azure Features and Tools:

*   **Azure Machine Learning Compute Instance** – A managed VM with Jupyter and terminal access, used for running notebooks; the terminal is accessed via Azure ML Studio or Jupyter interface.
    
*   **Azure ML Studio – Compute Instances UI**: Provides a way to open JupyterLab or Jupyter Notebook interface and an integrated terminal for the compute instance, as well as start/stop/restart controls for the instance.
    
*   **Command-line Tools on Compute Instance**: Standard tools available in the compute instance environment, such as **apt (Advanced Package Tool)** for Ubuntu package management, **Conda** (Anaconda/Miniconda for environment and package management), **pip** (Python package installer), which are used to configure the instance.
    
*   **Azure ML CLI**: The Azure ML CLI v2 (`az ml` commands) can be installed in the compute instance environment via terminal (e.g. using pip) and used to interact with Azure ML resources directly from the terminal.
    
*   **Azure ML Python SDK**: Pre-installed on compute instances (or upgradable via terminal) – ensures the instance has the necessary Azure ML Python libraries; terminal may be used to update the SDK to a specific version as required.
    
*   **Integrated Development Tools**: Git (for version control) is typically available in the compute instance and can be used via terminal to manage code; also, the terminal can be used to run tools like **Node.js NPM**, **R** installers, etc., if the project demands a multi-language environment.
    

### Sub-subsection 2.2.2: Access and wrangle data in notebooks

Key Knowledge, Concepts, and Tasks:

*   **Access data** from various sources within an Azure ML notebook by connecting through Azure ML datastores or direct data asset references (e.g. reading from Azure Blob storage, Data Lake, databases, etc. using the credentials/config tied to the workspace).
    
*   Use the Azure ML SDK or Python libraries in the notebook to **load data** into memory for analysis – for example, retrieving a registered dataset (Data asset) as a pandas DataFrame or reading data from a datastore path using pandas (`read_csv`, `read_parquet`, etc.) or other relevant data connectors.
    
*   Perform **data exploration and profiling** in the notebook: examine the dataset’s shape and schema, use summary statistics (mean, median, distribution of values), and visualizations (histograms, box plots, etc.) to understand data distribution and detect anomalies or outliers.
    
*   Execute **data cleaning** operations in code: handle missing values (e.g. impute or drop), remove or correct faulty data entries, deal with duplicates, and apply data type conversions as needed to prepare the data for modeling.
    
*   Conduct **feature engineering and transformation** steps within the notebook environment: for example, encode categorical variables (one-hot encoding or label encoding), normalize or scale numeric features, create new features from existing ones (such as date-time features, text feature extraction, etc.), and split data into train/validation/test sets as appropriate.
    
*   Ensure data transformations are repeatable and documented: keep track of the transformations applied (possibly by writing them as scripts or functions within the notebook) so that they can be reproduced in a pipeline or future environment. Optionally, save the processed dataset or features back to an Azure ML **data asset** or datastore for reuse in training experiments.
    

Relevant Azure Features and Tools:

*   **Azure ML Datastores** – Abstraction for data storage (blob containers, ADLS, etc.) attached to the workspace; used to easily access data in notebooks via paths or dataset objects without manual credentials.
    
*   **Azure ML Datasets / Data Assets** – Registered data resources in Azure ML (TabularDataset in SDK v1 or Data asset in SDK v2) that can be loaded directly in code. For example, `mlclient.data.get(name)` to retrieve a data asset, or using `Dataset.Tabular.from_delimited_files` in SDK v1.
    
*   **Azure ML Python SDK (Data Access)** – Tools and classes for reading data: e.g. `Dataset` and `Datastore` classes in azureml-core (v1) or `azure.ai.ml` data interfaces (v2) to load or stream data from Azure storage into the notebook environment.
    
*   **Jupyter Notebook in Azure ML Studio** – The interactive coding environment where data wrangling code is executed; supports running pandas, matplotlib, and other libraries to inspect and transform data.
    
*   **Python Data Libraries** – (Used within Azure ML notebooks) Libraries such as **pandas** for DataFrame operations, **NumPy** for numerical computing, and others like **pyarrow** or **koalas** if working with different data formats; while not Azure-specific services, these are essential tools for data wrangling in the Azure ML notebook context.
    
*   **Azure ML Data Preview and Profile (UI)** – In Azure ML Studio’s Data asset section, you can preview samples of data and see basic profiles (summary stats). In notebooks, similar profiling can be done with libraries (e.g. pandas profiling or the Azure ML “data-profile” widget if available).
    

### Sub-subsection 2.2.3: Wrangle data interactively with attached Synapse Spark pools and serverless Spark compute

Key Knowledge, Concepts, and Tasks:

*   **Set up a Spark compute environment** for Azure ML: attach an existing Azure Synapse Analytics **Spark pool** to the Azure ML workspace (via the Attached Compute feature), or utilize Azure ML’s **serverless Spark compute** capability. This provides a Spark cluster for big data processing within Azure ML.
    
*   Initiate an **interactive Spark session** from an Azure ML notebook, connecting to the attached Spark pool or serverless Spark instance. (For example, using notebook **compute context switch or magic commands** to start a session on the Spark cluster.)
    
*   **Load large datasets using Spark** within the notebook: use PySpark commands or Spark’s readers (such as `spark.read.csv`, `spark.read.parquet`, etc.) to bring data from Azure storage (Blob storage, Data Lake, etc.) into Spark DataFrames. This allows handling of datasets that are too large for local memory by leveraging distributed computing.
    
*   Perform **distributed data wrangling** with Spark: use Spark DataFrame transformations and actions to cleanse and transform data at scale. For example, filter and select relevant records, join multiple large datasets, aggregate data (group by operations), and apply custom transformations using Spark’s APIs across the cluster.
    
*   Utilize **Spark SQL or DataFrame API** for interactive exploration: you can create temporary views and run SQL queries on data, or directly use PySpark DataFrame methods to examine schema, get summary statistics, or sample the data, all in an interactive manner within the notebook.
    
*   Optimize and monitor the Spark operations (understand concepts like partitions and lazy evaluation) to efficiently wrangle data. Although interactive, Spark will execute jobs across the cluster – ensure that the Spark UI/logs (accessible via Synapse or Azure ML link) are used to monitor performance if needed.
    
*   After transformation, **persist the processed data**: write the output of Spark data wrangling to a storage location or Azure ML data asset (e.g. using `dataframe.write.parquet` to an ADLS path or registering the result as a new dataset) so that it can be used in subsequent machine learning training steps or experiments.
    

Relevant Azure Features and Tools:

*   **Azure Synapse Analytics – Spark Pools**: Big data Spark cluster pools that can be attached to Azure ML. These provide the Spark execution back-end for running PySpark code from Azure ML notebooks.
    
*   **Azure ML Attached Compute (Spark)**: In Azure ML Studio’s Compute section, the ability to attach a Synapse Spark pool or enable a serverless Spark compute. Once attached, these appear as compute targets that notebooks can use for Spark sessions.
    
*   **Azure ML Serverless Spark**: An Azure ML-managed Spark compute option (no separate Synapse workspace needed) that allows on-demand creation of Spark clusters for interactive data prep. Configured via CLI/SDK or Studio (when available) and used similarly to an attached Spark pool.
    
*   **Jupyter Notebook Spark integration**: Within Azure ML notebooks, the interface to use Spark – e.g. selecting the Spark compute as the notebook’s kernel or using magic commands like `%%spark` to execute code on the Spark cluster. Azure ML may use the `%synapse` or similar magics to manage the remote Spark session.
    
*   **PySpark and Spark SQL**: The libraries and runtime provided on the Spark pool – PySpark (Python API for Spark) is used for data transformations, and Spark’s SQL engine can be used for queries. These come as part of the Spark environment attached to Azure ML.
    
*   **Azure Data Lake Storage / Blob Storage**: Common data sources and sinks for Spark jobs. The attached Spark pool will typically have connectivity to the Azure storage accounts (often via the Azure ML datastore credentials) so it can read/write large datasets directly.
    
*   **Azure ML Pipeline (Spark components)**: (If using pipelines) Azure ML provides Spark-enabled components or you can run Spark steps as part of a pipeline using the attached Spark compute. In interactive notebook context, this might not be a separate tool, but it's worth noting that Spark pools can also be used in non-interactive pipeline jobs for data preparation.
    

### Sub-subsection 2.2.4: Retrieve features from a feature store to train a model

Key Knowledge, Concepts, and Tasks:

*   Connect to an Azure Machine Learning **Feature Store** to leverage pre-engineered features for model training. This involves identifying the feature store resource (which may be a dedicated feature store workspace or a feature store within the current workspace) that contains the features you need.
    
*   **Discover and select features** relevant to your ML scenario from the feature store: browse or query the available feature sets (collections of features) and choose specific features (by name) that should be included in your training dataset. Understand the context of these features (what entity they relate to, data update frequency, etc.).
    
*   Use the feature store SDK or Azure ML interface to **retrieve offline feature data**. Typically, you will have an **observation dataset** (e.g. a table of entities with a timestamp and label) and you use the feature store to join features to this dataset. This may involve creating a **feature retrieval specification** listing desired features and then performing a lookup/join.
    
*   Perform a **point-in-time join** through the feature store to avoid data leakage: when retrieving features for training, ensure that for each training example (observation) you only get feature values up to the time of that observation. The feature store handles this by requiring timestamp information and doing a join such that future data is not included.
    
*   Generate a **feature-enhanced training dataset** as the output of the feature store retrieval. The result will be a dataset (for example, a pandas DataFrame, Spark DataFrame, or a file in storage) that contains the label (target) and all the requested feature columns, ready for model training.
    
*   Incorporate the retrieved features into model training code (e.g., load the DataFrame and proceed with model development). Ensure that the process and the specific features used are documented for reproducibility.
    
*   (Advanced) **Maintain feature lineage**: understand that the feature store can track which features were used to train a model. It’s a best practice to package the feature retrieval specification with the trained model artifact when registering the model. This allows Azure ML to record lineage between the model and the feature sets, and it enables retrieving the same features during inference for consistency.
    

Relevant Azure Features and Tools:

*   **Azure ML Managed Feature Store** – A service that stores feature sets; it can be a separate Azure ML workspace designated to hold features (and can serve multiple project workspaces). This is the source from which features are fetched.
    
*   **Feature Store SDK (Azure ML)** – The Python SDK interfaces for interacting with the feature store. Key classes/functions include `FeatureStoreClient` (to connect to a feature store workspace), methods to **resolve feature URIs** or feature names, and `get_offline_features()` to perform the feature retrieval (point-in-time join) given an observation dataset.
    
*   **Azure ML Studio – Feature Store UI**: In the Azure ML Studio, the **Features** section (if enabled) allows users to browse feature stores, feature sets, and feature definitions. This UI helps in discovering which features are available and viewing their metadata.
    
*   **Feature Retrieval Components**: Azure ML provides built-in pipeline components for feature retrieval. For instance, there is an **offline feature retrieval component** that can be used in Azure ML pipelines to automatically join features with observation data. (In notebook scenarios, similar logic is executed via the SDK.)
    
*   **Azure Data Storage for Feature Store**: The feature store uses underlying storage (like Azure Data Lake Storage) to store offline feature data. When retrieving features, the data may be read from these stores. It’s useful to be aware of the storage connection – e.g. ensuring the compute doing retrieval has access to the feature store’s offline storage.
    
*   **Azure ML Feature Store Online Endpoint** (for completeness, though related to inference): After training, if online inference is needed, features can be served via an online feature store endpoint. While training mainly uses offline features, knowing that an online store exists for real-time scoring is part of feature store usage (not directly used to _train_ but relevant to deployment scenarios).
    

### Sub-subsection 2.2.5: Track model training by using MLflow

Key Knowledge, Concepts, and Tasks:

*   **Integrate MLflow tracking** into custom model training (scripts or notebooks) to record experiment metadata. This means initializing MLflow at the start of training and using it to log key information such as hyperparameters, metrics, models, and other artifacts during the run.
    
*   Use MLflow APIs in your code to **log parameters and metrics**: e.g., call `mlflow.log_param("param_name", value)` for hyperparameters or run settings, and `mlflow.log_metric("metric_name", value, step=epoch)` to record performance metrics (optionally at multiple steps or epochs).
    
*   Leverage **MLflow autologging** when appropriate: MLflow can automatically capture metrics, parameters, and models for certain machine learning frameworks (like TensorFlow, PyTorch, scikit-learn, etc.) by calling `mlflow.autolog()`. This can simplify tracking by automatically recording common training info.
    
*   Ensure MLflow is configured to use the Azure ML workspace’s tracking server. When running inside Azure ML (for example, on a compute instance or in a submitted job), MLflow is typically pre-configured to log to the workspace. If running outside, you might need to set the `MLFLOW_TRACKING_URI` to the Azure ML workspace. In most Azure ML notebook/job scenarios, simply using MLflow will log to the workspace experiment by default (the Azure ML SDK integrates with MLflow).
    
*   Confirm that each training run is being recorded as an **experiment run in Azure ML** with MLflow: e.g., after running training code, verify via Azure ML Studio or CLI that a run entry is created under your experiment name, containing the logged metrics/params. This enables you to compare runs.
    
*   Use MLflow to **log artifacts** from training: save output artifacts such as model files (using `mlflow.log_artifact()` or `mlflow.pytorch.log_model()` etc. for specific frameworks) so that the trained model and any relevant files (plots, etc.) are uploaded and associated with the run record.
    
*   Benefit from MLflow tracking to facilitate experiment management: with all runs tracked, you can query past runs (via MLflow API or Azure ML UI) to retrieve metrics, download models, and generally keep a history of model development, which is crucial for reproducibility and model selection.
    

Relevant Azure Features and Tools:

*   **MLflow Tracking API** – The MLflow Python library (`mlflow` package) used within notebooks or scripts to log metrics, parameters, and artifacts. Functions like `mlflow.start_run()`, `mlflow.log_metric()`, `mlflow.log_param()`, `mlflow.log_artifact()` are core tools for tracking.
    
*   **Azure Machine Learning Workspace (MLflow backend)** – Azure ML integrates MLflow as the backend for experiment tracking. The Azure ML Workspace acts as an MLflow tracking server (with experiment and run records stored in Azure). You typically do not need to set up a separate MLflow server; using MLflow inside Azure ML automatically logs to the workspace.
    
*   **Azure ML Studio – Experiments & Runs UI**: The interface in Azure ML Studio where you can see a list of experiments and their runs. Each run (logged via MLflow or AzureML SDK) will show logged metrics, parameters, artifacts, and output logs. This UI is a key tool to review what MLflow has recorded.
    
*   **Azure ML CLI / Python SDK for Run Tracking**: You can also use Azure ML’s CLI (`az ml run show`, `az ml run list`) or Python SDK (`MLFlowClient` or the Azure ML Experiment/Runs interfaces) to programmatically query run details that were logged via MLflow. This is useful for integrating run info into reports or for automation.
    
*   **MLflow Autologging Integrations**: While not Azure-specific, Azure ML environments support MLflow autologging. For example, if using TensorFlow or PyTorch in Azure ML, calling `mlflow.autolog()` will leverage those integrations. This reduces manual logging and is a feature of MLflow available in Azure ML.
    
*   **Azure ML Pipeline/Job integration with MLflow**: When you submit jobs or pipelines in Azure ML, you can still use MLflow inside them. Azure ML ensures that MLflow’s outputs are persisted. (For instance, if using an Azure ML ScriptRun or Command job, MLflow logs inside the script will appear in the run record.)
    

### Sub-subsection 2.2.6: Evaluate a model, including responsible AI guidelines

Key Knowledge, Concepts, and Tasks:

*   **Evaluate the trained model’s performance** on a hold-out test dataset (or validation data) using relevant metrics. Calculate quantitative metrics appropriate for the task: e.g., for classification models compute accuracy, precision, recall, F1-score, ROC-AUC; for regression models compute mean absolute error (MAE), mean squared error (MSE)/RMSE, R²; for forecasting, use metrics like MAPE, sMAPE, etc.
    
*   Generate **evaluation plots or confusion matrices** to qualitatively assess performance: for classification, produce a confusion matrix to see the breakdown of predicted vs actual classes (and possibly precision/recall per class); for regression, plot predicted vs actual values or residuals to inspect patterns in errors; for time-series, plot forecasts vs actuals.
    
*   Check for **overfitting or underfitting** by comparing performance on training data vs validation/test data. If a model shows much higher performance on training than on test, it may be overfitting. Use this insight to decide if the model is generalizing well or if it needs regularization or more data.
    
*   Apply **Responsible AI guidelines** during evaluation:
    
    *   **Fairness**: Evaluate model fairness across key subgroups. For example, if the data has sensitive attributes (like gender, ethnicity, age group), slice the test data by these attributes and compute metrics for each group to detect any disparity. This helps identify bias where the model may perform better for one group than another.
        
    *   **Transparency and Explainability**: Use model interpretability techniques to explain how the model arrives at its predictions. Compute **feature importance** scores (for tree-based models, use impurity or permutation importance; for complex models use SHAP values or LIME) to see which features are driving predictions. Ensure these make sense domain-wise and do not rely on spurious correlations.
        
*   Perform **error analysis** to find patterns in the model’s errors. Analyze the cases where the model predicts incorrectly or has large error: determine if there are common characteristics among those cases (e.g., all misclassified examples belong to a certain category or all high-error instances share a certain feature value range). This can highlight systematic issues or blind spots in the model.
    
*   Evaluate the model’s **robustness and reliability**: consider how the model might perform on data slightly outside the training distribution or with noise. While this may not be fully measurable with existing test data, it’s part of responsible evaluation to consider if the model could behave unexpectedly in certain scenarios and whether additional testing (stress testing or adversarial testing) is needed.
    
*   Summarize the evaluation findings and any **responsible AI concerns**: document if any subgroup bias was found, if any important feature influence seems problematic, or if the model’s performance is inadequate for certain segments. This documentation will guide potential remediation (like collecting more data for weak areas, applying bias mitigation, or choosing a simpler model for transparency) before deploying the model.
    

Relevant Azure Features and Tools:

*   **scikit-learn Metrics & Evaluation Tools**: Commonly used library in Azure ML notebooks for computing metrics (e.g., `sklearn.metrics.classification_report`, `confusion_matrix`, `roc_curve`, `mean_squared_error`, etc.) and plotting confusion matrices or ROC curves. (These are Python tools rather than Azure-specific, but they are typically used within Azure ML for model evaluation.)
    
*   **Azure Machine Learning Responsible AI Toolbox**: A suite of integrated tools in Azure ML for Responsible AI. Key components include:
    
    *   **Fairlearn** (Fairness Assessment): Provides metrics and visualization dashboards to compare model performance across groups and quantify fairness (e.g., disparity in accuracy or false positive rates). Azure ML can generate a Fairlearn dashboard for a model to help assess bias.
        
    *   **InterpretML** (Interpretability): Includes techniques like SHAP and LIME for explaining model predictions. Azure ML’s integration allows computing feature importance and individual prediction explanations, and can show an **Interpretation Dashboard** for models.
        
    *   **Error Analysis**: Azure’s Responsible AI package also offers an Error Analysis module that helps identify cohorts of data with high error rates (visualizing a tree of segments with error metrics). This is available via the Responsible AI dashboard, enabling systematic error pattern discovery.
        
    *   These tools can be used in notebooks (via `raiwidgets` or `responsibleai` SDK) or through Azure ML Studio’s Responsible AI dashboard (if the model is registered and an evaluation is run).
        
*   **Azure ML Studio – Model Evaluation UX**: In Azure ML, if you register a model and use the Responsible AI insights, you can generate an evaluation report. Azure ML Studio may provide visualizations like confusion matrix or metric charts for trained models (especially if using Designer or Automated ML, some charts appear). The **Responsible AI dashboard** can be launched in the Studio for a given model to interactively assess fairness and explanations.
    
*   **Azure ML Model Interpretability SDK**: Azure ML has had specific SDK support (like `azureml.interpret` and `azureml.contrib.fairness` in v1, and now consolidated in the `responsibleai` SDK) to produce interpretability insights (global and local feature importance) and fairness metrics. These SDK components are used to programmatically generate the data for RA insights which can then be visualized with RA widgets.
    
*   **Visualization and Logging Tools**: Using Matplotlib, Plotly, or built-in RA widget visualizations within notebooks to show evaluation results (confusion matrix plots, feature importance bar charts, fairness trade-off graphs). Azure ML notebooks support these visual outputs which can also be saved as artifacts.
    
*   **Azure ML Databases/Analytics for Data Exploration**: (Extended toolset) In some cases, large-scale error analysis might be done with Azure tools like Azure Data Explorer or by writing results to an Azure SQL/ADLS and querying. While not typical for basic exam scope, a data scientist might use Azure Data Explorer to analyze large log data or datasets for biases. (This ties into responsible data handling, but primary tools remain Fairlearn/InterpretML for model evaluation in Azure ML.)
    

## Subsection 2.3: Automate hyperparameter tuning
----------------------------------------------

### Sub-subsection 2.3.1: Select a sampling method

Key Knowledge, Concepts, and Tasks:

*   Understand the purpose of hyperparameter **sampling methods** in automated hyperparameter tuning: the sampling method determines how combinations of hyperparameter values are chosen from the defined search space for each trial run.
    
*   Know the supported sampling strategies in Azure ML and their characteristics:
    
    *   **Random Sampling**: Randomly selects values for each hyperparameter from the defined distributions. This method covers the search space stochastically and is useful for large or continuous search spaces. It’s not exhaustive but can find good solutions with fewer trials and is easy to parallelize. Results may differ between runs due to randomness (unless a fixed seed is set).
        
    *   **Grid Sampling**: Tries every possible combination of a specified set of values for hyperparameters (each hyperparameter is given an explicit list of values). This method is exhaustive and deterministic (same combinations each time), ensuring all corners of a small discrete search space are evaluated. However, it becomes infeasible if the search space is large because combinations grow exponentially, and it does not cover unseen values outside the grid.
        
    *   **Bayesian Sampling (Bayesian Optimization)**: Uses an intelligent, iterative approach to select the next set of hyperparameters based on previous trial results. It builds a surrogate model (e.g. Gaussian process) of the objective function. Bayesian sampling can find optimal or near-optimal hyperparameter values in fewer runs by focusing on promising areas of the search space. It involves more overhead per iteration and is not trivially parallel (often sequential or limited parallelism) but is sample-efficient.
        
*   Criteria for choosing a sampling method:
    
    *   Use **Grid** when the parameter space is very small and discrete or when you need reproducibility and thoroughness over a limited set of options.
        
    *   Use **Random** for larger search spaces or when each trial is cheap to evaluate; it’s simple and can run many trials in parallel, giving a broad search that often yields a good result without tuning overhead.
        
    *   Use **Bayesian** when trials are expensive and you want to converge to the optimum in fewer runs; suitable for smaller-scale tuning where intelligent selection can save resources, but less beneficial if you can simply afford many random trials or if parallel execution is a priority.
        
*   Recognize how Azure ML implements these:
    
    *   Random and Grid sampling in Azure ML will generate all combinations (grid) or a stream of random combinations (random) up front (random with a fixed seed would be reproducible).
        
    *   Bayesian sampling in Azure ML will require an **early termination** or iteration count to know when to stop; it updates after each completed run’s metric.
        
*   Be aware that all methods require the search space to be defined, but they use it differently (grid expects discrete values lists; random/bayesian can use distributions). Also know that random and Bayesian can handle continuous distributions naturally, whereas grid requires discretization into specific values.
    

Relevant Azure Features and Tools:

*   **Azure ML Hyperparameter Tuning (HyperDrive/Sweep)** – The Azure service that executes hyperparameter sweep experiments supporting random, grid, and bayesian sampling. It orchestrates multiple runs on compute targets according to the sampling method.
    
*   **AzureML SDK v1 – HyperDriveConfig**: In SDK v1, `HyperDriveConfig` uses a `sampling_algorithm` parameter or separate classes:
    
    *   `RandomParameterSampling` – class where you define a dictionary of param distributions for random search.
        
    *   `GridParameterSampling` – class with a dictionary of discrete values for grid search.
        
    *   `BayesianParameterSampling` – class for Bayesian optimization (v1 had this for HyperDrive to use Bayesian optimization service).
        
*   **Azure ML SDK v2 – Sweep Job**: In SDK v2 (azure.ai.ml), when configuring a hyperparameter sweep job (SweepJob), you specify the `sampling_algorithm` or just `sampling`:
    
    *   For example, `sampling=RandomSampling`, `GridSampling`, or `BayesianSampling` in the job configuration. The SDK v2 may not expose Bayesian yet if not fully supported, but assuming it does per exam syllabus.
        
*   **Azure ML CLI v2**: YAML specification for hyperparameter tuning jobs:
    
    *   In the YAML, under the sweep job definition, there’s a field like `sampling_algorithm: random|grid|bayesian` (or similar key) to choose the method.
        
*   **Azure ML Studio (UI)**: There isn’t a full GUI for designing HyperDrive sweeps in the Studio at this time (unlike AutoML which has a UI), but you can view the details of a sweep experiment once running:
    
    *   The **Experiment Run UI** will show the type of sampling being used and you can see child runs being created. In some Azure ML older interfaces (or Designer component), you might have limited UI for hyperparameter tuning with preset methods, but primarily code/CLI is used.
        
*   **Parallel Execution and Compute**: Tools/considerations for each method:
    
    *   For Random/Grid, Azure ML can launch many runs in parallel (up to the max\_concurrent\_jobs you set, limited by compute cluster nodes).
        
    *   For Bayesian, Azure ML often runs a few trials initially then subsequent ones sequentially or in small batches (since each batch depends on previous results). The service handles this logic internally. Compute target (AML Compute) is where these runs actually execute.
        
*   **Azure ML Experimentation Tracking**: Regardless of method, Azure ML will track each hyperparameter trial as a child run. Tools like Azure ML Studio or the SDK can be used to retrieve best run, etc. There are convenience methods (e.g. `HyperDriveRun.get_best_run()` in SDK v1) that are part of the tools to fetch results after sampling.
    

### Sub-subsection 2.3.2: Define the search space

Key Knowledge, Concepts, and Tasks:

*   Identify which **hyperparameters** of your model or training process should be tuned, and define a range or set of values for each – this collection of definitions is the hyperparameter **search space**.
    
*   For **continuous numeric hyperparameters** (e.g., learning rate, regularization strength, etc.), define a range and distribution:
    
    *   Use a **uniform distribution** over a range \[min, max\] if all values in the interval are equally likely.
        
    *   Use a **log-uniform (logarithmic) distribution** if the hyperparameter spans several orders of magnitude (common for parameters like learning rate or alpha, where 0.001 to 1.0 might be explored on a log scale).
        
    *   Use a **normal (Gaussian) distribution** centered at an expected good value if you have a prior belief of a likely optimum and want to explore around it (less common than uniform in broad searches).
        
    *   For Azure ML specifically, you might specify continuous distributions with functions like `uniform(min, max)`, `loguniform(min, max)`, or `normal(mean, sd)` in your search space definition.
        
*   For **integer hyperparameters** (e.g., number of layers, tree depth, batch size when treated discretely):
    
    *   Ensure the search space yields integer values. Azure ML allows discrete uniform or quantized distributions, e.g., `randint(min, max)` for a uniform random integer in a range, or `quniform(min, max, q)` which gives multiples of q in \[min, max\].
        
    *   Alternatively, define an explicit set of integers using a choice list if only specific values make sense.
        
*   For **categorical hyperparameters** or options (e.g., optimizer type {SGD, Adam, RMSprop} or a boolean flag):
    
    *   Use a discrete **choice list** of the possible values. Azure ML’s search space definition supports `choice([...])` to enumerate all allowed values (strings, bools, or even numeric if you prefer specific fixed values).
        
    *   Each choice is treated distinctly in sampling. Grid sampling will try each choice, random will pick among them randomly, Bayesian will also handle them but treats it like a discrete variable.
        
*   Define the search space carefully considering any **interdependencies or conditional parameters**: Azure ML’s basic search space does not natively support conditional logic (like “if optimizer = Adam, then learning\_rate range is...”), so if certain hyperparameters only apply in some cases, you may need to encode that logic inside your training script rather than the search space.
    
*   Keep the search space **bounded and reasonable**: extremely wide ranges can lead to many poor-performing trials or inefficient searches. Use domain knowledge to set sensible limits (for example, don’t search learning rate from 1e-10 to 1.0 flat; narrow it to 1e-4 to 1e-1 if you know typical values).
    
*   Ensure that the search space definition in Azure ML (via SDK or YAML) is correctly formatted:
    
    *   In SDK v1 (HyperDrive): you provide a dictionary to a ParameterSampling object, e.g., `{"learning_rate": uniform(0.001, 0.1), "batch_size": choice(16, 32, 64) ...}`.
        
    *   In SDK/CLI v2: within a Sweep job, you define `search_space` with each hyperparam name and an expression or list (the YAML might look like: `learning_rate: uniform(0.001, 0.1)`, `batch_size: [16, 32, 64]` for a choice).
        
*   Recognize that for **grid sampling**, the search space must be discrete (each hyperparameter defined by an explicit list of values). For **random/Bayesian**, you can use distributions or lists; if a list is given under random, it will randomly pick from the list.
    
*   Double-check that **all hyperparameters in the code** correspond to those in the search space and are properly consumed by the training script. (E.g., the script should read those hyperparameter values from arguments or environment so that the hyperparameter tuning actually affects the training behavior.)
    

Relevant Azure Features and Tools:

*   **Azure ML HyperDrive (SDK v1) Parameter Space Definition**: Using classes and functions from `azureml.train.hyperdrive`:
    
    *   Parameter distribution functions like `choice()`, `uniform()`, `loguniform()`, `normal()`, `randint()` are provided to easily define search spaces.
        
    *   These are used in conjunction with a ParameterSampling object to feed into HyperDriveConfig.
        
*   **Azure ML SDK v2 – SweepJob Search Space**: In the `azure.ai.ml` SDK v2, the Sweep job or command component uses a `search_space` parameter (often a dict in code or part of job YAML):
    
    *   Accepts distributions or list values. Possibly uses a similar syntax or `Distribution` classes (to be confirmed by SDK docs) – likely string expressions in YAML (e.g., `"uniform(0.0, 1.0)"`) or programmatic objects.
        
    *   The SDK v2 might use classes like `Choice(values=[])`, `Uniform(min_value, max_value)`, etc., or rely on passing strings. The exact usage aside, the concept is the same.
        
*   **Azure ML CLI v2**: Defining search space in a YAML file for hyperparameter tuning:
    
    *   The YAML uses a section like:
        
        yaml
        
        Copy
        
        `search_space:   learning_rate: uniform(0.001, 0.1)   batch_size: choice(16, 32, 64)   optimizer: choice(["sgd", "adam", "adamax"])`
        
        This is interpreted by Azure ML – no code needed, you just declare it and the service parses it.
        
*   **Azure ML Studio (UI)**: If using the visual interface (e.g., Azure ML Designer’s Hyperparameter Tuning module), the UI would provide fields to enter values or ranges for each hyperparameter. But for the exam, assume code/YAML-driven definitions. There isn’t a direct search-space editor in the main Studio interface outside Designer.
    
*   **Configurable Metrics**: Not directly part of search space, but related: ensure the training script logs the metric corresponding to hyperparameters. Azure ML relies on the metric to decide the outcome of each hyperparam combination. Tools like `azureml.core.Run` (v1) or MLflow (v2) are used in the script to log the metric.
    
*   **Validation of Search Space**: Azure ML will validate the search space on submission. If something is mis-specified (like a syntax error in a distribution or an unsupported type), it will throw an error. Testing the search space definition with the SDK (e.g. printing or dry-run) is a practice but not a tool per se; however, the Azure ML service is robust in reading these definitions.
    
*   **Conditional or Complex Spaces**: If needed, Azure ML doesn’t support them natively as a feature, so one uses custom logic in code. There are no separate tools in Azure ML to define conditional hyperparams aside from manually orchestrating separate tuning jobs.
    

### Sub-subsection 2.3.3: Define the primary metric

Key Knowledge, Concepts, and Tasks:

*   Choose the **primary metric** that the hyperparameter tuning process will optimize. This metric should reflect the objective of your model and is typically one of the evaluation metrics computed during model training.
    
*   For a given ML task, identify an appropriate metric:
    
    *   Classification examples: **Accuracy**, **AUC (Area Under ROC Curve)**, **F1-score**, **Precision**, **Recall**, etc., depending on what aspect of performance is most important (e.g., use AUC for imbalanced binary classification to focus on ranking quality, or F1 to balance precision/recall in certain contexts).
        
    *   Regression examples: **MSE (Mean Squared Error)** or RMSE, **MAE (Mean Absolute Error)**, **R² (Coefficient of Determination)**, etc.
        
    *   Forecasting examples: maybe **MAPE** or **sMAPE**, or they might reduce to MSE depending on implementation.
        
    *   The metric must be one that your training script can compute and log for each run.
        
*   Modify the training script or pipeline to **log the chosen metric** consistently:
    
    *   Ensure that at the end of each training run (or during it), the code outputs the primary metric value using Azure ML’s logging (e.g., `run.log()` in SDK v1 or MLflow logging in SDK v2). The name you log this metric under must match what you declare as the primary metric in the tuning configuration.
        
    *   For example, if your primary metric is accuracy, make sure your script logs `accuracy` (exact naming) so that HyperDrive/Sweep can pick it up.
        
*   Specify the **optimization goal** for the primary metric in the hyperparameter tuning configuration:
    
    *   Metrics like accuracy, F1, AUC should be **maximized** (higher is better).
        
    *   Metrics like error (MSE, MAE) should be **minimized** (lower is better).
        
    *   Azure ML needs to know this to compare runs properly. Typically, you provide both the metric name and whether to maximize or minimize.
        
*   Understand that the hyperparameter tuning service will use the primary metric to **rank runs and decide the best run** (and also to make decisions for early termination if that’s used). Only one primary metric is allowed for the optimization process, although you can log others for analysis.
    
*   Verify that the **scale of the metric** is appropriate for comparison:
    
    *   For example, if using a custom metric, ensure it’s something where “higher vs lower is better” is clearly set.
        
    *   If using cross-validation inside the training script, perhaps the script should log the mean metric as the primary value for that run.
        
*   (If applicable) be aware of how often the metric is evaluated in a single run:
    
    *   For shorter runs that produce one final metric, it’s straightforward (one final value).
        
    *   For longer training processes (say training for many epochs), you might log intermediate metrics per epoch. Azure ML hyperparameter tuning will, however, look at the final metric by default for each run (unless an early termination policy monitors intermediate values).
        
    *   If early termination is used, Azure ML might look at intermediate metrics (e.g., every N epochs) – in such cases, ensure that intermediate logging of the primary metric happens so the service has data points to work with.
        
*   Document which metric was primary in experiment results: later, when reviewing experiments, it’s important to remember what metric was optimized. This helps interpret why a particular hyperparameter set was chosen as best (it might not be “best” on another metric that wasn’t optimized, which is fine but should be understood).
    

Relevant Azure Features and Tools:

*   **Azure ML HyperDriveConfig (v1)** – has parameters like `primary_metric_name` and `primary_metric_goal` (where goal is "maximize" or "minimize"). For example: `primary_metric_name="accuracy", primary_metric_goal=PrimaryMetricGoal.MAXIMIZE`.
    
*   **Azure ML SweepJob (v2)** – in the job specification, the objective is defined typically as:
    
    yaml
    
    Copy
    
    `objective:   primary_metric: <metric_name>   goal: <Maximize/Minimize>`
    
    or programmatically via something like `objective=Objective(primary_metric_name="accuracy", goal=ObjectiveGoal.MAXIMIZE)` in SDK.
    
*   **Azure ML CLI v2** – YAML configuration for hyperparameter tuning includes the primary metric definition in the `objective` section. The user must fill metric name and goal appropriately.
    
*   **Training Script Logging (Azure ML integration)**:
    
    *   Using the Azure ML **Run context (SDK v1)**: e.g. `run = Run.get_context()` then `run.log(metric_name, value)`.
        
    *   Using **MLflow (SDK v2)**: e.g. `mlflow.log_metric(metric_name, value)`.
        
    *   These tools ensure that the metrics show up in Azure ML runs. Azure ML will look for the metric by name in the run’s reported metrics.
        
*   **Azure ML Studio – Experiment Run Details**: Once runs are executed, in the Azure ML UI you can see each run’s metrics. The primary metric might be highlighted or used for the chart that compares runs (particularly in hyperparameter tuning runs, Azure ML often shows a chart of primary metric vs. iteration or so).
    
*   **Azure ML Analysis Tools**:
    
    *   After tuning, you might use the SDK to fetch the best run: e.g., `hyperdrive_run.get_best_run_by_primary_metric()` in SDK v1, which uses the primary metric defined to sort runs.
        
    *   Or in Studio, the runs table for a sweep can be sorted by the primary metric column to see the best easily.
        
*   **Common Metrics Support**: Azure ML doesn’t limit which metric name you use (it’s arbitrary string matching), but if you use Automated ML or certain components, they have predefined metrics. In custom tuning, it’s free-form. The tools to compute those metrics (scikit-learn, etc.) are up to you to include in the environment.
    
*   **Consideration**: If using custom metrics or multiple metrics, Azure ML has no direct tool to optimize multiple metrics simultaneously (no multi-objective optimization in HyperDrive). You’d pick one as primary. Tools like **Azure ML metrics logging** are there to log all, but optimization is single-metric.
    

### Sub-subsection 2.3.4: Define early termination options

Key Knowledge, Concepts, and Tasks:

*   Understand the purpose of **early termination (early stopping) policies** in hyperparameter tuning: these automatically stop poorly performing runs before completion, to save time and computational resources, based on interim results.
    
*   Know the types of early termination policies supported in Azure Machine Learning and how each works:
    
    *   **Bandit Policy**: Stops runs that are significantly worse than the best run so far. You configure a slack (tolerance) and an evaluation interval. For example, a bandit policy might say: after at least N iterations (or N seconds) of a run, if the run’s primary metric is worse by more than a slack amount (or percentage) compared to the best metric achieved so far across all runs, then terminate that run. This requires the run to report the primary metric periodically (e.g., after each epoch).
        
    *   **Median Stopping Policy**: Stops a run if its performance is below the median performance of the runs completed so far at the same point in time (same iteration count). Concretely, at each evaluation interval, it looks at the primary metric of the run and compares it to the median of the primary metric from all runs that have finished that interval. If the run’s metric is less favorable than the median, the run is terminated. This assumes multiple runs are started around the same time and have metrics reported at similar intervals.
        
    *   **Truncation Selection Policy**: Cancels a certain percentage of the worst runs at each evaluation interval. For example, you might specify a truncation policy with 20%: that means at each checkpoint, the bottom 20% of runs (based on primary metric) will be stopped, allowing only the top 80% to continue. This policy needs enough runs in progress to rank them.
        
*   Configure the chosen policy in the hyperparameter tuning setup:
    
    *   Decide on the **evaluation interval** (could be in terms of iterations/epochs or time). For example, evaluate every 1 epoch or every 5 epochs, or every fixed time slice. The runs must log the metric at least at that frequency.
        
    *   Set the **delay or warm-up**: often policies have a delay parameter (e.g., don’t apply the policy until a run has executed a minimum number of iterations or a minimum amount of time). This ensures that every run gets a fair chance to start and produce initial results before potential termination (to avoid cutting off all runs prematurely due to initial random conditions or startup overhead).
        
    *   Set the **specific thresholds**:
        
        *   Bandit: slack amount or slack factor (e.g., allow 10% worse than best run’s metric to continue).
            
        *   Median: usually no extra parameter besides interval (it implicitly uses median).
            
        *   Truncation: the fraction of runs to kill each round.
            
    *   Example: A bandit policy might be configured as “Slack = 0.2 (20%), evaluation\_interval = 1 epoch, delay\_evaluation = 5 epochs” meaning a run’s metric can be at most 20% worse than the best run’s metric at the same point; start applying this after 5 epochs have completed, and check every epoch thereafter.
        
*   Understand trade-offs of early stopping:
    
    *   If too strict or too early, you might terminate runs that could later improve (some algorithms have slower start). For instance, a deep learning model might start with a high loss but then rapidly improve; an early stop could wrongly terminate it if not configured with a proper delay or slack.
        
    *   If too lenient, you might not save much time because most runs will complete regardless of poor performance.
        
    *   The goal is to save resources by not finishing runs that are unlikely to beat the best.
        
*   Recognize that early termination is especially useful when each training run is long or expensive, and when intermediate results are indicative of final performance.
    
*   Ensure that the training script is logging the primary metric **frequently** enough for the early termination to make decisions. Without periodic metric reporting (like per epoch or at least a few times during training), the early stopping policy won’t have data to act on.
    
*   Note that early termination is optional in hyperparameter tuning; you can run without it (letting all runs finish). But using it can drastically cut down on total time if many hyperparameter configurations are clearly suboptimal early on.
    
*   Be aware of Azure ML’s implementation:
    
    *   The service (HyperDrive or Sweep) monitors runs and will send a cancel signal to those runs that meet the stop criteria. Those runs will transition to a Completed state with status indicating "Cancelled" or "Early stopped".
        
    *   The best run and others continue normally. Ensure your code can handle a sudden termination (usually not an issue; Azure ML will just stop the process).
        
*   After experiment, check how many runs were terminated early. This gives insight into how strict the policy was and if it was effective.
    

Relevant Azure Features and Tools:

*   **AzureML HyperDrive (v1) EarlyTerminationPolicy**:
    
    *   Classes in `azureml.train.hyperdrive` such as:
        
        *   `BanditPolicy` – parameters: slack\_amount or slack\_factor, evaluation\_interval, delay\_evaluation.
            
        *   `MedianStoppingPolicy` – parameters: evaluation\_interval, delay\_evaluation.
            
        *   `TruncationSelectionPolicy` – parameters: truncation\_percentage, evaluation\_interval, delay\_evaluation.
            
    *   These are passed to HyperDriveConfig via the `policy` argument.
        
*   **Azure ML SDK v2 Sweep Job Early Termination**:
    
    *   Likely uses a unified field like `early_termination` in the SweepJob configuration, where you can specify the type and settings.
        
    *   In YAML (CLI v2), you might see something like:
        
        yaml
        
        Copy
        
        `early_termination:   type: MedianStopping   evaluation_interval: 1   delay_evaluation: 5`
        
        or for Bandit:
        
        yaml
        
        Copy
        
        `early_termination:   type: Bandit   evaluation_interval: 1   delay_evaluation: 5   slack_factor: 0.2`
        
        (Exact syntax might differ, but conceptually this).
        
    *   The SDK v2 likely has corresponding Python objects or uses the same classes under the hood.
        
*   **Azure ML CLI v2** – supports configuring early termination in the hyperparameter sweep YAML as shown above.
    
*   **Azure ML Studio – Run monitoring**:
    
    *   In the experiment UI, you can observe runs being marked as terminated by the policy. Azure ML might label them accordingly. The best run’s status remains Completed, while stopped ones might show as Canceled with an explanation in logs.
        
    *   There isn’t an interactive way to tweak early stopping via UI once running (must be set before).
        
*   **Logs and Debugging**:
    
    *   Azure ML will output info in the HyperDrive or sweep logs about applying policies. For example, you might see messages like “Run X terminated by BanditPolicy, metric X below threshold relative to best run”.
        
    *   This helps to confirm the policy is in effect. No separate tool, but logging is part of Azure ML’s service.
        
*   **Parallel/Adaptive Nature**:
    
    *   Tools-wise, early termination works in conjunction with the scheduler of HyperDrive. For Bayesian sampling, early termination can still be used but Bayesian itself is somewhat sequential. For random/grid, early stopping can significantly prune the search.
        
    *   Azure ML takes care of coordinating this – as a user, you just see fewer runs fully finishing. The `HyperDriveRun` object (v1) or the sweep job result (v2) can show how many runs were completed vs terminated.
        
*   **Testing Policies**: Although not an Azure service, as a practice you might simulate a smaller experiment to ensure your metric reporting and policy react as expected. The Azure ML tools don’t provide a simulator, but one can examine one training run’s metric trajectory to choose sensible policy parameters.
    
*   In summary, Azure ML’s hyperparameter tuning toolset integrates early termination as an optional feature – you configure it, and the service’s backend (with the above classes or YAML settings) handles enforcement.
    

## Section 3: Train and deploy models
==================================

## Subsection 3.1: Run model training scripts
------------------------------------------

### Sub-subsection 3.1.1: Consume data in a job

Key Knowledge, Concepts, and Tasks:

*   Understanding how to specify and consume input data for an Azure ML training job (local files, Azure Blob/ADLS paths, Azure ML datastores, or registered data assets)
    
*   Using Azure Machine Learning datastores to securely connect to data sources and referencing them in jobs (mounting or downloading data from blob storage, data lakes, etc.)
    
*   Defining job inputs in the job configuration (via Azure ML CLI/SDK) with appropriate data types (`uri_file`, `uri_folder`, `mltable`) pointing to the dataset location
    
*   Differentiating input delivery modes: read-only mount vs. download vs. direct access, and choosing the optimal mode based on data size and read/write needs
    
*   Configuring identity for data access in jobs (using user identity passthrough or managed identity of the compute) when accessing secure or private data sources
    
*   Ensuring the training script is written to read from the provided input path (Azure ML will mount or copy data to a path like `/mnt/inputs/...` for the job to consume)
    

Relevant Azure Features and Tools:

*   **Azure ML Datastores** – workspace data connections to Azure storage services (Blob, ADLS) used to reference data in jobs
    
*   **Azure ML Data Assets** – versioned data registrations (e.g., datasets or MLTable) that can be passed as inputs to jobs by name
    
*   **Azure ML CLI v2** – job YAML `inputs` section (with fields like `path`, `type`, `mode`) to configure data inputs; commands like `az ml job create --inputs`
    
*   **Azure ML Python SDK (v2)** – `azure.ai.ml` classes such as `Input` and enums for `InputOutputModes` (e.g., `mount`, `download`) to programmatically set up job data inputs
    
*   **Azure ML Studio (Data)** – visual interface to create/manage datastores and data assets, which can then be consumed in jobs
    
*   **Identity configurations for jobs** – using `UserIdentity` or `ManagedIdentity` in job definitions to handle authentication to data sources without embedding secrets
    

### Sub-subsection 3.1.2: Configure compute for a job run

Key Knowledge, Concepts, and Tasks:

*   Selecting an appropriate compute target for the training job (e.g., local vs. cloud): understanding Azure ML managed computes like compute clusters vs. single-node compute instances
    
*   Knowledge of Azure ML Compute Cluster (AmlCompute) for scalable training on multiple VMs or larger hardware, versus Compute Instance for development or lightweight jobs
    
*   Specifying the compute target in the job configuration (e.g., setting `compute: azureml:<compute-name>` in a job YAML or using `compute_name`/`compute` parameter in SDK)
    
*   Choosing VM SKU types that match the job requirements (CPU machines for classical ML, GPU machines for deep learning; ensuring the SKU has sufficient memory/CPU/GPU for the workload)
    
*   Understanding how Azure ML allocates resources: jobs on AmlCompute may queue until the cluster nodes are available; clusters can auto-scale within min/max node limits
    
*   (If applicable) Configuring multi-node or distributed training settings – e.g., specifying number of nodes or processes for a job if using MPI/Horovod, and ensuring the compute target can accommodate that
    
*   Awareness of compute quota and region: ensuring the workspace has available quota for the chosen compute SKU and that the compute is in the same region as the workspace for the job to run
    

Relevant Azure Features and Tools:

*   **Azure ML Compute Clusters** – managed VM scale sets for training jobs (configurable in Azure ML Studio or via CLI/SDK, referenced by name in job configs)
    
*   **Azure ML Compute Instances** – single VM environments primarily for interactive use or as a job target for smaller experiments
    
*   **Azure ML CLI** – commands to create/manage compute (`az ml compute create`, `az ml compute update`) and usage in job YAML (`compute: azureml:<cluster-name>`)
    
*   **Azure ML Python SDK** – using MLClient to work with compute (e.g., `ml_client.compute.get("<name>")`) and specifying the compute in job submissions (`command(..., compute="<name>")`)
    
*   **Azure ML Studio (Compute section)** – GUI to create and monitor compute resources, adjust cluster sizes, view statuses of compute targets
    
*   **Attached Compute Targets** – knowledge of attaching external computes (like Azure Arc-enabled Kubernetes or Databricks) if needed, though primary focus is on Azure ML managed compute for training jobs
    
*   **(Optional) Azure ML Serverless Compute** – understanding that Azure ML can run jobs on a serverless compute (managed on-demand) for small workloads, without pre-provisioning a cluster (if supported in current version)
    

### Sub-subsection 3.1.3: Configure an environment for a job run

Key Knowledge, Concepts, and Tasks:

*   Understanding Azure ML environments as the runtime definition for jobs (encapsulation of OS, Python packages, libraries, and settings needed to execute the training script)
    
*   Utilizing curated (built-in) environments vs. custom environments: curated environments come pre-configured with common frameworks (TensorFlow, PyTorch, Scikit-learn, etc.), while custom environments allow specifying exact dependencies
    
*   Defining an environment in job configurations: referencing a registered environment by name:version, or embedding an inline environment spec (conda YAML or Docker image) in the job YAML/SDK
    
*   Including all necessary Python packages and versions that the training code requires (e.g., data processing libraries, ML frameworks) to ensure the job runs successfully on the compute target
    
*   Managing environment consistency and reproducibility: versioning environments so that successive runs use the same setup, and updating environments when dependency changes are needed
    
*   Understanding that environments can specify base Docker images, custom Docker build steps, environment variables, and software settings (like CUDA versions for GPU support)
    
*   Recognizing that using Azure ML environments helps avoid “it works on my machine” issues by providing a controlled, repeatable setup for training runs
    

Relevant Azure Features and Tools:

*   **Azure ML Environment (workspace asset)** – an Azure ML resource representing a Docker environment; can be created from a conda YAML or Dockerfile and reused by name
    
*   **Curated Environments** – Azure ML-provided environment definitions (e.g., `"AzureML-sklearn-1.0-ubuntu20.04-py38-cpu"` or other frameworks) that are optimized and cached for quick startup
    
*   **Azure ML CLI** – support for environment YAML definitions and registration (`az ml environment create -f environment.yml`), and referencing environments in job YAML (`environment: azureml:<env-name>:<version>`)
    
*   **Azure ML Python SDK** – `azure.ai.ml.entities.Environment` class to programmatically create or load environments, and ability to set an Environment object on a command/job definition
    
*   **Azure ML Studio (Environments UI)** – interface to view available environments, their Docker details, and create new environments by specifying conda packages or docker images
    
*   **Package Dependency Files** – conda environment YAML or `requirements.txt` files used to specify environment content; Azure ML can build environments from these specifications
    
*   **Docker Support** – ability to bring a custom Docker base image (with preinstalled packages) in an environment definition for specialized requirements
    

### Sub-subsection 3.1.4: Track model training with MLflow in a job run

Key Knowledge, Concepts, and Tasks:

*   Integrating MLflow tracking into Azure ML training jobs to record experiment metrics, parameters, and outputs (Azure ML uses MLflow as the underlying tracking mechanism for jobs)
    
*   Enabling and using MLflow **autologging** for popular ML libraries (e.g., `mlflow.autolog()` for frameworks like sklearn, TensorFlow, PyTorch) so that training metrics and model artifacts are automatically logged
    
*   Manually logging custom metrics, parameters, and artifacts from within training code using MLflow APIs (`mlflow.log_metric()`, `mlflow.log_param()`, `mlflow.log_artifact()`, etc.) for complete experiment tracking
    
*   Logging the trained model with MLflow (e.g., `mlflow.sklearn.log_model()` or using `mlflow.log_artifacts()` for custom model files) to record the model in a standardized format (including MLmodel metadata)
    
*   Knowing that Azure ML automatically sets up the MLflow tracking URI for the job (pointing to the workspace’s experiment tracking store) – every Azure ML job run corresponds to an MLflow run
    
*   Verifying and analyzing tracked information after the run: viewing run metrics, charts, parameters, and artifacts in Azure ML Studio (under the experiment or job run details)
    
*   Utilizing MLflow Tracking Client or Azure ML SDK after the run to query or retrieve run results programmatically (for example, fetching the run by ID and reading logged metrics or downloading artifacts)
    

Relevant Azure Features and Tools:

*   **MLflow Library** – used within training scripts to log metrics (`mlflow.log_metric`), parameters (`mlflow.log_param`), and models (`mlflow.<framework>.log_model` or `mlflow.pyfunc.log_model`)
    
*   **Azure ML – MLflow Integration** – the `azureml-mlflow` package ensures that MLflow is configured to log to the Azure ML workspace (no custom MLflow server needed; uses workspace as backend)
    
*   **Azure ML Studio (Experiments/Jobs)** – provides UI to inspect MLflow-tracked results: metrics charts over epochs, parameters list, output files, and registered models from runs
    
*   **Azure ML CLI** – commands like `az ml job show -n <job_name>` display run metrics and statuses (reflecting MLflow logs), and `az ml job download` to get artifacts logged via MLflow
    
*   **Azure ML Python SDK** – `MLClient` to list or get job runs; ability to use `mlflow.tracking.MlflowClient` pointing to Azure ML to search runs or register models from runs
    
*   **MLflow Autologging** – integration in Azure ML curated environments often includes MLflow, so calling `mlflow.autolog()` will automatically capture training metrics and model without extensive manual logging
    
*   **Azure ML Metrics & Monitoring** – Azure ML experiments use MLflow under the hood, so any MLflow-compatible tools or the Azure ML UI can be used to monitor training progress in near real-time
    

### Sub-subsection 3.1.5: Define parameters for a job

Key Knowledge, Concepts, and Tasks:

*   Parameterizing training jobs to make them flexible: understanding how to define **input parameters** (like hyperparameters or config options) that can be passed to the training script at runtime
    
*   Modifying the training script to accept command-line arguments (e.g., using Python’s `argparse` to define arguments such as `--learning-rate`, `--batch-size`, etc.) so that values can be injected when the job runs
    
*   Specifying parameter values in the Azure ML job submission configuration:
    
    *   In YAML or SDK, using an `inputs` or `parameters` field for primitive types (string, integer, boolean, number) to pass values
        
    *   Incorporating those parameters into the job’s command line (e.g., `command: python train.py --lr ${{inputs.learning_rate}}`)
        
*   Differentiating between **data inputs** and **parameters**: data inputs are typically file or dataset references, while parameters are scalar values that modify how the code runs
    
*   Using Azure ML CLI `--set` or job create parameters to override defaults at submission (for instance, setting different hyperparameter values without changing the YAML or code)
    
*   Defining default values for parameters (either in the script or component definition) for convenience, and validating parameter ranges or types within the script if necessary
    
*   In pipeline scenarios, declaring pipeline-level parameters or component inputs (e.g., a pipeline can have a float input for learning rate that gets passed into the training component), allowing one pipeline definition to be reused with different settings
    

Relevant Azure Features and Tools:

*   **Azure ML Job YAML (v2)** – support for parameterized inputs: define inputs with types like `integer`, `number`, `string`, etc., and reference them in the command section using `${{inputs.<param_name>}}`
    
*   **Azure ML Python SDK** – when constructing a Command or Pipeline job, the ability to define inputs (via `Input` class for data or directly as function arguments for primitive types in @dsl pipelines) and pass values when submitting (`job = pipeline_job( param1=VALUE )`)
    
*   **Azure ML CLI** – the `az ml job create` command allows overriding inputs on the fly using `--set inputs.<name>=<value>` (or in pipeline submission, `--set jobs.<step>.inputs.<name>=...`)
    
*   **Azure ML Studio** – for pipeline jobs, a UI to input parameter values before running the pipeline (each defined pipeline input appears in the interface for user-specified values)
    
*   **Component Interface (Azure ML Component YAML)** – in custom components, listing parameters under `inputs` with a primitive type enables those to be treated as parameters when the component (or pipeline) is executed
    
*   **Hyperparameter Tuning (HyperDrive)** – although a separate feature, understanding parameters is foundational; tuning jobs vary parameter inputs automatically within defined search spaces (this ties in with how parameters are passed to the training job)
    

### Sub-subsection 3.1.6: Run a script as a job

Key Knowledge, Concepts, and Tasks:

*   Packaging and submitting a standalone training script to run on Azure ML as an experiment, rather than running locally, for improved reproducibility and scalability
    
*   Preparing the script and working directory: ensure all necessary code (training script and supporting files) are in a project folder that Azure ML will upload to the compute target
    
*   Creating an Azure ML job definition for the script:
    
    *   Specify the entry script name and arguments (e.g., `python train.py --arg value`)
        
    *   Define the compute target, environment, and any inputs (data or parameters) needed
        
    *   Optionally set up output directories (Azure ML by default will handle outputs in `./outputs` or as named outputs)
        
*   Submitting the job via CLI (`az ml job create`) or SDK (`ml_client.jobs.create_or_update`), and understanding that this triggers the Azure ML service to schedule and run the script on the chosen compute
    
*   Monitoring the job run: the job will have a unique run ID; being able to check status (Queued/Running/Completed/Failed) and view live logs or wait for completion
    
*   Handling outputs and artifacts: knowing that anything written to the designated output directories or logged via MLflow will be persisted and available after the run (in Azure ML workspace storage or artifact location)
    
*   Recognizing the isolation of the job run: the script runs in a clean environment on the remote compute, so any needed context (data, env variables) must be provided through the job config – you cannot rely on local runtime state
    

Relevant Azure Features and Tools:

*   **Azure ML CLI (Jobs)** – using YAML job definitions (`command` jobs) that specify code, environment, compute, inputs, and the command line to run the script; then `az ml job create -f job.yaml` to submit
    
*   **Azure ML Python SDK** – constructing a job with the `command()` function or `CommandJob` class (defining script, code path, etc.), and submitting via `MLClient`
    
*   **Azure ML Studio – Jobs** – a section where submitted jobs are listed; you can view job details, logs, metrics, and re-run or clone jobs (note: initial job submission is typically via code or CLI, not UI, but monitoring is via Studio)
    
*   **Azure ML VS Code Extension** – allows submitting an Azure ML run directly from VS Code, converting a local script into a remote run (using a `.runconfig` or job definition under the hood)
    
*   **ScriptRunConfig/Experiment (SDK v1)** – older constructs (deprecated) where you configure a script run; understanding may help but SDK v2’s command job is the current approach
    
*   **Job Outputs/Artifacts** – concept of output data or model registration: e.g., specifying `outputs` in job YAML for data or model, or using MLflow inside the script to output a model artifact that Azure ML can later register or deploy
    

### Sub-subsection 3.1.7: Use logs to troubleshoot job run errors

Key Knowledge, Concepts, and Tasks:

*   Identifying where to find execution logs for a failed or completed job run to diagnose issues (e.g., initialization logs, stdout/stderr from the training script, and any system logs)
    
*   Understanding Azure ML’s logging structure: common log files include `stdoutlogs.txt` (standard output), `stderrlogs.txt` (errors), `logs/azureml/` (setup and infrastructure logs), and component-specific logs for pipeline steps
    
*   Accessing logs through Azure ML Studio by navigating to the job’s **Outputs + logs** section, which provides direct viewing/downloading of logs and error messages
    
*   Using Azure ML CLI/SDK to retrieve logs:
    
    *   Streaming logs in real time while the job runs (e.g., `az ml job stream` for a running job to watch progress and see any errors immediately)
        
    *   Downloading logs after the fact (`az ml job download`) to inspect all log files locally or using `MLClient.jobs.download()` in SDK
        
*   Analyzing typical errors from logs:
    
    *   Package or module import failures (environment not having a needed library)
        
    *   Data access issues (paths not found or permission denied errors if data isn’t mounted or accessible)
        
    *   Script bugs (Python exceptions, stack traces visible in stderr)
        
    *   Resource issues (out-of-memory errors, GPU device errors, etc., possibly noted in the logs)
        
*   Applying troubleshooting steps based on log info: e.g., if logs show a missing package, update the environment; if data path is wrong, correct the input configuration; if code has an exception, fix the bug and resubmit
    
*   (Optionally) Utilizing Azure’s broader logging and monitoring ecosystem for advanced scenarios: sending logs to Azure Log Analytics or enabling Application Insights (for online endpoints) – though for training jobs, the primary method is via job logs in workspace storage
    

Relevant Azure Features and Tools:

*   **Azure ML Studio – Job Logs UI** – convenient in-browser viewing of logs like console output and error stream for each run, and summary of error if run failed (includes exit codes, error messages)
    
*   **Azure ML CLI** – `az ml job stream -n <job_name>` to tail live logs of a running job in the terminal; `az ml job download -n <job_name> --output-dir <local_folder>` to fetch all logs once the job has finished
    
*   **Azure ML Python SDK** – methods to get logs programmatically, e.g., `ml_client.jobs.stream(name=...)` or using the `Run` object (in SDK v1, `run.get_details_with_logs()`) to collect logs for analysis
    
*   **Storage Account (workspace default storage)** – behind the scenes, all logs are stored in Azure Blob Storage under the workspace’s container (in a path like `azureml/job-history/<job-id>/logs/`), which advanced users could access if needed
    
*   **Azure Monitor / Log Analytics** – can be configured for Azure ML but mainly for operational telemetry; not typically required for basic job troubleshooting, but could aggregate logs across runs or send alerts on failures
    
*   **Common Error Reference** – Azure ML documentation often provides error codes or common failure modes (e.g., `UserError` vs `SystemError`) which can be cross-referenced when an error appears in logs to understand root cause faster
    

## Subsection 3.2: Implement training pipelines
--------------------------------------------

### Sub-subsection 3.2.1: Create custom components

Key Knowledge, Concepts, and Tasks:

*   Understanding what an Azure ML component is: a reusable, self-contained step in a pipeline that encapsulates a piece of logic (for example, data prep, training, evaluation) with defined inputs and outputs
    
*   Creating a custom component definition from scratch:
    
    *   Writing the component specification (usually in a YAML file) which includes the component name, version, inputs/outputs definitions (with names and types), the command to execute, and the environment to use
        
    *   Preparing the code that the component will run (e.g., a Python script or command-line program) and ensuring it follows the contract (reads from the specified inputs and writes to the specified outputs paths)
        
*   Ensuring the component interface is clear: each input can be a data asset (uri\_file, uri\_folder, mltable, etc.) or a primitive parameter, and each output is typically a data artifact or model
    
*   Registering the component with Azure ML for reuse (optional): adding it to the workspace or a registry with a name and version so it can be easily referenced in pipeline jobs without redefining it each time
    
*   Testing the component in isolation if possible (by running it as a standalone Azure ML job or locally) to verify that it executes successfully given the inputs and produces the expected outputs
    
*   Understanding component versioning and maintenance: updating a component (e.g., code change or dependency change) should typically result in a new version so existing pipelines aren’t broken
    
*   Recognizing that components can be of different types (Python command components, pipeline components, etc.), but the most common is a **Command component** which runs arbitrary commands or scripts on a compute target
    

Relevant Azure Features and Tools:

*   **Azure ML Component YAML schema** – defines how to structure the component specification (`$schema`, `name`, `version`, `inputs`, `outputs`, `environment`, `command`, etc.)
    
*   **Azure ML Python SDK (v2) - Component class** – ability to create components via code, e.g., using the `command()` function or the `@component` decorator to turn a Python function into a component
    
*   **Azure ML CLI** – `az ml component create -f <component.yml>` to register a component in the workspace or in an Azure ML registry (making it discoverable and shareable)
    
*   **Azure ML Studio (Components)** – a section in Azure ML Studio where you can browse registered components (with their interface and versions), though authoring is typically done via code or YAML
    
*   **Source Code and Assets for Components** – e.g., a component can refer to a code folder or a URL (GitHub, etc.) for its code; Azure ML will snapshot that code when registering the component
    
*   **Azure ML Environment (for components)** – reference to an Azure ML environment in the component spec to define the runtime. This can be a curated or custom environment that includes all packages needed for the component’s code
    
*   **Built-in Components** – Azure ML provides some pre-built components (especially for data prep or feature store operations); while not “custom”, understanding exists but custom component creation is needed for bespoke logic
    

### Sub-subsection 3.2.2: Create a pipeline

Key Knowledge, Concepts, and Tasks:

*   Building an Azure ML pipeline (workflow) by orchestrating multiple components (steps) to accomplish an end-to-end machine learning process (for example: data ingestion → data preprocessing → model training → model evaluation)
    
*   Authoring pipelines using Azure ML SDK v2 (Python DSL) or YAML:
    
    *   In Python, using the `@dsl.pipeline` decorator or functional pipeline construction where you instantiate component objects and connect them
        
    *   In YAML, writing a pipeline job specification that lists each step under `jobs:` with references to component definitions (by name or inline) and how their inputs/outputs are wired
        
*   Setting pipeline inputs and outputs at the top level if needed (e.g., a pipeline might accept a data asset or a parameter which is then passed into one of the steps) to allow runtime customization
    
*   Establishing dependencies between steps implicitly by linking data: Azure ML will execute steps in the correct order based on data flow (you don’t have to manually specify an order, just the connections)
    
*   Ensuring each component in the pipeline has the required compute and environment context set – either defined in the component or overridden in the pipeline job
    
*   Validating the pipeline definition before running: all component references should be valid (existing in workspace or defined inline), input types should match output types they are connected to, and no required inputs are left unassigned
    
*   Saving or **publishing** pipeline definitions if needed (in v2, you typically just keep the pipeline job YAML or Python definition and run it, rather than a separate publish step as in v1)
    

Relevant Azure Features and Tools:

*   **Azure ML Python DSL (v2)** – using `azure.ai.ml.dsl` (decorators like `@dsl.pipeline`) and constructing pipeline objects by composing component functions; then submitting via `ml_client.jobs.create_or_update(pipeline_job)`
    
*   **Azure ML Pipeline Job YAML** – a JSON/YAML schema where multiple steps (jobs) are defined, each possibly referencing a component (via `component: azureml:<name>:<version>` or inline component spec); supports nesting pipelines as well
    
*   **Azure ML CLI** – `az ml job create -f pipeline_job.yml` to submit a pipeline job defined in a YAML; CLI can also validate the YAML structure against the schema before submission
    
*   **Azure ML Studio – Pipeline Designer** – a visual interface (drag-and-drop) to create pipelines by selecting components and connecting them; under the hood it creates a pipeline draft that can be run or exported
    
*   **Component Registry** – if components are registered in the workspace or an Azure ML Registry, the pipeline YAML/SDK can reference them easily without embedding code, facilitating reuse across pipelines and projects
    
*   **Data Binding and Pipeline Expressions** – the syntax (in YAML or SDK) to bind outputs to inputs, use pipeline parameters, etc. (e.g., `${{parent.inputs.pipeline_param}}` or `${{jobs.step1.outputs.out1}}` in YAML to refer to pipeline-level input or another step’s output)
    
*   **Parallelism and Concurrency** – understanding that by default independent steps run in parallel if possible; can also specify `depends_on` manually if a sequencing is needed without data dependency (not commonly needed if outputs/inputs are properly used)
    

### Sub-subsection 3.2.3: Pass data between steps in a pipeline

Key Knowledge, Concepts, and Tasks:

*   Connecting pipeline steps by making one step’s output the input of another, thereby creating a dependency and data flow:
    
    *   For example, Step 1 processes raw data and produces a cleaned dataset as output; Step 2 takes that cleaned dataset as an input for training
        
*   Defining outputs in component specifications (each output has a name and type, e.g., `output_folder` of type `uri_folder`) and ensuring the component code writes the intended data to the designated output path
    
*   Defining matching inputs in downstream components (e.g., an input of type `uri_folder` that will receive the path from the previous step’s output)
    
*   In pipeline definitions (Python or YAML), assigning one step’s output to another step’s input:
    
    *   In Python SDK: `step2.inputs.data = step1.outputs.processed_data`
        
    *   In YAML: `inputs: input_data: job_output_path: <step1_name>/<output_name>` or using the `${{jobs.step1.outputs.output_name}}` notation
        
*   Azure ML automatically handling data movement for linked inputs/outputs:
    
    *   The output data is stored in the workspace’s default storage (or datastore) and made available to the next step, typically via mounting or download as needed
        
    *   You don’t need to manually copy files between steps; the service manages passing the reference
        
*   Considering data formats and serialization: ensure the format the first step writes (CSV, Parquet, model file, etc.) is what the second step expects to read. The pipeline doesn’t interpret the content, just passes the location
    
*   Knowing that intermediate data can be large, so plan outputs deliberately (you can also use datastores with specific storage if needed for large data). Also, intermediate outputs can be optional or temporary – by default they are kept for lineage unless you specify otherwise
    
*   (Advanced) Using pipeline data caching: Azure ML may reuse a previous step’s output if the step is re-run with same inputs and caching enabled, which saves time by not recomputing data unnecessarily
    

Relevant Azure Features and Tools:

*   **Azure ML Component I/O** – component YAML definitions for outputs (using `Output` with type like `uri_folder`, `mltable`, etc.) and corresponding input definitions in other components
    
*   **Pipeline Job YAML linking** – syntax such as `${{jobs.stepA.outputs.out1}}` to pass a data reference; also `job_output_path` shorthand to connect steps within a YAML definition
    
*   **Azure ML Python SDK** – when building pipelines with the SDK, the component’s output is an object that can be directly assigned to another’s input attribute, leveraging the SDK’s type checking and linking under the hood
    
*   **Data movement under the hood** – Azure ML uses the workspace’s Blob Storage (or specified datastores) to store pipeline step outputs. The **DataStore** and **DataPath** APIs can be used to manage custom locations if needed
    
*   **Azure ML Studio – Pipeline Graph** – shows visually the connections (an output port of one node connected to input port of another). When hovering, it shows the data type being passed, confirming the linkage
    
*   **MLTable (Data asset)** – if using MLTable outputs/inputs, Azure ML ensures the output folder has an MLTable definition and the downstream step can consume it as a tabular dataset easily
    
*   **Pipeline Input/Output Artifacts** – final outputs of the pipeline can also be declared (e.g., a model output); similar concept to step outputs but at the pipeline level for end results, which can also feed into other workflows or be registered
    

### Sub-subsection 3.2.4: Run and schedule a pipeline

Key Knowledge, Concepts, and Tasks:

*   Executing a pipeline on demand: submitting the pipeline job (via CLI, SDK, or UI) which will run all steps in order on the specified computes. Monitoring pipeline execution just like any other job (with sub-run details for each step)
    
*   Scheduling pipelines for automated recurring runs:
    
    *   Setting up a schedule with a time-based trigger (using either a simple recurrence, e.g., “every Monday 8 AM”, or a cron expression for more complex schedules)
        
    *   Associating the schedule with a pipeline job definition (this can be a pipeline YAML or a reference to an existing pipeline job). Each trigger fires a new pipeline run
        
*   Ensuring pipeline inputs are configured for unattended runs: e.g., if the pipeline needs new data each run, the schedule might point to a periodically updated dataset, or include a parameter that changes (like a date range)
    
*   Using Azure ML’s internal scheduling (v2) vs. external schedulers: Azure ML v2 allows scheduling without publishing the pipeline. You can also orchestrate pipeline runs via external tools (like Azure Data Factory, GitHub Actions, etc.) if needed
    
*   Managing and modifying schedules: pausing or updating a schedule (for instance, to change frequency or update the pipeline version it points to), and disabling or deleting schedules when not needed
    
*   Understanding limitations of schedules: event-based triggers (like “on data arrival”) are not natively supported in v2 schedules – focus is on time-based scheduling. For event-based, an external service would need to call Azure ML
    
*   Considering pipeline versioning: if the pipeline definition changes (new components or logic), you might update the schedule to use the new YAML or job definition. Azure ML does not automatically version pipeline jobs; you maintain the definition that the schedule uses
    

Relevant Azure Features and Tools:

*   **Azure ML CLI** – scheduling commands and YAML:
    
    *   YAML schema for Schedule (including `trigger` with `type: recurrence` or `cron`, plus `create_job` pointing to a pipeline job YAML or a job name)
        
    *   CLI command `az ml schedule create -f schedule.yml` to register the schedule, and `az ml schedule list/show` to view schedules
        
*   **Azure ML Python SDK** – classes like `JobSchedule`, `RecurrenceTrigger`, `CronTrigger` to create schedules in code, e.g., `ml_client.schedules.create_or_update(job_schedule)`
    
*   **Azure ML Studio (UI for Pipeline scheduling)** – in pipeline job detail page, an option to **Create schedule** via a form (select recurrence pattern, start time, etc.) which creates a schedule behind the scenes
    
*   **Cron and Recurrence Expressions** – understanding the syntax for cron (if using cron trigger) vs simpler frequency/interval settings. The CLI/SDK allow both methods to express schedule frequency
    
*   **Azure ML Pipeline endpoints (v1)** – conceptually in SDK v1 one would publish a pipeline and then schedule it; in v2, publishing is optional. The schedule can directly reference a pipeline job YAML, making the process more straightforward
    
*   **External Orchestration** – mention that tools like Azure Data Factory or Azure Synapse pipelines can trigger Azure ML pipelines via REST API calls or linked service, as an alternative to Azure ML’s built-in scheduler (useful if coordinating with data processes)
    
*   **Monitoring Schedules** – once a schedule is set, each run is a normal pipeline job. You monitor those jobs through the Jobs list. The schedule itself can be viewed/edited via CLI or Studio (e.g., you might see next run time, last run status)
    

### Sub-subsection 3.2.5: Monitor and troubleshoot pipeline runs

Key Knowledge, Concepts, and Tasks:

*   Tracking the progress of an active pipeline run: viewing which steps have completed, which are running, and the overall pipeline status (running/succeeded/failed)
    
*   Using Azure ML Studio’s pipeline run interface:
    
    *   The graph view indicates each component’s status (color-coded or icons for running, completed, failed)
        
    *   The ability to click on each step to see its logs, outputs, and any error messages if it failed
        
*   Identifying failing step(s) in a pipeline:
    
    *   If one step fails, subsequent dependent steps are typically not run. The pipeline will be marked failed. Determining which step had the error is the first step to troubleshooting
        
    *   Examining that step’s logs (just like troubleshooting a single job) to find the cause (exception trace, resource error, etc.)
        
*   Checking data flowing between steps if issues arise:
    
    *   Verifying that the output of one step was produced as expected (correct files, format) and was accessible by the next step
        
    *   If a step output is not found or has wrong data, that could cause a downstream step to fail or produce wrong results
        
*   Utilizing the pipeline run details:
    
    *   The **Output+logs** section will be available for each step when you select it, as well as a high-level pipeline run log
        
    *   Viewing metrics logged per step (if steps log metrics via MLflow, those can be seen per step run) to ensure intermediate results make sense
        
*   Employing retry or rerun strategies:
    
    *   If a pipeline step is known to have intermittent issues (like transient data connection failures), consider adding a retry count in the component execution (Azure ML allows a `max_retries` setting in component specification)
        
    *   Using pipeline caching if appropriate to skip recomputation for steps that did succeed, when re-running after fixing an issue (ensuring the `force_rerun` flag is handled appropriately if using cached results)
        
*   Overall pipeline debugging: sometimes it’s useful to run steps in isolation to debug (by creating a temporary test job for a component) or insert debugging info (like logging shapes of data between steps). These are manual but help pinpoint pipeline issues
    

Relevant Azure Features and Tools:

*   **Azure ML Studio – Pipeline Run Graph** – primary tool for monitoring: shows a node graph with live status updates; clicking a node (step) shows its run info, logs, metrics, and outputs. The top-level pipeline run page shows overall status and a timeline of steps
    
*   **Azure ML CLI/SDK** – to get pipeline run status programmatically:
    
    *   `az ml job show -n <pipeline_job_name>` will show status and can list child run IDs for each step
        
    *   `az ml job list --parent-name <pipeline_job_name>` to list all step runs with their statuses
        
    *   SDK: `ml_client.jobs.get(<pipeline_job_name>)` and possibly `ml_client.jobs.list(parent_job_name=<pipeline_job_name>)` to iterate child runs; or using the MLflow tracking client to query by experiment/pipeline run ID
        
*   **Logs and Output Artifacts per step** – using the same log retrieval tools (CLI or SDK) but targeting the specific step run (each pipeline step is essentially a job with its own ID). E.g., `az ml job download -n <step_run_id>` for logs of a specific step
    
*   **Alerts/Notifications** – although not built-in to Azure ML, one could integrate with Azure Monitor to get alerts when a pipeline fails. Azure ML can send events to Event Grid (workspace events) that a pipeline run failed, which could trigger an email or other notification via Logic Apps
    
*   **Azure ML Pipeline caching** – a feature that can be enabled in pipeline components (using `@pipeline` settings or YAML) to reuse outputs from previous identical runs. Useful to know when troubleshooting, as it might skip a step if inputs unchanged – ensure you’re debugging the latest code if caching is on
    
*   **Responsible Logging** – ensuring each step produces enough logging to diagnose issues (for example, if a step reads a dataset, log how many records; if training, log training metrics). This isn’t an Azure feature per se, but a practice that aids in monitoring pipeline health and diagnosing problems
    

## Subsection 3.3: Manage models
-----------------------------

### Sub-subsection 3.3.1: Define the signature in the MLmodel file

Key Knowledge, Concepts, and Tasks:

*   Understanding the **MLflow model format**: when a model is logged with MLflow, it creates an artifact with a directory containing the model files and an `MLmodel` metadata file
    
*   Knowing what a **model signature** is: a specification of the model’s expected inputs and outputs (often in terms of schema or tensor shapes/dtypes). It typically includes column names and types for inputs (if dataframe-like input) and the type/shape of the output
    
*   The purpose of defining a signature: to document and enforce the correct input schema for the model during serving or inference. This helps catch mismatches (for example, wrong column order or missing features) and serves as formal model interface documentation
    
*   How to generate or define the signature when saving a model:
    
    *   Use example input data and the trained model to infer signature (e.g., `from mlflow.models import infer_signature; signature = infer_signature(example_input, example_output)`)
        
    *   Pass this signature to MLflow when logging the model (`mlflow.<framework>.log_model(..., signature=signature)`), so that it gets recorded in the MLmodel file
        
    *   Alternatively, manually construct a signature if needed (less common; usually infer\_signature covers it)
        
*   Ensuring the MLmodel file contains the signature and an input example (MLflow can also save a sample input as `input_example` for reference)
    
*   Recognizing how the signature is used later: during deployment, some serving tools can validate incoming payloads against the signature. Even if not enforced, it’s valuable for developers to know input requirements
    
*   **No code changes to the model itself** are needed for a signature – it’s metadata. The data scientist must remember to include it during model registration/logging. This is often part of a best practice for model management
    

Relevant Azure Features and Tools:

*   **MLflow’s infer\_signature and ModelSignature** – MLflow utility to automatically create a schema description of model input/output. E.g., `infer_signature(pandas_dataframe, model.predict(pandas_dataframe))`
    
*   **MLmodel file structure** – inside the MLflow model artifact, contains sections like `signature:` with `inputs: [...]` and `outputs: [...]` describing the data schemas, and `flavors:` describing how to load the model
    
*   **Azure ML integration** – Azure ML’s model registry stores MLflow models including their MLmodel file. The Azure ML Studio Model details page will show the schema if the signature is present (making it easier to see what inputs the model expects)
    
*   **Azure ML CLI/SDK (model registration)** – If using Azure ML to register a model that was created via MLflow, ensure the MLmodel file is included. If using `mlflow.register_model`, the signature goes along as part of the model artifact
    
*   **Model Validation** – (conceptual) At deployment time, Azure ML’s scoring server for MLflow models might utilize the signature for input validation. If not automatically, it’s still recommended to manually validate inputs against the signature in the scoring script
    
*   **Example Inputs** – alongside signature, MLflow allows logging an `input_example`. Azure ML model registry will keep this as well. This can be used in UI or by developers to quickly understand and test the model contract
    
*   **Responsible AI/Model Cards** – while not directly about signature, note that documenting input/output is part of responsible model documentation. The signature contributes to this by formally specifying the model’s expected features
    

### Sub-subsection 3.3.2: Package a feature retrieval specification with the model artifact

Key Knowledge, Concepts, and Tasks:

*   Understanding what a **feature retrieval specification** is in Azure ML context: a file (typically YAML) that lists the features used in model training, including which feature store and feature set they came from, and how to retrieve them (it’s like a recipe for pulling the same features for new data)
    
*   The need to include this spec with the model: when a model is trained using features from an Azure ML **Feature Store**, packaging the spec with the model ensures that:
    
    *   **Lineage tracking** is preserved – Azure ML can trace which feature sets and feature store contributed to the model (visible in model details/lineage graph)
        
    *   **Consistent inference** – the spec can be loaded at inference time to fetch the correct features for incoming data from an online feature store, ensuring the model gets the same inputs it was trained on
        
*   Tasks during training pipeline:
    
    *   Generate the feature retrieval spec after selecting features for training. This is done via the feature store SDK or component (for example, after pulling features for the training dataset, use `FeatureStoreClient.generate_feature_retrieval_spec` to create the YAML)
        
    *   Ensure the spec file (commonly named `feature_retrieval_spec.yaml`) is output by the training step and then copied into the model artifact directory (so it sits alongside model files like model.pkl, MLmodel, etc.)
        
    *   When logging or registering the model, include this file. If using MLflow, `mlflow.log_artifact("feature_retrieval_spec.yaml")` after saving the model, or place it in the same folder before `mlflow.log_model` so it gets picked up
        
*   Verifying that the final registered model in Azure ML has the spec file in its content (so that anyone fetching the model or deploying it will have access to the spec)
    
*   Knowledge that the spec file must be at the **root of the model artifact** and with the expected name, so that Azure ML can automatically recognize it for lineage (and some inference utilities might look for it by name)
    
*   Understanding that if the spec is not included, the model’s link to the feature store is lost – making it harder to reproduce or update features reliably. Always package the spec for feature store scenarios
    

Relevant Azure Features and Tools:

*   **Azure ML Feature Store** – the service that manages feature sets. The feature retrieval spec ties a model to specific features from the store (it’s generated using the Feature Store SDK in a training pipeline)
    
*   **Feature Store SDK (azureml-featurestore)** – provides methods like `FeatureStoreClient.generate_feature_retrieval_spec` and `FeatureStoreClient.resolve_feature_retrieval_spec` to create and use the spec
    
*   **Built-in Feature Retrieval Component** – Azure ML has a pipeline component that can output a feature retrieval spec together with a retrieved dataset, simplifying the inclusion of the spec in training workflows
    
*   **Model Artifact Management** – when using MLflow or Azure ML to log models, be sure to include additional files:
    
    *   MLflow allows logging extra files (artifacts) with the model
        
    *   Azure ML CLI `az ml model create --path` will include all files in the given path – so put the spec in the same folder as model files
        
*   **Azure ML Studio – Model Lineage** – once a model with a spec is registered, the Studio UI will show linked feature sets under the model’s lineage. Likewise, feature set pages will list models that were trained using them (if spec is present)
    
*   **Inference-time usage** – to actually use the spec in production, one would load it in the scoring script to know which features to query from an online feature store for new input data (requires Feature Store client and the spec file from model)
    
*   **Model Tags/Metadata** – although the spec is a file, sometimes you might also tag the model with relevant info (like feature store IDs or feature set versions) as metadata. However, having the spec file is the formal requirement for Azure ML to track lineage automatically
    

### Sub-subsection 3.3.3: Register an MLflow model

Key Knowledge, Concepts, and Tasks:

*   The process of **registering a model** that was trained and logged via MLflow into Azure ML’s model registry, so it becomes a named versioned asset independent of the run
    
*   Methods to register MLflow models:
    
    *   Using MLflow’s API: `mlflow.register_model(model_uri, name)` where `model_uri` could be something like `runs:/<run_id>/<artifact_path>` pointing to a model in an experiment run (or a local path, e.g., `file://...` if saved locally), and `name` is the desired model name in the registry
        
    *   This creates a model entry in Azure ML (since Azure ML is backing the MLflow registry when configured) with a new version number
        
*   Ensuring that MLflow is set to use Azure ML’s tracking URI so that `mlflow.register_model` actually targets the Azure ML workspace’s registry (when using Azure ML notebooks or jobs, this is often automatically set via `azureml-mlflow`)
    
*   Alternative Azure ML-centric ways: using Azure ML CLI or SDK to register the model:
    
    *   `az ml model create --name <name> --version <ver> --path <model_folder>` if you have the model files (including MLmodel) locally
        
    *   Or `MLClient.models.create_or_update(ManagedModel(...))` via SDK. However, if using MLflow, the MLflow API is straightforward and preserves lineage from the run
        
*   After registration, understanding the model will appear in the Azure ML Studio Model registry with the given name and a new version. It can be assigned additional metadata like description, tags at registration time or subsequently
    
*   The concept of **stages** in MLflow (Staging/Production) – Azure ML’s integration does not automatically enforce these, but you can still use `mlflow.register_model` and later update stage via MLflow Client if needed. Azure ML primarily organizes by versions rather than stages
    
*   Logging or capturing the run context: best practice is to register models from an experiment run so that lineage is tracked (Azure ML will know which run produced the model). If registering from a local file, consider manually recording provenance
    
*   Verifying registration success by querying the model registry for the model name and checking the latest version
    

Relevant Azure Features and Tools:

*   **MLflow Tracking URI** – ensure `mlflow.set_tracking_uri()` is pointing to Azure ML workspace (or use `azureml-mlflow` which auto-configures it when running in Azure ML context). The `mlflow.register_model` call uses this to know where the registry is
    
*   **MLflow Model Registry API** – functions like `mlflow.register_model`, `MlflowClient.create_registered_model`, `MlflowClient.create_model_version` for finer control. E.g., using `MlflowClient` if you need to add tags or descriptions at the time of registration
    
*   **Azure ML Model Registry** – the backend that stores model artifacts. After registration, use Azure ML Studio (Models blade) or `az ml model show -n <name> -v <version>` to see details. The artifact content (files) will include the MLflow model directory (with MLmodel, code, etc.)
    
*   **Azure ML CLI for models** – `az ml model create` or `az ml model register` (v1 CLI had register; v2 uses create) which is an alternative to MLflow. With MLflow, though, you often let Azure ML automatically handle model registration if you use the `mlflow.register_model` approach
    
*   **Azure ML SDK Model class** – not needed if using MLflow, but for completeness: one can register a model by creating a Model entity in SDK (providing path and metadata) and calling `ml_client.models.create_or_update()`
    
*   **Model Lineage in Azure ML** – if the model is registered from a run, Azure ML will link the model version to that run (and experiment) automatically. This is visible in Studio under model’s Run ID. Ensure your MLflow tracking context is an Azure ML run when logging and registering for this to happen
    
*   **Continuous Integration/Deployment** – note that in MLOps scenarios, one might programmatically register models as part of pipelines. Both MLflow and Azure ML CLI/SDK allow this. E.g., after a training job, a script could use MLflow to register the best model, which could then trigger a deployment pipeline
    

### Sub-subsection 3.3.4: Assess a model by using responsible AI principles

Key Knowledge, Concepts, and Tasks:

*   Evaluating a trained model for fairness, transparency, and reliability as part of Responsible AI practices before deployment or decision-making:
    
    *   **Fairness/Bias Assessment**: checking if model performance differs across groups (e.g., across genders, ethnicities, age groups if applicable) to detect potential bias. Requires selecting sensitive features and computing metrics like disparate impact, equal opportunity difference, etc.
        
    *   **Model Interpretability**: understanding how features contribute to individual predictions and overall model decisions. Techniques include feature importance, SHAP values for local explanations, and global explanation methods to rank feature influence
        
    *   **Causal Analysis (if applicable)**: analyzing cause-and-effect if you have causal relationships in data, to see if changes in certain features would significantly change outcomes (not always part of initial model assessment, but part of RAI toolbox)
        
    *   **Counterfactuals and What-if**: generating hypothetical scenarios (e.g., “if this input person were older, would the prediction change?”) to probe model decision boundaries and ensure they align with expectations
        
    *   **Model Performance Transparency**: beyond accuracy, looking at metrics like precision/recall by subgroup, error distribution, false positive/negative rates in different slices of data
        
*   Using Azure’s tools for Responsible AI:
    
    *   The **Fairlearn** package for fairness metrics and disparity visualization (Azure ML can produce a Fairness dashboard where you configure sensitive feature and compare metrics)
        
    *   The **Interpret-ML/SHAP** tooling for explanations (Azure ML’s interpretability SDK or the integrated Responsible AI Dashboard provides feature importance charts and individual prediction explanations)
        
    *   The **Responsible AI Dashboard** (RAI) in Azure ML, which consolidates fairness, explanations, error analysis, etc., into one interactive report. You generate it by computing all these insights (either via code or built-in Azure ML components)
        
*   Tasks include:
    
    *   Selecting the appropriate fairness metrics (e.g., demographic parity, equalized odds) and computing them on model predictions
        
    *   Generating an interpretability report (e.g., using SHAP values to see top features globally and per prediction)
        
    *   Reviewing these results to identify any red flags (e.g., model is less accurate for a certain group, or relies heavily on a feature that could proxy for a sensitive attribute)
        
    *   Documenting the findings as part of a model report or **Model Card**, and making decisions (e.g., retrain with more balanced data or exclude a problematic feature) based on these responsible AI assessments
        
*   Ensuring compliance with responsible AI guidelines: not deploying a model without this assessment if domain requires fairness (finance, healthcare, etc.), and using the tools to guide mitigations (like post-processing or pre-processing techniques if bias is found)
    

Relevant Azure Features and Tools:

*   **Azure ML Fairlearn Dashboard** – a component or wizard in Azure ML that uses the Fairlearn library; allows you to upload model predictions and sensitive feature values to visualize disparities and compute fairness metrics
    
*   **Azure ML Interpretability (SDK v1: azureml.interpret, SDK v2: integrated via Responsible AI Toolbox)** – provides integration with **SHAP** and **LIME** for explaining model behavior. E.g., `TabularExplainer` or directly using **SHAP** package for tree-based models
    
*   **Responsible AI Toolbox and Dashboard** – an open-source toolkit (raiwidgets, raimitigations) integrated into Azure ML. The **RAI Dashboard** in Azure ML can be generated via the `ResponsibleAIDashboard` component or by code (using `RAIInsights` object to accumulate model, data, and analyses, then `RAIInsights.create_dashboard()` to produce interactive UI)
    
*   **Azure ML Studio (Responsible AI)** – Azure ML Studio might allow viewing a Responsible AI dashboard if one is logged as an artifact (it can host an interactive dashboard for a logged RAIInsights package). Also, there are Azure ML Designer components for Responsible AI that output a dashboard HTML
    
*   **Fairlearn SDK** – use `fairlearn.metrics.MetricFrame` to compute group metrics and the visualization dashboard (`fairlearn.widget.FairnessDashboard`) to interactively analyze them (can be used in Jupyter notebooks and Azure ML notebooks)
    
*   **Azure ML Model Assessment Module** – in some Azure ML learning pipelines or AutoML, there are built-in result charts for fairness and explanations. For custom models, one uses the above tools explicitly
    
*   **AI Explanation Interface** – for example, if using Azure ML’s “Model Explanation” cloud service (a legacy concept) or via Azure’s Responsible AI Insights in the portal, these complement the above SDK-driven approach
    
*   **Outcome** – after using these tools, you might use **Azure ML Model registry to store model insights** as notes or tags (not automated, but part of model documentation). Azure’s Responsible AI dashboard results can also be saved and versioned as artifacts for audit purposes. The key tool aspect is that Azure provides the SDKs and components to generate these insights conveniently
    

## Subsection 3.4: Deploy a model
------------------------------

### Sub-subsection 3.4.1: Configure settings for online deployment

Key Knowledge, Concepts, and Tasks:

*   Identifying configuration requirements for deploying a model to an online (real-time) endpoint in Azure ML:
    
    *   **Compute instance type and size** for inference: choosing an appropriate VM SKU (CPU vs GPU, number of cores/memory) to meet the latency and throughput needs of the service
        
    *   **Instance count**: deciding how many replicas (pods) of the model to start with. At least 1 for availability; possibly more for load or setting up autoscaling (min/max instances and scale rules)
        
    *   **Environment (inference environment)**: selecting or creating an environment that contains all dependencies needed at inference (this may be a curated environment for inference or one derived from the training environment with inference-specific packages)
        
    *   **Scoring script (entry script)**: ensuring there is a script that knows how to load the model and handle requests. If deploying an MLflow model or a custom model with Azure ML, you might use the built-in server or specify a custom scoring script
        
    *   **Model asset**: confirming the model to deploy (usually by name:version from the registry, or a local path). The deployment configuration must include what model files or MLflow model to use
        
    *   **Authentication and network**: deciding if the endpoint should require authentication (Azure ML supports key and Azure AD token auth for endpoints) and if it’s public or behind a virtual network (advanced scenario). Basic setups will be public with auth keys/tokens
        
    *   **Resource allocation settings**: setting max payload size, max concurrent requests per instance, request timeout, etc., if deviating from defaults is needed for your specific model (these are tuning parameters for the endpoint)
        
*   Preparing these settings typically in a deployment YAML or via parameters in SDK:
    
    *   e.g., `instance_type`, `instance_count`, `model`, `environment`, `code/scoring_script`, `identity` (if using managed identity for endpoints), `traffic` (if updating existing endpoint with a new deployment)
        
*   Considering **scalability** and cost: understand that more instances and larger VMs give higher throughput but cost more; autoscaling can shut down instances when idle. Configuring an **autoscale policy** (like scale based on CPU utilization or queue length) if needed
    
*   Ensuring the environment and model are compatible: e.g., if model is PyTorch, the environment must have PyTorch installed, etc. If using MLflow model deploy, Azure ML will attempt to use a matching environment automatically
    
*   Validating config before deployment: Azure ML can sometimes do dry-run validation of YAML; but generally, the user must ensure compute SKU exists in the region, model path is correct, environment image can be resolved, etc., to avoid deployment failures
    

Relevant Azure Features and Tools:

*   **Azure ML Managed Online Endpoints** – a managed service that provides HTTPS endpoint, SSL, scaling, etc. (This is the main target for online deployment in Azure ML v2)
    
*   **Azure ML Endpoint YAML (online)** – configuration file where you specify `name`, `auth_mode` (e.g., key or AMLToken), and potentially properties like `tags` or description for the endpoint
    
*   **Azure ML Deployment YAML (online)** – configuration for the deployment under an endpoint: key fields include `endpoint_name`, `model` (path or azureml:model reference), `environment` (Docker environment or use `environment_variables`), `code` + `scoring_script` (path to code and entry script if needed), `instance_type`, `instance_count`, `request_settings` (for optional request tweaks)
    
*   **Azure ML CLI** – `az ml online-endpoint create` (to create the endpoint shell with name and auth) and `az ml online-deployment create` (to create or update a deployment with the above settings)
    
*   **Azure ML Python SDK** – `OnlineEndpoint` and `ManagedOnlineDeployment` classes:
    
    *   Use `ml_client.online_endpoints.begin_create_or_update(endpoint)` and `ml_client.online_deployments.begin_create_or_update(deployment)`
        
    *   Within deployment, specify things like `model=Model(name, version)`, `environment=Environment(name,version)` or use a `ManagedOnlineDeploymentSettings` for compute config
        
*   **Azure ML Studio** – graphical deployment UI: from the Models registry, you can select “Deploy to online endpoint”, which provides forms to choose compute size, instance count, environment (it automates creation of endpoint and deployment YAML behind scenes)
    
*   **AKS vs Managed Endpoints** – knowledge that Azure ML can also deploy to user-managed AKS clusters (requires attaching an AKS as compute); in that case, settings might include cluster name, and the instance\_type is determined by the cluster’s node SKU. But for the exam, emphasis is likely on managed endpoints unless specified
    
*   **Autoscale Configuration** – Azure ML managed endpoints autoscale by default (scale to zero if no traffic, up on traffic) for certain SKU families; explicit autoscale rules can be set via CLI/SDK (like target utilization). It’s good to know one can set `scale_settings` in deployment (min\_instances, max\_instances, scale\_rule)
    
*   **Logging/Monitoring Settings** – enabling Application Insights for an endpoint (set `app_insights_enabled: true` in endpoint YAML to capture detailed logs) and setting up Azure Log Analytics for consolidated logging (advanced, but mentionable as part of configuration considerations)
    

### Sub-subsection 3.4.2: Deploy a model to an online endpoint

Key Knowledge, Concepts, and Tasks:

*   The end-to-end process of deploying a model:
    
    1.  **Register the model** (already covered in manage models) – ensure the model you want to deploy is in the workspace (or provide a local path if doing a one-off deploy, though best practice is registry)
        
    2.  **Create an online endpoint** – if not already existing. This is a logical host for one or more deployed models, with a stable scoring URL. Needs a unique name (global within region) and sets auth mode
        
    3.  **Create a deployment** – attach the model to the endpoint with the configuration from 3.4.1 (compute, environment, scoring script, etc.). If an endpoint has only one deployment, it automatically gets 100% traffic
        
    4.  **Deployment process** – Azure ML will build the container environment (pull base image, install packages if custom environment, load model artifact) and start the container. The deployment is in progress during this container build and startup
        
    5.  **Verification** – ensure the deployment reaches a healthy state. This includes health probes calling the scoring endpoint in the container. If model initialization fails or the app crashes, the deployment will be unhealthy. Monitoring logs during deployment is key to troubleshoot (e.g., missing package, error in init)
        
*   Possibly deploying a **new version** of a model to an existing endpoint:
    
    *   Creating a new deployment (say “v2”) while keeping “v1” running, then shifting some or all traffic to v2 if needed. This involves understanding traffic routing and how endpoints support multiple deployments for blue-green upgrades
        
    *   For exam focus, deploying a single model is primary, but knowledge that traffic can be managed (e.g., `az ml online-endpoint update --traffic`) is useful
        
*   Zero-downtime considerations: if updating a live endpoint, best practice is to deploy a new deployment and gradually route traffic. But if simply one deployment replaced by another, Azure ML tries to minimize downtime but a short disruption may occur
    
*   Clean-up and maintenance: removing a deployment or endpoint when not needed (to save cost). Knowing to delete endpoints via CLI/Studio when experiments are done
    
*   Emphasizing the difference between deploying an MLflow model vs custom:
    
    *   MLflow model: Azure ML will use the MLflow model’s conda environment (if available) or a default environment to serve it with a generic scoring script (depending on flavor, e.g., if it’s a sklearn model, it uses mlflow’s serving code)
        
    *   Custom model: you must provide a scoring script and possibly custom environment. The deployment steps are the same but you supply more content
        
*   After deployment, linking back to model management: you can update the model (roll out new version) or roll back by changing traffic to a previous deployment. The endpoint remains the same for client applications
    

Relevant Azure Features and Tools:

*   **Azure ML CLI**:
    
    *   Example: `az ml online-endpoint create --name <endpoint_name> --auth-mode key` to set up endpoint
        
    *   Then `az ml online-deployment create --name <deployment_name> --endpoint <endpoint_name> -f deployment.yml` to deploy the model. You can also include `--all-traffic` to direct endpoint traffic to this deployment (if adding a new one)
        
    *   `az ml online-deployment get-logs` to retrieve logs if deployment fails, etc.
        
*   **Azure ML Python SDK**:
    
    *   Construct endpoint: `endpoint = ManagedOnlineEndpoint(name=..., auth_mode="key")` and create
        
    *   Construct deployment: `deployment = ManagedOnlineDeployment(name=..., endpoint_name=..., model=model, environment=env, code="./src", entry_script="score.py", instance_type="Standard_X", instance_count=1)` and then `ml_client.online_deployments.begin_create_or_update(deployment)`
        
    *   Optionally use high-level convenience like `ml_client.online_endpoints.invoke` for testing after deployment
        
*   **Azure ML Studio** – after filling out deployment form, it shows the deployment progress. You can see events like container pulling, image build logs, and health check. In Studio’s Endpoint view, each deployment has a status (Healthy/Unhealthy)
    
*   **Deployment Logs and Debugging** – Tools: `az ml online-deployment get-logs` (for latest logs of a deployment) and enabling Application Insights (which allows deeper inspection of requests after deployment)
    
*   **Traffic Management** – `az ml online-endpoint update --name <endpoint> --traffic {"deployA": 0, "deployB": 100}` or similar JSON, to split traffic. SDK: update endpoint’s traffic property. This is how you swap versions in production without downtime
    
*   **AKS deployment** (advanced alternative):
    
    *   If deploying to AKS, you use `kubernetes_online_endpoint` and `kubernetes_online_deployment` in YAML or similar SDK calls. Need to have an AKS attached. Not required unless exam specifically brings up, but knowledge that managed endpoints simplify not needing AKS cluster management
        
*   **Cleaning up**:
    
    *   `az ml online-endpoint delete` to remove endpoint and all deployments
        
    *   Or `az ml online-deployment delete` to remove a specific deployment from an endpoint (if doing A/B testing or rolling updates, etc.)
        
    *   Ensure to remove unused endpoints to avoid charges (for managed endpoints, when scaled to zero it’s minimal cost, but any allocated instances will cost)
        

### Sub-subsection 3.4.3: Test an online deployed service

Key Knowledge, Concepts, and Tasks:

*   Approaches to testing a deployed model endpoint to verify it is functioning and producing correct predictions:
    
    *   Using the Azure ML CLI/SDK to invoke the endpoint with test data
        
    *   Manually via Azure ML Studio’s endpoint test interface or via a REST client using the endpoint’s scoring URL
        
*   Preparing a **request payload** in the correct format that the endpoint expects:
    
    *   For a typical REST endpoint, this is JSON. The schema depends on how the scoring script or model expects input (e.g., a JSON with a list of feature values, or a dictionary of column name to value). If an MLflow model was deployed, the input might need to be a JSON with a key `"data"` containing an array of rows or a pandas-record style
        
    *   Knowing where to find or how to structure this JSON from the model signature or documentation
        
*   Authentication for testing:
    
    *   If using CLI/SDK while logged in, it handles auth automatically.
        
    *   If using raw REST, need to obtain a token or key. For example, get the auth token via `az account get-access-token` (for AMLToken auth) or get the API key from `az ml online-endpoint get-credentials` if key auth. Then include it in the HTTP header
        
*   Checking the response:
    
    *   The output will usually be a JSON with predictions (could be a single value or an array). Validate that it’s reasonable given the input
        
    *   Measure latency from the response or the CLI output (Azure ML returns some timing info or you measure client-side) to ensure performance is as expected
        
    *   If the endpoint supports logs, look at logs to verify the request was processed (especially if the output is not as expected, logs might show an error or stack trace that wasn’t surfaced to client)
        
*   Testing multiple scenarios:
    
    *   Good practice: test a few different inputs, including edge cases, to ensure model handles them (the service should not crash on unexpected values – if it does, fix the scoring script or input validation)
        
    *   Possibly test concurrency if needed (send multiple requests in parallel to see if scaling is appropriate), though manual testing might be limited
        
*   Utilizing tooling for convenience:
    
    *   The Azure ML SDK `invoke` method allows passing a dictionary or JSON and returns the prediction result directly in Python, which is convenient for quick tests in a notebook or script
        
    *   Azure ML Studio’s “Test” tab allows you to input raw JSON or form fields (if the input schema is simple) and will display the inference result
        
*   Being aware of error handling:
    
    *   If the endpoint returns an error (HTTP 4xx/5xx), interpret it: e.g., 400 might mean bad input format, 500 could mean an unhandled exception in scoring. Use that info to correct the request or fix the service as needed
        
    *   Security: do not include sensitive keys in client code; use Azure AD tokens or manage keys securely when testing outside CLI/SDK
        

Relevant Azure Features and Tools:

*   **Azure ML CLI** – `az ml online-endpoint invoke --name <endpoint_name> --request-file sample.json [--deployment <dep_name>]` to send the contents of `sample.json` as the request payload. CLI handles retrieving auth token or using the key based on endpoint’s auth mode
    
*   **Azure ML Python SDK** – `ml_client.online_endpoints.invoke(endpoint_name="<name>", deployment_name="<dep_name>", request_file="sample.json")` or alternatively `response = ml_client.online_endpoints.invoke(endpoint_name, inputs=data_dict)`. The SDK will return the prediction result in Python object (often a dict or list)
    
*   **Azure ML Studio (Endpoint Test)** – a UI where you can select the endpoint (and deployment, if multiple), paste in JSON or interact with a form if provided, and execute a test request. It displays the output or any error message received
    
*   **REST API / cURL** – constructing a direct HTTP POST:
    
    *   URL is of form `https://<workspace-id>.<region>.inference.ml.azure.com/score` for MLToken auth endpoints, or `<endpoint-name>.<region>.inference.ml.azure.com/score` for key auth (the exact domain can be found via CLI `show` or Studio)
        
    *   Set header `Authorization: Bearer <token>` or `Authorization: Bearer <key>` depending on auth, and content type `application/json`
        
    *   Body with JSON. This is how external apps will consume the model, so understanding this format is important for integration
        
*   **Logging and Monitoring** – after test calls, one can use `az ml online-deployment get-logs` to see if those calls triggered any logging (especially useful if something went wrong). If Application Insights enabled, you could even query telemetry of the requests
    
*   **Error Simulation** – testing the service’s robustness, e.g., send an incomplete payload or wrong data type intentionally to see if it returns a useful error. This can help ensure input validation is handled (in scoring script) and that the service doesn’t just crash
    
*   **Latency/Throughput Measurement** – for simple tests, manual timing or checking CLI output. For more rigorous testing, one might use tools like JMeter or Locust with the endpoint’s REST URL to simulate load (not an Azure tool, but relevant in evaluating an endpoint’s readiness)
    

### Sub-subsection 3.4.4: Configure compute for a batch deployment

Key Knowledge, Concepts, and Tasks:

*   Determining the compute resources on which a batch inference job will run:
    
    *   Typically using an **Azure ML Compute Cluster** (AmlCompute) for batch deployments. This allows the batch jobs to scale out over multiple nodes if needed, and scale to zero when idle
        
    *   Selecting an appropriate VM SKU for batch jobs: consider the nature of batch processing (e.g., if each batch job is heavy on CPU or needs GPU for inference). Often batch scoring can use CPU machines unless model inference specifically requires GPU acceleration
        
    *   Setting the **instance\_count** or nodes to allocate when the batch job runs. You might choose a fixed number or let the cluster autoscale within a range. In batch deployment config, `instance_count` could be the maximum parallel nodes to use for a single invocation
        
    *   Understanding that unlike online endpoints (which keep instances running awaiting requests), batch endpoint deployments do not hold the compute alive constantly. They utilize the compute cluster on demand when a batch job is submitted
        
*   Additional batch compute settings:
    
    *   **Concurrency per instance**: how many files or data partitions each node can process in parallel. You may configure `max_concurrency_per_instance` if the scoring code can handle parallel threads
        
    *   **Mini-batch size**: if the batch input is a large list of files or records, you can specify how many to send to the scoring script at once (the script can be written to process a mini-batch for efficiency). E.g., process 1000 rows per invocation in one go
        
    *   **Timeouts**: possibly configure a timeout per batch or per item if needed, to avoid jobs hanging indefinitely
        
*   Ensuring the compute target is available in the workspace and in a running state:
    
    *   The cluster can scale to 0 nodes when not in use (recommended to save cost). When a batch job is invoked, Azure ML will automatically scale it up to the required number of nodes (provided within min/max range and quota)
        
    *   Check that the cluster’s min nodes is 0 and max is >= needed parallelism. If not, adjust cluster settings (either via CLI or in Studio under Compute)
        
*   Considering data locality and size:
    
    *   If batch data is huge, using a compute in the same region and ensuring efficient network (maybe even using managed identity to access data directly from storage to each node) is important
        
    *   Large output handling: the batch outputs will be written to storage; compute should have enough disk if writing temp files etc. (Typically not an issue unless processing TBs of data per node)
        
*   Recognize that for batch endpoints, using standard compute clusters is the norm. There isn’t a “serverless” batch compute today; you manage by cluster auto-scaling
    
*   Optionally, know that you could attach an AKS or Azure Batch pool as compute for batch, but in Azure ML v2, AmlCompute is the straightforward way
    

Relevant Azure Features and Tools:

*   **Azure ML Compute Cluster (AmlCompute)** – create or use an existing cluster via Azure ML Studio or CLI (`az ml compute create -n clustername --size STANDARD_DS3_V2 --max-instances 5` etc.). This cluster will be referenced in the batch deployment config
    
*   **Batch Deployment YAML** – fields to set:
    
    *   `compute: azureml:<cluster-name>` to specify which compute
        
    *   `instance_count:` the number of nodes to use for this deployment’s jobs (somewhat analogous to initial nodes; Azure ML will try to use that many for each run, up to cluster max)
        
    *   `max_concurrency_per_instance:` (optional) how many parallel tasks per node
        
    *   `mini_batch_size:` (optional) how many items per mini-batch to send into the script
        
    *   `output_file_name:` (optional) pattern for output file naming for results
        
*   **Azure ML CLI** – `az ml batch-deployment create -f batch_deployment.yaml --endpoint-name <endpoint>` includes the compute config. Ensure the cluster exists first or include a step to create it
    
*   **Azure ML Python SDK** – using `BatchDeployment` class or `batch_deployment = ml_client.batch_deployments.create_or_update(...)` with a deployment object that has `compute=compute_cluster_name` and the other settings
    
*   **Azure ML Studio** – if using UI to deploy batch model, you will select from available computes. Only compute clusters that are attached and active will show. The UI might allow creating a new compute cluster on the fly as well. It also asks for instance count, etc.
    
*   **Compute Sizing** – familiarity with common VMs: e.g., CPU clusters (Standard\_D series), memory-optimized (Standard\_E), GPU clusters (Standard\_NC for NVIDIA GPUs). If model inference is heavy (like large transformer on GPU), one might pick NC series for batch too
    
*   **Cluster Auto-scaling** – ensure the cluster’s autoscale settings (min\_node, max\_node) cover the needed range for batch. E.g., if instance\_count in deployment is 5, max\_nodes of cluster should be at least 5. Azure ML will request scale-out when job submitted
    
*   **Attached Compute Alternatives** – Knowledge that an Azure Batch or Synapse Spark could theoretically run batch scoring, but those would be orchestrated differently (not via batch endpoints). For the context of batch endpoints, stick to Azure ML managed compute clusters
    

### Sub-subsection 3.4.5: Deploy a model to a batch endpoint

Key Knowledge, Concepts, and Tasks:

*   The workflow to deploy a model for batch inference:
    
    1.  **Create a Batch Endpoint** – similar to online, define a name (unique in workspace, not public-facing though like online endpoint). Batch endpoints don’t have real-time traffic; they queue jobs. Auth for batch endpoints is simpler (jobs are typically triggered by authorized users or pipelines, not public access)
        
    2.  **Create a Batch Deployment** – configuration specifying the model, compute, environment, and how to run the batch scoring job:
        
        *   Model: name/version or local path
            
        *   Compute: the cluster to run on (and instance\_count etc. as above)
            
        *   Environment & code: environment with necessary libraries, and a scoring script (or if using MLflow model, possibly leverage mlflow’s default batch mechanism but usually you provide an entry script for batch)
            
        *   Output settings: define how/where results will be saved (you can specify an output datastore or it will use workspace default; and file naming if needed)
            
        *   Mini-batch and concurrency configurations if applicable
            
    3.  Once created, the batch endpoint has a default deployment (you can have multiple, but usually one is active as “default”). The endpoint itself doesn’t do anything until invoked; it’s essentially a placeholder with config
        
*   Differences from online deployment:
    
    *   No live scoring URL to hit continuously. Instead, you **invoke** (submit) a batch job when you want to run it. So deployment is about preparing the environment and logic for those future jobs
        
    *   No traffic splitting concept in batch endpoints; however, you can have versions (you might manually choose which deployment to invoke by name if multiple exist)
        
    *   Batch deployments often involve reading from a source, processing, and writing output, so the scoring script structure is different: it reads files or data in bulk rather than a single request
        
*   Validation of batch deployment:
    
    *   Ensure the scoring script can handle the input format that will be provided (likely the script will accept an input directory or file pattern and an output directory path as arguments, given by Azure ML at runtime)
        
    *   Test the deployment logic with a small sample by triggering a job (the actual running is covered in 3.4.6, but deploying includes maybe a test run to verify it works)
        
*   If using MLflow model for batch:
    
    *   Azure ML can deploy an MLflow model to batch similarly by specifying model and environment without custom code – but often you’ll still provide a custom script to iterate over input data
        
    *   There is a possibility to use MLflow’s pyfunc predict in a batch loop internally
        
*   Clean-up and updating:
    
    *   Can update the deployment to a new model version similarly by creating a new deployment (or updating existing one, though CLI might require creating new or using same name with --set to update fields)
        
    *   Delete deployments or endpoints when not needed to avoid clutter (no running cost if not invoked, except minimal storage for artifacts, but good practice)
        

Relevant Azure Features and Tools:

*   **Azure ML Batch Endpoint YAML** – defines the endpoint (name, optional auth or description). For batch, `auth_mode` defaults to AMLToken (only workspace users can invoke easily). Create via CLI or SDK
    
*   **Azure ML Batch Deployment YAML** – defines deployment specifics as above (model, compute, environment, etc. for batch). Key difference from online YAML: has `output_file_name:` and no traffic percentage (since no live traffic), and possibly `mini_batch_size`, `error_threshold` (how many item failures allowed)
    
*   **Azure ML CLI**:
    
    *   `az ml batch-endpoint create --name <endpoint_name>`
        
    *   `az ml batch-deployment create --name <deployment_name> --endpoint-name <endpoint_name> -f batch_deployment.yaml --set default=true` (to set this deployment as default for the endpoint, meaning it will be used when invoking without specifying deployment)
        
*   **Azure ML Python SDK**:
    
    *   Use `BatchEndpoint` and `BatchDeployment` classes. E.g., `endpoint = BatchEndpoint(name=...)` then `ml_client.batch_endpoints.create_or_update(endpoint)`
        
    *   For deployment: `deployment = BatchDeployment(name=..., endpoint_name=..., model=..., environment=..., code=..., compute=..., output_file_name="predictions.csv", ...)` then `ml_client.batch_deployments.create_or_update(deployment)`
        
    *   Mark default via `deployment.set_default(True)` or similar property if needed
        
*   **Azure ML Studio** – interface for batch endpoints (under Endpoints, there’s a tab for Batch endpoints). You can create a new batch endpoint, select model, environment, compute, etc. Much like online wizard but tailored for batch settings (including output location config). After creation, you can use UI to submit jobs as well
    
*   **Scoring Script for Batch** – often called `score.py`, but its function is different: it might read a list of input files from an environment variable or argument, loop through each, make predictions, and save results. Azure ML passes inputs/outputs to it either via args or by conventions like input directory path. Ensure you know how Azure ML passes batch data references (usually the input dataset is mounted and `SCORING_DATA` env var or similar might be used, depending on component)
    
*   **Data Input for Batch Deployment** – not fixed at deployment time. You define the expected input (e.g., the script will accept a folder of files or a file list). But the actual source is provided when you invoke. So deployment just states “I will process data of type X”. For example, in YAML you might declare an `Input` for the deployment component if you register it, but typically invocation handles that
    
*   **Multiple Deployments** – You could deploy different models or versions under one batch endpoint (with different names). When invoking, you can choose which deployment to run. If none specified, the endpoint’s default deployment runs. This might be used for A/B testing in batch scenario or if you maintain old/new version accessible.
    

### Sub-subsection 3.4.6: Invoke the batch endpoint to start a batch scoring job

Key Knowledge, Concepts, and Tasks:

*   Running a batch inference job on a deployed batch endpoint by invoking it with the input data:
    
    *   You must provide the **input data source** for the job. This could be:
        
        *   A path to data in a datastore (e.g., URI pointing to a folder or file in blob storage, or an MLTable dataset registered in workspace)
            
        *   Possibly a list of files or a wildcard path
            
        *   In CLI, often `--input-data <datastore path>` is used, or `--input-data <dataset-name:version>` if using a registered data asset
            
    *   Optionally, specify an **output** location if you want results somewhere specific; otherwise Azure ML will put outputs in the default datastore under a unique job folder
        
    *   If the batch deployment expects any additional parameters (not common, but e.g., if the script uses some parameter like threshold), you’d provide those in the invoke command as well
        
*   Understanding the asynchronous nature:
    
    *   The `invoke` call will submit the job and return quickly (with a job ID or confirmation). The actual scoring happens asynchronously on the compute. You then monitor that job to completion
        
    *   The batch endpoint queuing: if you invoke multiple times, it can queue or run them in parallel depending on compute availability (by default, I believe batch endpoints handle one job at a time unless you scale out endpoints horizontally with multiple deployments)
        
*   Monitoring the batch scoring job:
    
    *   Use Azure ML Studio or CLI to track the job status. It will appear under the pipeline jobs or batch jobs section. The job will have logs like any training job. Key places to check if something fails: the output logs of the scoring script
        
    *   If part of a pipeline or automated process, you might wait for job completion programmatically
        
*   Retrieving results:
    
    *   Once finished, results are typically written to the specified output. For example, if output was a folder, inside it might be a file per mini-batch or a consolidated predictions file
        
    *   Azure ML might also attach the output as a **Data asset** temporarily accessible via the job's outputs (in Studio, you might see a link to download results or preview)
        
    *   You may use `az ml job download` to get output files locally, or go to the blob storage container path
        
*   Handling errors:
    
    *   If some items failed during processing, Azure ML will mark job as failed if the number of failures exceeded `error_threshold` (which by default might be 0 meaning any error fails whole job). If threshold is higher, job can succeed with partial failures. You should still check logs for what failed
        
    *   If job fails completely, read error logs (maybe the scoring script crashed due to some unhandled case or environment issue) and then fix and re-invoke
        
*   Integrating invocation into workflows:
    
    *   Often batch endpoint invocation will be done via Python SDK or REST API as part of a scheduled pipeline or on-demand from another service (like after a new data blob arrives, a logic app triggers a batch invoke)
        
    *   You should know how to call the endpoint via REST: similar to online but it's a different route (like a management call rather than inference request). Actually, Azure ML's REST for batch endpoints goes through the Azure ML management API (not a public scoring URL). So typically one uses the CLI/SDK or triggers via pipeline
        
*   Clean up after completion:
    
    *   The compute cluster will scale down if idle. The endpoint remains for future use. Outputs remain in storage until you clean or override them. Good practice to archive or remove old outputs if they are large and not needed
        

Relevant Azure Features and Tools:

*   **Azure ML CLI** – `az ml batch-endpoint invoke --name <endpoint_name> --input-data <data_path_or_asset> [--deployment-name <dep_name>] [--output <output_path>]`. This command returns a job reference or monitors until completion (it might have a `--wait` flag to block until done). You can also specify `--mini-batch-size` or `--instance-count` overrides here if supported (or those are fixed by deployment config)
    
*   **Azure ML Python SDK** – `ml_client.batch_endpoints.invoke(endpoint_name="<name>", input_data=<data_source>, deployment_name="<dep_name>")`. The `input_data` can be given as:
    
    *   A path or DataInput object (e.g., `Input(path="azureml://datastores/<ds>/paths/<folder>")`)
        
    *   Or a named dataset (if the BatchDeployment was defined to take a specific Input name, you might call a pipeline or job to run it – but simpler is direct invoke method)
        
    *   This returns an object for the submitted job (you can then `.wait_for_completion()` or poll `.status`)
        
*   **Azure ML Studio** – on a batch endpoint’s page, there’s likely a button “Invoke” or “Submit batch job”. It will ask for input dataset (you can choose a registered dataset or point to a datastore path), and an output location. Submitting that will create a job you can track in the UI (the endpoint page usually lists recent jobs)
    
*   **Job Monitoring** – whether triggered via CLI, SDK, or UI, you use the regular job monitoring tools:
    
    *   CLI: `az ml job show -n <job_id>` or `az ml job list --parent-name <endpoint_name>` etc.
        
    *   SDK: `ml_client.jobs.get(job_id)`
        
    *   Studio: under Jobs, filter by Batch Inference or find the specific run. Also on Endpoint page, it might list runs with their status
        
*   **Results Access**:
    
    *   CLI: `az ml job download -n <job_id> --output-dir local_folder` will fetch the output file(s) from the run (if not too large). Alternatively, if output was written to a known datastore, use storage tools or `az ml data download` if the output was registered as a data asset
        
    *   In Studio, once job is complete, you might see output data under job Outputs; if it’s an MLTable, you can preview it. Or it may just show a link to the blob path where results are stored
        
*   **Integration**:
    
    *   You can call batch endpoints from pipelines (one pipeline step could be an “invoke batch endpoint” step, or more commonly, you may not wrap batch endpoint in another pipeline because the batch endpoint itself is a job orchestrator)
        
    *   Batch endpoints can be triggered via REST as part of automation: call the Azure REST API for jobs to create a job referencing the batch endpoint (the CLI/SDK is easier though). If building a custom app, using the Python SDK inside it or the CLI via script might be common
        
*   **Error Threshold and Retry**:
    
    *   Deployment config `error_threshold` (e.g., set to 5 means if more than 5 mini-batches fail, mark job failed; otherwise succeed with error report)
        
    *   `retry_settings` in deployment config can auto-retry failed mini-batches X times
        
    *   These settings influence how invoke outcome is determined (so know they exist, even if default is no retries and any error fails job)
        


# Section 4: Optimize language models for AI applications
=======================================================

## Subsection 4.1: Prepare for model optimization
----------------------------------------------

### Sub-subsection 4.1.1: Select and deploy a language model from the model catalog

**Key Knowledge, Concepts, and Tasks:**

*   Understand the Azure AI model catalog as a repository of pre-trained language models (including Azure OpenAI models and partner/opensource models)
    
*   Identify suitable models for a given task by reviewing model cards (capabilities, size, modalities, benchmark scores, etc.) and filtering the catalog by criteria (provider, task type, deployment availability)
    
*   Choose appropriate deployment options (e.g., **standard** serverless endpoint vs. **managed compute** deployment) based on latency, throughput, and cost requirements
    
*   Deploy the selected model to an endpoint in Azure (e.g., an **online endpoint** in Azure Machine Learning or via Azure OpenAI Service)
    
*   Allocate necessary compute resources or throughput quota for the deployment and configure scaling or capacity settings as needed
    
*   Verify that the deployed model endpoint is running and accessible (e.g., by checking deployment status and health after deployment)
    

**Relevant Azure Features and Tools:**

*   **Azure AI Foundry model catalog** – Web portal interface to browse and select foundation models (Azure Machine Learning Studio’s model catalog)
    
*   **Azure Machine Learning Studio – Endpoints** – UI to deploy selected models to managed online endpoints
    
*   **Azure OpenAI Service** – Provides access to Microsoft-hosted OpenAI models; requires creating a deployment of a chosen model before use
    
*   **Azure CLI / Azure ML Python SDK** – Command-line (`az ml model deploy` etc.) or programmatic tools (Azure ML `MLClient`) to deploy models from the catalog
    
*   **Managed Online Endpoints** – Azure ML managed inferencing infrastructure for custom model deployments (automates provisioning of VMs/containers for the model)
    

### Sub-subsection 4.1.2: Compare language models using benchmarks

**Key Knowledge, Concepts, and Tasks:**

*   Use model **benchmark metrics** and leaderboards to evaluate and compare the performance of different language models (e.g., accuracy on NLP tasks, inference speed, token limits)
    
*   Interpret benchmark results provided in model cards (such as scores on standard datasets or tasks) to inform model selection
    
*   Perform side-by-side evaluation of candidate models on sample tasks or data (possibly using the model catalog’s “Compare Models” functionality)
    
*   Understand common evaluation criteria for language models: correctness of outputs, coherence, relevance, factual accuracy, and other domain-specific metrics
    
*   Consider model size and cost trade-offs when comparing models (e.g., larger models may yield higher accuracy but with higher latency and cost)
    
*   If needed, conduct custom benchmarking by running multiple models on the same input dataset and measuring key metrics (manual or programmatic evaluation)
    

**Relevant Azure Features and Tools:**

*   **Azure AI Foundry model comparison** – Built-in “Compare Models” feature and performance leaderboard in the model catalog for side-by-side evaluation
    
*   **Model card Benchmark tab** – Part of the Azure ML model catalog UI showing standardized benchmark results for select models
    
*   **Azure Machine Learning Notebooks** – For running custom evaluation scripts on multiple models using Azure ML compute or endpoints
    
*   **Hugging Face Evaluate integration** (via Azure ML) – Optionally use Hugging Face datasets/metrics within Azure ML to benchmark open models (if applicable to scenario)
    
*   **Azure OpenAI Usage Metrics** – Monitor token usage and response times for different deployed models to compare efficiency in real scenarios
    

### Sub-subsection 4.1.3: Test a deployed language model in the playground

**Key Knowledge, Concepts, and Tasks:**

*   Validate a newly deployed model by sending test queries/prompts and observing the responses in an interactive environment
    
*   Use an AI **playground** or testing console to manually input prompts and examine outputs for correctness, completeness, tone, and formatting
    
*   Adjust generation parameters (e.g., temperature, max tokens, top\_p) in the playground to see their effect on the model’s output
    
*   Ensure the model responds as expected for representative inputs (covering various scenarios or edge cases relevant to the application)
    
*   Identify any immediate issues with the deployment (latency, errors, content filtering triggers) during interactive testing
    
*   Record or save successful prompt-output examples from the playground for reference in further development or optimization steps
    

**Relevant Azure Features and Tools:**

*   **Azure OpenAI Studio – Playground** – Web-based prompt testing interface for Azure OpenAI deployments (supports both text completion and chat completions testing)
    
*   **Azure AI Studio (Foundry) Playground** – Integrated testing UI in Azure Machine Learning for deployed foundation models (allows entering prompts and viewing outputs)
    
*   **Azure ML Endpoint Test pane** – In Azure ML Studio, the “Test” tab of an online endpoint to submit sample requests and see responses (JSON input/output tester)
    
*   **REST API testing tools** – Alternately, use tools like cURL or Azure REST clients to call the endpoint’s REST URL with test data (useful for testing authentication and format)
    
*   **Azure Monitor logs** (for deployed service) – Check logs or Application Insights (if configured) while testing in the playground to monitor model response times or errors
    

### Sub-subsection 4.1.4: Select an optimization approach

**Key Knowledge, Concepts, and Tasks:**

*   Understand the **optimization options** for improving a language model’s performance for a task: prompt engineering, retrieval augmented generation (RAG), and fine-tuning
    
*   Identify scenario requirements (data availability, knowledge domain, performance needs, cost constraints) to decide among approaches:
    
    *   When to use **prompt engineering** (no model training, quick iteration on prompts, good for steering model behavior if base knowledge is sufficient)
        
    *   When to use **RAG** (augment model with external domain data via retrieval, avoids altering model weights, helpful for providing up-to-date or proprietary information)
        
    *   When to use **fine-tuning** (customize model by training on task-specific examples to improve output quality or style, requires enough data and resources)
        
*   Consider trade-offs of each approach:
    
    *   Prompt engineering has low cost and no deployment changes but might hit limits of the base model’s knowledge or consistency
        
    *   RAG requires building and maintaining a document index, but keeps data external and can leverage smaller models effectively
        
    *   Fine-tuning can achieve better accuracy and efficiency for specific tasks, but involves training overhead, potential model drift, and ongoing hosting costs
        
*   Evaluate if combinations of approaches are beneficial (e.g., prompt engineering in conjunction with RAG, or fine-tuning plus RAG for highly specialized systems)
    
*   Ensure compliance and feasibility: e.g., check if fine-tuning is allowed for the chosen model, or if data confidentiality favors RAG (where data isn’t submitted to model training)
    

**Relevant Azure Features and Tools:**

*   **Azure OpenAI Service** – Using out-of-the-box models with prompt engineering (no additional training required, just API usage and prompt design)
    
*   **Azure Cognitive Search** – Core component for RAG implementations, providing indexing and vector search over external data to ground model outputs
    
*   **Azure Machine Learning Prompt Flow** – Orchestration tool to implement complex prompt strategies or RAG pipelines without modifying model weights (facilitates prompt engineering and retrieval chaining)
    
*   **Azure Machine Learning Fine-tuning pipelines** – Tools to perform custom model fine-tuning on Azure (either via Azure OpenAI fine-tuning or using Azure ML training jobs for open-source models)
    
*   **Cost and usage analytics** (Azure Cost Management, Azure OpenAI usage charts) – Helps in deciding approach by comparing costs of heavy prompting vs. maintaining indexes vs. training jobs
    

## Subsection 4.2: Optimize through prompt engineering and prompt flow
-------------------------------------------------------------------

### Sub-subsection 4.2.1: Test prompts with manual evaluation

**Key Knowledge, Concepts, and Tasks:**

*   Iteratively **craft and refine prompts** by manually observing model outputs and judging their quality
    
*   Use a systematic approach to prompt testing: vary wording, context provided, and instructions to see how the model’s responses change
    
*   Manually evaluate each prompt’s output against desired criteria (accuracy of content, completeness, coherence, following instructions, etc.)
    
*   Document the outcomes of different prompts – noting which formulations lead to better results or avoid certain errors
    
*   Identify failure cases or unwanted behaviors through testing and adjust the prompt strategy to address them (e.g., adding constraints or examples)
    
*   Recognize the limitations of manual evaluation (subjectivity, small sample sizes) and ensure a diverse set of test queries is used to cover different aspects of the task
    

**Relevant Azure Features and Tools:**

*   **Azure OpenAI Studio Playground (Chat/Completion)** – Interactive tool to quickly try out prompt variations and view the model’s responses in real time
    
*   **Azure AI Foundry prompt testing** – Azure ML Studio interface allowing one-off prompt executions (e.g., run a prompt flow node individually to see result)
    
*   **Jupyter Notebooks with Azure ML** – Use Python SDK or REST calls in a notebook to test prompts programmatically, while manually reviewing outputs inline
    
*   **Version control for prompts** (manual) – Maintain a log or spreadsheet of prompt variants tested, along with notes on their performance (to track which prompt is current best)
    
*   **Team review** (process) – Optionally involve domain experts to manually rate or review outputs for important prompts (ensuring evaluation is thorough for critical tasks)
    

### Sub-subsection 4.2.2: Define and track prompt variants

**Key Knowledge, Concepts, and Tasks:**

*   Create multiple **prompt variants** for the same task to experiment with different phrasings, context order, or instructions
    
*   Assign identifiers or names to each prompt variant to track them easily (especially when running experiments or sharing with team members)
    
*   Keep a structured record of prompt variants, the changes made in each, and the rationale (for example, “Variant A: asks question directly; Variant B: provides role-play context first”)
    
*   Track the performance of each variant on a set of evaluation queries or criteria (e.g., which prompt yields more accurate or user-preferred responses)
    
*   Use consistent test conditions when comparing variants (same model, parameters, and inputs) to ensure fairness
    
*   Continuously update and prune variants based on results – focus on the most promising versions and iterate further on those
    

**Relevant Azure Features and Tools:**

*   **Azure Machine Learning Prompt Flow** – Can be used to manage experiments with multiple prompts (e.g., create parallel flows or branches for each prompt variant)
    
*   **Prompt Flow evaluation flows** – Special flows that can automate comparing outputs from different prompt versions against reference answers or evaluation metrics
    
*   **MLflow tracking (Azure ML integration)** – Utilize MLflow or Azure ML Experiments to log each prompt variant as an “experiment run” with parameters (prompt text) and outcomes (scores or sample outputs)
    
*   **Azure DevOps or Git for prompt files** – Store prompt templates or configurations in a repository to version control changes over time
    
*   **Documentation/Excel for prompt tests** – Simple tools like tables to record each variant and its qualitative/quantitative results (ensuring no variant is lost or confused)
    

### Sub-subsection 4.2.3: Create prompt templates

**Key Knowledge, Concepts, and Tasks:**

*   Design **prompt templates** that include fixed instructions and placeholders for dynamic content (e.g., user query, contextual data)
    
*   Structure prompts into consistent sections (such as system instructions, context, question) to enforce a format across all uses
    
*   Use variables or macros in the template to insert run-time values (for example: a placeholder for a user’s name, or an ${input\_text} field for the content to summarize)
    
*   Ensure the template provides enough guidance for the model (clear instructions, role definitions if needed) while leaving placeholders for the variable parts
    
*   Validate that the prompt template works with different placeholder values by testing with sample inputs (the outputs should remain relevant and well-formed)
    
*   Organize and store prompt templates for reuse, especially if multiple team members or components will use the same template pattern
    

**Relevant Azure Features and Tools:**

*   **Azure ML Prompt Flow interface** – Supports creating prompt nodes with parameterized inputs (using syntax like `${inputs.var}` to reference flow inputs or previous node outputs in a prompt)
    
*   **PromptFlow YAML definitions** – The flow’s definition file (flow.dag.yaml) allows definition of prompt templates with placeholders that get filled at runtime
    
*   **Azure OpenAI system and few-shot prompt design** – Although not a formal templating tool, using Azure OpenAI’s chat system messages and example dialogues in a consistent template-like manner for all sessions
    
*   **Jinja2 or string templates in SDK code** – If using Python/SDK, employ template libraries or format strings to programmatically inject variables into prompt strings consistently
    
*   **Azure Cognitive Search + Prompt template** – In RAG scenarios, design templates that include slots for retrieved documents (e.g., a section like “Context:\\n{retrieved\_text}\\nQuestion: {user\_question}\\nAnswer:”)
    

### Sub-subsection 4.2.4: Define chaining logic with the prompt flow SDK

**Key Knowledge, Concepts, and Tasks:**

*   Break down complex tasks into a **sequence of prompt-driven steps** (chaining), where the output of one step feeds into the next
    
*   Use the Prompt Flow SDK to define multi-step workflows: incorporate nodes for LLM calls, data transformations, tool calls (e.g., Python functions for calculations or queries)
    
*   Define the **DAG (directed acyclic graph)** of a prompt flow: specifying how data flows from one node to another (for example, retrieval node → prompt node → post-processing node)
    
*   Implement conditional logic in the flow if needed (using the SDK’s ability to activate or skip nodes based on conditions, enabling dynamic chains)
    
*   Leverage the SDK’s decorator approach to create custom tools/nodes: e.g., using `@tool` to wrap Python functions that will be executed as part of the flow
    
*   Manage input and output schema for the flow and each node: clearly define what each node expects (prompts, context, variables) and what it returns for the next step
    
*   Ensure the entire chain is orchestrated correctly: the sequence should achieve the desired result (such as first retrieving relevant info, then feeding it into a prompt, then perhaps formatting the answer)
    

**Relevant Azure Features and Tools:**

*   **Prompt Flow SDK (promptflow Python package)** – Provides classes and decorators to define flow components (LLM calls, tools) and link them together in code
    
*   **Azure Machine Learning Studio – Prompt flow editor** – Visual editing environment to add nodes (LLM, Prompt, Python, etc.), connect them, and configure execution order and dependencies
    
*   **Node types in Prompt Flow** – Built-in node options like LLM invocations, embedding generation, data retrieval (for RAG), and Python code nodes for custom logic
    
*   **Conditional execution in prompt flow** – Feature in the UI/SDK to set activation conditions (“when” clauses) on nodes, enabling branching logic within the chain
    
*   **VS Code Prompt Flow extension** – Integration that allows development and testing of prompt flow definitions locally with YAML or Python, then syncing with Azure ML (for advanced users)
    

### Sub-subsection 4.2.5: Use tracing to evaluate your flow

**Key Knowledge, Concepts, and Tasks:**

*   Utilize the **tracing tools** to observe the execution details of a prompt flow run for debugging and evaluation
    
*   Inspect the step-by-step trace of a flow: verify that each node executed in the correct sequence and examine the input/output at each stage
    
*   Check performance metrics in the trace: note durations of each node (especially LLM calls), number of tokens consumed, and any errors or exceptions thrown
    
*   Use trace outputs to identify inefficiencies or issues (e.g., a retrieval node returning empty results, or an LLM node taking too long or hitting token limits)
    
*   Leverage the span information in traces – understand different span types (LLM calls, function executions, retrieval operations) and review their details to pinpoint bottlenecks
    
*   If available, review any metrics logged during the flow (e.g., if the flow included an evaluation step that uses `log_metric`, see those results in the trace or output)
    
*   Iterate on the flow design based on trace findings: e.g., adjust prompts, add timeouts, or refine chaining logic where needed to improve overall flow reliability and performance
    

**Relevant Azure Features and Tools:**

*   **Azure ML Prompt Flow Trace viewer** – Graphical trace interface that visualizes the execution timeline and data flow after running a prompt flow (with node-by-node details)
    
*   **Trace tab outputs** – Detailed logs for each node in a flow run, showing input parameters, outputs generated, token usage, and execution time for debugging
    
*   **PromptFlow SDK tracing** – Automatic generation of trace spans for each operation; developers can also log custom events or metrics via the SDK (e.g., `promptflow.log_metric()`)
    
*   **Azure Application Insights (optional)** – If integrated, can capture runtime telemetry from the flow or the deployed components, complementing the built-in trace for deeper performance analysis
    
*   **Run history in Azure ML** – Stored records of past flow runs (with their traces) in Azure ML Studio, allowing comparison of different runs or replaying a sequence to reproduce issues
    

## Subsection 4.3: Optimize through Retrieval Augmented Generation (RAG)
---------------------------------------------------------------------

### Sub-subsection 4.3.1: Prepare data for RAG, including cleaning, chunking, and embedding

**Key Knowledge, Concepts, and Tasks:**

*   Gather and preprocess the domain data that will be used to ground the language model (documents, knowledge base articles, PDFs, etc.)
    
*   **Clean the data**: remove irrelevant sections, boilerplate, or sensitive content; normalize text (fix encoding issues, strip HTML tags or markdown if necessary) to improve quality
    
*   **Chunk the data** into manageable pieces for embedding:
    
    *   Determine optimal chunk size (by characters or tokens) that balances context completeness with prompt token limits
        
    *   Use overlapping windows or paragraph/sentence boundaries as needed to preserve context and improve retrieval results
        
    *   Assign unique identifiers or metadata to each chunk (e.g., document ID, section headings) to trace answers back to sources
        
*   Generate **embeddings** for each chunk using a chosen embedding model:
    
    *   Use a consistent embedding model across all data (to ensure vectors are comparable)
        
    *   Batch process the text chunks to obtain vector representations (each vector capturing the semantic content of the chunk)
        
    *   Store relevant metadata alongside the vector (e.g., original text snippet, source reference) for use at retrieval time
        
*   Ensure the embedding process covers all data and handle updates:
    
    *   If new or updated documents arrive, repeat the cleaning, chunking, and embedding for those entries and update the store
        
    *   Verify that embeddings are of expected dimension and normalized if required by the retrieval algorithm (cosine similarity vs dot product considerations)
        
*   Prepare any necessary supporting data structures (e.g., a mapping from chunk IDs to full document or to page number) that will be used when presenting the retrieved context to the LLM
    

**Relevant Azure Features and Tools:**

*   **Azure Cognitive Search Indexers and Skillset** – Can be used to automate data ingestion: built-in skills to extract text from files (PDF, Office docs) and custom skills to perform cleaning or text splitting
    
*   **Azure Cognitive Search “Splitter” skill** – (If available) skill for splitting documents into chunks by paragraphs, sentences, or regex delimiters during indexing
    
*   **Azure OpenAI Embeddings API** – Service to generate embeddings using models like _text-embedding-ada_ or Azure AI Studio’s embedding models (returns high-dimensional vector for each input text)
    
*   **Azure AI Foundry embedding models** – Pre-trained embedding models (from Azure OpenAI or others) accessible via Azure ML model catalog for computing vector representations
    
*   **Python libraries (NLTK, TextSplit, etc.)** – Used in Azure ML notebooks or functions to custom-clean and chunk text data prior to embedding if not using an automated pipeline
    
*   **Azure AI Document Intelligence** – Useful for extracting raw text from complex documents (OCR for scanned images, form parsing), which can then feed into the RAG preparation process
    

### Sub-subsection 4.3.2: Configure a vector store

**Key Knowledge, Concepts, and Tasks:**

*   Choose an appropriate **vector storage solution** for holding embeddings and enabling similarity search (consider scale of data and performance requirements)
    
*   Set up the vector store with the correct schema or structure:
    
    *   Define how each vector and its metadata will be stored (e.g., as records in a database, with fields for the vector and associated text or IDs)
        
    *   Ensure the store can handle the vector dimensionality and supports the similarity metric needed (cosine similarity, Euclidean, etc.)
        
*   Populate the vector store with all embedding vectors generated from the data:
    
    *   Insert vectors in bulk if possible, and verify the number of stored vectors matches the number of chunks
        
    *   Index the vectors for efficient similarity search (e.g., create approximate nearest neighbor indices if supported to speed up queries)
        
*   Configure any indexing parameters relevant to performance:
    
    *   For large datasets, use indexing techniques or clustering to optimize search (e.g., IVF indexes, partitioning, compression if using libraries like FAISS)
        
    *   Tune recall vs. speed settings if available (e.g., number of neighbors to explore, distance threshold)
        
*   Implement vector similarity query functionality:
    
    *   Ensure you can query the store with a new embedding (from a user’s question) and retrieve top-K similar vectors (the relevant chunks)
        
    *   Test the retrieval with sample queries to confirm it returns relevant results from the stored data
        
*   Plan for maintenance of the vector store:
    
    *   If data changes, update or remove corresponding vectors to keep the store in sync
        
    *   Monitor size and memory usage; if using in-memory store ensure persistence or rebuilding strategy on service restarts
        

**Relevant Azure Features and Tools:**

*   **Azure Cosmos DB (NoSQL) with Vector Index** – Azure Cosmos DB now offers integrated vector search capabilities (preview) allowing indexing vectors and querying by similarity
    
*   **Azure Cache for Redis (Vector Similarity)** – Redis Enterprise with vector data type and similarity search module for real-time vector retrieval in memory
    
*   **FAISS (Facebook AI Similarity Search)** – Common library used within Azure ML or custom services to build and query vector indices for large datasets
    
*   **Hnswlib / Annoy** – Other vector indexing libraries that can be used in a Python environment to configure approximate nearest neighbor search
    
*   **Third-party Vector DB services** – Solutions like Pinecone, Weaviate, or Qdrant (can be used alongside Azure via API) if a managed specialized vector database is preferred
    
*   **LangChain or SDK integration** – Developer libraries that abstract vector store operations and can interface with Azure Cognitive Search or custom vector stores for RAG implementations
    

### Sub-subsection 4.3.3: Configure an Azure AI Search-based index store

**Key Knowledge, Concepts, and Tasks:**

*   Set up an **Azure Cognitive Search index** to use as the document store for RAG (with optional vector search enabled):
    
    *   Define the index schema including fields for content, metadata (titles, IDs), and a vector field to store embeddings
        
    *   If using vector capabilities, mark the vector field with proper attributes (dimension, similarity function such as cosine) in the index definition
        
*   Ingest the content into the Azure AI Search index:
    
    *   Use data sources (e.g., Azure Blob Storage or Azure SQL) and indexers to pull in documents, or push data programmatically via the index API
        
    *   For RAG, implement a strategy to break documents into chunks for indexing (this can be done prior to ingestion or via a custom skill during indexing)
        
    *   Ensure each index document corresponds to a chunk and contains the chunk text, embedding vector, and reference info
        
*   Integrate embedding generation into the indexing process:
    
    *   Option 1: Pre-compute embeddings for each chunk and upload them to the index (include vector values in the indexing JSON)
        
    *   Option 2: Use Cognitive Search **Skillset** with an AI skill to call an embedding model (such as Azure OpenAI) at index time to generate vectors for each document
        
*   Enable and test **vector search queries** on the index:
    
    *   Use Azure AI Search’s REST API or SDK to issue vector similarity queries (providing an embedding as query vector and getting top matches)
        
    *   Optionally combine vector search with keyword filters or semantic ranking if hybrid search is needed (Azure Search supports queries mixing vector and text criteria)
        
    *   Fine-tune query parameters like `topK` (number of results to retrieve) and similarity score cutoff based on the quality of results observed
        
*   Secure and monitor the search index:
    
    *   Configure index permissions and API keys (query key/admin key) to restrict access
        
    *   Monitor indexing pipeline status and query performance metrics through Azure portal or Search service logs to ensure the index store operates reliably
        

**Relevant Azure Features and Tools:**

*   **Azure Cognitive Search service** – The primary Azure service for full-text and vector indexing and search (Azure AI Search is the new name reflecting cognitive search capabilities)
    
*   **Azure Cognitive Search portal (Index management)** – UI to define index schema, upload data sources, set up skillsets, and monitor indexing jobs
    
*   **Azure Search REST API / .NET SDK / Python SDK** – Programmatic interfaces to create indexes, add documents with vectors (`vector` field type), and execute search or vector queries
    
*   **Cognitive Search Skillset (Custom skills)** – Use custom skills to integrate with Azure OpenAI or other ML model endpoints to generate embeddings during indexing
    
*   **Semantic search and reranker** – Additional Azure Search features that can be used in conjunction with vector results (e.g., semantic ranking of retrieved passages to improve answer quality)
    
*   **Azure Monitor for Search** – Provides metrics on query latency, indexing throughput, and capacity which are useful to tune the index store for RAG scenarios
    

### Sub-subsection 4.3.4: Evaluate your RAG solution

**Key Knowledge, Concepts, and Tasks:**

*   Assess the **effectiveness of the RAG pipeline** in delivering accurate and helpful responses:
    
    *   Evaluate if the retrieved context pieces are relevant to user queries and if the LLM’s answers correctly utilize that context
        
    *   Check for reduction in hallucinations or incorrect answers compared to using the LLM alone (the goal of RAG is improved grounding)
        
*   Use a set of test questions with known answers or reference documents to systematically measure performance:
    
    *   Determine accuracy or success rate: how often does the RAG system produce the expected answer or contain the facts from the source?
        
    *   Evaluate the quality of answers (completeness, clarity) with the provided context versus without it
        
*   Analyze retrieval performance:
    
    *   Ensure the vector store or search index returns relevant chunks for a variety of queries; measure recall (did the correct reference appear in top K results?)
        
    *   If certain queries fail to retrieve useful context, adjust chunking, embeddings, or add missing data and test again
        
*   Monitor the end-to-end latency of RAG responses (retrieval + LLM generation time) and ensure it is within acceptable bounds for the application
    
*   Gather user feedback if possible:
    
    *   Users or domain experts can review answers for correctness and usefulness, highlighting any mistakes for further tuning
        
    *   Keep track of any queries where the system failed or the answer was poor, then diagnose whether retrieval or generation was the cause
        
*   Iterate on the RAG design based on evaluation findings:
    
    *   Improve indexing (add data, refine chunks) if answers are missing information
        
    *   Refine prompt template that injects retrieved text into the LLM to better utilize the context (maybe the prompt needs to emphasize using the data)
        
    *   If necessary, consider increasing the number of retrieved documents or adjusting the similarity threshold to improve context coverage
        

**Relevant Azure Features and Tools:**

*   **Prompt Flow evaluation flows** – In Azure ML, set up an evaluation flow that runs a batch of query prompts through the RAG system and computes metrics (e.g., compares answers to a ground-truth)
    
*   **Custom evaluation scripts (Python)** – Use Azure ML compute or notebooks to simulate the RAG process on a validation dataset and measure accuracy/precision of answers
    
*   **Azure Cognitive Search query logs** – Analyze search query logs and results to see how often relevant documents are being returned for the test queries (helpful for debugging retrieval)
    
*   **Azure OpenAI usage data** – Monitor the token usage and response timings for the LLM when fed with retrieved contexts (to ensure prompt size is not excessive and latency is manageable)
    
*   **User feedback collection tools** – If the RAG solution is deployed (e.g., a bot or app), use Azure Application Insights or custom logging to gather user ratings or outcome labels for each Q&A interaction
    
*   **Azure Monitor dashboards** – Combine metrics from the search index and the LLM endpoint (availability, errors, performance) to track the RAG solution’s reliability and to spot any regressions after changes
    

## Subsection 4.4 Optimize through fine-tuning
--------------------------------------------

### Sub-subsection 4.4.1: Prepare data for fine-tuning

**Key Knowledge, Concepts, and Tasks:**

*   Identify and gather **training data** suited to the task or domain for which the model will be fine-tuned (e.g. domain-specific Q&A pairs, example dialogues, labeled text samples)
    
*   Clean and preprocess the data:
    
    *   Remove noise, errors, or unwanted content from training examples (ensure quality input/output pairs)
        
    *   Ensure consistent format across the dataset (e.g., all text in UTF-8, similar style in prompts and responses)
        
    *   Anonymize or strip sensitive information if needed, to comply with privacy or compliance guidelines
        
*   Structure the training data in the required format for the target model:
    
    *   For Azure OpenAI chat models, format data as conversations in JSONL with roles (system/user/assistant) and ensure each line is a complete training example
        
    *   For other models, prepare input-output pairs appropriately (could be CSV, JSONL, or TFRecord depending on framework)
        
    *   Include any special tokens or delimiters the model expects between prompt and completion if using completion-style fine-tuning
        
*   Split the data into training and validation sets:
    
    *   Reserve a portion of examples for validation to monitor fine-tuning performance and detect overfitting
        
    *   Ensure the split is representative (covering various types of queries or scenarios in both sets)
        
*   Verify dataset size and diversity:
    
    *   Check that the volume of data is sufficient for fine-tuning (while small fine-tunes are possible, more data generally yields better results)
        
    *   Include diverse examples that cover the range of inputs the model will handle, to avoid narrow tuning that could degrade performance on unseen cases
        
*   Prepare any necessary data storage and accessibility:
    
    *   Upload the prepared dataset to a location accessible by the fine-tuning process (Azure Blob Storage, Azure ML datastore, or directly via Azure AI Studio interface)
        
    *   Ensure the file format and encoding meet the fine-tuning service requirements (e.g., newline-delimited JSON for OpenAI API)
        

**Relevant Azure Features and Tools:**

*   **Azure AI Foundry – Data and Indexes** – Section of Azure ML Studio for managing data files; can be used to upload and store the fine-tuning dataset (e.g., JSONL file)
    
*   **Azure OpenAI fine-tuning data format** – Guidelines and schema provided by Azure OpenAI for training files (such as the specific JSONL structure for chat or completion models)
    
*   **Azure Machine Learning Datastores** – Register cloud storage (Blob, ADLS) in Azure ML to easily access training data in fine-tuning jobs or notebooks
    
*   **Azure ML Data Labeling** – (If applicable) tool to label or curate training data, particularly if creating a dataset for supervised fine-tuning from raw data (e.g., classification or regression labels)
    
*   **Python data preparation libraries** – Use pandas, json libraries, or NLP libraries in Azure ML notebooks to preprocess and format text data prior to fine-tuning
    
*   **Responsible AI considerations** – Azure guidelines or content filters to ensure training data for fine-tuning does not violate usage policies (important to check data against OpenAI content standards if fine-tuning those models)
    

### Sub-subsection 4.4.2: Select an appropriate base model

**Key Knowledge, Concepts, and Tasks:**

*   Determine the **base model** that best matches the task requirements and is eligible for fine-tuning:
    
    *   Consider model capability (Does it support the language or task? e.g., code generation vs. general GPT vs. domain-specific model)
        
    *   Consider model size and performance (larger models may achieve higher accuracy but are costlier to fine-tune and deploy; smaller models might be sufficient for simpler tasks)
        
    *   Ensure the model supports fine-tuning: some Azure OpenAI models (like GPT-3.5 Turbo) allow fine-tuning, whereas others (like certain GPT-4 versions) may not
        
*   Review the base model’s pre-training knowledge and behavior:
    
    *   Choose a model that already has strength in the area of interest (e.g., use a code-focused model as base for a coding assistant, use a conversational model for chatbot tasks)
        
    *   Check if the model has any known limitations that fine-tuning cannot overcome (such as token limit constraints or lacking multi-lingual capability if your use case needs it)
        
*   Consider the **foundation model provider**:
    
    *   Azure OpenAI models (like Davinci, Curie, GPT-3.5 Turbo) are convenient for fine-tuning via Azure’s managed process
        
    *   Open-source models (like Llama 2, GPT-J, etc.) can be fine-tuned in Azure ML with custom training code if needed – pick one with a suitable license and community support
        
*   Factor in the available data versus model complexity:
    
    *   For a very large model, ensure you have enough high-quality training data to meaningfully fine-tune; otherwise a smaller base model might generalize better with limited data
        
    *   If real-time inference cost or latency is a concern, you might opt for a moderately sized model as the base to fine-tune rather than the largest model
        
*   Verify region and resource availability for the chosen model:
    
    *   In Azure OpenAI, not all model types are available in all regions or with fine-tuning enabled – confirm the target model can be fine-tuned in your Azure region
        
    *   Ensure you have access/quotas for the model (some models require special access or have limited preview availability for fine-tuning)
        

**Relevant Azure Features and Tools:**

*   **Azure AI Model Catalog** – Browse available foundation models (Azure OpenAI models like GPT-3.5 family, as well as partner models like Meta Llama) to choose a base; filter for models that support fine-tuning
    
*   **Azure OpenAI Model summary** – Documentation or portal info that lists which models allow fine-tuning (e.g., GPT-3 base models, GPT-3.5 Turbo) and any constraints
    
*   **Azure AI Studio fine-tune UI** – When initiating fine-tuning in Azure AI Studio, you select the base model from a dropdown of supported models
    
*   **Azure Machine Learning registries** – If using custom or community models, the registry/workspace will contain the model checkpoints that can be used as a base for custom fine-tuning jobs
    
*   **Model selection guides** – Azure documentation or the model card info can guide which model is suited for which task (for example, hinting if a model is better at summarization vs. conversation)
    
*   **Compute resource considerations** – Knowledge of Azure ML compute instance types or Azure OpenAI pricing tiers needed for different model sizes (not a tool per se, but informs practical selection)
    

### Sub-subsection 4.4.3: Run a fine-tuning job

**Key Knowledge, Concepts, and Tasks:**

*   Initiate the fine-tuning process for the chosen model with the prepared dataset:
    
    *   For Azure OpenAI, use the fine-tuning workflow to submit a fine-tune job (supplying base model name, training data file, validation file, and hyperparameters)
        
    *   For custom model fine-tuning (open-source models), create and run a training script or pipeline in Azure ML that loads the base model and trains it on your data (possibly using libraries like Transformers)
        
*   Configure fine-tuning parameters:
    
    *   Set the number of epochs, batch size, and learning rate (or use defaults if unsure) – these control how the model will be updated during fine-tuning
        
    *   If the platform allows, enable techniques like early stopping or evaluate on validation set each epoch to prevent overfitting
        
    *   Consider enabling auto-deployment in Azure OpenAI fine-tune (optional) to deploy the model once training is complete, for immediate use
        
*   Use appropriate compute resources:
    
    *   Azure OpenAI fine-tuning jobs run on managed infrastructure automatically; just ensure you have the quota and the job is running in a supported region
        
    *   For Azure ML custom jobs, select a VM SKU with adequate GPU memory if fine-tuning a large model (e.g., NC series VMs for deep learning) and define the environment (Docker image or conda env with necessary frameworks)
        
*   Monitor the fine-tune job progress:
    
    *   Watch the job status in Azure AI Studio or via API – statuses like running, completed, failed
        
    *   Stream or check logs periodically for any issues (like format errors in data or learning problems)
        
    *   Azure OpenAI jobs will output intermediate metrics to a results file; for custom jobs, you might log training loss/accuracy per epoch to stdout or a tracking system
        
*   Handle job completion:
    
    *   Once finished, the fine-tuned model is saved (in Azure OpenAI, a new model entry is created; in custom, you’ll have a model artifact to register)
        
    *   If auto-deployed, test the deployed custom model; if not, proceed to deploy it to an endpoint for inference
        
    *   In case of job failure or suboptimal result, refine parameters or data and resubmit as needed
        

**Relevant Azure Features and Tools:**

*   **Azure AI Studio – Fine-tuning UI** – Guided interface in Azure OpenAI (Foundry) for configuring and submitting fine-tune jobs (with steps to select model, dataset, and parameters)
    
*   **Azure OpenAI Fine-tuning REST API / Python SDK** – Programmatic option to create fine-tuning jobs (e.g., using `openai.Job.create()` via the OpenAI Python SDK or REST endpoints for fine-tuning)
    
*   **Azure Machine Learning Jobs** – If doing custom fine-tuning, use Azure ML job definitions (command jobs or pipeline jobs) to run training code on compute clusters; enables tracking and logging via Azure ML
    
*   **Weights & Biases integration** – Azure OpenAI fine-tuning offers optional integration with W&B to automatically log training metrics and charts for the fine-tune job
    
*   **Azure ML CLI** – Command-line interface to submit and monitor jobs (for custom model fine-tune, e.g., `az ml job create --file fine tune spec.yaml`)
    
*   **Compute resources** – Azure ML Compute clusters or instances for training (e.g., GPU-enabled clusters for large models); Azure OpenAI handles compute internally but may reflect in capacity allocation
    

### Sub-subsection 4.4.4: Evaluate your fine-tuned model

**Key Knowledge, Concepts, and Tasks:**

*   Analyze the fine-tuning output metrics and logs to assess training success:
    
    *   Review the **results file or training logs** for final training loss and token accuracy, and how they improved over epochs
        
    *   Check that training and validation loss decreased and converged – a high gap between them may indicate overfitting
        
    *   Look at token-level accuracy or other provided metrics to gauge how well the model learned the examples
        
*   Validate model performance on a **hold-out test set** or real-world queries:
    
    *   Run the fine-tuned model on examples that were not in training data to see if it generalizes well and truly improved on the base model
        
    *   Compare outputs from the fine-tuned model to outputs from the original base model for the same prompts – confirm that fine-tuning led to better adherence to instructions or correctness as intended
        
    *   Ensure the model retains general capabilities (not so overfit that it fails on inputs outside the fine-tuned scope)
        
*   Gather qualitative and quantitative evaluation:
    
    *   Quantitatively measure improvement if possible (e.g., higher accuracy or BLEU score on an evaluation dataset after fine-tuning)
        
    *   Qualitatively review outputs for style and content – check if the fine-tuned model’s responses meet the desired tone, format, or specificity that was lacking before
        
*   Check for any new issues introduced by fine-tuning:
    
    *   Monitor if the model started to output any undesirable content or errors that weren’t present originally (could happen if training data had biases or format issues)
        
    *   Verify the model still follows base constraints (e.g., OpenAI safety filters still apply; the model should not have learned to ignore system messages unless intended)
        
*   Decide if further tuning is needed:
    
    *   If results are not satisfactory, identify if the cause is insufficient data, inappropriate base model, or suboptimal training parameters and plan a next iteration
        
    *   You may consider _continuous fine-tuning_ – using the newly fine-tuned model as a base for additional fine-tuning on more data, if incremental improvement is needed
        
    *   If results are good, proceed to deploy the fine-tuned model for production usage and keep monitoring performance with real user input
        

**Relevant Azure Features and Tools:**

*   **Azure OpenAI fine-tuning results.csv** – File attached to each fine-tune job containing per-step metrics (training/validation loss, token accuracy) which can be downloaded and reviewed
    
*   **Azure AI Studio – Fine-tune job details** – Visual charts in the portal plotting loss and accuracy over time for training vs validation data, helping to spot overfitting or anomalies
    
*   **Playground testing of fine-tuned model** – After deployment, use the Azure OpenAI Studio Playground or curl/SDK calls to test the new model on various prompts and compare against expectations
    
*   **Prompt Flow for evaluation** – Construct an evaluation pipeline in prompt flow to automatically test the fine-tuned model on a set of queries and measure results (similar to how one would evaluate RAG or prompt variants)
    
*   **A/B testing frameworks** – If deploying alongside the base model, route some queries to each and compare user outcomes or feedback (this can be done via application logic or experimentation frameworks in Azure)
    
*   **Azure Monitor / App Insights** – In production, track metrics for the fine-tuned model’s usage, such as error rates or user feedback ratings, to ensure it performs well and consistently over time