# Monitor endpoints | Langflow Documentation

The endpoints are for internal Langflow functionality, primarily related to running flows in the **Playground** , storing chat history, and generating flow logs.

This information is primarily for those who are building custom components or contributing to the Langflow codebase in a way that requires calling or understanding these endpoints.

For typical application development with Langflow, there are more appropriate options for monitoring, debugging, and memory management. For more information, see the following:

  * [Logs](/logging): Langflow log storage locations, customization options, and where to view logs in the visual editor
  * [Test flows in the Playground](/concepts-playground): Run flows and inspect message history
  * [Memory management options](/memory): Langflow storage locations and options, including the database, cache, and chat history

## Vertex builds​

The Vertex build endpoints () are exclusively for **Playground** functionality.

When you run a flow in the **Playground** , Langflow calls the endpoint in [chat.py](https://github.com/langflow-ai/langflow/blob/main/src/backend/base/langflow/api/v1/chat.py#L143). This call retrieves the flow data, builds a graph, and executes the graph. As each component (or node) is executed, the function calls , which may call the individual components' method, if it exists. If a component doesn't have a function, the build still returns a component.

The function allows components to execute logic at runtime. For example, the [**Recursive Character Text Splitter** component](https://github.com/langflow-ai/langflow/blob/main/src/backend/base/langflow/components/langchain_utilities/recursive_character.py) is a child of the class. When text needs to be processed, the parent class's method is called, which creates a object and uses it to split the text according to the defined parameters. The split text is then passed on to the next component. This all occurs when the component is built.

### Get Vertex builds​

Retrieve Vertex builds for a specific flow.

Result

### Delete Vertex builds​

Delete Vertex builds for a specific flow.

Result

## Messages endpoints​

The endpoints store, retrieve, edit, and delete records in the message table in [](/memory) Typically, these are called implicitly when running flows that produce message history, or when inspecting and modifying **Playground** memories.

### Get messages​

Retrieve a list of all messages:

To filter messages, use the , , , and query parameters.

To sort the results, use the query parameter.

This example retrieves messages sent by and in a given chat session () and orders the messages by timestamp.

Result

### Delete messages​

Delete specific messages by their IDs.

This example deletes the message retrieved in the previous example.

Result

### Update message​

Update a specific message by its ID.

This example updates the value of message .

Result

### Update session ID​

Update the session ID for messages.

This example updates the value to .

Result

### Delete messages by session​

Delete all messages for a specific session.

Result

## Get transactions​

Retrieve all transactions, which are interactions between components, for a specific flow. This information is also available in [flow logs](/logging).

Result

## See also​

  * [Use voice mode](/concepts-voice-mode)
  * [Session ID](/session-id)

  * Vertex builds
    * Get Vertex builds
    * Delete Vertex builds
  * Messages endpoints
    * Get messages
    * Delete messages
    * Update message
    * Update session ID
    * Delete messages by session
  * Get transactions
  * See also