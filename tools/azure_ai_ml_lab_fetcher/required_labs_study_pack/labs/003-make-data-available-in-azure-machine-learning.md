# 03 - Make data available in Azure Machine Learning

- Source file: 003-mslearn-azure-ml-03-Make-data-available.md
- Code snippets extracted: 4

## Lab overview

Although it's fairly common to work with data on their local file system, in an enterprise environment it can be more effective to store the data in a central location where multiple data scientists and machine learning engineers can access it. In this exercise, you'll explore *datastores* and *data assets*, which are the primary objects used to abstract data access in Azure Machine Learning.

## Key sections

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

## Practice steps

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

## Extracted code snippets

- snippet_01.sh (azurecli)
- snippet_02.sh (azurecli)
- snippet_03.sh (azurecli)
- snippet_04.sh (azurecli)
