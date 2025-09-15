# Create Variable | Langflow Documentation

Create a new variable.

Request Body  — **REQUIRED**  
---  
Name — **REQUIRED** Name of the variable  
Value — **REQUIRED** Encrypted value of the variable  
Default Fields — **REQUIRED**  
TypeType of the variable  
Created AtCreation time of the variable  
Updated AtCreation time of the variable  
Responses  
---  
Successful Response| Schema  — **OPTIONAL**  
---  
uuid  
Name — **OPTIONAL** Name of the variable  
Type — **OPTIONAL** Type of the variable  
Value — **OPTIONAL** Encrypted value of the variable  
Default Fields — **OPTIONAL** Default fields for the variable  
  
Validation Error| Schema  — **OPTIONAL**  
---  
object[] — **OPTIONAL**|  undefined[]  
---  
Message  
Error Type