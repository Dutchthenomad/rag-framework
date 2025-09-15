# Prompt Template | Langflow Documentation

Use the **Prompt Template** core component to create a _prompt_ that supplies instructions and context to an LLM or agent, separate from other input like chat messages and file uploads.

Prompts are structured input that use natural language, fixed values, and dynamic variables to provide baseline context for the LLM. For example:

  * Define a consistent structure for user queries, making it easier for the LLM to understand and respond appropriately.
  * Define a specific output format for the LLM, such as JSON or structured text.
  * Define a role for the LLM, such as or .
  * Allow the LLM to reference chat memory.

The **Prompt Template** component can also output variable instructions to other components later in the flow.

## Prompt Template parameters​

Name| Display Name| Description  
---|---|---  
template| Template| Input parameter. Create a prompt template with dynamic variables ().  
prompt| Prompt Message| Output parameter. The built prompt message returned by the method.  
  
## Define variables in prompts​

Variables in a **Prompt Template** component dynamically add fields to the **Prompt Template** component so that your flow can receive definitions for those values from other components, Langflow global variables, or fixed input.

For example, with the [**Message History** component](/components-helpers#message-history), you can use a variable to pass chat history to the prompt. However, the **Agent** component includes built-in chat memory that is enabled by default. For more information, see [Memory management options](/memory).

The following steps demonstrate how to add variables to a **Prompt Template** component:

  1. Create a flow based on the **Basic prompting** template.

This template already has a **Prompt Template** component, but the template only contains natural language instructions: 

This prompt defines a role for the LLM's chat interactions, but it doesn't include variables that help you create prompts that adapt dynamically to changing contexts, such as different users and environments.

  2. Click the **Prompt Template** component, and then add some variables to the **Template** field.

Variables are declared by wrapping the variable name in curly braces, like . For example, the following template creates and variables:

  3. Click **Check & Save** to save the template.

After adding the variables to the template, new fields are added to the **Prompt Template** component for each variable.

  4. Provide input for the variable fields:

     * Connect the fields to other components to pass the output from those components to the variables.
     * Use Langflow global variables.
     * Enter fixed values directly into the fields.

You can add as many variables as you like in your template. For example, you could add variables for and , and then feed that information in from other components, such as **Text Input** , **URL** , or **File** components.

## See also​

  * [**LangChain Prompt Hub** component](/bundles-langchain#prompt-hub)
  * [**Processing** components](/components-processing)

  * Prompt Template parameters
  * Define variables in prompts
  * See also