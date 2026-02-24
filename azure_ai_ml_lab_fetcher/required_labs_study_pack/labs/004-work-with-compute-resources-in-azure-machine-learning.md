# 04 - Work with compute resources in Azure Machine Learning

- Source file: 004-mslearn-azure-ml-04-Work-with-compute.md
- Code snippets extracted: 6

## Lab overview

One of the key benefits of the cloud is the ability to use scalable, on-demand compute resources for cost-effective processing of large data. In this exercise, you'll learn how to use cloud compute in Azure Machine Learning to run experiments and production code at scale.

## Key sections

- Work with compute resources in Azure Machine Learning
- Before you start
- Provision an Azure Machine Learning workspace
- Create the compute setup script
- Create the compute instance
- Configure the compute instance
- Create a compute cluster
- Delete Azure resources

## Practice steps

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

## Extracted code snippets

- snippet_01.sh (azurecli)
- snippet_02.sh (azurecli)
- snippet_03.sh (azurecli)
- snippet_04.sh (azurecli)
- snippet_05.sh (azurecli)
- snippet_06.txt (text)
