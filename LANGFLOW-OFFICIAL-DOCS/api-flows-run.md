# Flow trigger endpoints | Langflow Documentation

Use the and endpoints to run flows.

To create, read, update, and delete flows, see [Flow management endpoints](/api-flows).

## Run flow​

tip

Langflow automatically generates Python, JavaScript, and curl code snippets for the endpoint for all flows. For more information, see [Generate API code snippets](/concepts-publish#generate-api-code-snippets).

Execute a specified flow by ID or name. Flow IDs can be found on the code snippets on the [**API access** pane](/concepts-publish#api-access) or in a flow's URL.

The following example runs the **Basic Prompting** template flow with flow parameters passed in the request body. This flow requires a chat input string (), and uses default values for all other parameters.

The response from includes metadata, inputs, and outputs for the run.

Result

The following example illustrates a response from a Basic Prompting flow:

If you are parsing the response in an application, you most likely need to extract the relevant content from the response, rather than pass the entire response back to the user. For an example of a script that extracts data from a Langflow API response, see the [Quickstart](/get-started-quickstart).

### Stream LLM token responses​

With , the flow is executed as a batch with optional LLM token response streaming.

To stream LLM token responses, append the query parameter to the request:

LLM chat responses are streamed back as events, culminating in a final event that closes the connection.

Result

The following example is truncated to illustrate a series of events as well as the final event that closes the LLM's token streaming response:

### Run endpoint headers​

Header| Info| Example  
---|---|---  
Content-Type| Required. Specifies the JSON format.| "application/json"  
accept| Optional. Specifies the response format.| "application/json"  
x-api-key| Optional. Required only if authentication is enabled.| "sk-..."  
  
### Run endpoint parameters​

Parameter| Type| Info  
---|---|---  
flow_id| UUID/string| Required. Part of URL:   
stream| Boolean| Optional. Query parameter:   
input_value| string| Optional. JSON body field. Main input text/prompt. Default:   
input_type| string| Optional. JSON body field. Input type ("chat" or "text"). Default:   
output_type| string| Optional. JSON body field. Output type ("chat", "any", "debug"). Default:   
output_component| string| Optional. JSON body field. Target component for output. Default:   
tweaks| object| Optional. JSON body field. Component adjustments. Default:   
session_id| string| Optional. JSON body field. Conversation context ID. See [Session ID](/session-id). Default:   
  
### Request example with all headers and parameters​

## Webhook run flow​

Use the endpoint to start a flow by sending an HTTP request.

tip

After you add a [**Webhook** component](/components-data#webhook) to a flow, open the [**API access** pane](/concepts-publish), and then click the **Webhook curl** tab to get an automatically generated request for your flow. For more information, see [Trigger flows with webhooks](/webhook).

Result

## Deprecated flow trigger endpoints​

The following endpoints are deprecated and replaced by the endpoint:

  *   * 

  * Run flow
    * Stream LLM token responses
    * Run endpoint headers
    * Run endpoint parameters
    * Request example with all headers and parameters
  * Webhook run flow
  * Deprecated flow trigger endpoints