# 23 - Fine-tune a language model

- Source file: 023-mslearn-ai-studio-05-Finetune-model.md
- Code snippets extracted: 4

## Lab overview

When you want a language model to behave a certain way, you can use prompt engineering to define the desired behavior. When you want to improve the consistency of the desired behavior, you can opt to fine-tune a model, comparing it to your prompt engineering approach to evaluate which method best fits your needs. In this exercise, you'll fine-tune a language model with the Microsoft Foundry that you want to use for a custom chat application scenario. You'll compare the fine-tuned model with a base model to assess whether the fine-tuned model fits your needs better. Imagine you work for a trave

## Key sections

- Fine-tune a language model
- Deploy a model in a Microsoft Foundry project
- Fine-tune a model
- Chat with a base model
- Review the training file
- Deploy the fine-tuned model
- Test the fine-tuned model
- Clean up

## Practice steps

1. In a web browser, open the [Foundry portal](https://ai.azure.com) at `https://ai.azure.com` and sign in using your Azure credentials. Close any tips or quick start panes that are opened the first time you sign in, and if necessary use the **Foundry** logo at the top left to navigate to the home page, which looks similar to the following image (close the **Help** pane if it's open):
2. In the home page, in the **Explore models and capabilities** section, search for the `gpt-4o` model; which we'll use in our project.
3. In the search results, select the **gpt-4o** model to see its details, and then at the top of the page for the model, select **Use this model**.
4. When prompted to create a project, enter a valid name for your project and expand **Advanced options**.
5. Select **Customize** and specify the following settings for your project:
6. Select **Create** and wait for your project to be created. If prompted, deploy the gpt-4o model using the **Global standard** deployment type and customize the deployment details to set a **Tokens per minute rate limit** of 50K (or the maximum available if less than 50K).
7. When your project is created, the chat playground will be opened automatically so you can test your model:
8. In the **Setup** pane, note the name of your model deployment; which should be **gpt-4o**. You can confirm this by viewing the deployment in the **Models and endpoints** page (just open that page in the navigation pane on the left).
9. In the navigation pane on the left, select **Overview** to see the main page for your project; which looks like this:
10. Download the [training dataset](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-studio/refs/heads/main/data/travel-finetune-hotel.jsonl) at `https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-studio/refs/heads/main/data/travel-finetune-hotel.jsonl`and save it as a JSONL file locally.
11. Navigate to the **Fine-tuning** page under the **Build and customize** section, using the menu on the left.
12. Select the button to add a new fine-tune model, select the **gpt-4o** model and then select **Next**.
13. **Fine-tune** the model using the following configuration:
14. Submit the fine-tuning details, and the job will start. It may take some time to complete. You can continue with the next section of the exercise while you wait.
15. In the navigation pane on the left, select **Playgrounds** and open the **Chat playground**.
16. Verify your deployed **gpt-4o** base model is selected in setup pane.
17. In the chat window, enter the query `What can you do?` and view the response.
18. Update the system message in the setup pane with the following prompt:
19. Select **Apply changes** to update the system message.
20. In the chat window, enter the query `What can you do?` again, and view the response.
21. Update the system message again with a new prompt:
22. Continue testing your chat application to verify it doesn't provide any information that isn't grounded in retrieved data. For example, ask the following questions and review the model's answers, paying particular attention to the tone and writing style that the model uses to respond:
23. Open the JSONL file you downloaded previously (you can open it in any text editor)
24. Examine the list of the JSON documents in the training data file. The first one should be similar to this (formatted for readability):
25. Navigate to the **Fine-tuning** page under **Build and customize** to find your fine-tuning job and its status. If it's still running, you can opt to continue chatting with your deployed base model or take a break. If it's completed, you can continue.
26. Select the fine-tuning job link to open its details page. Then, select the **Metrics** tab and explore the fine-tune metrics.
27. Deploy the fine-tuned model with the following configurations:
28. Wait for the deployment to be complete before you can test it, this might take a while. Check the **Provisioning state** until it has succeeded (you may need to refresh the browser to see the updated status).
29. When the deployment is ready, navigate to the fine-tuned model and select **Open in playground**.
30. Ensure the system message includes these instructions:
31. Test your fine-tuned model to assess whether its behavior is more consistent now. For example, ask the following questions again and explore the model's answers:
32. After reviewing the responses, how do they compare to those of the base model?

## Extracted code snippets

- snippet_01.txt (text)
- snippet_02.txt (text)
- snippet_03.json (json)
- snippet_04.txt (text)
