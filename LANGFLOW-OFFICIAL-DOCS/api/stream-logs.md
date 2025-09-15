# Stream Logs | Langflow Documentation

HTTP/2 Server-Sent-Event (SSE) endpoint for streaming logs.

It establishes a long-lived connection to the server and receives log messages in real-time. The client should use the header "Accept: text/event-stream".

Responses  
---  
Successful Response| Schema  — **OPTIONAL**  
---  
undefined