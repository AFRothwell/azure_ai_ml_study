# 20 - Use a prompt flow to manage conversation in a chat app

- Source file: 020-mslearn-ai-studio-03-Use-prompt-flow-chat.md
- Code snippets extracted: 1

## Lab overview

**Objective**: Assist users with travel-related inquiries, offering tips, advice, and recommendations as a knowledgeable travel agent. **Capabilities**: - Provide up-to-date travel information, including destinations, accommodations, transportation, and local attractions. - Offer personalized travel suggestions based on user preferences, budget, and travel dates. - Share tips on packing, safety, and navigating travel disruptions. - Help with itinerary planning, including optimal routes and must-see landmarks. - Answer common travel questions and provide solutions to potential travel issues. **

## Key sections

- Use a prompt flow to manage conversation in a chat app
- Create a Foundry hub and project
- Configure resource authorization
- Deploy a generative AI model
- Create a prompt flow
- Test the flow
- Deploy the flow
- Clean up

## Practice steps

1. In a web browser, open the [Foundry portal](https://ai.azure.com) at `https://ai.azure.com` and sign in using your Azure credentials. Close any tips or quick start panes that are opened the first time you sign in, and if necessary use the **Foundry** logo at the top left to navigate to the home page, which looks similar to the following image (close the **Help** pane if it's open):
2. In the browser, navigate to `https://ai.azure.com/managementCenter/allResources` and select **Create new**. Then choose the option to create a new **AI hub resource**.
3. In the **Create a project** wizard, enter a valid name for your project, and select the option to create a new hub. Then use the **Rename hub** link to specify a valid name for your new hub, expand **Advanced options**, and specify the following settings for your project:
4. Wait for your project to be created.
5. In a new browser tab, open the [Azure portal](https://portal.azure.com) at `https://portal.azure.com`, signing in with your Azure credentials if prompted; and view the resource group containing your Azure AI hub resources.
6. Select the **Foundry** resource for your hub to open it. Then expand its **Resource Management** section and select the **Identity** page:
7. If the status of the system assigned identity is **Off**, switch it **On** and save your changes. Then wait for the change of status to be confirmed.
8. Return to the resource group page, and then select the **Storage account** resource for your hub and view its **Access Control (IAM)** page:
9. Add a role assignment to the `Storage blob data reader` role for the managed identity used by your Foundry project resource:
10. When you've reviewed and assigned the role access to allow the Foundry managed identity to read blobs in the storage account, close the Azure portal tab and return to the Foundry portal.
11. In the pane on the left for your project, in the **My assets** section, select the **Models + endpoints** page.
12. In the **Models + endpoints** page, in the **Model deployments** tab, in the **+ Deploy model** menu, select **Deploy base model**.
13. Search for the **gpt-4o** model in the list, and then select and confirm it.
14. Deploy the model with the following settings by selecting **Customize** in the deployment details:
15. Wait for the deployment to complete.
16. In the Foundry portal navigation bar, in the **Build and customize** section, select **Prompt flow**.
17. Create a new flow based on the **Chat flow** template, specifying `Travel-Chat` as the folder name.
18. To be able to test your flow, you need compute, and it can take a while to start; so select **Start compute session** to get it started while you explore and modify the default flow.
19. View the prompt flow, which consists of a series of *inputs*, *outputs*, and *tools*. You can expand and edit the properties of these objects in the editing panes on the left, and view the overall flow as a graph on the right:
20. View the **Inputs** pane, and note that there are two inputs (chat history and the user's question)
21. View the **Outputs** pane and note that there's an output to reflect the model's answer.
22. View the **Chat** LLM tool pane, which contains the information needed to submit a prompt to the model.
23. In the **Chat** LLM tool pane, for **Connection**, select the connection for the Azure OpenAI service resource in your AI hub. Then configure the following connection properties:
24. Modify the **Prompt** field as follows, removing the `\` escape in the YAML loop:
25. In the **Inputs** section for the **Chat** LLM tool (under the prompt), ensure the following variables are set:
26. Save the changes to the flow.
27. Ensure the compute session is running. If not, wait for it to start.
28. On the toolbar, select **Chat** to open the **Chat** pane, and wait for the chat to initialize.
29. Enter the query: `I have one day in London, what should I do?` and review the output. The Chat pane should look similar to this:
30. On the toolbar, select **Deploy** and deploy the flow with the following settings:
31. In Foundry portal, in the navigation pane, in the **My assets** section, select the **Models + endpoints** page.
32. Initially, the page may show only your model deployments. It may take some time before the deployment is listed, and even longer before it's successfully created.
33. When the deployment has *succeeded*, select it. Then, view its **Test** page.
34. Enter the prompt `What is there to do in San Francisco?` and review the response.
35. Enter the prompt `Tell me something about the history of the city.` and review the response.
36. View the **Consume** page for the endpoint, and note that it contains connection information and sample code that you can use to build a client application for your endpoint - enabling you to integrate the prompt flow solution into an application as a generative AI application.

## Extracted code snippets

- snippet_01.yml (yml)
