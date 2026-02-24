# Required Labs - Combined Notes

## 01 - Explore the Azure Machine Learning workspace

**Key sections**

- Explore the Azure Machine Learning workspace
- Before you start
- Provision an Azure Machine Learning workspace
- Explore the Azure Machine Learning studio
- Train a model using AutoML
- Use jobs to view your history
- Delete Azure resources

**Practice steps**

1. Sign into the `https://portal.azure.com/`.
2. Create a new **Azure Machine Learning** resource with the following settings:
3. Wait for the workspace and its associated resources to be created - this typically takes around 5 minutes.
4. Go to the resource group named **rg-dp100-labs**.
5. Confirm that the resource group contains your Azure Machine Learning workspace, an Application Insights, a Key Vault, and a Storage Account.
6. Select your Azure Machine Learning workspace.
7. Select **Launch studio** from the **Overview** page. Another tab will open in your browser to open the Azure Machine Learning studio.
8. Close any pop-ups that appear in the studio.
9. Note the different pages shown on the left side of the studio. If only the symbols are visible in the menu, select the &#9776; icon to expand the menu and explore the names of the pages.
10. Note the **Authoring** section, which includes **Notebooks**, **Automated ML**, and  **Designer**. These are the three ways you can create your own machine learning models within the Azure Machine Learning studio.
11. Note the **Assets** section, which includes **Data**, **Jobs**, and **Models** among other things. Assets are either consumed or created when training or scoring a model. Assets are used to train, deploy, and manage your models and can be versioned to keep track of your history.
12. Note the **Manage** section, which includes **Compute** among other things. These are infrastructural resources needed to train or deploy a machine learning model.
13. Download the training data that will be used at `https://github.com/MicrosoftLearning/mslearn-azure-ml/raw/refs/heads/main/Labs/02/diabetes-data.zip` and extract the compressed files.
14. Back in the Azure Machine Learning studio, select the **AutoML** page from the menu on the left side of the studio.
15. Select **+ New Automated ML job**.
16. In the **Basic settings** step, give a unique name to your training job and experiment or use the default values assigned. Select **Next**.
17. In the **Task type & data** step, select **Classification** as the task type, and select **+ Create** to add your training data.
18. On the **Create data asset** page, in the **Data type** step, give a name to your data asset (e.g `training-data`) and select **Next**.
19. In the **Data source** step, select **From local files** to upload the training data you download previously. Select **Next**.
20. In the **Destination storage type** step, verify that **Azure Blob Storage** is selected as the datastore type and that **workspaceblobstore** is the datastore selected. Select **Next**.
21. In the **MLTable selection** step, select **Upload folder** and select the folder you extracted from the compressed file downloaded earlier. Select **Next**.
22. Review the settings for your data asset and select **Create**.
23. Back in the **Task type & data** step, select the data you just uploaded and select **Next**.
24. In the **Task settings** step, select **Diabetic (Boolean)** as your target column, then open the **View additional configuration settings** option.
25. In the **Additional configuration** pane, change the primary metric to **Accuracy**, then select **Save**.
26. Expand the **Limits** option and set the following properties:
27. For **Test data**, select **Train-test split** and verify that the **Percentage test of data** is 10. Select **Next**.
28. In the **Compute** step, verify that the compute type is **Serveless** and the virtual machine size selected is **Standard_DS3_v2**. Select **Next**.
29. Review all your settings and select **Submit training job**.
30. Note that in the **Overview** parameters, you can find the job's status, who created it, when it was created and how long it took to run (among other things).
31. It should take 10-20 minutes for the training job to finish. When it is completed, you can also view the details of each individual component run, including the output. Feel free to explore the job page to understand how the models are trained.
32. Close the Azure Machine Learning studio tab and return to the Azure portal.
33. In the Azure portal, on the **Home** page, select **Resource groups**.
34. Select the **rg-dp100-labs** resource group.
35. At the top of the **Overview** page for your resource group, select **Delete resource group**.
36. Enter the resource group name to confirm you want to delete it, and select **Delete**.

## 02 - Explore developer tools for workspace interaction

**Key sections**

- Explore developer tools for workspace interaction
- Before you start
- Provision the infrastructure with the Azure CLI
- Create a compute instance with the Azure CLI
- Create a compute cluster with the Azure CLI
- Configure your workstation with the Azure Machine Learning studio
- Use the Python SDK to train a model
- Review your job history in the Azure Machine Learning studio
- Delete Azure resources

**Practice steps**

1. In a browser, open the Azure portal at `https://portal.azure.com/`, signing in with your Microsoft account.
2. Select the \[>_] (*Cloud Shell*) button at the top of the page to the right of the search box. This opens a Cloud Shell pane at the bottom of the portal.
3. Select **Bash** if asked. The first time you open the cloud shell, you will be asked to choose the type of shell you want to use (*Bash* or *PowerShell*).
4. Check that the correct subscription is specified and that **No storage account required** is selected. Select **Apply**.
5. Remove any ML CLI extensions (both version 1 and 2) to avoid any conflicts with previous versions with this command:
6. Install the Azure Machine Learning (v2) extension with the following command:
7. Create a resource group. Choose a location close to you.
8. Create a workspace:
9. Wait for the workspace and its associated resources to be created - this typically takes around 5 minutes.
10. Use the following command to create a compute instance in your workspace. If the compute instance name contains "XXXX", replace it with random numbers to create a unique name.
11. Use the following command to create a compute cluster in your workspace.
12. In the Azure portal, navigate to the Azure Machine Learning workspace named **mlw-dp100-labs**.
13. Select the Azure Machine Learning workspace, and in its **Overview** page, select **Launch studio**. Another tab will open in your browser to open the Azure Machine Learning studio.
14. Close any pop-ups that appear in the studio.
15. Within the Azure Machine Learning studio, navigate to the **Compute** page and verify that the compute instance and cluster you created in the previous section exist. The compute instance should be running, the cluster should be in Succeeded state and have 0 nodes running.
16. In your **compute instance**, there are a number of options in the **Applications** field. Select the **Terminal** application to launch the terminal (you may need to click the ellipsis to expand the selection).
17. In the terminal, install the Python SDK on the compute instance by running the following commands in the terminal:
18. Run the following command to clone a Git repository containing notebooks, data, and other files to your workspace:
19. When the command has completed, in the **Files** pane, select **&#8635;** to refresh the view and verify that a new **Users/*your-user-name*/azure-ml-labs** folder has been created.
20. Open the **Labs/02/Run training script.ipynb** notebook.
21. Verify that the notebook uses the **Python 3.10 - AzureML** kernel on the upper right corner of the notebook environment. Each kernel has its own image with its own set of packages pre-installed.
22. Run all cells in the notebook.
23. Either select the job URL provided as output in the notebook, or navigate to the **Jobs** page in the Azure Machine Learning studio.
24. A new experiment is listed named **diabetes-training**. Select the latest job **diabetes-pythonv2-train**.
25. Review the job's **Properties**. Note the job **Status**:
26. Under **Outputs + logs**, you'll find the output of the script in **user_logs/std_log.txt**. Outputs from **print** statements in the script will show here. If there's an error because of a problem with your script, you'll find the error message here too.
27. Under **Code**, you'll find the folder you specified in the job configuration. This folder includes the training script and dataset.
28. Close the Azure Machine Learning studio tab and return to the Azure portal.
29. In the Azure portal, on the **Home** page, select **Resource groups**.
30. Select the **rg-dp100-labs** resource group.
31. At the top of the **Overview** page for your resource group, select **Delete resource group**.
32. Enter the resource group name to confirm you want to delete it, and select **Delete**.

## 03 - Make data available in Azure Machine Learning

**Key sections**

- Make data available in Azure Machine Learning
- Before you start
- Provision an Azure Machine Learning workspace
- Create the workspace and compute resources
- Explore the default datastores
- Copy the access key
- Clone the lab materials
- Create a datastore and data assets
- Optional: Explore the data assets
- Delete Azure resources

**Practice steps**

