# Retrieve Vertices Order | Langflow Documentation

deprecated

This endpoint has been deprecated and may be removed in future versions of the API.

Retrieve the vertices order for a given flow.

Args: flow_id (str): The ID of the flow. background_tasks (BackgroundTasks): The background tasks. data (Optional[FlowDataRequest], optional): The flow data. Defaults to None. stop_component_id (str, optional): The ID of the stop component. Defaults to None. start_component_id (str, optional): The ID of the start component. Defaults to None. session (AsyncSession, optional): The session dependency.

Returns: VerticesOrderResponse: The response containing the ordered vertex IDs and the run ID.

Raises: HTTPException: If there is an error checking the build status.

Path Parameters  
---  
uuid — **REQUIRED**  
Query Parameters  
---  
Data  
Stop Component Id  
Start Component Id  
Responses  
---  
Successful Response| Schema  — **OPTIONAL**  
---  
string[]  
uuid  
string[]  
  
Validation Error| Schema  — **OPTIONAL**  
---  
object[] — **OPTIONAL**|  undefined[]  
---  
Message  
Error Type