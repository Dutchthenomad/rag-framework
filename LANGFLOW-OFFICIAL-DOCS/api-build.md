# Build endpoints | Langflow Documentation

important

The endpoints are used by Langflow's frontend visual editor code. These endpoints are part of the internal Langflow codebase.

Don't use these endpoints to run flows in applications that use your Langflow flows. To run flows in your apps, see [Flow trigger endpoints](/api-flows-run).

The endpoints support Langflow's frontend code for building flows in the Langflow visual editor. You can use these endpoints to build vertices and flows, as well as execute flows with streaming event responses. You might need to use or understand these endpoints when contributing to the Langflow codebase.

## Build flow and stream events​

This endpoint builds and executes a flow, returning a job ID that can be used to stream execution events.

  1. Send a POST request to the endpoint:

Result

  2. After receiving a job ID from the build endpoint, use the endpoint to stream the execution results:

Result

The endpoint has a query parameter that defaults to true. To disable streaming and get all events at once, set .

## Build headers​

Header| Info| Example  
---|---|---  
Content-Type| Required. Specifies the JSON format.| "application/json"  
accept| Optional. Specifies the response format.| "application/json"  
x-api-key| Optional. Required only if authentication is enabled.| "sk-..."  
  
## Build parameters​

Parameter| Type| Description  
---|---|---  
inputs| object| Optional. Input values for flow components.  
data| object| Optional. Flow data to override stored configuration.  
files| array[string]| Optional. List of file paths to use.  
start_component_id| string| Optional. ID of the component where the execution should start. Component values can be found in [Langflow JSON files](/concepts-flows-import#langflow-json-file-contents)  
stop_component_id| string| Optional. ID of the component where the execution should stop. Component values can be found in [Langflow JSON files](/concepts-flows-import#langflow-json-file-contents).  
log_builds| Boolean| Whether to record build logs. Default: Enabled (true).  
  
### Set start and stop points​

The endpoint accepts optional values for and to control where the flow run starts and stops. Setting for a component triggers the same behavior as clicking **Run component** on that component in the visual editor: The specified component and all dependent components leading up to that component will run.

The following example stops flow execution at an **OpenAI** component:

### Override flow parameters​

The endpoint also accepts inputs for directly, instead of using the values stored in the Langflow database. This is useful for running flows without having to pass custom values through the visual editor.

Result

## See also​

  * [Get Vertex builds](/api-monitor#get-vertex-builds)
  * [Delete Vertex builds](/api-monitor#delete-vertex-builds)
  * [Session ID](/session-id)

  * Build flow and stream events
  * Build headers
  * Build parameters
    * Set start and stop points
    * Override flow parameters
  * See also