# Projects endpoints | Langflow Documentation

Use the endpoint to create, read, update, and delete [Langflow projects](/concepts-flows#projects).

## Read projects​

Get a list of Langflow projects, including project IDs, names, and descriptions.

Result

## Create project​

Create a new project.

Result

To add flows and components at project creation, retrieve the and values from the [](/api-reference-api-examples#get-all-components) and [/flows/read](/api-flows#read-flows) endpoints and add them to the request body.

Adding a flow to a project moves the flow from its previous location. The flow isn't copied.

## Read project​

Retrieve details of a specific project.

To find the UUID of your project, call the read projects endpoint.

Result

## Update project​

Update the information of a specific project with a request.

Each PATCH request updates the project with the values you send. Only the fields you include in your request are updated. If you send the same values multiple times, the update is still processed, even if the values are unchanged.

Result

## Delete project​

Delete a specific project.

Result

## Export a project​

Download all flows from a project as a zip file.

The flag is optional.

## Import a project​

Import a project and its flows by uploading a Langflow project zip file:

  * Read projects
  * Create project
  * Read project
  * Update project
  * Delete project
  * Export a project
  * Import a project