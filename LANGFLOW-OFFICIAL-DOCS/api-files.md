# Files endpoints | Langflow Documentation

Use the endpoints to move files between your local machine and Langflow.

## Differences between and ​

There are two versions of the endpoints.

offers the following improvements over :

  * files are organized by instead of . This means files are owned by users, and they aren't attached to specific flows. You can upload a file to Langflow one time, and use it with multiple flows.
  * files are tracked in the Langflow database.
  * supports bulk upload and delete.
  * responses contain more descriptive metadata.

However, doesn't support image files. To send image files to your flows through the API, use Upload image files (v1).

## Files/V1 endpoints​

Use the endpoints to move files between your local machine and Langflow.

### Upload file (v1)​

Upload a file to the endpoint: Replace **FILE_NAME** with the uploaded file name.

Replace with the name and extension of the file you want to upload. Not all file types are supported.

Result

### Upload image files (v1)​

Send image files to Langflow to use them in flows.

The default file limit is 100 MB. To change this limit, set the [environment variable](/environment-variables).

  1. Attach the image to a request with () and the file path:

A successful request returns the for the image in the Langflow file management system in the format . For example:

  2. Use the returned to send the image file to other components that can accept file input. Where you specify the file path depends on the component type.

The following example runs the **Basic Prompting** template flow, passing the image file and the query as input for the **Chat Input** component. In this case, the file path is specified in .

tip

For help with tweaks, use the **Input Schema** in a flow's [**API access** pane](/concepts-publish#api-access). Setting tweaks with **Input Schema** also automatically populates the required component IDs.

### List files (v1)​

List all files associated with a specific flow.

Result

### Download file (v1)​

Download a specific file from a flow.

Result

### Delete file (v1)​

Delete a specific file from a flow.

Result

## Files/V2 endpoints​

Use the endpoints to move files between your local machine and Langflow.

The endpoints can be authenticated by an API key or JWT. To create a Langflow API key and export it as an environment variable, see [Get started with the Langflow API](/api-reference-api-examples).

### Upload file (v2)​

Upload a file to your user account. The file can be used across multiple flows.

The file is uploaded in the format , such as .

  1. To retrieve your current , call the endpoint:

Result

  2. In the POST request to , replace **@FILE_NAME.EXTENSION** with the uploaded file name and its extension. You must include the ampersand () in the request to instruct curl to upload the contents of the file, not the string .

The file is uploaded in the format , and the API returns metadata about the uploaded file:

### Send files to your flows (v2)​

important

The endpoint can't send image files to flows. To send image files to your flows through the API, see Upload image files (v1).

This endpoint uploads files to your Langflow server's file management system. To use an uploaded file in a flow, send the file path to a flow with a [**File** component](/components-data#file).

The default file limit is 100 MB. To configure this value, change the [environment variable](/environment-variables).

  1. To send a file to your flow with the API, POST the file to the endpoint.

Replace **FILE_NAME.EXTENSION** with the name and extension of the file you want to upload. This is the same step described in Upload file (v2), but since you need the filename to upload to your flow, it is included here.

The file is uploaded in the format , and the API returns metadata about the uploaded file:

  2. To use this file in your flow, add a **File** component to your flow. This component loads files into flows from your local machine or Langflow file management.

  3. Run the flow, passing the to the component in the object:

To get the component's ID, call the [Read flow](/api-flows#read-flow) endpoint or inspect the component in the visual editor.

If the file path is valid, the flow runs successfully.

### List files (v2)​

List all files associated with your user account.

Result

### Download file (v2)​

Download a specific file by its ID and file extension.

You must specify the file type you expect in the value.

Result

### Edit file name (v2)​

Change a file name.

Result

### Delete file (v2)​

Delete a specific file by its ID.

Result

### Delete all files (v2)​

Delete all files associated with your user account.

Result

## Create upload file (Deprecated)​

This endpoint is deprecated. Use the endpoints instead.

## See also​

  * [Manage files](/concepts-file-management)

  * Differences between and 
  * Files/V1 endpoints
    * Upload file (v1)
    * Upload image files (v1)
    * List files (v1)
    * Download file (v1)
    * Delete file (v1)
  * Files/V2 endpoints
    * Upload file (v2)
    * Send files to your flows (v2)
    * List files (v2)
    * Download file (v2)
    * Edit file name (v2)
    * Delete file (v2)
    * Delete all files (v2)
  * Create upload file (Deprecated)
  * See also