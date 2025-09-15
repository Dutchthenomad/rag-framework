# Quickstart | Langflow Documentation

Get started with Langflow by loading a template flow, running it, and then serving it at the API endpoint.

## Prerequisites​

  * [Install and start Langflow](/get-started-installation)

  * Create an [OpenAI API key](https://platform.openai.com/api-keys)

  * Create a [Langflow API key](/api-keys-and-authentication)

Create a Langflow API key

A Langflow API key is a user-specific token you can use with Langflow.

To create a Langflow API key, do the following:

    1. In Langflow, click your user icon, and then select **Settings**.

    2. Click **Langflow API Keys** , and then click **Add New**.

    3. Name your key, and then click **Create API Key**.

    4. Copy the API key and store it securely.

    5. To use your Langflow API key in a request, set a environment variable in your terminal, and then include an header or query parameter with your request. For example:

## Run the Simple Agent template flow​

  1. In Langflow, click **New Flow** , and then select the **Simple Agent** template.

The **Simple Agent** template consists of an [**Agent** component](/agents) connected to [**Chat Input** and **Chat Output** components](/components-io), a [**Calculator** component](/components-helpers#calculator), and a [**URL** component](/components-data#url). When you run this flow, you submit a query to the agent through the **Chat Input** component, the agent uses the **Calculator** and **URL** tools to generate a response, and then returns the response through the **Chat Output** component.

Many components can be tools for agents, including [Model Context Protocol (MCP) servers](/mcp-server). The agent decides which tools to call based on the context of a given query.

  2. In the **Agent** component, enter your OpenAI API key directly or click the **Globe** to create a [global variable](/configuration-global-variables).

This guide uses an OpenAI model for demonstration purposes. If you want to use a different provider, change the **Model Provider** and **Model Name** fields, and then provide credentials for your selected provider.

  3. To run the flow, click **Playground**.

  4. To test the **Calculator** tool, ask the agent a simple math question, such as To help you test and evaluate your flows, the **Playground** shows the agent's reasoning process as it analyzes the prompt, selects a tool, and then uses the tool to generate a response. In this case, a math question causes the agent to select the **Calculator** tool and use an action like .

  5. To test the **URL** tool, ask the agent about current events. For this request, the agent selects the **URL** tool's action, and then returns a summary of current news headlines.

  6. When you are done testing the flow, click **Close**.

Next steps

Now that you've run your first flow, try these next steps:

  * Edit your **Simple Agent** flow by attaching different tools or adding more [components](/concepts-components) to the flow.
  * [Build your own flows](/concepts-flows) from scratch or by modifying other template flows.
  * Integrate flows into your applications, as explained in Run your flows from external applications.

## Run your flows from external applications​

Langflow is an IDE, but it's also a runtime you can call through the [Langflow API](/api-reference-api-examples) with Python, JavaScript, or HTTP.

When you start Langflow locally, you can send requests to the local Langflow server. For production applications, you need to [deploy a stable Langflow instance](/deployment-overview) to handle API calls.

For example, you can use the endpoint to run a flow and get the result.

Langflow provides code snippets to help you get started with the Langflow API.

  1. When editing a flow, click **Share** , and then click **API access**.

The default code in the API access pane constructs a request with the Langflow server , , and a of request data. The code snippets automatically include the and values for the flow, and a script to include your if you've set it as an environment variable in your terminal session. Replace these values if you're using the code for a different server or flow. The default Langflow server address is .

     * Python
     * JavaScript
     * curl

  2. Copy the snippet, paste it in a script file, and then run the script to send the request. If you are using the curl snippet, you can run the command directly in your terminal.

If the request is successful, the response includes many details about the flow run, including the session ID, inputs, outputs, components, durations, and more. The following is an example of a response from running the **Simple Agent** template flow:

Result

In a production application, you probably want to select parts of this response to return to the user, store in logs, and so on. The next steps demonstrate how you can extract data from a Langflow API response to use in your application.

### Extract data from the response​

The following example builds on the API pane's example code to create a question-and-answer chat in your terminal that stores the agent's previous answer.

  1. Incorporate your **Simple Agent** flow's snippet into the following script. This script runs a question-and-answer chat in your terminal and stores the agent's previous answer so you can compare them.

     * Python
     * JavaScript

  2. To view the agent's previous answer, type . To close the terminal chat, type .

### Use tweaks to apply temporary overrides to a flow run​

You can include tweaks with your requests to temporarily modify flow parameters. Tweaks are added to the API request, and temporarily change component parameters within your flow. Tweaks override the flow's components' settings for a single run only. They don't modify the underlying flow configuration or persist between runs.

Tweaks are added to the endpoint's . To assist with formatting, you can define tweaks in Langflow's **Input Schema** pane before copying the code snippet.

  1. To open the **Input Schema** pane, from the **API access** pane, click **Input Schema**.
  2. In the **Input Schema** pane, select the parameter you want to modify in your next request. Enabling parameters in the **Input Schema** pane doesn't permanently change the listed parameters. It only adds them to the sample code snippets.
  3. For example, to change the LLM provider from OpenAI to Groq, and include your Groq API key with the request, select the values **Model Providers** , **Model** , and **Groq API Key**. Langflow updates the object in the code snippets based on your input parameters, and includes default values to guide you. Use the updated code snippets in your script to run your flow with your overrides.

## Next steps​

  * [Trigger flows with the Langflow API](/concepts-publish)
  * [Use Langflow as a Model Context Protocol (MCP) server](/mcp-server)
  * [Containerize a Langflow application](/develop-application)
  * [File management](/concepts-file-management)

  * Prerequisites
  * Run the Simple Agent template flow
  * Run your flows from external applications
    * Extract data from the response
    * Use tweaks to apply temporary overrides to a flow run
  * Next steps