# Experimental Run Flow | Langflow Documentation

Executes a specified flow by ID with optional input values, output selection, tweaks, and streaming capability.

This endpoint supports running flows with caching to enhance performance and efficiency.

### Parameters:​

  * (str): The unique identifier of the flow to be executed.
  * (List[InputValueRequest], optional): A list of inputs specifying the input values and components for the flow. Each input can target specific components and provide custom values.
  * (List[str], optional): A list of output names to retrieve from the executed flow. If not provided, all outputs are returned.
  * (Optional[Tweaks], optional): A dictionary of tweaks to customize the flow execution. The tweaks can be used to modify the flow's parameters and components. Tweaks can be overridden by the input values.
  * (bool, optional): Specifies whether the results should be streamed. Defaults to False.
  * (Union[None, str], optional): An optional session ID to utilize existing session data for the flow execution.
  * (User): The user associated with the current API key. Automatically resolved from the API key.

### Returns:​

A object containing the selected outputs (or all if not specified) of the executed flow and the session ID. The structure of the response accommodates multiple inputs, providing a nested list of outputs for each input.

### Raises:​

HTTPException: Indicates issues with finding the specified flow, invalid input formats, or internal errors during flow execution.

### Example usage:​

This endpoint facilitates complex flow executions with customized inputs, outputs, and configurations, catering to diverse application requirements.

Path Parameters  
---  
uuid — **REQUIRED**  
Request Body   
---  
Inputs  
Outputs  
Stream  
Session Id  
Responses  
---  
Successful Response| Schema  — **OPTIONAL**  
---  
Outputs — **OPTIONAL**  
Session Id — **OPTIONAL**  
  
Validation Error| Schema  — **OPTIONAL**  
---  
object[] — **OPTIONAL**|  undefined[]  
---  
Message  
Error Type