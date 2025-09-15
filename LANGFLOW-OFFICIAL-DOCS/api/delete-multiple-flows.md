# Delete Multiple Flows | Langflow Documentation

Delete multiple flows by their IDs.

Args: flow_ids (List[str]): The list of flow IDs to delete. user (User, optional): The user making the request. Defaults to the current active user. db (Session, optional): The database session.

Returns: dict: A dictionary containing the number of flows deleted.

Request Body  — **REQUIRED**  
---  
uuid[]  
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