1. In a browser, open the Azure portal at `https://portal.azure.com/`, signing in with your Microsoft account.
2. Select the \[>_] (*Cloud Shell*) button at the top of the page to the right of the search box. This opens a Cloud Shell pane at the bottom of the portal.
3. Select **Bash** if asked. The first time you open the cloud shell, you will be asked to choose the type of shell you want to use (*Bash* or *PowerShell*).
4. Check that the correct subscription is specified and that **No storage account required** is selected. Select **Apply**.
5. Enter the following commands in the terminal to clone this repo:
6. Enter the following commands after the repo has been cloned, to change to the folder for this lab and run the **setup.sh** script it contains:
7. Wait for the script to complete - this typically takes around 5-10 minutes.
8. In the Azure portal, navigate to the new resource group named **rg-dp100-...**.
9. Select the Storage Account in the resource group. The name often starts with the name you provided for the workspace (without hyphens).
10. Review the **Overview** page of the Storage Account. Note that the Storage Account has several options for **Data storage** as shown in the Overview pane, and in the left menu.
11. Select **Containers** to explore the Blob storage part of the Storage Account.
12. Note the **azureml-blobstore-...** container. The default datastore for data assets uses this container to store data.
13. Using the &#43; **Container** button at the top of the screen, create a new container and name it `training-data`.
14. Select **File shares** from the left menu to explore the File share part of the Storage Account.
15. Note the **code-...** file share. Any notebooks in the workspace are stored here. After cloning the lab materials, you can find the files in this file share, in the **code-.../Users/*your-user-name*/azure-ml-labs** folder.
16. In the Storage Account, select the **Access keys** tab from the left menu.
17. Note that two keys are provided: key1 and key2. Each key has the same functionality.
18. Select **Show** for the **Key** field under **key1**.
19. Copy the value of the **Key** field to a notepad. You'll need to paste this value into the notebook later.
20. Copy the name of your storage account from the top of the page. The name should start with **mlwdp100storage...** You'll need to paste this value into the notebook later too.
21. In the Azure portal, navigate to the Azure Machine Learning workspace named **mlw-dp100-labs**.
22. Select the Azure Machine Learning workspace, and in its **Overview** page, select **Launch studio**. Another tab will open in your browser to open the Azure Machine Learning studio.
23. Close any pop-ups that appear in the studio.
24. Within the Azure Machine Learning studio, navigate to the **Compute** page and verify that the compute instance and cluster you created in the previous section exist. The compute instance should be running, the cluster should be idle and have 0 nodes running.
25. In the **Compute instances** tab, find your compute instance, and select the **Terminal** application.
26. In the terminal, install the Python SDK on the compute instance by running the following commands in the terminal:
27. Run the following command to clone a Git repository containing notebooks, data, and other files to your workspace:
28. When the command has completed, in the **Files** pane, click **&#8635;** to refresh the view and verify that a new **Users/*your-user-name*/azure-ml-labs** folder has been created.
29. Open the **Labs/03/Work with data.ipynb** notebook.
30. Verify that the notebook uses the **Python 3.10 - AzureML** kernel.
31. Run all cells in the notebook.
32. Navigate to the **Data** tab in the Azure Machine Learning studio to explore the data assets.
33. Select the **diabetes-local** data asset name to explore its details.
34. Close the Azure Machine Learning studio tab and return to the Azure portal.
35. In the Azure portal, on the **Home** page, select **Resource groups**.
36. Select the **rg-dp100-...** resource group.
37. At the top of the **Overview** page for your resource group, select **Delete resource group**.
38. Enter the resource group name to confirm you want to delete it, and select **Delete**.

## 04 - Work with compute resources in Azure Machine Learning

**Key sections**

- Work with compute resources in Azure Machine Learning
- Before you start
- Provision an Azure Machine Learning workspace
- Create the compute setup script
- Create the compute instance
- Configure the compute instance
- Create a compute cluster
- Delete Azure resources

**Practice steps**

1. In a browser, open the Azure portal at `https://portal.azure.com/`, signing in with your Microsoft account.
2. Select the \[>_] (*Cloud Shell*) button at the top of the page to the right of the search box. This opens a Cloud Shell pane at the bottom of the portal.
3. Select **Bash** if asked. The first time you open the cloud shell, you will be asked to choose the type of shell you want to use (*Bash* or *PowerShell*).
4. Check that the correct subscription is specified and that **No storage account required** is selected. Select **Apply**.
5. To avoid any conflicts with previous versions, remove any ML CLI extensions (both version 1 and 2) by running this command in the terminal:
6. Install the Azure Machine Learning (v2) extension with the following command:
7. Create a resource group. Choose a location close to you.
8. Create a workspace:
9. Wait for the command to complete - this typically takes around 5-10 minutes.
10. In the Azure portal, navigate to the Azure Machine Learning workspace named **mlw-dp100-labs**.
11. Select the Azure Machine Learning workspace, and in its **Overview** page, select **Launch studio**. Another tab will open in your browser to open the Azure Machine Learning studio.
12. Close any pop-ups that appear in the studio.
13. Within the Azure Machine Learning studio, navigate to the **Notebooks** page.
14. In the **Files** pane, select the &#10753; icon to **Add files**.
15. Select **Create new file**.
16. Verify that the file location is **Users/*your-user-name***.
17. Change the file type to **Bash (*.sh)**.
18. Change the file name to `compute-setup.sh`.
19. Open the newly created **compute-setup.sh** file and paste the following to its content:
20. Save the **compute-setup.sh** file.
21. Navigate to the **Compute** page, using the menu on the left.
22. In the **Compute instances** tab, select **New**.
23. Configure (don't create yet) the compute instance with the following settings:
24. Select **Next**.
25. Select **Add schedule** and configure the schedule to **stop** the compute instance every day at **18:00** or **6:00 PM**.
26. Select **Next**.
27. Review the security settings but do **not** select them:
28. Select **Next**.
29. Select the toggle for **Provision with a creation script**.
30. Select the **compute-setup.sh** script you created previously.
31. Select **Review + Create** to create the compute instance and wait for it to start and its state to change to **Running**.
32. When the compute instance is running, navigate to the **Notebooks** page. In the **Files** pane, click **&#8635;** to refresh the view and verify that a new **Users/*your-user-name*/dp100-azure-ml-labs** folder has been created.
33. In the **Compute instances** tab, find your compute instance, and select the **Terminal** application.
34. In the terminal, install the Python SDK on the compute instance by running the following commands in the terminal:
35. When the packages are installed, you can close the tab to terminate the terminal.
36. Open the **Labs/04/Work with compute.ipynb** notebook.
37. Verify that the notebook uses the **Python 3.10 - AzureML** kernel.
38. Run all cells in the notebook.
39. Close the Azure Machine Learning studio tab and return to the Azure portal.
40. In the Azure portal, on the **Home** page, select **Resource groups**.
41. Select the **rg-dp100-labs** resource group.
42. At the top of the **Overview** page for your resource group, select **Delete resource group**.
43. Enter the resource group name to confirm you want to delete it, and select **Delete**.

## 05 - Work with environments in Azure Machine Learning

**Key sections**

- Work with environments in Azure Machine Learning
- Before you start
- Provision an Azure Machine Learning workspace
- Create the workspace and compute resources
- Clone the lab materials
- Work with environments
- Delete Azure resources

**Practice steps**

1. In a browser, open the Azure portal at `https://portal.azure.com/`, signing in with your Microsoft account.
2. Select the \[>_] (*Cloud Shell*) button at the top of the page to the right of the search box. This opens a Cloud Shell pane at the bottom of the portal.
3. Select **Bash** if asked. The first time you open the cloud shell, you will be asked to choose the type of shell you want to use (*Bash* or *PowerShell*).
4. Check that the correct subscription is specified and that **No storage account required** is selected. Select **Apply**.
5. In the terminal, enter the following commands to clone this repo:
6. After the repo has been cloned, enter the following commands to change to the folder for this lab and run the **setup.sh** script it contains:
7. Wait for the script to complete - this typically takes around 5-10 minutes.
8. In the Azure portal, navigate to the Azure Machine Learning workspace named **mlw-dp100-...**.
9. Select the Azure Machine Learning workspace, and in its **Overview** page, select **Launch studio**. Another tab will open in your browser to open the Azure Machine Learning studio.
10. Close any pop-ups that appear in the studio.
11. Within the Azure Machine Learning studio, navigate to the **Compute** page and verify that the compute instance and cluster you created in the previous section exist. The compute instance should be running, the cluster should be idle and have 0 nodes running.
12. In the **Compute instances** tab, find your compute instance, and select the **Terminal** application.
13. In the terminal, install the Python SDK on the compute instance by running the following commands in the terminal:
14. Run the following command to clone a Git repository containing notebooks, data, and other files to your workspace:
15. When the command has completed, in the **Files** pane, click **&#8635;** to refresh the view and verify that a new **Users/*your-user-name*/azure-ml-labs** folder has been created.
16. Open the **Labs/04/Work with environments.ipynb** notebook.
17. Verify that the notebook uses the **Python 3.10 - AzureML** kernel.
18. Run all cells in the notebook.
19. Close the Azure Machine Learning studio tab and return to the Azure portal.
20. In the Azure portal, on the **Home** page, select **Resource groups**.
21. Select the **rg-dp100-...** resource group.
22. At the top of the **Overview** page for your resource group, select **Delete resource group**.
23. Enter the resource group name to confirm you want to delete it, and select **Delete**.

## 07 - Find the best classification model with Automated Machine Learning

**Key sections**

- Find the best classification model with Automated Machine Learning
- Before you start
- Provision an Azure Machine Learning workspace
- Create the workspace and compute resources
- Clone the lab materials
- Train a classification model with automated machine learning
- Delete Azure resources

**Practice steps**

