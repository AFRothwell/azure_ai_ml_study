# 24 - Apply content filters to prevent the output of harmful content

- Source file: 024-mslearn-ai-studio-06-Explore-content-filters.md
- Code snippets extracted: 6

## Lab overview

Microsoft Foundry includes default content filters to help ensure that potentially harmful prompts and completions are identified and removed from interactions with the service. Additionally, you can define custom content filters for your specific needs to ensure your model deployments enforce the appropriate responsible AI principles for your generative AI scenario. Content filtering is one element of an effective approach to responsible AI when working with generative AI models. In this exercise, you'll explore the effects of content filters in Foundry. This exercise will take approximately 

## Key sections

- Apply content filters to prevent the output of harmful content
- Deploy a model in a Foundry project
- Chat using the content filter
- Create and apply a custom content filter
- Test your custom content filter
- Clean up

## Practice steps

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

## Extracted code snippets

- snippet_01.txt (text)
- snippet_02.txt (text)
- snippet_03.txt (text)
- snippet_04.txt (text)
- snippet_05.txt (text)
- snippet_06.txt (text)
