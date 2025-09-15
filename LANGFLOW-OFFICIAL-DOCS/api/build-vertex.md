# Build Vertex | Langflow Documentation

deprecated

This endpoint has been deprecated and may be removed in future versions of the API.

Build a vertex instead of the entire graph.

Args: flow_id (str): The ID of the flow. vertex_id (str): The ID of the vertex to build. background_tasks (BackgroundTasks): The background tasks dependency. inputs (Optional[InputValueRequest], optional): The input values for the vertex. Defaults to None. files (List[str], optional): The files to use. Defaults to None. current_user (Any, optional): The current user dependency. Defaults to Depends(get_current_active_user).

Returns: VertexBuildResponse: The response containing the built vertex information.

Raises: HTTPException: If there is an error building the vertex.

Path Parameters  
---  
uuid — **REQUIRED**  
Vertex Id — **REQUIRED**  
Request Body   
---  
Files  
Responses  
---  
Successful Response| Schema  — **OPTIONAL**  
---  
Id — **OPTIONAL**  
Inactivated Vertices — **OPTIONAL**  
Next Vertices Ids — **OPTIONAL**  
Top Level Vertices — **OPTIONAL**  
Valid  
Params — **OPTIONAL**  
object  
Timestamp — **OPTIONAL**  
  
Validation Error| Schema  — **OPTIONAL**  
---  
object[] — **OPTIONAL**|  undefined[]  
---  
Message  
Error Type