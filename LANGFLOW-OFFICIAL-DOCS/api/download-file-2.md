# Download File | Langflow Documentation

Download a file by its ID or return its content as a string/bytes.

Args: file_id: UUID of the file. current_user: Authenticated user. session: Database session. storage_service: File storage service. return_content: If True, return raw content (str) instead of StreamingResponse.

Returns: StreamingResponse for client downloads or str for internal use.

Path Parameters  
---  
uuid — **REQUIRED**  
Query Parameters  
---  
Return Content  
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