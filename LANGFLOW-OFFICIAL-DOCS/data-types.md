# Langflow data types | Langflow Documentation

Langflow components are designed to accept and produce specific types of inputs and outputs. Input and output data types define the structure and flow of information between components. Understanding these structures helps you build applications that provide valid input and correctly anticipate the output format.

[Component ports](/concepts-components#component-ports) represent the data types that each component can send and receive. Some data types are self-evident from the fields they are attached to; for example, a **System Message** field accepts message data. [Port colors](/concepts-components#port-colors) also indicate the port's data type. For example **Data** ports, represented by , either accept or emit structured data objects.

When building flows, connect output ports to input ports of the same type (color) to transfer that type of data between two components.

tip

  * In the [workspace](/concepts-overview#workspace), hover over a port to see connection details for that port.

  * Click a port to filter the **Components** menu by compatible components.

  * If two components have incompatible data types, you can use a processing component like the [**Type Convert** component](/components-processing#type-convert) to convert the data between components.

## Data​

**Data** ports accept or produce the type, which is a structured data object, like a JSON payload that you might send to an API. This data type is used to pass key-value pairs between components, such as user profiles, settings, or other structured information.

objects include a primary text field, indicated by a , and additional metadata.

### Schema and attributes​

The schema is defined in [](https://github.com/langflow-ai/langflow/blob/main/src/backend/base/langflow/schema/data.py).

The following attributes are available:

  * : A object stores key-value pairs within the attribute. This is the object's core dictionary. Each key is a field name, and the values can be any supported data type.
  * : The key in that is considered the primary text value.
  * : Fallback if is missing. The default is .

objects can be serialized to JSON, created from JSON, or created from other dictionary data. However, the resulting object is a structured object with validation and methods, not a plain dictionary. For example, when serialized into JSON, the previous Python example becomes the following JSON object:

## DataFrame​

**DataFrame** ports accept or produce [pandas DataFrames](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html), which are similar to the tabular CSV data.

Use the type to work with data containing multiple rows or records.

### Schema and attributes​

The schema is defined in [](https://github.com/langflow-ai/langflow/blob/main/src/backend/base/langflow/schema/dataframe.py).

The following attributes are available:

  * **Full pandas compatibility** : All pandas DataFrame methods and functionality are supported

  * **Langflow integration** : Accepts lists of  objects, dictionaries, or existing DataFrames.

  * **Convenience methods** :

    *     *     *     *     *     *   * **Text key support** : Maintains and attributes for  object compatibility.

### DataFrame structure​

A DataFrame has a tabular data structure with rows and columns. Keys are columns, and each object in the array is a row.

When represented as tabular data, the preceding DataFrame object is structured as follows:

## Embeddings​

**Embeddings** ports emit or ingest vector embeddings to support functions like similarity search.

The data type is used specifically by components that either produce or consume vector embeddings, such as the [**Embedding Model** components](/components-embedding-models) and [**Vector Store** components](/components-vector-stores).

For example, **Embedding Model** components output data that you can connect to an **Embedding** input port on a **Vector Store** component.

For information about the underlying Python classes that produce , see the [LangChain Embedding models documentation](https://python.langchain.com/docs/integrations/text_embedding/).

## LanguageModel​

The type is a specific data type that can be produced by **Language Model** components and accepted by components that use an LLM.

When you change a **Language Model** component's output type from **Model Response** to **Language Model** , the component's output port changes from a **Message** port to a **Language Model** port .

Then, you connect the outgoing **Language Model** port to a **Language Model** input port on a compatible component, such as a **Smart Function** component.

For more information about using these components in flows and toggling output, see [**Language Model** components](/components-models#language-model-output-types).

LanguageModel is an instance of LangChain ChatModel

Because Langflow is built on LangChain, is actually an instance of a [LangChain chat model](https://python.langchain.com/docs/concepts/chat_models/) that uses the configuration parameters set in the originating component.

Often, components produce an instance of an [integrated chat model](https://python.langchain.com/docs/integrations/chat/) that is designed to support the specific model provider, such as [](https://python.langchain.com/docs/integrations/chat/openai/) or [](https://python.langchain.com/docs/integrations/chat/anthropic/).

You can inspect the [component code](/concepts-components#component-code) to see the specific instance it produces.

## Memory​

**Memory** ports are used to integrate a **Message History** component with external chat memory storage.

For more information, see the [**Message History** component](/components-helpers#message-history).

## Message​

**Message** ports accept or produce data, which extends the  type with additional fields and methods for text input typically used in chat flows.

This data type is used by many components.

tip

Components that accept or produce data may not include all attributes in the incoming or outgoing data. As long as the data is compatible with the schema, it can be valid.

When building flows, focus on the fields shown on each component in the workspace, rather than the data types passed between components. The details of a particular data type are often only relevant when you are debugging a flow or component that isn't producing the expected output.

For example, a **Chat Input** component only requires the content of the **Input Text** () field. The component then constructs a complete object before passing the data to other components in the flow.

### Schema, structure, and attributes​

The schema is defined in [](https://github.com/langflow-ai/langflow/blob/main/src/backend/base/langflow/schema/message.py). Some attributes have their own schema definitions, such as [](https://github.com/langflow-ai/langflow/blob/main/src/backend/base/langflow/schema/content_block.py).

data is structured as a JSON object. For example:

The attributes included in a specific object depend on the context, including the component type, flow activity, and whether the message is a query or response. Some common attributes include the following:

  * : The main message content.
  * : Identifies the originator of a chat message as either or .
  * : The display name for the sender. Defaults to or .
  * : The chat [session identifier](/session-id).
  * : The ID of the flow that the message is associated with. and are the same if the flow doesn't use custom session IDs.
  * : The UTC timestamp that the message was sent.
  * : A list of file paths or images included with the message
  * : Container for rich content input, such as text, media, or code. Also contains error message information if the LLM can't process the input.
  * : , , , or .

Not all attributes are required, and some components accept message-compatible input, such as raw text input. The strictness depends on the component.

### Message data in Input and Output components​

In flows with [**Chat Input and Output** components](/components-io#chat-io), data provides a consistent structure for chat interactions, and it is ideal for chatbots, conversational analysis, and other use cases based on a dialogue with an LLM or agent. In these flows, the **Playground** chat interface prints only the attributes that are relevant to the conversation, such as , , and error messages from . To see all attributes, inspect the message logs in the **Playground**.

In flows with [**Text Input and Output** components](/components-io#text-io), data is used to pass simple text strings without the chat-related metadata. These components handle data as independent text strings, not as part of an ongoing conversation. For this reason, a flow with only **Text Input and Output** components isn't compatible with the **Playground**. For more information, see [**Input and Output** components](/components-io).

When using the Langflow API, the response includes the object along with other response data from the flow run. Langflow API responses can be extremely verbose, so your applications must include code to extract relevant data from the response to return to the user. For an example, see the [Langflow quickstart](/get-started-quickstart).

Additionally, input sent to the input port of input/output components does _not_ need to be a complete object because the component constructs the object that is then passed to other components in the flow or returned as flow output. In fact, some components shouldn't receive a complete object because some attributes, like should be added by the component for accuracy.

## Tool​

**Tool** ports connect tools to an **Agent** component.

Tools can be other components where you enabled **Tool Mode** , they can be the dedicated **MCP Tools** component, or they can be other components that only support **Tool Mode**. Multiple tools can be connected to the same **Agent** component at the same port.

Functionally, data is a LangChain object that can be used in agent flows.

For more information, see [Configure tools for agents](/agents-tools) and [Use Langflow as an MCP client](/mcp-client).

## Unknown or multiple types​

If a port can accept or produce multiple data types, it is represented by the gray port icon .

Hover over the port to see the accepted or produced data types.

## View data types in flows​

In Langflow, you can use **Inspect output** to view the output of individual components. This can help you learn about the different data type and debug problems with invalid or malformed inputs and output.

The following example shows how to inspect the output of a [**Type Convert** component](/components-processing#type-convert), which can convert data from one type to another:

  1. Create a flow, and then connect a **Chat Input** component to a **Type Convert** component.

  2. In the **Chat Input** component, enter some text for the type converter to process.

  3. On the **Type Convert** component, click **Run component** , and then click **Inspect output**.

The default output is data, which is the same as the input coming from the **Chat Input** component. To see the data converted to or , change the **Output Type** on the **Type Convert** component, and then rerun the component.

     * Message
     * Data
     * DataFrame

## See also​

  * [**Processing** components](/components-processing)
  * [Custom components](/components-custom-components)
  * [Pydantic Models](https://docs.pydantic.dev/latest/api/base_model/)
  * [pandas.DataFrame](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html)

  * Data
    * Schema and attributes
  * DataFrame
    * Schema and attributes
    * DataFrame structure
  * Embeddings
  * LanguageModel
  * Memory
  * Message
    * Schema, structure, and attributes
    * Message data in Input and Output components
  * Tool
  * Unknown or multiple types
  * View data types in flows
  * See also