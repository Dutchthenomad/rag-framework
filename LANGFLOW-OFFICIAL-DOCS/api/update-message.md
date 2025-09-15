# Update Message | Langflow Documentation

Update Message

Path Parameters  
---  
uuid — **REQUIRED**  
Request Body  — **REQUIRED**  
---  
Text  
Sender  
Sender Name  
Session Id  
Files  
Edit  
Error  
Responses  
---  
Successful Response| Schema  — **OPTIONAL**  
---  
date-time — **OPTIONAL**  
Sender  
Sender Name  
Session Id  
Text  
string[] — **OPTIONAL**  
Error — **OPTIONAL**  
Edit — **OPTIONAL**  
object — **OPTIONAL**|  Text Color — **OPTIONAL**  
---  
Background Color — **OPTIONAL**  
Edited — **OPTIONAL**  
object — **OPTIONAL**|  Id — **OPTIONAL** The id of the source component.  
---  
Display Name — **OPTIONAL** The display name of the source component.  
Source — **OPTIONAL** The source of the message. Normally used to display the model name (e.g. 'gpt-4o')  
Icon — **OPTIONAL**  
Allow Markdown — **OPTIONAL**  
Positive Feedback — **OPTIONAL**  
State — **OPTIONAL****Possible values:** [, ]  
undefined[] — **OPTIONAL**  
Category — **OPTIONAL**  
object[] — **OPTIONAL**|  Title  
---  
object[]  
Allow Markdown — **OPTIONAL**  
Media Url — **OPTIONAL**  
uuid  
Flow Id  
  
Validation Error| Schema  — **OPTIONAL**  
---  
object[] — **OPTIONAL**|  undefined[]  
---  
Message  
Error Type