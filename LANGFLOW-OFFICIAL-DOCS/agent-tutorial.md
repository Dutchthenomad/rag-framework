# Connect applications to agents | Langflow Documentation

This tutorial shows you how to connect a JavaScript application to a [Langflow agent](/agents).

With an agent, your application can use any connected tools to retrieve more contextual and timely data without changing any application code. The tools are selected by the agent's internal LLM to solve problems and answer questions.

## Prerequisites​

  * [Install and start Langflow](/get-started-installation)
  * Create a [Langflow API key](/api-keys-and-authentication)
  * Install the [Langflow JavaScript client](/typescript-client)
  * Create an [OpenAI API key](https://platform.openai.com/api-keys)

This tutorial uses an OpenAI LLM. If you want to use a different provider, you need a valid credential for that provider.

## Create an agent flow​

The following steps modify the **Simple Agent** template to connect a [**Directory** component](/components-data#directory) and a [**Web Search** component](/components-data#web-search) as tools for an **Agent** component. The **Directory** component loads all files of a given type from a target directory on your local machine, and the **Web Search** component performs a DuckDuckGo search. When connected to an **Agent** component as tools, the agent has the option to use these components when handling requests.

  1. In Langflow, click **New Flow** , and then select the **Simple Agent** template.

  2. Remove the **URL** and **Calculator** tools, and then add **Directory** and **Web Search** components to your flow.

  3. In the **Directory** component's **Path** field, enter the directory path and file types that you want to make available to the **Agent** component.

In this tutorial, the agent needs access to a record of customer purchases, so the directory name is and the file type is . Later in this tutorial, the agent will be prompted to find values in the customer data.

You can adapt the tutorial to suit your data, or, to follow along with the tutorial, you can download [](/assets/files/customer_orders-0c1c00f9ebd1f6b3c9ede72af1b67ca2.csv) and save it in a folder on your local machine.

  4. In the **Directory** and **Web Search** [components' header menus](/concepts-components#component-menus), enable **Tool Mode** so you can use the components with an agent.

  5. Connect the **Directory** and **Web Search** components' **Toolset** ports to the **Agent** component's **Tools** port.

  6. In the **Agent** component, enter your OpenAI API key.

If you want to use a different provider or model, edit the **Model Provider** , **Model Name** , and **API Key** fields accordingly.

  7. To test the flow, click **Playground** , and then ask the LLM a question, such as 

Given the example prompt, the LLM would respond with recommendations and web links for items based on previous orders in .

The **Playground** prints the agent's chain of thought as it selects tools to use and interacts with functionality provided by those tools. For example, the agent can use the **Directory** component's tool to retrieve a [DataFrame](/data-types#dataframe), and the **Web Search** component's tool to find links to related items.

## Add a Prompt Template component to the flow​

In this example, the application sends a customer's email address to the Langflow agent. The agent compares the customer's previous orders within the **Directory** component, searches the web for used versions of those items, and returns three results.

  1. To include the email address as a value in your flow, add a [**Prompt Template** component](/components-prompts) to your flow between the **Chat Input** and **Agent** components.

  2. In the **Prompt Template** component's **Template** field, enter Adding the value in curly braces creates a new input in the **Prompt Template** component, and the component connected to the port is supplying the value for that variable. This creates a point for the user's email to enter the flow from your request. If you aren't using the example file, modify the input to search for a value in your dataset.

At this point your flow has six components. The **Chat Input** component is connected to the **Prompt Template** component's **email** input port. Then, the **Prompt Template** component's output is connected to the **Agent** component's **System Message** input port. The **Directory** and **Web Search** components are connected to the **Agent** component's **Tools** port. Finally, the **Agent** component's output is connected to the **Chat Output** component, which returns the final response to the application.

## Send requests to your flow from a JavaScript application​

With your flow operational, connect it to a JavaScript application to use the agent's responses.

  1. To construct a JavaScript application to connect to your flow, gather the following information:

     * : Your Langflow server's domain. The default value is . You can get this value from the code snippets on your flow's [**API access** pane](/concepts-publish#api-access).
     * : Your flow's UUID or custom endpoint name. You can get this value from the code snippets on your flow's [**API access** pane](/concepts-publish#api-access).
     * : A valid [Langflow API key](/api-keys-and-authentication).
  2. Copy the following script into a JavaScript file, and then replace the placeholders with the information you gathered in the previous step. If you're using the example file, you can run this example as-is with the example email address in the code sample. If not, modify the to search for a value in your dataset.

  3. Save and run the script to send the request and test the flow.

Your application receives three URLs for recommended used items based on a customer's previous orders in your local CSV, all without changing any code.

Result

The following is an example response from this tutorial's flow. Due to the nature of LLMs and variations in your inputs, your response might be different.

  4. To quickly check traffic to your flow, open the **Playground**. New sessions are named after the user's email address. Keeping sessions distinct helps the agent maintain context. For more on session IDs, see [Session ID](/session-id).

## Next steps​

For more information on building or extending this tutorial, see the following:

  * [Model Context Protocol (MCP) servers](/mcp-server)
  * [Langflow deployment overview](/deployment-overview)

  * Prerequisites
  * Create an agent flow
  * Add a Prompt Template component to the flow
  * Send requests to your flow from a JavaScript application
  * Next steps