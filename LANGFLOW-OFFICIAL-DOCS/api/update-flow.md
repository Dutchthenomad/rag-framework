# Update Flow | Langflow Documentation

Update a flow.

Path Parameters  
---  
uuid — **REQUIRED**  
Request Body  — **REQUIRED**  
---  
Name  
Description  
Data  
Folder Id  
Endpoint Name  
Mcp Enabled  
Locked  
Action Name  
Action Description  
Fs Path  
Responses  
---  
Successful Response| Schema  — **OPTIONAL**  
---  
Name  
Description — **OPTIONAL**  
Icon — **OPTIONAL**  
Icon Bg Color — **OPTIONAL**  
Gradient — **OPTIONAL**  
Data — **OPTIONAL**  
Is Component — **OPTIONAL**  
Updated At — **OPTIONAL**  
Webhook — **OPTIONAL** Can be used on the webhook endpoint  
Endpoint Name — **OPTIONAL**  
Tags — **OPTIONAL** The tags of the flow  
Locked — **OPTIONAL**  
Mcp Enabled — **OPTIONAL** Can be exposed in the MCP server  
Action Name — **OPTIONAL** The name of the action associated with the flow  
Action Description — **OPTIONAL** The description of the action associated with the flow  
AccessTypeEnum — **OPTIONAL****Possible values:** [, ]  
uuid  
User Id  
Folder Id  
  
Validation Error| Schema  — **OPTIONAL**  
---  
object[] — **OPTIONAL**|  undefined[]  
---  
Message  
Error Type