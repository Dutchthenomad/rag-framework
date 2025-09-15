# Import and export flows | Langflow Documentation

You can export flows to transfer them between Langflow instances, share them with others, or create backups.

## Export a flow​

There are three ways to export flows:

  * **Export from projects** : On the [**Projects** page](/concepts-flows#projects), find the flow you want to export, click **More** , and then select **Export**. To export all flows in a project, click **Options** on the **Projects** list, and then select **Download**.

  * **Export by sharing** : When editing a flow, click **Share** , and then click **Export**.

  * **Export with the Langflow API** : To export one flow, use the [](/api-flows#export-flows) endpoint. To export all flows in a project, use the [](/api-projects#export-a-project) endpoint.

Exported flows are downloaded to your local machine as JSON files named . If you export an entire project, the JSON files are packaged in a zip archive. For more information, see Langflow JSON file contents.

### Save with my API keys​

When exporting from the **Projects** page or **Share** menu, you can select **Save with my API keys** to export the flow _and_ any defined API key variables. Non-API key variables are included in the export regardless of the **Save with my API keys** setting.

warning

If you enter the literal key into a component's **API key** field, then **Save with my API keys** exports the literal key value.

If your key is stored in a Langflow global variable, **Save with my API keys** exports only the variable name.

When you or another user import the flow to another Langflow instance, that instance must have Langflow global variables with the same names and valid values in order to run the flow successfully. If any variables are missing or invalid, those variables must be created or edited after importing the flow.

## Import a flow​

You can import Langflow JSON files from your local machine in the following ways:

  * **Import to projects** : On the **Projects** page, click **Upload a flow** , and then select the Langflow JSON file to import.
  * **Import anywhere** : Drag and drop Langflow JSON files from your file explorer into your Langflow window to import a flow from any Langflow page.
  * **Import with the Langflow API** : To import one Langflow JSON file, use the [](/api-flows#import-flows) endpoint. To import a zip archive of Langflow JSON files, use the [](/api-projects#import-a-project) endpoint.

### Run an imported flow​

Once imported, your flow is ready to use. If the flow contains any global variables, make sure your Langflow instance has global variables with the same names and valid values. For more information, see [Save with my API keys](/concepts-flows-import#save-with-my-api-keys).

## Langflow JSON file contents​

An exported flow is downloaded to your local machine as a JSON file named .

Langflow JSON files contain nodes and edges that describe components and connections, and additional metadata that describe the flow.

For an example Langflow JSON file, examine the [Basic Prompting.json](https://github.com/langflow-ai/langflow/blob/main/src/backend/base/langflow/initial_setup/starter_projects/Basic%20Prompting.json) file in the Langflow repository.

### Nodes​

Nodes represent the components that make up the flow. For example, this object represents a **Chat Input** component:

Each node has a unique identifier in the format of , such as .

Entrypoint nodes, such as the node, are the first node executed when running a flow.

### Edges​

Edges represent the connections between nodes.

The connection between the node and the node is represented as an edge:

This edge shows that the component outputs a type to the node, which is the node. The component accepts the type at the field.

### Additional metadata and project information​

Additional information about the flow is stored in the root object.

  * Metadata and project information including the name, description, and of the flow:

  * Visual information about the flow defining the initial position of the flow in the workspace:

  * Notes are comments that help you understand the flow within the workspace. They may contain links, code snippets, and other information. Notes are written in Markdown and stored as objects.

## See also​

  * [Build flows](/concepts-flows)
  * [Share and embed flows](/concepts-publish)

  * Export a flow
    * Save with my API keys
  * Import a flow
    * Run an imported flow
  * Langflow JSON file contents
    * Nodes
    * Edges
    * Additional metadata and project information
  * See also