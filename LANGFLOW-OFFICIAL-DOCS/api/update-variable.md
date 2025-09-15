# Update Variable | Langflow Documentation

Update a variable.

Path Parameters  
---  
uuid — **REQUIRED**  
Request Body  — **REQUIRED**  
---  
uuid — **REQUIRED**  
NameName of the variable  
ValueEncrypted value of the variable  
Default FieldsDefault fields for the variable  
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