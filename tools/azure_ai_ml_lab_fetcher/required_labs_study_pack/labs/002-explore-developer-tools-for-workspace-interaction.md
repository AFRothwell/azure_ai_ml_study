# 02 - Explore developer tools for workspace interaction

- Source file: 002-mslearn-azure-ml-02-Explore-developer-tools.md
- Code snippets extracted: 8

## Lab overview

You can use various tools to interact with the Azure Machine Learning workspace. Depending on what task you need to perform and your preference for developer tool, you can choose which tool to use when. This lab is designed as an introduction to the developer tools commonly used for workspace interaction. If you want to learn how to use a specific tool in more depth, there are other labs to explore.

## Key sections

- Explore developer tools for workspace interaction
- Before you start
- Provision the infrastructure with the Azure CLI
- Create a compute instance with the Azure CLI
- Create a compute cluster with the Azure CLI
- Configure your workstation with the Azure Machine Learning studio
- Use the Python SDK to train a model
- Review your job history in the Azure Machine Learning studio
- Delete Azure resources

## Practice steps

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

## Extracted code snippets

- snippet_01.sh (azurecli)
- snippet_02.sh (azurecli)
- snippet_03.sh (azurecli)
- snippet_04.sh (azurecli)
- snippet_05.sh (azurecli)
- snippet_06.sh (azurecli)
- snippet_07.txt (text)
- snippet_08.txt (text)
