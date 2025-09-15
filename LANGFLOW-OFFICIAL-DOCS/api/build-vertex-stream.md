# Build Vertex Stream | Langflow Documentation

deprecated

This endpoint has been deprecated and may be removed in future versions of the API.

Build a vertex instead of the entire graph.

This function is responsible for building a single vertex instead of the entire graph. It takes the and as required parameters, and an optional . It also depends on the and services.

If is not provided, it retrieves the graph from the cache using the . If is provided, it loads the session data using the .

Once the graph is obtained, it retrieves the specified vertex using the . If the vertex does not support streaming, an error is raised. If the vertex has a built result, it sends the result as a chunk. If the vertex is not frozen or not built, it streams the vertex data. If the vertex has a result, it sends the result as a chunk. If none of the above conditions are met, an error is raised.

If any exception occurs during the process, an error message is sent. Finally, the stream is closed.

Returns: A object with the streamed vertex data in text/event-stream format.

Raises: HTTPException: If an error occurs while building the vertex.

Path Parameters  
---  
uuid — **REQUIRED**  
Vertex Id — **REQUIRED**  
Responses  
---  
Successful Response  
Validation Error| Schema  — **OPTIONAL**  
---  
object[] — **OPTIONAL**|  undefined[]  
---  
Message  
Error Type