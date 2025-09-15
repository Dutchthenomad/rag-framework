# Create custom Python components | Langflow Documentation

Custom components extend Langflow's functionality through Python classes that inherit from . This enables integration of new features, data manipulation, external services, and specialized tools.

In Langflow's node-based environment, each node is a "component" that performs discrete functions. Custom components are Python classes which define:

  * **Inputs** — Data or parameters your component requires.
  * **Outputs** — Data your component provides to downstream nodes.
  * **Logic** — How you process inputs to produce outputs.

The benefits of creating custom components include unlimited extensibility, reusability, automatic field generation in the visual editor based on inputs, and type-safe connections between nodes.

Create custom components for performing specialized tasks, calling APIs, or adding advanced logic.

Custom components in Langflow are built upon:

  * The Python class that inherits from .
  * Class-level attributes that identify and describe the component.
  * Input and output lists that determine data flow.
  * Internal variables for logging and advanced logic.

## Class-level attributes​

Define these attributes to control a custom component's appearance and behavior:

  * : A user-friendly label shown in the visual editor.

  * : A brief summary shown in tooltips and printed below the component name when added to a flow.

  * : A decorative icon from Langflow's icon library, printed next to the name.

Langflow uses [Lucide](https://lucide.dev/icons) for icons. To assign an icon to your component, set the icon attribute to the name of a Lucide icon as a string, such as . Langflow renders icons from the Lucide library automatically.

  * : A unique internal identifier, typically the same name as the folder containing your component code.

  * : An optional link to external documentation, such as API or product documentation.

### Structure of a custom component​

A Langflow custom component is more than a class with inputs and outputs. It includes an internal structure with optional lifecycle steps, output generation, front-end interaction, and logic organization.

A basic component:

  * Inherits from .
  * Declares metadata like , , , and more.
  * Defines and lists.
  * Implements methods matching output specifications.

A minimal custom component skeleton contains the following:

### Internal Lifecycle and Execution Flow​

Langflow's engine manages:

  * **Instantiation** : A component is created and internal structures are initialized.
  * **Assigning Inputs** : Values from the visual editor or connections are assigned to component fields.
  * **Validation and Setup** : Optional hooks like .
  * **Outputs Generation** : or triggers output methods.

**Optional Hooks** :

  * or can run setup logic before the component's main execution.
  * , , or can be overridden to customize how the component is called or to define custom execution logic.

### Inputs and outputs​

Custom component inputs are defined with properties like:

  * , 
  * Optional: , , , , , 

For example:

  * : simple text input.
  * : selectable options.
  * : specialized connections.

Custom component properties define:

  * , , 
  * Optional: 

For more information, see [Custom component inputs and outputs](/components-custom-components#custom-component-inputs-and-outputs).

### Associated Methods​

Each output is linked to a method:

  * The output method name must match the method name.
  * The method typically returns objects like Message, Data, or DataFrame.
  * The method can use inputs with .

For example:

### Components with multiple outputs​

A component can define multiple outputs. Each output can have a different corresponding method. For example:

#### Output Grouping Behavior with ​

By default, components in Langflow that produce multiple outputs only allow one output selection in the visual editor. The component will have only one output port where the user can select the preferred output type.

This behavior is controlled by the parameter:

  * **(default)** : When a component has more than one output and is false or not set, the outputs are grouped in the visual editor, and the user must select one.

Use this option when the component is expected to return only one type of output when used in a flow.

  * ****: All outputs are available simultaneously in the visual editor. The component has one output port for each output, and the user can connect zero or more outputs to other components.

Use this option when the component is expected to return multiple values that are used in parallel by downstream components or processes.

  * False or not set
  * True

In this example, the visual editor provides a single output port, and the user can select one of the outputs. Since is the default behavior, it doesn't need to be explicitly set in the component, as shown in this example:

In this example, all outputs are available simultaneously in the visual editor:

  2. 

### Common internal patterns​

#### ​

To initialize a custom component with counters set:

#### Override or ​

You can override to define custom execution logic, although the default behavior from the base class usually covers most cases.

#### Store data in ​

Use as a shared storage for data or counters across the component's execution flow:

## Directory structure requirements​

By default, Langflow looks for custom components in the directory.

If you're creating custom components in a different location using the [environment variable](/environment-variables), components must be organized in a specific directory structure to be properly loaded and displayed in the visual editor:

Each category directory **must** contain an file for Langflow to properly recognize and load the components. This is a Python package requirement that ensures the directory is treated as a module.

Components must be placed inside category folders, not directly in the base directory.

The category folder name determines where the component appears in the Langflow **Components** menu. For example, to add a component to the **Helpers** category, place it in the subfolder:

You can have multiple category folders to organize components into different categories:

This folder structure is required for Langflow to properly discover and load your custom components. Components placed directly in the base directory aren't loaded.

## Custom component inputs and outputs​

Inputs and outputs define how data flows through the component, how it appears in the visual editor, and how connections to other components are validated.

### Inputs​

Inputs are defined in a class-level list. When Langflow loads the component, it uses this list to render component fields and [ports](/concepts-components#component-ports) in the visual editor. Users or other components provide values or connections to fill these inputs.

An input is usually an instance of a class from (such as , , or ). The most common constructor parameters are:

  * ****: The internal variable name, accessed with .
  * ****: The label shown to users in the visual editor.
  * ****_(optional)_ : A tooltip or short description.
  * ****_(optional)_ : The default value.
  * ****_(optional)_ : If true, moves the field into the "Advanced" section.
  * ****_(optional)_ : If true, forces the user to provide a value.
  * ****_(optional)_ : If true, allows multiple values.
  * ****_(optional)_ : Restricts allowed connection types (e.g., , ).

Here are the most commonly used input classes and their typical usage.

**Text Inputs** : For simple text entries.

  * ****creates a single-line text field.
  * ****creates a multi-line text area.

**Numeric and Boolean Inputs** : Ensures users can only enter valid numeric or Boolean data.

  * ****,****, and****provide fields for Boolean, integer, and float values, ensuring type consistency.

**Dropdowns** : For selecting from predefined options, useful for modes or levels.

  * ****

**Secrets** : A specialized input for sensitive data, ensuring input is hidden in the visual editor.

  * ****for API keys and passwords.

**Specialized Data Inputs** : Ensures type-checking and color-coded connections in the visual editor.

  * ****expects a object (typically with and optional ).
  * ****expects a object, used in chat or agent flows.
  * ****simplifies access to the field of a .

**Handle-Based Inputs** : Used to connect outputs of specific types, ensuring correct pipeline connections.

  * ****

**File Uploads** : Allows users to upload files directly through the visual editor or receive file paths from other components.

  * ****

**Lists** : Set to accept multiple values, ideal for batch or grouped operations.

This example defines three inputs: a text field (), a Boolean toggle (), and a dropdown selection ().

### Outputs​

Outputs are defined in a class-level list. When Langflow renders a component, each output becomes a connector point in the visual editor. When you connect something to an output, Langflow automatically calls the corresponding method and passes the returned object to the next component.

An output is usually an instance of from , with common parameters:

  * ****: The internal variable name.
  * ****: The label shown in the visual editor.
  * ****: The name of the method called to produce the output.
  * ****_(optional)_ : Help text shown on hover.

The method must exist in the class, and it is recommended to annotate its return type for better type checking. You can also set a message inside the method to show progress or logs.

**Common Return Types** :

  * ****: Structured chat messages.
  * ****: Flexible object with and optional .
  * ****: Pandas-based tables ().
  * **Primitive types** : , , (not recommended if you need type/color consistency).

In this example, the component defines its output using the outputs list. The output is linked to the method, so when connected to another component (node), Langflow calls this method and passes its returned to the next node. This demonstrates how each output maps to a method that generates the actual output data.

### Tool Mode​

Components that support **Tool Mode** can be used as standalone components (when _not_ in **Tool Mode**) or as tools for other components with a **Tools** input, such as **Agent** components.

You can allow a custom component to support **Tool Mode** by setting :

Langflow currently supports the following input types for **Tool Mode** :

  *   *   *   *   *   * 

## Typed annotations​

In Langflow, **typed annotations** allow Langflow to visually guide users and maintain flow consistency.

Typed annotations provide:

  * **Color-coding** : Outputs like or get distinct colors.
  * **Validation** : Langflow blocks incompatible connections automatically.
  * **Readability** : Developers can quickly understand data flow.
  * **Development tools** : Better code suggestions and error checking in your code editor.

### Common Return Types​

  * : For chat-style outputs. Connects to any of several -compatible inputs.

  * : For structured data like dicts or partial texts. Connects only to (ports that accept ).

  * : For tabular data. Connects only to (ports that accept ).

  * Primitive Types (, , ): Returning primitives is allowed but wrapping in or is recommended for better consistency in the visual editor.

### Tips for typed annotations​

When using typed annotations, consider the following best practices:

  * **Always Annotate Outputs** : Specify return types like , , or to enable proper visual editor color-coding and validation.
  * **Wrap Raw Data** : Use , , or wrappers instead of returning plain structures.
  * **Use Primitives Carefully** : Direct or returns are fine for simple flows, but wrapping improves flexibility.
  * **Annotate Helpers Too** : Even if internal, typing improves maintainability and clarity.
  * **Handle Edge Cases** : Prefer returning structured with error fields when needed.
  * **Stay Consistent** : Use the same types across your components to make flows predictable and easier to build.

## Enable dynamic fields​

In **Langflow** , dynamic fields allow inputs to change or appear based on user interactions. You can make an input dynamic by setting . Optionally, setting triggers the method to adjust the input's visibility or properties in real time, creating a contextual visual editor experience that only exposes relevant fields based on the user's choices.

In this example, the operator field triggers updates with . The field is initially hidden and controlled with .

### Implement ​

When a field with is modified, Langflow calls the method, passing the updated field name, value, and the component's configuration to dynamically adjust the visibility or properties of other fields based on user input.

This example will show or hide the field when the user selects a different operator.

### Additional Dynamic Field Controls​

You can also modify other properties within , such as:

  * : Set 

  * : Set 

  * : Modify dynamic dropdown options.

### Tips for Managing Dynamic Fields​

When working with dynamic fields, consider the following best practices to ensure a smooth user experience:

  * **Minimize field changes** : Hide only fields that are truly irrelevant to avoid confusing users.
  * **Test behavior** : Ensure that adding or removing fields doesn't accidentally erase user input.
  * **Preserve data** : Use to hide fields without losing their values.
  * **Clarify logic** : Add notes to explain why fields appear or disappear based on conditions.
  * **Keep it manageable** : If the dynamic logic becomes too complex, consider breaking it into smaller components, unless it serves a clear purpose in a single node.

## Error handling and logging​

In Langflow, robust error handling ensures that your components behave predictably, even when unexpected situations occur, such as invalid inputs, external API failures, or internal logic errors.

### Error handling techniques​

  * **Raise Exceptions** : If a critical error occurs, you can raise standard Python exceptions such as , or specialized exceptions like . Langflow will automatically catch these and display appropriate error messages in the visual editor, helping users quickly identify what went wrong.

  * **Return Structured Error Data** : Instead of stopping a flow abruptly, you can return a Data object containing an "error" field. This approach allows the flow to continue operating and enables downstream components to detect and handle the error gracefully.

### Improve debugging and flow management​

  * **Use** : Each component has a status field where you can store short messages about the execution result—such as success summaries, partial progress, or error notifications. These appear directly in the visual editor, making troubleshooting easier for users.

  * **Stop specific outputs with** : You can halt individual output paths when certain conditions fail, without affecting the entire component. This is especially useful when working with components that have multiple output branches.

  * **Log events** : You can log key execution details inside components. Logs are displayed in the "Logs" or "Events" section of the component's detail view and can be accessed later through the flow's debug panel or exported files, providing a clear trace of the component's behavior for easier debugging.

### Tips for error handling and logging​

To build more reliable components, consider the following best practices:

  * **Validate inputs early** : Catch missing or invalid inputs at the start to prevent broken logic.
  * **Summarize with** : Use short success or error summaries to help users understand results quickly.
  * **Keep logs concise** : Focus on meaningful messages to avoid cluttering the visual editor.
  * **Return structured errors** : When appropriate, return instead of raising exceptions to allow downstream handling.
  * **Stop outputs selectively** : Only halt specific outputs with if necessary, to preserve correct flow behavior elsewhere.

## Contribute custom components to Langflow​

See [How to Contribute](/contributing-components) to contribute your custom component to Langflow.

  * Class-level attributes
    * Structure of a custom component
    * Internal Lifecycle and Execution Flow
    * Inputs and outputs
    * Associated Methods
    * Components with multiple outputs
    * Common internal patterns
  * Directory structure requirements
  * Custom component inputs and outputs
    * Inputs
    * Outputs
    * Tool Mode
  * Typed annotations
    * Common Return Types
    * Tips for typed annotations
  * Enable dynamic fields
    * Implement 
    * Additional Dynamic Field Controls
    * Tips for Managing Dynamic Fields
  * Error handling and logging
    * Error handling techniques
    * Improve debugging and flow management
    * Tips for error handling and logging
  * Contribute custom components to Langflow