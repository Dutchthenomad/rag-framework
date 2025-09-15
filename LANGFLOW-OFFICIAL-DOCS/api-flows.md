# Flow management endpoints | Langflow Documentation

Use the endpoint to create, read, update, and delete flows.

If you want to use the Langflow API to run a flow, see [Flow trigger endpoints](/api-flows-run).

## Create flow​

Creates a new flow.

Result

## Create flows​

Creates multiple new flows, returning an array of flow objects.

## Read flow​

Retrieves a specific flow by its ID.

Result

## Read flows​

Returns a JSON object containing a list of flows.

Retrieve all flows with pagination:

To retrieve flows from a specific project, use the query parameter:

## Read sample flows​

Retrieves a list of sample flows:

## Update flow​

Updates an existing flow by its ID.

This example changes the value for from a random UUID to .

Result

## Delete flow​

Deletes a specific flow by its ID.

Result

## Export flows​

Exports specified flows to a ZIP file.

This endpoint downloads a ZIP file containing [Langflow JSON files](/concepts-flows-import#langflow-json-file-contents) for each flow ID listed in the request body.

Result

## Import flows​

Imports flows by uploading a [Langflow-compatible JSON file](/concepts-flows-import#langflow-json-file-contents).

To specify a target project for the flow, include the query parameter . The target must already exist before uploading a flow. Call the [/api/v1/projects/](/api-projects#read-projects) endpoint for a list of available projects.

This example uploads a local file named to a project specified by a variable:

Result

  * Create flow
  * Create flows
  * Read flow
  * Read flows
  * Read sample flows
  * Update flow
  * Delete flow
  * Export flows
  * Import flows