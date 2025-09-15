# Custom Component Update | Langflow Documentation

Update a custom component with the provided code request.

This endpoint generates the CustomComponentFrontendNode normally but then runs the method on the latest version of the template. This ensures that every time it runs, it has the latest version of the template.

Args: code_request (CustomComponentRequest): The code request containing the updated code for the custom component. user (User, optional): The user making the request. Defaults to the current active user.

Returns: dict: The updated custom component node.

Raises: HTTPException: If there's an error building or updating the component SerializationError: If there's an error serializing the component to JSON

Request Body  — **REQUIRED**  
---  
Code — **REQUIRED**  
Frontend Node  
Field — **REQUIRED**  
Field Value  
object — **REQUIRED**  
Tool Mode  
Responses  
---  
Successful Response| Schema  — **OPTIONAL**  
---  
undefined  
  
Validation Error| Schema  — **OPTIONAL**  
---  
object[] — **OPTIONAL**|  undefined[]  
---  
Message  
Error Type