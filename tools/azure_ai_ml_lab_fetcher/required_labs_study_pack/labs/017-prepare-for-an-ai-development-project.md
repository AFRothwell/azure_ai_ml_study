# 17 - Prepare for an AI development project

- Source file: 017-mslearn-ai-studio-01-Explore-ai-studio.md
- Code snippets extracted: 1

## Lab overview

In this exercise, you use Microsoft Foundry portal to create a project, ready to build an AI solution. This exercise takes approximately **30** minutes.

## Key sections

- Prepare for an AI development project
- Open Microsoft Foundry portal
- Create a project
- Review project endpoints
- Test a generative AI model
- Summary
- Clean up

## Practice steps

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

## Extracted code snippets

- snippet_01.txt (text)
