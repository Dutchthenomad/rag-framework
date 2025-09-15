# Langflow TypeScript client | Langflow Documentation

The Langflow TypeScript client allows your TypeScript applications to programmatically interact with the Langflow API.

For the client code repository, see [langflow-client-ts](https://github.com/datastax/langflow-client-ts/).

For the npm package, see [@datastax/langflow-client](https://www.npmjs.com/package/@datastax/langflow-client).

## Install the Langflow TypeScript package​

To install the Langflow typescript client package, use one of the following commands:

  * npm
  * yarn
  * pnpm

## Initialize the Langflow TypeScript client​

  1. Import the client into your code.

  2. Initialize a object to interact with your server:

Replace and with values from your deployment. The default Langflow base URL is . To create an API key, see [API keys and authentication](/api-keys-and-authentication).

## Connect to your server and get responses​

  1. With your Langflow client initialized, test the connection by calling your Langflow server.

The following example runs a flow () by sending the flow ID and a chat input string:

Replace the following:

     * : The URL of your Langflow server.
     * : The ID of the flow you want to run.
     * : The chat input message you want to send to trigger the flow. This is only valid for flows with a **Chat Input** component.
  2. Review the result to confirm that the client connected to your Langflow server.

The following example shows the response from a well-formed request that reached the Langflow server and successfully started the flow:

In this case, the response includes a [](/session-id) that is a unique identifier for the client-server session and an array that contains information about the flow run.

  3. Optional: If you want to get full response objects from the server, change to stringify the returned JSON object:

The exact structure of the returned and objects depends on the components and configuration of your flow.

  4. Optional: If you want the response to include only the chat message from the **Chat Output** component, change to use the convenience function:

## Use advanced TypeScript client features​

The TypeScript client can do more than just connect to your server and run a flow.

This example builds on the quickstart with additional features for interacting with Langflow:

  1. Pass [tweaks](/concepts-publish#input-schema) as an object with the request. Tweaks are programmatic run-time overrides for component settings.

This example changes the LLM used by a language model component in a flow::

  2. Pass a [session ID](/session-id) with the request to separate the conversation from other flow runs, and to be able to continue this conversation by calling the same session ID in the future:

  3. Instead of calling on the Flow object, call with the same arguments to get a streaming response:

The response is a [](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream) of objects. For more information on streaming Langflow responses, see the [ endpoint](/api-flows-run#run-flow).

  4. Run the modified TypeScript application to run the flow with , , and streaming:

Replace the following:

     * : The URL of your Langflow server.
     * : The ID of the flow you want to run.
     * : The chat input message you want to send to trigger the flow, assuming the flow has a **Chat Input** component.
     * : Any tweak modifiers to apply to the flow run. This example changes the LLM used by a component in the flow.
     * : Pass a custom session ID. If omitted or empty, the flow ID is the default session ID.
Result

With streaming enabled, the response includes the flow metatadata and timestamped events for flow activity. For example:

## Retrieve Langflow logs with the TypeScript client​

To retrieve [Langflow logs](/logging), you must enable log retrieval on your Langflow server by including the following values in your Langflow file:

The following example script starts streaming logs in the background, and then runs a flow so you can monitor the flow run:

Replace the following:

  * : The URL of your Langflow server.
  * : The ID of the flow you want to run.
  * : The chat input message you want to send to trigger the flow, assuming the flow has a **Chat Input** component.

Logs begin streaming indefinitely, and the flow runs once.

Result

The following example result is truncated for readability, but you can follow the messages to see how the flow instantiates its components, configures its model, and processes the outputs.

The object, at the end of the stream, is returned to the client with the flow result in the array.

For more information, see [Logs endpoints](/api-logs).

  * Install the Langflow TypeScript package
  * Initialize the Langflow TypeScript client
  * Connect to your server and get responses
  * Use advanced TypeScript client features
  * Retrieve Langflow logs with the TypeScript client