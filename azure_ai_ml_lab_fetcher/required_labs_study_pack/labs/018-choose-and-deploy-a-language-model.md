# 18 - Choose and deploy a language model

- Source file: 018-mslearn-ai-studio-02-Explore-model-catalog.md
- Code snippets extracted: 5

## Lab overview

The Microsoft Foundry model catalog serves as a central repository where you can explore and use a variety of models, facilitating the creation of your generative AI scenario. In this exercise, you'll explore the model catalog in Foundry portal, and compare potential models for a generative AI application that assists in solving problems. This exercise will take approximately **25** minutes.

## Key sections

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

## Practice steps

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

## Extracted code snippets

- snippet_01.txt (text)
- snippet_02.txt (text)
- snippet_03.txt (text)
- snippet_04.txt (text)
- snippet_05.txt (text)
