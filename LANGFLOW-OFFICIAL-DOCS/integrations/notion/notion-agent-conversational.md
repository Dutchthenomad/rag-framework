# Notion Conversational Agent | Langflow Documentation

The Notion Conversational Agent is an AI-powered assistant that interacts with your Notion workspace through natural language conversations. This flow performs Notion-related tasks like creating pages, searching for information, and managing content, all through a chat interface.

## Prerequisites​

  * [A Notion App](/integrations/notion/setup)
  * [A Notion account and API key](https://www.notion.so/my-integrations)
  * [An OpenAI API key](https://platform.openai.com/account/api-keys)
  * Recommended: [Download the Conversation Agent Flow JSON](/assets/files/Conversational_Notion_Agent-29ab60cb11e52e7bbb1a4917f4799629.json), and then [import the flow](/concepts-flows-import) into Langflow.

## Components​

  * **Chat Input** : Accepts user queries and commands
  * **Chat Output** : Displays the agent's responses
  * **Language Model** : Processes user input and generates responses with an OpenAI model
  * **Tool Calling Agent** : Coordinates the use of various Notion tools based on user input
  * **Toolkit** : Combines multiple Notion-specific tools into a single toolkit
  * **Notion Tools** : Various components for interacting with Notion, including:
    * List Users
    * List Database Properties
    * List Pages
    * Page Content Viewer
    * Create Page
    * Update Page Property
    * Add Content to Page
    * Search
  * **Message History** : Stores conversation history
  * **Prompt Template** : Provides system instructions and context for the agent
  * **Current Date** : Supplies the current date and time for context

## Run the Conversational Notion Agent​

  1. Open Langflow and create a new flow.
  2. Add the components listed above to your flow canvas, or Download the [Conversation Agent Flow](/assets/files/Conversational_Notion_Agent-29ab60cb11e52e7bbb1a4917f4799629.json)(Download link) and **Import** the JSON file into Langflow.
  3. Connect the components as shown in the flow diagram.
  4. Input the Notion and OpenAI API keys in their respective components.
  5. To start the flow, click the "Play" button in Langflow.
  6. In the chat interface, enter a Notion-related request or question. For example:
     * "Create a new page in my task database"
     * "Search for pages about project management"
     * "List all users in my Notion workspace"
  7. The agent will process your request, use the appropriate Notion tools, and provide a response.
  8. Continue the conversation, asking follow-up questions or giving new commands as needed.

## Example Interactions​

## Customization​

The flow can be customized to meet your team's specific needs. For example:

  1. Adjust the system prompt to change the agent's behavior or context.
  2. Add or remove Notion tools based on your specific needs.
  3. Modify the OpenAI model parameters (e.g., temperature) to adjust the agent's response style.

## Troubleshooting​

If you encounter issues:

  1. Ensure all API keys are correctly set and have the necessary permissions.
  2. Check that your Notion integration has access to the relevant pages and databases.
  3. Verify that all components are properly connected in the flow.
  4. Review the Langflow logs for any error messages.

For more advanced usage and integration options, refer to the [Notion API documentation](https://developers.notion.com/) and [Langflow documentation](/).

  * Prerequisites
  * Components
  * Run the Conversational Notion Agent
  * Example Interactions
  * Customization
  * Troubleshooting