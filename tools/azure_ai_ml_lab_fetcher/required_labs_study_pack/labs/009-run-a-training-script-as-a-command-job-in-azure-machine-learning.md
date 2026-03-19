# 09 - Run a training script as a command job in Azure Machine Learning

- Source file: 009-mslearn-azure-ml-08-Script-command-job.md
- Code snippets extracted: 5

## Lab overview

A notebook is ideal for experimentation and development. Once you've developed a machine learning model and it's ready for production, you'll want to train it with a script. You can run a script as a command job. In this exercise, you'll test a script and then run it as a command job.

## Key sections

- Run a training script as a command job in Azure Machine Learning
- Before you start
- Provision an Azure Machine Learning workspace
- Create the workspace and compute resources
- Clone the lab materials
- Convert a notebook to a script
- Test a script with the terminal
- Run a script as a command job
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

## Extracted code snippets

- snippet_01.sh (azurecli)
- snippet_02.sh (azurecli)
- snippet_03.txt (text)
- snippet_04.txt (text)
- snippet_05.txt (text)
