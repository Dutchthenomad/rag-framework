# Create a chatbot that can ingest files | Langflow Documentation

This tutorial shows you how to build a chatbot that can read and answer questions about files you upload, such as meeting notes or job applications.

For example, you could upload a contract and ask, “What are the termination clauses in this agreement?” Or upload a resume and ask, “Does this candidate have experience with marketing analytics?”

The main focus of this tutorial is to show you how to provide files as input to a Langflow flow, so your chatbot can use the content of those files in its responses.

## Prerequisites​

  * [Install and start Langflow](/get-started-installation)
  * Create a [Langflow API key](/api-keys-and-authentication)
  * Create an [OpenAI API key](https://platform.openai.com/api-keys)

This tutorial uses an OpenAI LLM. If you want to use a different provider, you need a valid credential for that provider.

## Create a flow that accepts file input​

To ingest files, your flow must have a **File** component attached to a component that receives input, such as a **Prompt Template** or **Agent** component.

The following steps modify the **Basic Prompting** template to accept file input:

  1. In Langflow, click **New Flow** , and then select the **Basic Prompting** template.

  2. In the **Language Model** component, enter your OpenAI API key.

If you want to use a different provider or model, edit the **Model Provider** , **Model Name** , and **API Key** fields accordingly.

  3. To verify that your API key is valid, click **Playground** , and then ask the LLM a question. The LLM should respond according to the specifications in the **Prompt Template** component's **Template** field.

  4. Exit the **Playground** , and then modify the **Prompt Template** component to accept file input in addition to chat input. To do this, edit the **Template** field, and then replace the default prompt with the following text:

tip

You can use any string to name your template variables. These strings become the names of the fields (input ports) on the **Prompt Template** component.

For this tutorial, the variables are named after the components that connect to them: **chat-input** for the **Chat Input** component and **file** for the **File** component.

  5. Add a [**File** component](/components-data#file) to the flow, and then connect the **Raw Content** output port to the **Prompt Template** component's **file** input port. To connect ports, click and drag from one port to the other.

You can add files directly to the **File** component to pre-load input before running the flow, or you can load files at runtime. The next section of this tutorial covers runtime file uploads.

At this point your flow has five components. The **Chat Input** and **File** components are connected to the **Prompt Template** component's input ports. Then, the **Prompt Template** component's output port is connected to the **Language Model** component's input port. Finally, the **Language Model** component's output port is connected to the **Chat Output** component, which returns the final response to the user.

## Send requests to your flow from a Python application​

This section of the tutorial demonstrates how you can send file input to a flow from an application.

To do this, your application must send a request to your Langflow server with the file you want to upload and a text prompt. The result includes the outcome of the flow run and the LLM's response.

This example uses a local Langflow instance, and it asks the LLM to evaluate a sample resume. If you don't have a resume on hand, you can download [fake-resume.txt](/assets/files/fake-resume-fa337cbdb18306bd29e3168f73409745.txt).

tip

For help with constructing file upload requests in Python, JavaScript, and curl, see the [Langflow File Upload Utility](https://langflow-file-upload-examples.onrender.com).

  1. To construct the request, gather the following information:

     * : Your Langflow server's domain. The default value is . You can get this value from the code snippets on your flow's [**API access** pane](/concepts-publish#api-access).
     * : Your flow's UUID or custom endpoint name. You can get this value from the code snippets on your flow's [**API access** pane](/concepts-publish#api-access).
     * : The UUID of the **File** component in your flow, such as . To find the component ID, open your flow in Langflow, click the **File** component, and then click **Controls**. The component ID is at the top of the **Controls** pane.
     * : The message you want to send to the Chat Input of your flow, such as 
     * and : The name and path to the local file that you want to send to your flow.
     * : A valid [Langflow API key](/api-keys-and-authentication).
  2. Copy the following script into a Python file, and then replace the placeholders with the information you gathered in the previous step:

This script contains two requests.

The first request uploads a file, such as , to your Langflow server at the endpoint. This request returns a file path that can be referenced in subsequent Langflow requests, such as 

The second request sends a chat message to the Langflow flow at the endpoint. The parameter includes the path to the uploaded file as the variable , and sends this file directly to the **File** component.

  3. Save and run the script to send the requests and test the flow.

The initial output contains the JSON response object from the file upload endpoint, including the internal path where Langflow stores the file. Then, the LLM retrieves the file and evaluates its content, in this case the suitability of the resume for a job position.

Result

The following is an example response from this tutorial's flow. Due to the nature of LLMs and variations in your inputs, your response might be different.

## Next steps​

To continue building on this tutorial, try these next steps.

### Process multiple files loaded at runtime​

To process multiple files in a single flow run, add a separate **File** component for each file you want to ingest. Then, modify your script to upload each file, retrieve each returned file path, and then pass a unique file path to each **File** component ID.

For example, you can modify to accept multiple **File** components. The following code is just an example; it isn't working code:

You can also use a [**Directory** component](/components-data#directory) to load all files in a directory or pass an archive file to the **File** component.

### Upload external files at runtime​

To upload files from another machine that isn't your local environment, your Langflow server must first be accessible over the internet. Then, authenticated users can upload files to your public Langflow server's endpoint, as shown in the tutorial. For more information, see [Langflow deployment overview](/deployment-overview).

### Preload files outside the chat session​

You can use the **File** component to load files anywhere in a flow, not just in a chat session.

In the visual editor, you can preload files to the **File** component by selecting them from your local machine or [Langflow file management](/concepts-file-management).

For example, you can preload an instructions file for a prompt template, or you can preload a vector store with documents that you want to query in a Retrieval Augmented Generation (RAG) flow.

For more information about the **File** component and other data loading components, see [**Data** components](/components-data).

  * Prerequisites
  * Create a flow that accepts file input
  * Send requests to your flow from a Python application
  * Next steps
    * Process multiple files loaded at runtime
    * Upload external files at runtime
    * Preload files outside the chat session