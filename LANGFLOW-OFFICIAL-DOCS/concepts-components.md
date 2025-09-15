# Components overview | Langflow Documentation

Components are the building blocks of your flows. Like classes in an application, each component is designed for a specific use case or integration.

tip

Langflow provides keyboard shortcuts for the workspace.

In the Langflow header, click your profile icon, select **Settings** , and then click **Shortcuts** to view the available shortcuts.

## Add a component to a flow​

To add a component to a flow, drag the component from the **Components** menu to the [workspace](/concepts-overview).

The **Components** menu is organized by component type or provider, and some components are hidden by default.

  * **Core** : The categories near the top of the **Components** menu are Langflow's core components. They are grouped by purpose, such as **Inputs and Outputs** or **Data**. **Beta** components are newly released and still in development.
  * **Bundles** : These components support specific third-party integrations, and they are grouped by provider.
  * **Legacy** : You can still use these components, but they are no longer supported. Legacy components are hidden by default; click **Component settings** to expose legacy components.

### Configure a component​

After adding a component to a flow, configure the component's parameters and connect it to the other components in your flows.

Each component has inputs, outputs, parameters, and controls related to the component's purpose. By default, components show only required and common options. To access additional settings and controls, including meta settings, use the component's header menu.

### Component header menus​

To access a component's header menu, click the component in your workspace.

A few options are available directly on the header menu. For example:

  * **Code** : Modify component settings by directly editing the component's Python code.
  * **Controls** : Adjust all component parameters, including optional settings that are hidden by default.
  * **Tool Mode** : Enable this option when combining a component with an **Agent** component.

For all other options, including **Delete** and **Duplicate** controls, click **Show More**.

### Rename a component​

To modify a component's name or description, click the component in the workspace, and then click **Edit**. Component descriptions accept Markdown syntax.

### Run a component​

To run a single component, click **Run component**. A **Last Run** value indicates that the component ran successfully.

Running a single component is different from running an entire flow. In a single component run, the function is called, which builds and runs only the single component with direct inputs provided through the visual editor (the parameter). The data is passed to the method that calls the component's method and runs it. Unlike running an entire flow, running a single component doesn't automatically execute its upstream dependencies.

### Inspect component output and logs​

To view the output and logs for a single component, click **Inspect**.

### Freeze a component​

important

Freezing a component also freezes all components upstream of the selected component.

Use the freeze option if you expect consistent output from a component _and all upstream components_ , and you only need to run those components once.

Freezing a component prevents that component and all upstream components from re-running, and it preserves the last output state for those components. Any future flow runs use the preserved output.

To freeze a component, click the component in the workspace to expose the component's header menu, click **Show More** , and then select **Freeze**.

## Component ports​

Around the border of each component, there are circular port icons like . These indicate a component _connection point_ or _port_.

Ports either accept input or produce output of a specific data type. You can infer the data type from the field the port is attached to or from the port's color. For example, the **System Message** field accepts [message data](/data-types#message), as illustrated by the blue port icon: .

When building flows, connect output ports to input ports of the same type (color) to transfer that type of data between two components. For information about the programmatic representation of each data type, see [Langflow data types](/data-types).

