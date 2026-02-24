# 22 - Create a generative AI app that uses your own data

- Source file: 022-mslearn-ai-studio-04-Use-own-data.md
- Code snippets extracted: 6

## Lab overview

Retrieval Augmented Generation (RAG) is a technique used to build applications that integrate data from custom data sources into a prompt for a generative AI model. RAG is a commonly used pattern for developing generative AI apps - chat-based applications that use a language model to interpret inputs and generate appropriate responses. In this exercise, you'll use Microsoft Foundry to integrate custom data into a generative AI solution. While this exercise is based on the Azure OpenAI Python SDK, you can develop AI chat applications using multiple language-specific SDKs; including: - [OpenAI f

## Key sections

- Create a generative AI app that uses your own data
- Create a Microsoft Foundry hub and project
- Deploy models
- Add data to your project
- Create an index for your data
- Test the index in the playground
- Create a RAG client app
- Prepare the application configuration
- Explore code to implement the RAG pattern
- Run the chat application
- Clean up

## Practice steps

1. In a web browser, open the [Foundry portal](https://ai.azure.com) at `https://ai.azure.com` and sign in using your Azure credentials. Close any tips or quick start panes that are opened the first time you sign in, and if necessary use the **Foundry** logo at the top left to navigate to the home page, which looks similar to the following image (close the **Help** pane if it's open):
2. In the browser, navigate to `https://ai.azure.com/managementCenter/allResources` and select **Create new**. Then choose the option to create a new **AI hub resource**.
3. In the **Create a project** wizard, enter a valid name for your project, and select the option to create a new hub. Then use the **Rename hub** link to specify a valid name for your new hub, expand **Advanced options**, and specify the following settings for your project:
4. Wait for your project to be created, and then navigate to your project.
5. In your project inside the Foundry portal, select **Model catalog** from the navigation pane on the left.
6. On the filter panel, select the **Collections** and insert `OpenAI` to filter by **OpenAI** collections only.
7. Search for `text-embedding-ada-002`, select it, and then on the detail page select **Use this model**. If a pop-up with purchase options appears, select the **Direct from Azure models** option.
8. Use the following settings by selecting **Customize** in the Deploy model wizard:
9. Return to the **Models catalog** page and repeat the previous steps to deploy a **gpt-4o** model using a **Global Standard** deployment of the most recent version with a TPM rate limit of **50K** (or the maximum available in your subscription if less than 50K).
10. In a new browser tab, download the [zipped archive of brochures](https://github.com/MicrosoftLearning/mslearn-ai-studio/raw/main/data/brochures.zip) from `https://github.com/MicrosoftLearning/mslearn-ai-studio/raw/main/data/brochures.zip` and extract it to a folder named **brochures** on your local file system.
11. In Foundry portal, in your project, in the navigation pane on the left, under **My assets**, select the **Data + indexes** page.
12. Select **+ New data**.
13. In the **Add your data** wizard, expand the drop-down menu to select **Upload files/folders**.
14. Select **Upload folder** and upload the **brochures** folder. Wait until all the files in the folder are listed.
15. Select **Next** and set the data name to `brochures`.
16. Wait for the folder to be uploaded and note that it contains several .pdf files.
17. In Foundry portal, in your project, in the navigation pane on the left, under **My assets**, select the **Data + indexes** page.
18. In the **Indexes** tab, add a new index with the following settings:
19. Create the vector index and wait for the indexing process to be completed, which can take a while depending on available compute resources in your subscription.
20. In the navigation pane on the left, select the **Playgrounds** page and open the **Chat** playground.
21. On the Chat playground page, in the Setup pane, ensure that your **gpt-4o** model deployment is selected. Then, in the main chat session panel, submit the prompt `Where can I stay in New York?`
22. Review the response, which should be a generic answer from the model without any data from the index.
23. In the Setup pane, expand the **Add your data** field, and then add the **brochures-index** project index and select the **hybrid (vector + keyword)** search type.
24. After the index has been added and the chat session has restarted, resubmit the prompt `Where can I stay in New York?`
25. Review the response, which should be based on data in the index.
26. Return to the browser tab containing the Azure portal (keeping the Foundry portal open in the existing tab).
27. Use the **[\>_]** button to the right of the search bar at the top of the page to create a new Cloud Shell in the Azure portal, selecting a ***PowerShell*** environment with no storage in your subscription.
28. In the cloud shell toolbar, in the **Settings** menu, select **Go to Classic version** (this is required to use the code editor).
29. In the cloud shell pane, enter the following commands to clone the GitHub repo containing the code files for this exercise (type the command, or copy it to the clipboard and then right-click in the command line and paste as plain text):
30. After the repo has been cloned, navigate to the folder containing the chat application code files:
31. In the cloud shell command-line pane, enter the following command to install the OpenAI SDK library:
32. Enter the following command to edit the configuration file that has been provided:
33. In the configuration file, replace the following placeholders:
34. After you've replaced the placeholders, in the code editor, use the **CTRL+S** command or **Right-click > Save** to save your changes and then use the **CTRL+Q** command or **Right-click > Quit** to close the code editor while keeping the cloud shell command line open.
35. Enter the following command to edit the code file that has been provided:
36. Review the code in the file, noting that it:
37. Use the **CTRL+Q** command to close the code editor without saving any changes, while keeping the cloud shell command line open.
38. In the cloud shell command-line pane, enter the following command to run the app:
39. When prompted, enter a question, such as `Where should I go on vacation to see architecture?` and review the response from your generative AI model.
40. Try a follow-up question, for example `Where can I stay there?`
41. When you're finished, enter `quit` to exit the program. Then close the cloud shell pane.
42. If you've finished exploring Foundry, return to the [Azure portal](https://portal.azure.com) at `https://portal.azure.com` and sign in using your Azure credentials if necessary. Then delete the resources in the resource group where you provisioned your Azure AI Search and Azure AI resources.

## Extracted code snippets

- snippet_01.txt (text)
- snippet_02.txt (text)
- snippet_03.txt (text)
- snippet_04.txt (text)
- snippet_05.txt (text)
- snippet_06.txt (text)
