# Use Langflow as an MCP server | Langflow Documentation

Langflow integrates with the [Model Context Protocol (MCP)](https://modelcontextprotocol.io/introduction) as both an MCP server and an MCP client.

This page describes how to use Langflow as an MCP server that exposes your flows as [tools](https://modelcontextprotocol.io/docs/concepts/tools) that [MCP clients](https://modelcontextprotocol.io/clients) can use when generating responses.

For information about using Langflow as an MCP client and managing MCP server connections within flows, see [Use Langflow as an MCP client](/mcp-client).

## Prerequisites​

  * A [Langflow project](/concepts-flows#projects) with at least one flow that has a [**Chat Output** component](/components-io#chat-output).

The **Chat Output** component is required to use a flow as an MCP tool.

  * Any LTS version of [Node.js](https://docs.npmjs.com/downloading-and-installing-node-js-and-npm) installed on your computer if you want to use MCP Inspector to test and debug flows.

  * [ngrok installed](https://ngrok.com/docs/getting-started/#1-install-ngrok) and an [ngrok authtoken](https://dashboard.ngrok.com/get-started/your-authtoken) if you want to [deploy a public Langflow server](/deployment-public-server).

## Serve flows as MCP tools​

MCP flow requirements

A flow must contain a [**Chat Output** component](/components-io#chat-output) to be used as a tool by MCP clients.

Each [Langflow project](/concepts-flows#projects) has an MCP server that exposes the project's flows as tools for use by MCP clients.

By default, all flows in a project are exposed as tools on the project's MCP server. You can change the exposed flows and tool metadata by managing the MCP server settings:

  1. Click the **MCP Server** tab on the [**Projects** page](/concepts-flows#projects), or, when editing a flow, click **Share** , and then select **MCP Server**.

The **Flows/Tools** section lists the flows that are currently being served as tools on this MCP server.

  2. To toggle exposed flows, click **Edit Tools** , and then select the flows that you want exposed as tools. To prevent a flow from being used as a tool, clear the checkbox in the first column.

  3. Close the **MCP Server Tools** dialog to save your changes.

### Edit flow tool names and descriptions​

Tool names and descriptions help MCP clients determine which actions your flows provide and when to use those actions. It is recommended to provide clear, descriptive names and descriptions for all tools that you serve to MCP clients.

To edit the names and descriptions of flow tools on a Langflow MCP server, do the following:

  1. Click the **MCP Server** tab on the [**Projects** page](/concepts-flows#projects), or, when editing a flow, click **Share** , and then select **MCP Server**.

  2. Click **Edit Tools**.

  3. Click the **Description** or **Tool** that you want to edit:

     * **Tool name** : Enter a name that makes it clear what the flow does when used as a tool by an agent.

     * **Tool description** : Enter a description that completely and accurately describes the specific actions the flow performs.

  4. Close the **MCP Server Tools** dialog to save your changes.

#### Importance of tool names and descriptions​

MCP clients use tool names and descriptions to determine which actions to use when generating responses.

Because MCP clients treat your Langflow project as a single MCP server with all of your enabled flows listed as tools, unclear names and descriptions can cause the agent to select tools incorrectly or inconsistently.

For example, a flow's default tool name is the flow ID, such as . This provides no information to an agent about the type of flow or its purpose.

To provide more context about your flows, make sure to name and describe your flows clearly when configuring your Langflow project's MCP server.

Think of these names and descriptions as function names and code comments. Use clear statements to describe the problems your flows solve.

Example: Tool name and description usage

For example, assume you create a flow based on the **Document Q &A** template that uses an LLM to chat about resumes, and then you give the flow the following name and description:

  * **Tool name** : 

  * **Tool description** : 

After connecting your Langflow MCP server to Cursor, you can ask Cursor about the resume, such as . Using the context provided by your tool name and description, the agent can decide to use the MCP tool to create a response about Emily's resume. If necessary, the agent asks permission to use the flow tool before generating the response.

If you ask about a different resume, such as , the agent can decide that isn't relevant to this request, because the tool description specifies that the flow is for Emily's resume. In this case, the agent might use another available tool, or it can inform you that it doesn't have access to information about Alex's. For example:

## Connect clients to your Langflow MCP server​

Langflow provides automatic installation and code snippets to help you deploy your Langflow MCP servers to your local MCP clients.

  * Auto install
  * JSON

info

The auto install option is available only for specific MCP clients, and the client must be installed locally to your Langflow server. If your client isn't supported or installed remotely from your Langflow server, use the **JSON** option.

  1. Install [Cursor](https://docs.cursor.com/get-started/installation), Claude, or Windsurf local to your Langflow instance.

  2. Recommended: Configure authentication for your MCP server.

  3. In Langflow, on the **Projects** page, click the **MCP Server** tab.

  4. On the **Auto install** tab, find your MCP client provider, and then click **Add**.

Your Langflow project's MCP server is automatically added to the configuration file for your local Cursor, Claude, or Windsurf client. For example, with Cursor, the server configuration is added to the configuration file.

Langflow attempts to add this configuration even if the selected client isn't installed. To verify the installation, check the available MCP servers in your client.

The JSON option allows you to connect a Langflow MCP server to any local or remote MCP client.

You can modify this process for any [MCP-compatible client](https://modelcontextprotocol.io/clients).

  1. Install [Cursor](https://docs.cursor.com/get-started/installation) or any other [MCP-compatible client](https://modelcontextprotocol.io/clients).

These steps use Cursor as an example. Modify them as needed for other clients.

  2. In Cursor, go to **Cursor Settings** , select **MCP** , and then click **Add New Global MCP Server** to open Cursor's global configuration file.

  3. Recommended: Configure authentication for your MCP server.

  4. In Langflow, on the **Projects** page, click the **MCP Server** tab.

  5. Click the **JSON** tab, copy the code snippet for your operating system, and then paste it into Cursor's file. For example:

The **MCP Server** tab automatically populates the , , and values.

The default Langflow server address is . If you are using a [public Langflow server](/deployment-public-server), the server address is automatically included.

If your Langflow server requires authentication, you must include your Langflow API key in the configuration. For more information, see MCP server authentication and environment variables.

  6. In Cursor, save and close the file.

  7. Confirm that your Langflow MCP server is on Cursor's **MCP Servers** list.

Once your MCP client is connected to your Langflow project's MCP server, your flows are registered as tools. Cursor determines when to use tools based on your queries, and requests permissions when necessary. For more information, see the MCP documentation for your client, such as [Cursor's MCP documentation](https://docs.cursor.com/context/model-context-protocol).

### MCP server authentication and environment variables​

You must provide a Langflow API key in your MCP client configuration if your [Langflow server has authentication enabled](/api-keys-and-authentication#start-a-langflow-server-with-authentication-enabled).

When this is the case, the code template in your project's **MCP Server** tab automatically includes the and arguments:

Click  **Generate API key** to automatically insert a new Langflow API key into the code template. Alternatively, you can replace with an existing Langflow API key.

To include other environment variables with your MCP server command, use the object with key-value pairs of environment variables:

### Deploy your Langflow MCP server externally​

To deploy your Langflow MCP server externally, see [Deploy a public Langflow server](/deployment-public-server).

## Use MCP Inspector to test and debug flows​

[MCP Inspector](https://modelcontextprotocol.io/docs/tools/inspector) is a common tool for testing and debugging MCP servers. You can use MCP Inspector to monitor your flows and get insights into how they are being consumed by the MCP server:

  1. Install MCP Inspector:

For more information about configuring MCP Inspector, including specifying a proxy port, see the [MCP Inspector GitHub project](https://github.com/modelcontextprotocol/inspector).

  2. Open a web browser and navigate to the MCP Inspector UI. The default address is .

  3. In the MCP Inspector UI, enter the connection details for your Langflow project's MCP server:

     * **Transport Type** : Select **SSE**.
     * **URL** : Enter the Langflow MCP server's endpoint. For example: 

If you've configured authentication for your MCP server, fill out the following additional fields:

     * **Transport Type** : Select **STDIO**.
     * **Command** : 
     * **Arguments** : Enter the following list of arguments, separated by spaces. Replace the values for , , and with the values from your Langflow MCP server. For example:

  4. Click **Connect**.

If the connection was successful, you should see your project's flows in the **Tools** tab. From this tab, you can monitor how your flows are being registered as tools by MCP, as well as test the tools with custom input values.

  5. To quit MCP Inspector, press `Control+C` in the same terminal window where you started it.

## Troubleshoot Langflow MCP servers​

If Claude for Desktop isn't using your server's tools correctly, you may need to explicitly define the path to your local or executable file in the configuration file.

  1. To find your UVX path, run .

To find your NPX path, run .

  2. Copy the path, and then replace or in your file.

     * uvx
     * npx

## See also​

  * [Use Langflow as an MCP client](/mcp-client)
  * [Use a DataStax Astra DB MCP server](/mcp-component-astra)
  * [MCP server environment variables](/environment-variables#mcp)

  * Prerequisites
  * Serve flows as MCP tools
    * Edit flow tool names and descriptions
  * Connect clients to your Langflow MCP server
    * MCP server authentication and environment variables
    * Deploy your Langflow MCP server externally
  * Use MCP Inspector to test and debug flows
  * Troubleshoot Langflow MCP servers
  * See also