# Logs endpoints | Langflow Documentation

Retrieve logs for your Langflow flow.

## Enable log retrieval​

The endpoint requires log retrieval to be enabled in your Langflow instance.

  1. To enable log retrieval, include these values in your file:

Log retrieval requires that is greater than 0. The default value is .

  2. Start Langflow with the updated :

## Stream logs​

Stream logs in real-time using Server Sent Events (SSE).

Result

## Retrieve logs with optional parameters​

Retrieve logs with optional query parameters:

  * : The number of logs before the timestamp or the last log.
  * : The number of logs after the timestamp.
  * : The timestamp to start getting logs from.

The default values for all three parameters is . With default values, the endpoint returns the last 10 lines of logs.

Result

  * Enable log retrieval
  * Stream logs
  * Retrieve logs with optional parameters