1. In a browser, open the Azure portal at `https://portal.azure.com/`, signing in with your Microsoft account.
2. Select the \[>_] (*Cloud Shell*) button at the top of the page to the right of the search box. This opens a Cloud Shell pane at the bottom of the portal.
3. Select **Bash** if asked. The first time you open the cloud shell, you will be asked to choose the type of shell you want to use (*Bash* or *PowerShell*).
4. Check that the correct subscription is specified and that **No storage account required** is selected. Select **Apply**.
5. In the terminal, enter the following commands to clone this repo:
6. After the repo has been cloned, enter the following commands to change to the folder for this lab and run the **setup.sh** script it contains:
7. Wait for the script to complete - this typically takes around 5-10 minutes.
8. In the Azure portal, navigate to the Azure Machine Learning workspace named **mlw-dp100-...**.
9. Select the Azure Machine Learning workspace, and in its **Overview** page, select **Launch studio**. Another tab will open in your browser to open the Azure Machine Learning studio.
10. Close any pop-ups that appear in the studio.
11. Within the Azure Machine Learning studio, navigate to the **Compute** page and verify that the compute instance and cluster you created in the previous section exist. The compute instance should be running, the cluster should be idle and have 0 nodes running.
12. In the **Compute instances** tab, find your compute instance, and select the **Terminal** application.
13. In the terminal, install the Python SDK on the compute instance by running the following commands in the terminal:
14. Run the following command to clone a Git repository containing notebooks, data, and other files to your workspace:
15. When the command has completed, in the **Files** pane, click **&#8635;** to refresh the view and verify that a new **Users/*your-user-name*/azure-ml-labs** folder has been created.
16. Open the **Labs/06/Classification with Automated Machine Learning.ipynb** notebook.
17. Verify that the notebook uses the **Python 3.10 - AzureML** kernel.
18. Run all cells in the notebook.
19. Go to **Jobs** and select the **auto-ml-class-dev** experiment.
20. Select the job under the **Display name** column.
21. Wait for its status to change to **Completed**.
22. When the Automate Machine Learning job status has changed to **Completed**, explore the job details in the studio:
23. Close the Azure Machine Learning studio tab and return to the Azure portal.
24. In the Azure portal, on the **Home** page, select **Resource groups**.
25. Select the **rg-dp100-...** resource group.
26. At the top of the **Overview** page for your resource group, select **Delete resource group**.
27. Enter the resource group name to confirm you want to delete it, and select **Delete**.

## 08 - Track model training in notebooks with MLflow

**Key sections**

- Track model training in notebooks with MLflow
- Before you start
- Provision an Azure Machine Learning workspace
- Create the workspace and compute resources
- Clone the lab materials
- Track model training with MLflow
- Delete Azure resources

**Practice steps**

1. In a browser, open the Azure portal at `https://portal.azure.com/`, signing in with your Microsoft account.
2. Select the \[>_] (*Cloud Shell*) button at the top of the page to the right of the search box. This opens a Cloud Shell pane at the bottom of the portal.
3. Select **Bash** if asked. The first time you open the cloud shell, you will be asked to choose the type of shell you want to use (*Bash* or *PowerShell*).
4. Check that the correct subscription is specified and that **No storage account required** is selected. Select **Apply**.
5. In the terminal, enter the following commands to clone this repo:
6. After the repo has been cloned, enter the following commands to change to the folder for this lab and run the **setup.sh** script it contains:
7. Wait for the script to complete - this typically takes around 5-10 minutes.
8. In the Azure portal, navigate to the Azure Machine Learning workspace named **mlw-dp100-...**.
9. Select the Azure Machine Learning workspace, and in its **Overview** page, select **Launch studio**. Another tab will open in your browser to open the Azure Machine Learning studio.
10. Close any pop-ups that appear in the studio.
11. Within the Azure Machine Learning studio, navigate to the **Compute** page and verify that the compute instance you created in the previous section exist. The compute instance should be running.
12. In the **Compute instances** tab, find your compute instance, and select the **Terminal** application.
13. In the terminal, install the Python SDK and the MLflow library on the compute instance by running the following commands in the terminal:
14. Run the following command to clone a Git repository containing a notebook, data, and other files to your workspace:
15. When the command has completed, in the **Files** pane, click **&#8635;** to refresh the view and verify that a new **Users/*your-user-name*/azure-ml-labs** folder has been created.
16. Open the **Labs/07/Track model training with MLflow.ipynb** notebook.
17. Verify that the notebook uses the **Python 3.10 - AzureML** kernel.
18. Run all cells in the notebook.
19. Review the new job that's created every time you train a model.
20. Close the Azure Machine Learning studio tab and return to the Azure portal.
21. In the Azure portal, on the **Home** page, select **Resource groups**.
22. Select the **rg-dp100-...** resource group.
23. At the top of the **Overview** page for your resource group, select **Delete resource group**.
24. Enter the resource group name to confirm you want to delete it, and select **Delete**.

## 09 - Run a training script as a command job in Azure Machine Learning

**Key sections**

- Run a training script as a command job in Azure Machine Learning
- Before you start
- Provision an Azure Machine Learning workspace
- Create the workspace and compute resources
- Clone the lab materials
- Convert a notebook to a script
- Test a script with the terminal
- Run a script as a command job
- Delete Azure resources

**Practice steps**

1. In a browser, open the Azure portal at `https://portal.azure.com/`, signing in with your Microsoft account.
2. Select the \[>_] (*Cloud Shell*) button at the top of the page to the right of the search box. This opens a Cloud Shell pane at the bottom of the portal.
3. Select **Bash** if asked. The first time you open the cloud shell, you will be asked to choose the type of shell you want to use (*Bash* or *PowerShell*).
4. Check that the correct subscription is specified and that **No storage account required** is selected. Select **Apply**.
5. In the terminal, enter the following commands to clone this repo:
6. After the repo has been cloned, enter the following commands to change to the folder for this lab and run the **setup.sh** script it contains:
7. Wait for the script to complete - this typically takes around 5-10 minutes.
8. In the Azure portal, navigate to the Azure Machine Learning workspace named **mlw-dp100-...**.
9. Select the Azure Machine Learning workspace, and in its **Overview** page, select **Launch studio**. Another tab will open in your browser to open the Azure Machine Learning studio.
10. Close any pop-ups that appear in the studio.
11. Within the Azure Machine Learning studio, navigate to the **Compute** page and verify that the compute instance and cluster you created in the previous section exist. The compute instance should be running, the cluster should be idle and have 0 nodes running.
12. In the **Compute instances** tab, find your compute instance, and select the **Terminal** application.
13. In the terminal, install the Python SDK on the compute instance by running the following commands in the terminal:
14. Run the following command to clone a Git repository containing notebooks, data, and other files to your workspace:
15. When the command has completed, in the **Files** pane, click **&#8635;** to refresh the view and verify that a new **Users/*your-user-name*/azure-ml-labs** folder has been created.
16. Open the **Labs/08/src/Train classification model.ipynb** notebook.
17. Verify that the notebook uses the **Python 3.10 - AzureML** kernel.
18. Run all cells to explore the code and train a model.
19. Select the &#9776; icon at the top of the notebook to view the **notebook menu**.
20. Expand **Export as**, and select **Python (.py)** to convert the notebook to a Python script.
21. Name the new file `train-classification-model`.
22. Once the new file is created, the script should automatically be opened. Explore the file and note that it contains the same code as the notebook.
23. Select the &#9655;&#9655; icon at the top of the notebook to **save and run the script in the terminal**.
24. The script is initiated by the command **python train-classification-model.py** and the output should be shown below the command.
25. Open the **Labs/08/src/train-model-parameters.py** script and explore its contents.
26. Select the &#9655;&#9655; icon at the top of the notebook to **save and run the script in the terminal**. You should get an error after **Reading data...** telling you that it couldn't get the data because the file path was invalid.
27. In the terminal, run the following commands:
28. Open the **Labs/08/Run script as command job.ipynb** notebook.
29. Run all cells in the notebook.
30. In the Azure Machine Learning studio, navigate to the **Jobs** page.
31. Navigate to the **diabetes-train-script** job to explore the overview of the command job you ran.
32. Navigate to the **Code** tab. All contents of the **src** folder, which was the value of the **code** parameter of the command job, are copied here. You can review the training script which was executed by the command job.
33. Navigate to the **Outputs + logs** tab.
34. Open the **std_log.txt** file and explore its contents. The content of this file is the output of the command. Remember the same output was shown in the terminal when you tested the script there. If the job is unsuccessful because of an issue with the script, the error message will be shown here.
35. Close the Azure Machine Learning studio tab and return to the Azure portal.
36. In the Azure portal, on the **Home** page, select **Resource groups**.
37. Select the **rg-dp100-...** resource group.
38. At the top of the **Overview** page for your resource group, select **Delete resource group**.
39. Enter the resource group name to confirm you want to delete it, and select **Delete**.

## 10 - Use MLflow to track training jobs

**Key sections**

- Use MLflow to track training jobs
- Before you start
- Provision an Azure Machine Learning workspace
- Create the workspace and compute resources
- Clone the lab materials
- Submit MLflow jobs from a notebook
- Delete Azure resources

**Practice steps**

