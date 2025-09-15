# Create Flows | Langflow Documentation

Create multiple new flows.

Request Body  — **REQUIRED**  
---  
object[] — **REQUIRED**|  Name — **REQUIRED**  
---  
Description  
Icon  
Icon Bg Color  
Gradient  
Data  
Is Component  
Updated At  
WebhookCan be used on the webhook endpoint  
Endpoint Name  
Tags  
Locked  
Mcp EnabledCan be exposed in the MCP server  
Action NameThe name of the action associated with the flow  
Action DescriptionThe description of the action associated with the flow  
AccessTypeEnum**Possible values:** [, ]  
User Id  
Folder Id  
Fs Path  
Responses  
---  
Successful Response| Schema  — **OPTIONAL**  
---  
object[]|  Name  
---  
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