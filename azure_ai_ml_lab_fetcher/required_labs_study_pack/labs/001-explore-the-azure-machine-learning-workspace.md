# 01 - Explore the Azure Machine Learning workspace

- Source file: 001-mslearn-azure-ml-02-Explore-Azure-Machine-Learning.md
- Code snippets extracted: 0

## Lab overview

Azure Machine Learning provides a data science platform to train and manage machine learning models. In this lab, you'll create an Azure Machine Learning workspace and explore the various ways to work with the workspace. The lab is designed as an introduction of the various core capabilities of Azure Machine Learning and the developer tools. If you want to learn about the capabilities in more depth, there are other labs to explore.

## Key sections

- Explore the Azure Machine Learning workspace
- Before you start
- Provision an Azure Machine Learning workspace
- Explore the Azure Machine Learning studio
- Train a model using AutoML
- Use jobs to view your history
- Delete Azure resources

## Practice steps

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

## Extracted code snippets

- No fenced code blocks were found in this lab