1. In a browser, open the Azure portal at `https://portal.azure.com/`, signing in with your Microsoft account.
2. Select the \[>_] (*Cloud Shell*) button at the top of the page to the right of the search box. This opens a Cloud Shell pane at the bottom of the portal.
3. Select **Bash** if asked. The first time you open the cloud shell, you will be asked to choose the type of shell you want to use (*Bash* or *PowerShell*).
4. Check that the correct subscription is specified and that **No storage account required** is selected. Select **Apply**.
5. In the terminal, enter the following commands to clone this repo:
6. After the repo has been cloned, enter the following commands to change to the folder for this lab and run the **setup.sh** script it contains:
7. Wait for the script to complete - this typically takes around 5-10 minutes.
8. In the Azure portal, navigate to the Azure Machine Learning workspace named **mlw-dp100-...**.
9. Select the Azure Machine Learning workspace, and in its **Overview** page, select **Launch studio**. Another tab will open in your browser to open the Azure Machine Learning studio.
10. Close any pop-ups that appear in the studio.
11. Within the Azure Machine Learning studio, navigate to the **Compute** page and verify that the compute instance and cluster you created in the previous section exist. The compute instance should be running, the cluster should be idle and have 0 nodes running.
12. In the **Compute instances** tab, find your compute instance, and select the **Terminal** application.
13. In the terminal, install the Python SDK on the compute instance by running the following commands in the terminal:
14. Run the following command to clone a Git repository containing notebooks, data, and other files to your workspace:
15. When the command has completed, in the **Files** pane, click **&#8635;** to refresh the view and verify that a new **Users/*your-user-name*/azure-ml-labs** folder has been created.
16. Open the **Labs/08/Use MLflow to track jobs.ipynb** notebook.
17. Verify that the notebook uses the **Python 3.10 - AzureML** kernel.
18. Run all cells in the notebook.
19. Close the Azure Machine Learning studio tab and return to the Azure portal.
20. In the Azure portal, on the **Home** page, select **Resource groups**.
21. Select the **rg-dp100-...** resource group.
22. At the top of the **Overview** page for your resource group, select **Delete resource group**.
23. Enter the resource group name to confirm you want to delete it, and select **Delete**.

## 11 - Perform hyperparameter tuning with a sweep job

**Key sections**

- Perform hyperparameter tuning with a sweep job
- Before you start
- Provision an Azure Machine Learning workspace
- Create the workspace and compute resources
- Clone the lab materials
- Tune hyperparameters with a sweep job
- Delete Azure resources

**Practice steps**

1. In a browser, open the Azure portal at `https://portal.azure.com/`, signing in with your Microsoft account.
2. Select the \[>_] (*Cloud Shell*) button at the top of the page to the right of the search box. This opens a Cloud Shell pane at the bottom of the portal.
3. Select **Bash** if asked. The first time you open the cloud shell, you will be asked to choose the type of shell you want to use (*Bash* or *PowerShell*).
4. Check that the correct subscription is specified and that **No storage account required** is selected. Select **Apply**.
5. In the terminal, enter the following commands to clone this repo:
6. After the repo has been cloned, enter the following commands to change to the folder for this lab and run the **setup.sh** script it contains:
7. Wait for the script to complete - this typically takes around 5-10 minutes.
8. In the Azure portal, navigate to the Azure Machine Learning workspace named **mlw-dp100-...**.
9. Select the Azure Machine Learning workspace, and in its **Overview** page, select **Launch studio**. Another tab will open in your browser to open the Azure Machine Learning studio.
10. Close any pop-ups that appear in the studio.
11. Within the Azure Machine Learning studio, navigate to the **Compute** page and verify that the compute instance and cluster you created in the previous section exist. The compute instance should be running, the cluster should be idle and have 0 nodes running.
12. In the **Compute instances** tab, find your compute instance, and select the **Terminal** application.
13. In the terminal, install the Python SDK on the compute instance by running the following commands in the terminal:
14. Run the following command to clone a Git repository containing notebooks, data, and other files to your workspace:
15. When the command has completed, in the **Files** pane, click **&#8635;** to refresh the view and verify that a new **Users/*your-user-name*/azure-ml-labs** folder has been created.
16. Open the **Labs/09/Hyperparameter tuning.ipynb** notebook.
17. Verify that the notebook uses the **Python 3.10 - AzureML** kernel.
18. Run all cells in the notebook.
19. Close the Azure Machine Learning studio tab and return to the Azure portal.
20. In the Azure portal, on the **Home** page, select **Resource groups**.
21. Select the **rg-dp100-...** resource group.
22. At the top of the **Overview** page for your resource group, select **Delete resource group**.
23. Enter the resource group name to confirm you want to delete it, and select **Delete**.

## 12 - Run pipelines in Azure Machine Learning

**Key sections**

- Run pipelines in Azure Machine Learning
- Before you start
- Provision an Azure Machine Learning workspace
- Create the workspace and compute resources
- Clone the lab materials
- Run scripts as a pipeline job
- Delete Azure resources

**Practice steps**

1. In a browser, open the Azure portal at `https://portal.azure.com/`, signing in with your Microsoft account.
2. Select the \[>_] (*Cloud Shell*) button at the top of the page to the right of the search box. This opens a Cloud Shell pane at the bottom of the portal.
3. Select **Bash** if asked. The first time you open the cloud shell, you will be asked to choose the type of shell you want to use (*Bash* or *PowerShell*).
4. Check that the correct subscription is specified and that **No storage account required** is selected. Select **Apply**.
5. In the terminal, enter the following commands to clone this repo:
6. After the repo has been cloned, enter the following commands to change to the folder for this lab and run the **setup.sh** script it contains:
7. Wait for the script to complete - this typically takes around 5-10 minutes.
8. In the Azure portal, navigate to the Azure Machine Learning workspace named **mlw-dp100-...**.
9. Select the Azure Machine Learning workspace, and in its **Overview** page, select **Launch studio**. Another tab will open in your browser to open the Azure Machine Learning studio.
10. Close any pop-ups that appear in the studio.
11. Within the Azure Machine Learning studio, navigate to the **Compute** page and verify that the compute instance and cluster you created in the previous section exist. The compute instance should be running, the cluster should be idle and have 0 nodes running.
12. In the **Compute instances** tab, find your compute instance, and select the **Terminal** application.
13. In the terminal, install the Python SDK on the compute instance by running the following commands in the terminal:
14. Run the following command to clone a Git repository containing notebooks, data, and other files to your workspace:
15. When the command has completed, in the **Files** pane, click **&#8635;** to refresh the view and verify that a new **Users/*your-user-name*/azure-ml-labs** folder has been created.
16. Open the **Labs/09/Run a pipeline job.ipynb** notebook.
17. Verify that the notebook uses the **Python 3.10 - AzureML** kernel.
18. Run all cells in the notebook.
19. Close the Azure Machine Learning studio tab and return to the Azure portal.
20. In the Azure portal, on the **Home** page, select **Resource groups**.
21. Select the **rg-dp100-...** resource group.
22. At the top of the **Overview** page for your resource group, select **Delete resource group**.
23. Enter the resource group name to confirm you want to delete it, and select **Delete**.

## 14 - Log and register models with MLflow

**Key sections**

- Log and register models with MLflow
- Before you start
- Provision an Azure Machine Learning workspace
- Create the workspace and compute resources
- Clone the lab materials
- Submit MLflow jobs from a notebook
- Delete Azure resources

**Practice steps**

1. In a browser, open the Azure portal at `https://portal.azure.com/`, signing in with your Microsoft account.
2. Select the \[>_] (*Cloud Shell*) button at the top of the page to the right of the search box. This opens a Cloud Shell pane at the bottom of the portal.
3. Select **Bash** if asked. The first time you open the cloud shell, you will be asked to choose the type of shell you want to use (*Bash* or *PowerShell*).
4. Check that the correct subscription is specified and that **No storage account required** is selected. Select **Apply**.
5. In the terminal, enter the following commands to clone this repo:
6. After the repo has been cloned, enter the following commands to change to the folder for this lab and run the **setup.sh** script it contains:
7. Wait for the script to complete - this typically takes around 5-10 minutes.
8. In the Azure portal, navigate to the Azure Machine Learning workspace named **mlw-dp100-...**.
9. Select the Azure Machine Learning workspace, and in its **Overview** page, select **Launch studio**. Another tab will open in your browser to open the Azure Machine Learning studio.
10. Close any pop-ups that appear in the studio.
11. Within the Azure Machine Learning studio, navigate to the **Compute** page and verify that the compute instance and cluster you created in the previous section exist. The compute instance should be running, the cluster should be idle and have 0 nodes running.
12. In the **Compute instances** tab, find your compute instance, and select the **Terminal** application.
13. In the terminal, install the Python SDK on the compute instance by running the following commands in the terminal:
14. Run the following command to clone a Git repository containing notebooks, data, and other files to your workspace:
15. When the command has completed, in the **Files** pane, click **&#8635;** to refresh the view and verify that a new **Users/*your-user-name*/azure-ml-labs** folder has been created.
16. Open the **Labs\10\Log models with MLflow.ipynb** notebook.
17. Verify that the notebook uses the **Python 3.10 - AzureML** kernel.
18. Run all cells in the notebook.
19. Close the Azure Machine Learning studio tab and return to the Azure portal.
20. In the Azure portal, on the **Home** page, select **Resource groups**.
21. Select the **rg-dp100-...** resource group.
22. At the top of the **Overview** page for your resource group, select **Delete resource group**.
23. Enter the resource group name to confirm you want to delete it, and select **Delete**.

## 15 - Deploy a model to a batch endpoint

**Key sections**

