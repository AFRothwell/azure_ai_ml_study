# 25 - Evaluate generative AI model performance

- Source file: 025-mslearn-ai-studio-07-Evaluate-prompt-flow.md
- Code snippets extracted: 2

## Lab overview

In this exercise, you'll use manual and automated evaluations to assess the performance of a model in the Microsoft Foundry portal. This exercise will take approximately **30** minutes.

## Key sections

- Evaluate generative AI model performance
- Create a Foundry hub and project
- Deploy models
- Manually evaluate a model
- Use automated evaluation
- Clean up

## Practice steps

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

## Extracted code snippets

- snippet_01.txt (text)
- snippet_02.txt (text)
