# Logic | Langflow Documentation

Langflow's **Logic** components provide functionalities for routing, conditional processing, and flow management.

## If-Else (conditional router)​

The **If-Else** component is a conditional router that routes messages by comparing two strings. It evaluates a condition by comparing two text inputs using the specified operator, and then routes the message to or depending on the evaluation.

The operator looks for single strings in the input () based on an operator and match text (), but it can also search for multiple words by matching a regex. Available operators include:

  * **equals** : Exact match comparison
  * **not equals** : Inverse of exact match
  * **contains** : Checks if the is found within 
  * **starts with** : Checks if begins with 
  * **ends with** : Checks if ends with 
  * **regex** : Matches on a case-sensitive pattern

By default, all operators are case insensitive except **regex**. **regex** is always case sensitive, and you can enable case sensitivity for all other operators in the If-Else parameters.

### Use the If-Else component in a flow​

The following example uses the **If-Else** component to check incoming chat messages with regex matching, and then output a different response depending on whether the match evaluated to true or false.

  1. Add an **If-Else** component to your flow, and then configure it as follows:

     * **Text Input** : Connect the **Text Input** port to a **Chat Input** component or another input.

If your input isn't in format, you can use another component to transform it, such as the [**Type Convert** component](/components-processing#type-convert) or [**Parser** component](/components-processing#parser). If your input isn't appropriate for format, consider using another component for conditional routing, such as the [**Data Operations** component](/components-processing#data-operations).

     * **Match Text** : Enter so the component looks for these values in incoming input. The regex match is case sensitive, so if you need to look for all permutations of , enter .

     * **Operator** : Select **regex**.

     * **Case True** : In the [component's header menu](/concepts-components#component-menus), click **Controls** , enable the **Case True** parameter, click **Close** , and then enter in the field.

The **Case True** message is sent from the **True** output port when the match condition evaluates to true.

No message is set for **Case False** so the component doesn't emit a message when the condition evaluates to false.

  2. Depending on what you want to happen when the outcome is **True** , add components to your flow to execute that logic:

     1. Add a **Language Model** , **Prompt Template** , and **Chat Output** component to your flow.

     2. In the **Language Model** component, enter your OpenAI API key or select a different provider and model.

     3. Connect the **If-Else** component's **True** output port to the **Language Model** component's **Input** port.

     4. In the **Prompt Template** component, enter instructions for the model when the evaluation is true, such as .

     5. Connect the **Prompt Template** component to the **Language Model** component's **System Message** port.

     6. Connect the **Language Model** component's output to the **Chat Output** component.

  3. Repeat the same process with another set of **Language Model** , **Prompt Template** , and **Chat Output** components for the **False** outcome.

Connect the **If-Else** component's **False** output port to the second **Language Model** component's **Input** port. In the second **Prompt Template** , enter instructions for the model when the evaluation is false, such as .

  4. To test the flow, open the **Playground** , and then send the flow some messages with and without your regex strings. The chat output should reflect the instructions in your prompts based on the regex evaluation.

### If-Else parameters​

Some parameters are hidden by default in the visual editor. You can modify all parameters through the **Controls** in the [component's header menu](/concepts-components#component-menus).

Name| Type| Description  
---|---|---  
input_text| String| Input parameter. The primary text input for the operation.  
match_text| String| Input parameter. The text to compare against.  
operator| Dropdown| Input parameter. The operator used to compare texts. Options include , , , , , and . The default is .  
case_sensitive| Boolean| Input parameter. When true, the comparison is case sensitive. The default is false. This setting doesn't apply to regex comparisons.  
max_iterations| Integer| Input parameter. The maximum number of iterations allowed for the conditional router. The default is 10.  
default_route| Dropdown| Input parameter. The route to take when max iterations are reached. Options include or . The default is .  
true_result| Message| Output parameter. The output produced when the condition is true.  
false_result| Message| Output parameter. The output produced when the condition is false.  
  
## Loop​

The **Loop** component iterates over a list of input by passing individual items to other components attached at the **Item** output port until there are no items left to process. Then, the **Loop** component passes the aggregated result of all looping to the component connected to the **Done** port.

### The looping process​

The **Loop** component is like a miniature flow within your flow. Here's a breakdown of the looping process:

  1. Accepts a list of [](/data-types#data) or [](/data-types#dataframe) objects, such as a CSV file, through the **Loop** component's **Inputs** port.

  2. Splits the input into individual items. For example, a CSV file is broken down by rows.

Specifically, the **Loop** component repeatedly extracts items by key in the or objects until there are no more items to extract. Each output is a objects.

  3. Iterates over each by passing them to the **Item** output port.

This port connects to one or more components that perform actions on each item. The final component in the **Item** loop connects back to the **Loop** component's **Looping** port to process the next item.

Only one component connects to the **Item** port, but you can pass the data through as many components as you need, as long as the last component in the chain connects back to the **Looping** port.

The **If-Else** component isn't compatible with the **Loop** component. For more information, see Conditional looping.

  4. After processing all items, the results are aggregated into a single object that is passed from the **Loop** component's **Done** port to the next component in the flow.

The following simplified Python code summarizes how the **Loop** component works. This _isn't_ the actual component code; it is only meant to help you understand the general process.

### Loop example​

In the follow example, the **Loop** component iterates over a CSV file until there are no rows left to process. In this case, the **Item** port passes each row to a **Type Convert** component to convert the row into a object, passes the to a **Structured Output** component to be processed into structured data that is then passed back to the **Loop** component's **Looping** port. After processing all rows, the **Loop** component loads the aggregated list of structured data into a Chroma DB database through the **Chroma DB** component connected to the **Done** port.

tip

For more examples of the **Loop** component, try the **Research Translation Loop** template in Langflow, or see the video tutorial [Mastering the Loop Component & Agentic RAG in Langflow](https://www.youtube.com/watch?v=9Wx7WODSKTo).

### Conditional looping​

The **If-Else** component isn't compatible with the **Loop** component. If you need conditional loop events, redesign your flow to process conditions before the loop. For example, if you are looping over a , you could use multiple [**DataFrame Operations** components](/components-processing#dataframe-operations) to conditionally filter data, and then run separate loops on each set of filtered data.

## Notify and Listen​

The **Notify** and **Listen** components are used together.

The **Notify** component builds a notification from the current flow's context, including specific data content and a status identifier.

The resulting notification is sent to the **Listen** component. The notification data can then be passed to other components in the flow, such as the **If-Else** component.

## Run flow​

The **Run Flow** component runs another Langflow flow as a subprocess of the current flow.

You can use this component to chain flows together, run flows conditionally, and attach flows to [**Agent** components](/components-agents) as [tools for agents](/agents-tools) to run as needed.

When used with an agent, the and metadata that the agent uses to register the tool are created automatically.

When you select a flow for the **Run Flow** component, it uses the target flow's graph structure to dynamically generate input and output fields on the **Run Flow** component.

### Run Flow parameters​

Some parameters are hidden by default in the visual editor. You can modify all parameters through the **Controls** in the [component's header menu](/concepts-components#component-menus).

Name| Type| Description  
---|---|---  
flow_name_selected| Dropdown| Input parameter. The name of the flow to run.  
session_id| String| Input parameter. The session ID for the flow run, if you want to pass a custom session ID for the subflow.  
flow_tweak_data| Dict| Input parameter. Dictionary of tweaks to customize the flow's behavior. Available tweaks depend on the selected flow.  
dynamic inputs| Various| Input parameter. Additional inputs are generated based on the selected flow.  
run_outputs| A of types (, , or )| Output parameter. All outputs are generated from running the flow.  
  
## Legacy Logic components​

The following **Logic** components are legacy components. You can still use them in your flows, but they are no longer supported and can be removed in a future release.

Replace these components with suggested alternatives as soon as possible. Components marked deprecated in addition to legacy should be replaced immediately.

Condition/Data Conditional Router

As an alternative to this legacy component, see the **If-Else** component.

The **Condition** component routes objects based on a condition applied to a specified key, including Boolean validation. It supports and for routing the results based on the condition evaluation.

This component is useful in workflows that require conditional routing of complex data structures, enabling dynamic decision-making based on data content.

It can process either a single object or a list of objects. The following actions occur when processing a list of objects:

  * Each object in the list is evaluated individually.
  * Objects meeting the condition go to .
  * Objects not meeting the condition go to .
  * If all objects go to one output, the other output is empty.

The **Condition** component accepts the following parameters:

Name| Type| Description  
---|---|---  
data_input| Data| Input parameter. The Data object or list of Data objects to process. This input can handle both single items and lists.  
key_name| String| Input parameter. The name of the key in the Data object to check.  
operator| Dropdown| Input parameter. The operator to apply. Options: , , , , , . Default: .  
compare_value| String| Input parameter. The value to compare against. Not shown/used when operator is .  
  
The options have the following behaviors:

  * : Exact match comparison between the key's value and compare_value.
  * : Inverse of exact match.
  * : Checks if compare_value is found within the key's value.
  * : Checks if the key's value begins with compare_value.
  * : Checks if the key's value ends with compare_value.
  * : Treats the key's value as a Boolean. The following values are considered true:
    * Boolean .
    * Strings: , , , , (case-insensitive)
    * Any other value is converted using Python's function

Pass

As an alternative to this legacy component, use the **If-Else** component to pass a message without modification.

The **Pass** component forwards the input message without modification.

It accepts the following parameters:

Name| Display Name| Info  
---|---|---  
input_message| Input Message| Input parameter. The message to forward.  
ignored_message| Ignored Message| Input parameter. A second message that is ignored. Used as a workaround for continuity.  
output_message| Output Message| Output parameter. The forwarded message from the input.  
  
Flow As Tool (deprecated)

This component constructed a tool from a function that ran a loaded flow.

It was deprecated in Langflow version 1.1.2 and replaced by the **Run Flow** component.

Sub Flow (deprecated)

This component integrated entire flows as components within a larger workflow. It dynamically generated inputs based on the selected flow and executed the flow with provided parameters.

It was deprecated in Langflow version 1.1.2 and replaced by the **Run Flow** component.

  * If-Else (conditional router)
    * Use the If-Else component in a flow
    * If-Else parameters
  * Loop
    * The looping process
    * Loop example
    * Conditional looping
  * Notify and Listen
  * Run flow
    * Run Flow parameters
  * Legacy Logic components