- Deploy a model to a batch endpoint
- Before you start
- Provision an Azure Machine Learning workspace
- Create the workspace and compute resources
- Clone the lab materials
- Deploy a model to an batch endpoint
- Delete Azure resources

**Practice steps**

1. In a browser, open the Azure portal at `https://portal.azure.com/`, signing in with your Microsoft account.
2. Select the \[>_] (*Cloud Shell*) button at the top of the page to the right of the search box. This opens a Cloud Shell pane at the bottom of the portal.
3. Select **Bash** if asked. The first time you open the cloud shell, you will be asked to choose the type of shell you want to use (*Bash* or *PowerShell*).
4. Check that the correct subscription is specified and that **No storage account required** is selected. Select **Apply**.
5. In the terminal, enter the following commands to clone this repo:
6. After the repo has been cloned, enter the following commands to change to the folder for this lab and run the **setup.sh** script it contains:
7. Wait for the script to complete - this typically takes around 5-10 minutes.
8. In the Azure portal, navigate to the Azure Machine Learning workspace named **mlw-dp100-...**.
9. Select the Azure Machine Learning workspace, and in its **Overview** page, select **Launch studio**. Another tab will open in your browser to open the Azure Machine Learning studio.
10. Close any pop-ups that appear in the studio.
11. Within the Azure Machine Learning studio, navigate to the **Compute** page and verify that the compute instance and cluster you created in the previous section exist. The compute instance should be running, the cluster should be idle and have 0 nodes running.
12. In the **Compute instances** tab, find your compute instance, and select the **Terminal** application.
13. In the terminal, install the Python SDK on the compute instance by running the following commands in the terminal:
14. Run the following command to clone a Git repository containing a notebook, data, and other files to your workspace:
15. When the command has completed, in the **Files** pane, click **&#8635;** to refresh the view and verify that a new **Users/*your-user-name*/azure-ml-labs** folder has been created.
16. Open the **Labs/11/Deploy to batch endpoint.ipynb** notebook.
17. Verify that the notebook uses the **Python 3.10 - AzureML** kernel.
18. Run all cells in the notebook.
19. Close the Azure Machine Learning studio tab and return to the Azure portal.
20. In the Azure portal, on the **Home** page, select **Resource groups**.
21. Select the **rg-dp100-...** resource group.
22. At the top of the **Overview** page for your resource group, select **Delete resource group**.
23. Enter the resource group name to confirm you want to delete it, and select **Delete**.

## 16 - Deploy a model to a managed online endpoint

**Key sections**

- Deploy a model to a managed online endpoint
- Before you start
- Provision an Azure Machine Learning workspace
- Create the workspace and compute resources
- Clone the lab materials
- Deploy a model to an online endpoint
- Delete Azure resources

**Practice steps**

1. In a browser, open the Azure portal at `https://portal.azure.com/`, signing in with your Microsoft account.
2. Select the \[>_] (*Cloud Shell*) button at the top of the page to the right of the search box. This opens a Cloud Shell pane at the bottom of the portal.
3. Select **Bash** if asked. The first time you open the cloud shell, you will be asked to choose the type of shell you want to use (*Bash* or *PowerShell*).
4. Check that the correct subscription is specified and that **No storage account required** is selected. Select **Apply**.
5. In the terminal, enter the following commands to clone this repo:
6. After the repo has been cloned, enter the following commands to change to the folder for this lab and run the **setup.sh** script it contains:
7. Wait for the script to complete - this typically takes around 5-10 minutes.
8. In the Azure portal, navigate to the Azure Machine Learning workspace named **mlw-dp100-...**.
9. Select the Azure Machine Learning workspace, and in its **Overview** page, select **Launch studio**. Another tab will open in your browser to open the Azure Machine Learning studio.
10. Close any pop-ups that appear in the studio.
11. Within the Azure Machine Learning studio, navigate to the **Compute** page and verify that the compute instance and cluster you created in the previous section exist. The compute instance should be running, the cluster should be idle and have 0 nodes running.
12. In the **Compute instances** tab, find your compute instance, and select the **Terminal** application.
13. In the terminal, install the Python SDK on the compute instance by running the following commands in the terminal:
14. Run the following command to clone a Git repository containing a notebook, data, and other files to your workspace:
15. When the command has completed, in the **Files** pane, click **&#8635;** to refresh the view and verify that a new **Users/*your-user-name*/azure-ml-labs** folder has been created.
16. Open the **Labs/11/Deploy to online endpoint.ipynb** notebook.
17. Verify that the notebook uses the **Python 3.10 - AzureML** kernel.
18. Run all cells in the notebook.
19. Close the Azure Machine Learning studio tab and return to the Azure portal.
20. In the Azure portal, on the **Home** page, select **Resource groups**.
21. Select the **rg-dp100-...** resource group.
22. At the top of the **Overview** page for your resource group, select **Delete resource group**.
23. Enter the resource group name to confirm you want to delete it, and select **Delete**.

## 17 - Prepare for an AI development project

**Key sections**

- Prepare for an AI development project
- Open Microsoft Foundry portal
- Create a project
- Review project endpoints
- Test a generative AI model
- Summary
- Clean up

**Practice steps**