tip

  * Hover over a port to see connection details for that port.

  * Click a port to filter the **Components** menu by compatible components.

  * If two components have incompatible data types, you can use a processing component like the [**Type Convert** component](/components-processing#type-convert) to convert the data between components.

### Dynamic ports​

Some components have ports that are dynamically added or removed. For example, the **Prompt Template** component accepts inputs within curly braces, and new ports are opened when a value within curly braces is detected in the **Template** field.

### Output type selection​

All components produce output that is either sent to another component in the flow or returned as the final flow result.

Some components can produce multiple types of output:

  * If the component emits all types at once, the component has multiple output ports in the visual editor. In component code, this is represented by 

  * If the component emits only one type, you must select the output type by clicking the output label near the output port, and then selecting the desired output type. In component code, this is represented by or omitting the parameter.

For example, the **Language Model** component can output _either_ a **Model Response** or **Language Model**. The **Model Response** output produces [](/data-types#message) data that can be passed to another component's port. The **Language Model** output must be connected to a component with a **Language Model** input, such as the [**Structured Output** component](/components-processing#structured-output), that uses the attached LLM to power the receiving component's reasoning.

### Port colors​

Component port colors indicate the data type ingested or emitted by the port. For example, a **Message** port either accepts or emits data.

The following table lists the component data types and their corresponding port colors:

Data type| Port color| Port icon example  
---|---|---  
Data| Red|   
DataFrame| Pink|   
Embeddings| Emerald|   
LanguageModel| Fuchsia|   
Memory| Orange|   
Message| Indigo|   
Tool| Cyan|   
Unknown or multiple types| Gray|   
  
## Component code​

You can edit components in the [workspace](/concepts-overview#workspace) and in code. When editing a flow, select a component, and then click **Code** to see and edit the component's underlying Python code.

All components have underlying code that determines how you configure them and what actions they can perform. In the context of creating and running flows, component code does the following:

  * Determines what configuration options to show in the visual editor.
  * Validates inputs based on the component's defined input types.
  * Processes data using the configured parameters, methods, and functions.
  * Passes results to the next component in the flow.

All components inherit from a base class that defines the component's interface and behavior. For example, the [**Recursive Character Text Splitter** component](https://github.com/langflow-ai/langflow/blob/main/src/backend/base/langflow/components/langchain_utilities/recursive_character.py) is a child of the [](https://github.com/langflow-ai/langflow/blob/main/src/backend/base/langflow/base/textsplitters/model.py) class.

Each component's code includes definitions for inputs and outputs, which are represented in the workspace as component ports. For example, the has four inputs. Each input definition specifies the input type, such as , as well as the encoded name, display name, description, and other parameters for that specific input. These values determine the component settings, such as display names and tooltips in the visual editor.

Additionally, components have methods or functions that handle their functionality. For example, the has two methods:

The method retrieves the text to be split from the component's input, which makes the data available to the class. The method creates a object by calling its parent class's method. Then, the text is split with the created splitter and passed to the next component.

## Component versions​

Component versions and states are stored in an internal Langflow database. When you add a component to a flow, you create a detached copy of the component based on the information in the Langflow database. These copies are detached from the primary Langflow database, and they don't synchronize with any updates that can occur when you upgrade your Langflow version.

In other words, an individual instance of a component retains the version number and state from the moment you add it to a specific flow. For example, if a component is at version 1.0 when you add it to a flow, it remains at version 1.0 _in that flow_ unless you update it.

### Update component versions​

When editing a flow in the workspace, Langflow notifies you if a component's workspace version is behind the database version so you can update the component's workspace version:

  * **Update ready** : This notification means the component update contains no breaking changes.

  * **Update available** : This notification means the component update might contain breaking changes.

Breaking changes modify component inputs and outputs, causing the components to be disconnected and break the flow. After updating the component, you might need to edit the component settings or reconnect component ports.

There are two ways to update components:

  * Click **Update** to update a single component. This is recommended for updates without breaking changes.

  * Click **Review** to view all available updates and create a snapshot before updating. This is recommended for updates with breaking changes.

To save a snapshot of your flow before updating the components, enable **Create backup flow before updating**. Backup flows are stored in the same project folder as the original flow with the suffix .

To update specific components, select the components you want to update, and then click **Update Components**.

Components are updated to the latest available version, based on the version of Langflow you are running.

## Group components​

Multiple components can be grouped into a single component for reuse. This is useful for organizing large flows by combining related components together, such as a RAG **Agent** component and it's associated tools or vector store components.

  1. Hold `Shift`, and then click and drag to highlight all components you want to merge. Components must be completely within the selection area to be merged.

Alternatively, to select components for merging one by one, hold `Ctrl` on Windows or `Cmd` on Mac, and then click each component to add them to the group.

  2. Release the mouse and keyboard, and then click **Group** to merge the components into a single, group component.

Grouped components are configured and managed as a single component, including the component name, code, and settings.

To ungroup the components, click the component in the workspace to expose the component's header menu, click **Show More** , and then select **Ungroup**.

If you want to reuse this grouping in other flows, click the component in the workspace to expose the component's header menu, click **Show More** , and then select **Save** to save the component to the **Components** menu.

  * Add a component to a flow
    * Configure a component
    * Component header menus
    * Rename a component
    * Run a component
    * Inspect component output and logs
    * Freeze a component
  * Component ports
    * Dynamic ports
    * Output type selection
    * Port colors
  * Component code
  * Component versions
    * Update component versions
  * Group components