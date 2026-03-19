# 19 - Create a generative AI chat app

- Source file: 019-mslearn-ai-studio-02a-AI-foundry-sdk.md
- Code snippets extracted: 12

## Lab overview

In this exercise, you use the Microsoft Foundry Python SDK to create a simple chat app that connects to a project and chats with a language model. While this exercise is based on the Foundry Python SDK, you can develop AI chat applications using multiple language-specific SDKs; including: - [Azure AI Projects for Python](https://pypi.org/project/azure-ai-projects) - [Azure AI Projects for Microsoft .NET](https://www.nuget.org/packages/Azure.AI.Projects) - [Azure AI Projects for JavaScript](https://www.npmjs.com/package/@azure/ai-projects) This exercise takes approximately **40** minutes.

## Key sections

- Create a generative AI chat app
- Deploy a model in a Foundry project
- Create a client application to chat with the model
- Prepare the application configuration
- Write code to connect to your project and chat with your model
- Sign into Azure and run the app
- Summary
- Clean up

## Practice steps

1. In a web browser, open the [Foundry portal](https://ai.azure.com) at `https://ai.azure.com` and sign in using your Azure credentials. Close any tips or quick start panes that are opened the first time you sign in, and if necessary use the **Foundry** logo at the top left to navigate to the home page, which looks similar to the following image (close the **Help** pane if it's open):
2. In the home page, in the **Explore models and capabilities** section, search for the `gpt-4o` model; which we'll use in our project.
3. In the search results, select the **gpt-4o** model to see its details, and then at the top of the page for the model, select **Use this model**.
4. When prompted to create a project, enter a valid name for your project and expand **Advanced options**.
5. Select **Customize** and specify the following settings for your project:
6. Select **Create** and wait for your project, including the gpt-4o model deployment you selected, to be created.
7. When your project is created, the chat playground will be opened automatically so you can test your model (if not, in the task pane on the left, select **Playgrounds** and then open the **Chat playground**).
8. In the **Setup** pane, note the name of your model deployment; which should be **gpt-4o**. You can confirm this by viewing the deployment in the **Models and endpoints** page (just open that page in the navigation pane on the left).
9. In the Foundry portal, view the **Overview** page for your project.
10. In the **Endpoints and keys** area, ensure that the **Foundry** library is selected and view the **Foundry project endpoint**. You'll use this endpoint to connect to your project and model in a client application.
11. Open a new browser tab (keeping the Foundry portal open in the existing tab). Then in the new tab, browse to the [Azure portal](https://portal.azure.com) at `https://portal.azure.com`; signing in with your Azure credentials if prompted.
12. Use the **[\>_]** button to the right of the search bar at the top of the page to create a new Cloud Shell in the Azure portal, selecting a ***PowerShell*** environment with no storage in your subscription.
13. In the cloud shell toolbar, in the **Settings** menu, select **Go to Classic version** (this is required to use the code editor).
14. In the cloud shell pane, enter the following commands to clone the GitHub repo containing the code files for this exercise (type the command, or copy it to the clipboard and then right-click in the command line and paste as plain text):
15. After the repo has been cloned, navigate to the folder containing the chat application code files and view them:
16. In the cloud shell command-line pane, enter the following command to install the libraries you'll use:
17. Enter the following command to edit the configuration file that has been provided:
18. In the code file, replace the **your_project_endpoint** placeholder with the appropriate endpoint for your model, and the **your_model_deployment** placeholder with the name assigned to your gpt-4o model deployment.
19. After you've replaced the placeholders, within the code editor, use the **CTRL+S** command or **Right-click > Save** to save your changes and then use the **CTRL+Q** command or **Right-click > Quit** to close the code editor while keeping the cloud shell command line open.
20. Enter the following command to edit the code file that has been provided:
21. In the code file, note the existing statements that have been added at the top of the file to import the necessary SDK namespaces. Then, find the comment **Add references**, and add the following code to reference the namespaces in the libraries you installed previously:
22. In the **main** function, under the comment **Get configuration settings**, note that the code loads the project connection string and model deployment name values you defined in the configuration file.
23. Find the comment **Initialize the project client**, and add the following code to connect to your Foundry project:
24. Find the comment **Get a chat client**, and add the following code to create a client object for chatting with a model:
25. Find the comment **Initialize prompt with system message**, and add the following code to initialize a collection of messages with a system prompt.
26. Note that the code includes a loop to allow a user to input a prompt until they enter "quit". Then in the loop section, find the comment **Get a chat completion** and add the following code to add the user input to the prompt, retrieve the completion from your model, and add the completion to the prompt (so that you retain chat history for future iterations):
27. Use the **CTRL+S** command to save your changes to the code file.
28. In the cloud shell command-line pane, enter the following command to sign into Azure.
29. When prompted, follow the instructions to open the sign-in page in a new tab and enter the authentication code provided and your Azure credentials. Then complete the sign in process in the command line, selecting the subscription containing your Foundry hub if prompted.
30. After you have signed in, enter the following command to run the application:
31. When prompted, enter a question, such as `What is the fastest animal on Earth?` and review the response from your generative AI model.
32. Try some follow-up questions, like `Where can I see one?` or `Are they endangered?`. The conversation should continue, using the chat history as context for each iteration.
33. When you're finished, enter `quit` to exit the program.
34. Open the [Azure portal](https://portal.azure.com) and view the contents of the resource group where you deployed the resources used in this exercise.
35. On the toolbar, select **Delete resource group**.
36. Enter the resource group name and confirm that you want to delete it.

## Extracted code snippets

- snippet_01.txt (text)
- snippet_02.txt (text)
- snippet_03.txt (text)
- snippet_04.txt (text)
- snippet_05.txt (text)
- snippet_06.py (python)
- snippet_07.py (python)
- snippet_08.py (python)
- snippet_09.py (python)
- snippet_10.py (python)
- snippet_11.txt (text)
- snippet_12.txt (text)