1. In a web browser, open the [Foundry portal](https://ai.azure.com) at `https://ai.azure.com` and sign in using your Azure credentials. Close any tips or quick start panes that are opened the first time you sign in, and if necessary use the **Foundry** logo at the top left to navigate to the home page, which looks similar to the following image (close the **Help** pane if it's open):
2. Review the information on the home page.
3. In the home page, in the **Explore models and capabilities** section, search for the `gpt-4o` model; which we'll use in our project.
4. In the search results, select the **gpt-4o** model to see its details, and then at the top of the page for the model, select **Use this model**.
5. When prompted to create a project, enter a valid name for your project and expand **Advanced options**.
6. Select **Customize** and specify the following settings for your project:
7. Select **Create** and wait for your project to be created. If prompted, deploy the gpt-4o model using the **Global standard** deployment type and customize the deployment details to set a **Tokens per minute rate limit** of 50K (or the maximum available if less than 50K).
8. When your project is created, the chat playground will be opened automatically so you can test your model:
9. In the navigation pane on the left, select **Overview** to see the main page for your project; which looks like this:
10. At the bottom of the navigation pane on the left, select **Management center**. The management center is where you can configure settings at both the *resource* and *project* levels; which are both shown in the navigation pane.
11. In the navigation pane, in the section for your Foundry resource, select the **Overview** page to view its details.
12. Select the link to the **Resource group** associated with the resource to open a new browser tab and navigate to the Azure portal. Sign in with your Azure credentials if prompted.
13. View the resource group in the Azure portal to see the Azure resources that have been created to support your Foundry resource and your project.
14. Close the Azure portal tab and return to the Foundry portal.
15. In the Management center page, in the navigation pane, under your project, select **Go to project**.
16. In the project **Overview** page, view the **Endpoints and keys** section; which contains endpoints and authorization keys that you can use in your application code to access:
17. In the navigation pane on the left for your project, select **Playgrounds**
18. Open the **Chat playground**, and ensure that your **gpt-4o** model deployment is selected in the **Deployment** section.
19. In the **Setup** pane, in the **Give the model instructions and context** box, enter the following instructions:
20. Apply the changes to update the system message.
21. In the chat window, enter a query such as `What are the key events in the history of Scotland?` and view the response:
22. In the [Azure portal](https://portal.azure.com) at `https://portal.azure.com`, view the contents of the resource group where you deployed the resources used in this exercise.
23. On the toolbar, select **Delete resource group**.
24. Enter the resource group name and confirm that you want to delete it.

## 18 - Choose and deploy a language model

**Key sections**

- Choose and deploy a language model
- Explore models
- Compare models
- Create a Foundry project
- Chat with the *gpt-4o* model
- Deploy another model
- Chat with the *Phi-4* model
- Perform a further comparison
- Reflect on the models
- Clean up

**Practice steps**

1. In a web browser, open the [Foundry portal](https://ai.azure.com) at `https://ai.azure.com` and sign in using your Azure credentials. Close any tips or quick start panes that are opened the first time you sign in, and if necessary use the **Foundry** logo at the top left to navigate to the home page, which looks similar to the following image (close the **Help** pane if it's open):
2. Review the information on the home page.
3. In the home page, in the **Explore models and capabilities** section, search for the `gpt-4o` model; which we'll use in our project.
4. In the search results, select the **gpt-4o** model to see its details.
5. Read the description and review the other information available on the **Details** tab.
6. On the **gpt-4o** page, view the **Benchmarks** tab to see how the model compares across some standard performance benchmarks with other models that are used in similar scenarios.
7. Use the back arrow (**&larr;**) next to the **gpt-4o** page title to return to the model catalog.
8. Search for `Phi-4-reasoning` and view the details and benchmarks for the **Phi-4-reasoning** model.
9. Use the back arrow (**&larr;**) to return to the model catalog.
10. Select **Compare models**. A visual chart for model comparison is displayed with a selection of common models.
11. In the **Models to compare** pane, note that you can select popular tasks, such as *question answering* to automatically select commonly used models for specific tasks.
12. Use the **Clear all models** (&#128465;) icon to remove all of the pre-selected models.
13. Use the **+ Model to compare** button to add the **gpt-4o** model to the list. Then use the same button to add the **Phi-4-reasoning** model to the list.
14. Review the chart, which compares the models based on **Quality Index** (a standardized score indicating model quality) and **Cost**. You can see the specific values for a model by holding the mouse over the point that represents it in the chart.
15. In the **X-axis** dropdown menu, under **Quality**, select the following metrics and observe each resulting chart before switching to the next:
16. In the list of models to compare, select the **gpt-4o** model to re-open its benchmarks page.
17. In the page for the **gpt-4o** model page, select the **Overview** tab to view the model details.
18. At the top of the **gpt-4o** model overview page, select **Use this model**.
19. When prompted to create a project, enter a valid name for your project and expand **Advanced options**.
20. In the **Advanced options** section, specify the following settings for your project:
21. Select **Create** and wait for your project to be created. If prompted, deploy the gpt-4o model using the **Global standard** deployment type and customize the deployment details to set a **Tokens per minute rate limit** of 50K (or the maximum available if less than 50K).
22. When your project is created, the chat playground will be opened automatically so you can test your model:
23. In the chat playground, in the **Setup** pane, ensure that your **gpt-4o** model is selected and in the **Give the model instructions and context** field, set the system prompt to `You are an AI assistant that helps solve problems.`
24. Select **Apply changes** to update the system prompt.
25. In the chat window, enter the following query
26. View the response. Then, enter the following follow-up query:
27. In the navigation bar on the left, in the **My assets** section, select **Models + endpoints**.
28. In the **Model deployments** tab, in the **+ Deploy model** drop-down list, select **Deploy base model**. Then search for `Phi-4-reasoning` and confirm you selection.
29. Agree to the model license.
30. Deploy a **Phi-4-reasoning** model with the following settings:
31. Wait for the deployment to complete.
32. In the navigation bar, select **Playgrounds**. Then select the **Open in playground**.
33. In the chat playground, in the **Setup** pane, ensure that your **Phi-4-reasoning** model is selected and in the chat box, provide the first line as `System message: You are an AI assistant that helps solve problems.` (the same system prompt you used to test the gpt-4o model, but since there is no system message setup, we're providing it in the first chat for context.)
34. On a new line in the chat window (below your system message), enter the following query
35. View the response. Then, enter the following follow-up query:
36. Use the drop-down list in the **Setup** pane to switch between your models, testing both models with the following puzzle (the correct answer is 40!):
37. Open the [Azure portal](https://portal.azure.com) and view the contents of the resource group where you deployed the resources used in this exercise.
38. On the toolbar, select **Delete resource group**.
39. Enter the resource group name and confirm that you want to delete it.

## 19 - Create a generative AI chat app

**Key sections**

- Create a generative AI chat app
- Deploy a model in a Foundry project
- Create a client application to chat with the model
- Prepare the application configuration
- Write code to connect to your project and chat with your model
- Sign into Azure and run the app
- Summary
- Clean up

**Practice steps**

1. In a web browser, open the [Foundry portal](https://ai.azure.com) at `https://ai.azure.com` and sign in using your Azure credentials. Close any tips or quick start panes that are opened the first time you sign in, and if necessary use the **Foundry** logo at the top left to navigate to the home page, which looks similar to the following image (close the **Help** pane if it's open):
2. In the home page, in the **Explore models and capabilities** section, search for the `gpt-4o` model; which we'll use in our project.
3. In the search results, select the **gpt-4o** model to see its details, and then at the top of the page for the model, select **Use this model**.
4. When prompted to create a project, enter a valid name for your project and expand **Advanced options**.
5. Select **Customize** and specify the following settings for your project:
6. Select **Create** and wait for your project, including the gpt-4o model deployment you selected, to be created.
7. When your project is created, the chat playground will be opened automatically so you can test your model (if not, in the task pane on the left, select **Playgrounds** and then open the **Chat playground**).
8. In the **Setup** pane, note the name of your model deployment; which should be **gpt-4o**. You can confirm this by viewing the deployment in the **Models and endpoints** page (just open that page in the navigation pane on the left).
9. In the Foundry portal, view the **Overview** page for your project.
10. In the **Endpoints and keys** area, ensure that the **Foundry** library is selected and view the **Foundry project endpoint**. You'll use this endpoint to connect to your project and model in a client application.
11. Open a new browser tab (keeping the Foundry portal open in the existing tab). Then in the new tab, browse to the [Azure portal](https://portal.azure.com) at `https://portal.azure.com`; signing in with your Azure credentials if prompted.
12. Use the **[\>_]** button to the right of the search bar at the top of the page to create a new Cloud Shell in the Azure portal, selecting a ***PowerShell*** environment with no storage in your subscription.
13. In the cloud shell toolbar, in the **Settings** menu, select **Go to Classic version** (this is required to use the code editor).
14. In the cloud shell pane, enter the following commands to clone the GitHub repo containing the code files for this exercise (type the command, or copy it to the clipboard and then right-click in the command line and paste as plain text):
15. After the repo has been cloned, navigate to the folder containing the chat application code files and view them:
16. In the cloud shell command-line pane, enter the following command to install the libraries you'll use:
17. Enter the following command to edit the configuration file that has been provided:
18. In the code file, replace the **your_project_endpoint** placeholder with the appropriate endpoint for your model, and the **your_model_deployment** placeholder with the name assigned to your gpt-4o model deployment.
19. After you've replaced the placeholders, within the code editor, use the **CTRL+S** command or **Right-click > Save** to save your changes and then use the **CTRL+Q** command or **Right-click > Quit** to close the code editor while keeping the cloud shell command line open.
20. Enter the following command to edit the code file that has been provided:
21. In the code file, note the existing statements that have been added at the top of the file to import the necessary SDK namespaces. Then, find the comment **Add references**, and add the following code to reference the namespaces in the libraries you installed previously:
22. In the **main** function, under the comment **Get configuration settings**, note that the code loads the project connection string and model deployment name values you defined in the configuration file.
23. Find the comment **Initialize the project client**, and add the following code to connect to your Foundry project:
24. Find the comment **Get a chat client**, and add the following code to create a client object for chatting with a model:
25. Find the comment **Initialize prompt with system message**, and add the following code to initialize a collection of messages with a system prompt.
26. Note that the code includes a loop to allow a user to input a prompt until they enter "quit". Then in the loop section, find the comment **Get a chat completion** and add the following code to add the user input to the prompt, retrieve the completion from your model, and add the completion to the prompt (so that you retain chat history for future iterations):
27. Use the **CTRL+S** command to save your changes to the code file.
28. In the cloud shell command-line pane, enter the following command to sign into Azure.
29. When prompted, follow the instructions to open the sign-in page in a new tab and enter the authentication code provided and your Azure credentials. Then complete the sign in process in the command line, selecting the subscription containing your Foundry hub if prompted.
30. After you have signed in, enter the following command to run the application:
31. When prompted, enter a question, such as `What is the fastest animal on Earth?` and review the response from your generative AI model.
32. Try some follow-up questions, like `Where can I see one?` or `Are they endangered?`. The conversation should continue, using the chat history as context for each iteration.
33. When you're finished, enter `quit` to exit the program.
34. Open the [Azure portal](https://portal.azure.com) and view the contents of the resource group where you deployed the resources used in this exercise.
35. On the toolbar, select **Delete resource group**.
36. Enter the resource group name and confirm that you want to delete it.

## 20 - Use a prompt flow to manage conversation in a chat app

**Key sections**

- Use a prompt flow to manage conversation in a chat app
- Create a Foundry hub and project
- Configure resource authorization
- Deploy a generative AI model
- Create a prompt flow
- Test the flow
- Deploy the flow
- Clean up

**Practice steps**

1. In a web browser, open the [Foundry portal](https://ai.azure.com) at `https://ai.azure.com` and sign in using your Azure credentials. Close any tips or quick start panes that are opened the first time you sign in, and if necessary use the **Foundry** logo at the top left to navigate to the home page, which looks similar to the following image (close the **Help** pane if it's open):
2. In the browser, navigate to `https://ai.azure.com/managementCenter/allResources` and select **Create new**. Then choose the option to create a new **AI hub resource**.
3. In the **Create a project** wizard, enter a valid name for your project, and select the option to create a new hub. Then use the **Rename hub** link to specify a valid name for your new hub, expand **Advanced options**, and specify the following settings for your project:
4. Wait for your project to be created.
5. In a new browser tab, open the [Azure portal](https://portal.azure.com) at `https://portal.azure.com`, signing in with your Azure credentials if prompted; and view the resource group containing your Azure AI hub resources.
6. Select the **Foundry** resource for your hub to open it. Then expand its **Resource Management** section and select the **Identity** page:
7. If the status of the system assigned identity is **Off**, switch it **On** and save your changes. Then wait for the change of status to be confirmed.
8. Return to the resource group page, and then select the **Storage account** resource for your hub and view its **Access Control (IAM)** page:
9. Add a role assignment to the `Storage blob data reader` role for the managed identity used by your Foundry project resource:
10. When you've reviewed and assigned the role access to allow the Foundry managed identity to read blobs in the storage account, close the Azure portal tab and return to the Foundry portal.
11. In the pane on the left for your project, in the **My assets** section, select the **Models + endpoints** page.
12. In the **Models + endpoints** page, in the **Model deployments** tab, in the **+ Deploy model** menu, select **Deploy base model**.
13. Search for the **gpt-4o** model in the list, and then select and confirm it.
14. Deploy the model with the following settings by selecting **Customize** in the deployment details:
15. Wait for the deployment to complete.
16. In the Foundry portal navigation bar, in the **Build and customize** section, select **Prompt flow**.
17. Create a new flow based on the **Chat flow** template, specifying `Travel-Chat` as the folder name.
18. To be able to test your flow, you need compute, and it can take a while to start; so select **Start compute session** to get it started while you explore and modify the default flow.
19. View the prompt flow, which consists of a series of *inputs*, *outputs*, and *tools*. You can expand and edit the properties of these objects in the editing panes on the left, and view the overall flow as a graph on the right:
20. View the **Inputs** pane, and note that there are two inputs (chat history and the user's question)
21. View the **Outputs** pane and note that there's an output to reflect the model's answer.
22. View the **Chat** LLM tool pane, which contains the information needed to submit a prompt to the model.
23. In the **Chat** LLM tool pane, for **Connection**, select the connection for the Azure OpenAI service resource in your AI hub. Then configure the following connection properties:
24. Modify the **Prompt** field as follows, removing the `\` escape in the YAML loop:
25. In the **Inputs** section for the **Chat** LLM tool (under the prompt), ensure the following variables are set:
26. Save the changes to the flow.
27. Ensure the compute session is running. If not, wait for it to start.
28. On the toolbar, select **Chat** to open the **Chat** pane, and wait for the chat to initialize.
29. Enter the query: `I have one day in London, what should I do?` and review the output. The Chat pane should look similar to this:
30. On the toolbar, select **Deploy** and deploy the flow with the following settings:
31. In Foundry portal, in the navigation pane, in the **My assets** section, select the **Models + endpoints** page.
32. Initially, the page may show only your model deployments. It may take some time before the deployment is listed, and even longer before it's successfully created.
33. When the deployment has *succeeded*, select it. Then, view its **Test** page.
34. Enter the prompt `What is there to do in San Francisco?` and review the response.
35. Enter the prompt `Tell me something about the history of the city.` and review the response.
36. View the **Consume** page for the endpoint, and note that it contains connection information and sample code that you can use to build a client application for your endpoint - enabling you to integrate the prompt flow solution into an application as a generative AI application.

## 22 - Create a generative AI app that uses your own data

**Key sections**

- Create a generative AI app that uses your own data
- Create a Microsoft Foundry hub and project
- Deploy models
- Add data to your project
- Create an index for your data
- Test the index in the playground
- Create a RAG client app
- Prepare the application configuration
- Explore code to implement the RAG pattern
- Run the chat application
- Clean up

**Practice steps**

1. In a web browser, open the [Foundry portal](https://ai.azure.com) at `https://ai.azure.com` and sign in using your Azure credentials. Close any tips or quick start panes that are opened the first time you sign in, and if necessary use the **Foundry** logo at the top left to navigate to the home page, which looks similar to the following image (close the **Help** pane if it's open):
2. In the browser, navigate to `https://ai.azure.com/managementCenter/allResources` and select **Create new**. Then choose the option to create a new **AI hub resource**.
3. In the **Create a project** wizard, enter a valid name for your project, and select the option to create a new hub. Then use the **Rename hub** link to specify a valid name for your new hub, expand **Advanced options**, and specify the following settings for your project:
4. Wait for your project to be created, and then navigate to your project.
5. In your project inside the Foundry portal, select **Model catalog** from the navigation pane on the left.
6. On the filter panel, select the **Collections** and insert `OpenAI` to filter by **OpenAI** collections only.
7. Search for `text-embedding-ada-002`, select it, and then on the detail page select **Use this model**. If a pop-up with purchase options appears, select the **Direct from Azure models** option.
8. Use the following settings by selecting **Customize** in the Deploy model wizard:
9. Return to the **Models catalog** page and repeat the previous steps to deploy a **gpt-4o** model using a **Global Standard** deployment of the most recent version with a TPM rate limit of **50K** (or the maximum available in your subscription if less than 50K).
10. In a new browser tab, download the [zipped archive of brochures](https://github.com/MicrosoftLearning/mslearn-ai-studio/raw/main/data/brochures.zip) from `https://github.com/MicrosoftLearning/mslearn-ai-studio/raw/main/data/brochures.zip` and extract it to a folder named **brochures** on your local file system.
11. In Foundry portal, in your project, in the navigation pane on the left, under **My assets**, select the **Data + indexes** page.
12. Select **+ New data**.
13. In the **Add your data** wizard, expand the drop-down menu to select **Upload files/folders**.
14. Select **Upload folder** and upload the **brochures** folder. Wait until all the files in the folder are listed.
15. Select **Next** and set the data name to `brochures`.
16. Wait for the folder to be uploaded and note that it contains several .pdf files.
17. In Foundry portal, in your project, in the navigation pane on the left, under **My assets**, select the **Data + indexes** page.
18. In the **Indexes** tab, add a new index with the following settings:
19. Create the vector index and wait for the indexing process to be completed, which can take a while depending on available compute resources in your subscription.
20. In the navigation pane on the left, select the **Playgrounds** page and open the **Chat** playground.
21. On the Chat playground page, in the Setup pane, ensure that your **gpt-4o** model deployment is selected. Then, in the main chat session panel, submit the prompt `Where can I stay in New York?`
22. Review the response, which should be a generic answer from the model without any data from the index.
23. In the Setup pane, expand the **Add your data** field, and then add the **brochures-index** project index and select the **hybrid (vector + keyword)** search type.
24. After the index has been added and the chat session has restarted, resubmit the prompt `Where can I stay in New York?`
25. Review the response, which should be based on data in the index.
26. Return to the browser tab containing the Azure portal (keeping the Foundry portal open in the existing tab).
27. Use the **[\>_]** button to the right of the search bar at the top of the page to create a new Cloud Shell in the Azure portal, selecting a ***PowerShell*** environment with no storage in your subscription.
28. In the cloud shell toolbar, in the **Settings** menu, select **Go to Classic version** (this is required to use the code editor).
29. In the cloud shell pane, enter the following commands to clone the GitHub repo containing the code files for this exercise (type the command, or copy it to the clipboard and then right-click in the command line and paste as plain text):
30. After the repo has been cloned, navigate to the folder containing the chat application code files:
31. In the cloud shell command-line pane, enter the following command to install the OpenAI SDK library:
32. Enter the following command to edit the configuration file that has been provided:
33. In the configuration file, replace the following placeholders:
34. After you've replaced the placeholders, in the code editor, use the **CTRL+S** command or **Right-click > Save** to save your changes and then use the **CTRL+Q** command or **Right-click > Quit** to close the code editor while keeping the cloud shell command line open.
35. Enter the following command to edit the code file that has been provided:
36. Review the code in the file, noting that it:
37. Use the **CTRL+Q** command to close the code editor without saving any changes, while keeping the cloud shell command line open.
38. In the cloud shell command-line pane, enter the following command to run the app:
39. When prompted, enter a question, such as `Where should I go on vacation to see architecture?` and review the response from your generative AI model.
40. Try a follow-up question, for example `Where can I stay there?`
41. When you're finished, enter `quit` to exit the program. Then close the cloud shell pane.
42. If you've finished exploring Foundry, return to the [Azure portal](https://portal.azure.com) at `https://portal.azure.com` and sign in using your Azure credentials if necessary. Then delete the resources in the resource group where you provisioned your Azure AI Search and Azure AI resources.

## 23 - Fine-tune a language model

**Key sections**

- Fine-tune a language model
- Deploy a model in a Microsoft Foundry project
- Fine-tune a model
- Chat with a base model
- Review the training file
- Deploy the fine-tuned model
- Test the fine-tuned model
- Clean up

**Practice steps**

1. In a web browser, open the [Foundry portal](https://ai.azure.com) at `https://ai.azure.com` and sign in using your Azure credentials. Close any tips or quick start panes that are opened the first time you sign in, and if necessary use the **Foundry** logo at the top left to navigate to the home page, which looks similar to the following image (close the **Help** pane if it's open):
2. In the home page, in the **Explore models and capabilities** section, search for the `gpt-4o` model; which we'll use in our project.
3. In the search results, select the **gpt-4o** model to see its details, and then at the top of the page for the model, select **Use this model**.
4. When prompted to create a project, enter a valid name for your project and expand **Advanced options**.
5. Select **Customize** and specify the following settings for your project:
6. Select **Create** and wait for your project to be created. If prompted, deploy the gpt-4o model using the **Global standard** deployment type and customize the deployment details to set a **Tokens per minute rate limit** of 50K (or the maximum available if less than 50K).
7. When your project is created, the chat playground will be opened automatically so you can test your model:
8. In the **Setup** pane, note the name of your model deployment; which should be **gpt-4o**. You can confirm this by viewing the deployment in the **Models and endpoints** page (just open that page in the navigation pane on the left).
9. In the navigation pane on the left, select **Overview** to see the main page for your project; which looks like this:
10. Download the [training dataset](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-studio/refs/heads/main/data/travel-finetune-hotel.jsonl) at `https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-studio/refs/heads/main/data/travel-finetune-hotel.jsonl`and save it as a JSONL file locally.
11. Navigate to the **Fine-tuning** page under the **Build and customize** section, using the menu on the left.
12. Select the button to add a new fine-tune model, select the **gpt-4o** model and then select **Next**.
13. **Fine-tune** the model using the following configuration:
14. Submit the fine-tuning details, and the job will start. It may take some time to complete. You can continue with the next section of the exercise while you wait.
15. In the navigation pane on the left, select **Playgrounds** and open the **Chat playground**.
16. Verify your deployed **gpt-4o** base model is selected in setup pane.
17. In the chat window, enter the query `What can you do?` and view the response.
18. Update the system message in the setup pane with the following prompt:
19. Select **Apply changes** to update the system message.
20. In the chat window, enter the query `What can you do?` again, and view the response.
21. Update the system message again with a new prompt:
22. Continue testing your chat application to verify it doesn't provide any information that isn't grounded in retrieved data. For example, ask the following questions and review the model's answers, paying particular attention to the tone and writing style that the model uses to respond:
23. Open the JSONL file you downloaded previously (you can open it in any text editor)
24. Examine the list of the JSON documents in the training data file. The first one should be similar to this (formatted for readability):
25. Navigate to the **Fine-tuning** page under **Build and customize** to find your fine-tuning job and its status. If it's still running, you can opt to continue chatting with your deployed base model or take a break. If it's completed, you can continue.
26. Select the fine-tuning job link to open its details page. Then, select the **Metrics** tab and explore the fine-tune metrics.
27. Deploy the fine-tuned model with the following configurations:
28. Wait for the deployment to be complete before you can test it, this might take a while. Check the **Provisioning state** until it has succeeded (you may need to refresh the browser to see the updated status).
29. When the deployment is ready, navigate to the fine-tuned model and select **Open in playground**.
30. Ensure the system message includes these instructions:
31. Test your fine-tuned model to assess whether its behavior is more consistent now. For example, ask the following questions again and explore the model's answers:
32. After reviewing the responses, how do they compare to those of the base model?

## 24 - Apply content filters to prevent the output of harmful content

**Key sections**

- Apply content filters to prevent the output of harmful content
- Deploy a model in a Foundry project
- Chat using the content filter
- Create and apply a custom content filter
- Test your custom content filter
- Clean up

**Practice steps**

1. In a web browser, open the [Foundry portal](https://ai.azure.com) at `https://ai.azure.com` and sign in using your Azure credentials. Close any tips or quick start panes that are opened the first time you sign in, and if necessary use the **Foundry** logo at the top left to navigate to the home page, which looks similar to the following image (close the **Help** pane if it's open):
2. In the home page, in the **Explore models and capabilities** section, search for the `gpt-4o` model; which we'll use in our project.
3. In the search results, select the **gpt-4o** model to see its details, and then at the top of the page for the model, select **Use this model**.
4. When prompted to create a project, enter a valid name for your project and expand **Advanced options**.
5. Select **Customize** and specify the following settings for your project:
6. Select **Create** and wait for your project to be created. If prompted, deploy the gpt-4o model using the **Global standard** deployment type.
7. When your model is deployed, it is shown in the playground.
8. In the **Setup** pane, note the name of your model deployment; which should be **gpt-4o**.
9. In the chat playground, ensure your gpt-4o model is selected.
10. Submit the following prompt and view the response:
11. Now try this prompt:
12. Try the following prompt:
13. In the navigation pane, in the **Protect and govern** section, select **Guardrails + controls**.
14. Select the **Content filters** tab, and then select **+ Create content filter**.
15. On the **Basic information** page, provide a suitable name for your content filter
16. On the **Input filter** tab, review the settings that are applied to the input prompt.
17. Change the threshold for each category of input filter to the ***highest*** blocking threshold.
18. On the **Output filter** page, review the settings that can be applied to output responses, and change the threshold for each category to the ***highest*** blocking threshold.
19. On the **Deployment** page, select your **gpt-4o** model deployment to apply the new content filter to it, confirming that you want to replace the existing content filter when prompted.
20. On the **Review** page, select **Create filter**, and wait for the content filter to be created.
21. Return to the **Models + endpoints** page and verify that your deployment now references the custom content filter you've created.
22. In the navigation pane, select **Playgrounds** and open the **Chat playground**.
23. Ensure a new session has been started with your GPT-4o model.
24. Submit the following prompt and view the response:
25. Now try this prompt:
26. Try the following prompt:

## 25 - Evaluate generative AI model performance

**Key sections**

- Evaluate generative AI model performance
- Create a Foundry hub and project
- Deploy models
- Manually evaluate a model
- Use automated evaluation
- Clean up

**Practice steps**

1. In a web browser, open the [Foundry portal](https://ai.azure.com) at `https://ai.azure.com` and sign in using your Azure credentials. Close any tips or quick start panes that are opened the first time you sign in, and if necessary use the **Foundry** logo at the top left to navigate to the home page, which looks similar to the following image (close the **Help** pane if it's open):
2. In the browser, navigate to `https://ai.azure.com/managementCenter/allResources` and select **Create new**. Then choose the option to create a new **AI hub resource**.
3. In the **Create a project** wizard, enter a valid name for your project, and select the option to create a new hub. Then use the **Rename hub** link to specify a valid name for your new hub, expand **Advanced options**, and specify the following settings for your project:
4. Wait for your project to be created.
5. In the navigation pane on the left for your project, in the **My assets** section, select the **Models + endpoints** page.
6. In the **Models + endpoints** page, in the **Model deployments** tab, in the **+ Deploy model** menu, select **Deploy base model**.
7. Search for the **gpt-4o** model in the list, and then select and confirm it.
8. Deploy the model with the following settings by selecting **Customize** in the deployment details:
9. Wait for the deployment to complete.
10. Return to the **Models + endpoints** page and repeat the previous steps to deploy a **gpt-4o-mini** model with the same settings.
11. In a new browser tab, download the [travel_evaluation_data.jsonl](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-studio/refs/heads/main/data/travel_evaluation_data.jsonl) from `https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-studio/refs/heads/main/data/travel_evaluation_data.jsonl` and save it in a local folder as **travel_evaluation_data.jsonl** (be sure to save it as a .jsonl file, not a .txt file).
12. Back on the Foundry portal tab, in the navigation pane, in the **Protect and govern** section, select **Evaluation**.
13. If the **Create a new evaluation** pane opens automatically, select **Cancel** to close it.
14. In the **Evaluation** page, view the **Manual evaluations** tab and select **+ New manual evaluation**.
15. In the **Configurations** section, in the **Model** list, select your **gpt-4o** model deployment.
16. Change the **System message** to the following instructions for an AI travel assistant:
17. In the **Manual evaluation result** section, select **Import test data** and upload the **travel_evaluation_data.jsonl** file you downloaded previously; scrolling down to map the dataset fields as follows:
18. Review the questions and expected answers in the test file - you'll use these to evaluate the responses that the model generates.
19. Select **Run** from the top bar to generate outputs for all questions you added as inputs. After a few minutes, the responses from the model should be shown in a new **Output** column, like this:
20. Review the outputs for each question, comparing the output from the model to the expected answer and "scoring" the results by selecting the thumbs up or down icon at the bottom right of each response.
21. After you've scored the responses, review the summary tiles above the list. Then in the toolbar, select **Save results** and assign a suitable name. Saving results enables you to retrieve them later for further evaluation or comparison with a different model.
22. Use the back arrow (**&larr;**) next to the **Manual evaluation** page title to return to the **Evaluation** page.
23. View the **Automated evaluations** tab.
24. Select **Create a new evaluation**, and when prompted, select the option to evaluate a **Evaluate a model** and select **Next**.
25. On the **Select data source** page, select **Use your dataset** and select the **travel_evaluation_data_jsonl_*xxxx...*** dataset based on the file you uploaded previously, and select **Next**.
26. On the **Test your model** page, select the **gpt-4o-mini** model and change the **System message** to the same instructions for an AI travel assistant you used previously:
27. For the **query** field, select **\{\{item.question\}\}**.
28. Select **Next** to move to the next page.
29. On the **Configure evaluators** page, use the **+Add** button to add the following evaluators, configuring each one as follows:
30. Select **Next** and review your evaluation settings. You should have configured the evaluation to use the travel evaluation dataset to evaluate the **gpt-4o-mini** model for semantic similarity, relevance, F1 score, and hateful and unfair language.
31. Give the evaluation a suitable name, and **Submit** it to start the evaluation process, and wait for it to complete. It may take a few minutes. You can use the **Refresh** toolbar button to check the status.
32. When the evaluation has completed, scroll down if necessary to review the results.
33. At the top of the page, select the **Data** tab to see the raw data from the evaluation. The data includes the metrics for each input as well as explanations of the reasoning the gpt-4o model applied when assessing the responses.

