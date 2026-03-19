# 11 - Perform hyperparameter tuning with a sweep job

- Source file: 011-mslearn-azure-ml-09-Hyperparameter-tuning.md
- Code snippets extracted: 4

## Lab overview

Hyperparameters are variables that affect how a model is trained, but which can't be derived from the training data. Choosing the optimal hyperparameter values for model training can be difficult, and usually involved a great deal of trial and error. In this exercise, you'll use Azure Machine Learning to tune hyperparameters by performing multiple training trials in parallel.

## Key sections

- Perform hyperparameter tuning with a sweep job
- Before you start
- Provision an Azure Machine Learning workspace
- Create the workspace and compute resources
- Clone the lab materials
- Tune hyperparameters with a sweep job
- Delete Azure resources

## Practice steps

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

## Extracted code snippets

- snippet_01.sh (azurecli)
- snippet_02.sh (azurecli)
- snippet_03.txt (text)
- snippet_04.txt (text)
