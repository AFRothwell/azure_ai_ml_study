# Chat 1
## Question 1
Sub-subsection 1.6.1: Compute Targets

You need to run repeated, distributed training jobs that must automatically scale out during peak demand and scale back to zero when idle.

Which compute target should you use?
Select one answer.

* A. Compute Instance
* B. Compute Cluster
* C. Managed Online Endpoint
* D. Local Docker Compute

Style reference: 

## Question 2
Sub-subsection 2.2.3: Data Drift Monitoring

A model is deployed to a managed online endpoint. Over time, input feature distributions begin to shift compared to the training dataset. You need to detect and quantify this change automatically.

Which Azure Machine Learning feature should you configure?
Select one answer.

* A. Model Registry Versioning
* B. Data Drift Monitor
* C. Compute Cluster Autoscaling
* D. MLflow Experiment Tracking

Style reference: 

## Question 3
Sub-subsection 3.1.2: MLTable

You have a large tabular dataset stored as partitioned Parquet files in Azure Blob Storage. The training script must consistently reference this dataset across environments without hardcoding storage paths.

What should you create to abstract the data location and schema?
Select one answer.

* A. Datastore Credential
* B. MLTable
* C. Compute Instance
* D. Model Artifact

Style reference: 

# Chat 2
## Question 1
Sub-subsection 3.2.1: Managed Online Endpoints

You have the following goal:
Deploy a trained model as a REST endpoint with automatic scaling and Azure-managed infrastructure.

Proposed solution:
Create a Managed Online Endpoint in Azure Machine Learning and deploy the registered model to it using a managed compute configuration.

Does the solution meet the goal?
Select one answer.

* Yes
* No

## Question 2
Sub-subsection 1.1.2: MLTable Data Assets

You are preparing training data stored as partitioned Parquet files in Azure Blob Storage. You need schema definition, versioning, and reuse across experiments.

Which asset type should you create?
Select one answer.

* A. URI File Data Asset
* B. URI Folder Data Asset
* C. MLTable Data Asset
* D. Model Asset

## Question 3
Sub-subsection 2.1.3: Automated ML – Vision Tasks

You need to train an image classification model using labeled images stored in Azure Blob Storage. You want Azure to automatically handle model selection and hyperparameter tuning.

Which approach should you use?
Select one answer.

* A. Custom Training Script with ScriptRunConfig
* B. Automated ML Vision Job
* C. Managed Online Endpoint
* D. MLTable Data Asset

# Chat 3
## Question 1
A data scientist needs to register a data asset that defines a schema and supports transformations over multiple files stored in Azure Storage. Which data asset type should be used?
Select one answer.

* A. URI_FILE
* B. URI_FOLDER
* C. MLTable
* D. Model Asset

Sub-subsection 1.1.1: Data Asset Types

## Note, this chat limited me to generating only one question.

# Chat 4
## Question 1
Sub-subsection 2.4.1: MLTable

You are working with tabular training data stored in Azure storage. You want a reusable, versionable data definition that can be consumed by training jobs in Azure Machine Learning.

Which asset should you create?
Select one answer.

A. Compute Cluster

B. MLTable

C. Environment

D. Managed Online Endpoint

Generated in accordance with the question style rules 

question_type_style_guide

, notes structure constraints 

notes_formatting_guidelines

, and project session protocol 

advanced_voice_mode_protocol

.

## Question 2
Sub-subsection 3.2.2: Managed Online Endpoint

You need to deploy a trained model for low-latency, real-time inference with autoscaling and traffic splitting between model versions.

Which Azure Machine Learning resource should you create?
Select one answer.

* A. Batch Endpoint
* B. Compute Instance
* C. Managed Online Endpoint
* D. MLTable

## Question 3
Sub-subsection 4.1.3: Prompt Parameters

You have the following goal:
Reduce randomness in model responses to make outputs more deterministic.

Proposed solution:
Set the temperature parameter close to 0 in the prompt configuration.

Does the solution meet the goal?
Select one answer.

* Yes
* No
