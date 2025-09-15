# Build Public Tmp | Langflow Documentation

Build a public flow without requiring authentication.

This endpoint is specifically for public flows that don't require authentication. It uses a client_id cookie to create a deterministic flow ID for tracking purposes.

The endpoint:

  1. Verifies the requested flow is marked as public in the database
  2. Creates a deterministic UUID based on client_id and flow_id
  3. Uses the flow owner's permissions to build the flow

Requirements:

  * The flow must be marked as PUBLIC in the database
  * The request must include a client_id cookie

Args: flow_id: UUID of the public flow to build background_tasks: Background tasks manager inputs: Optional input values for the flow data: Optional flow data files: Optional files to include stop_component_id: Optional ID of component to stop at start_component_id: Optional ID of component to start from log_builds: Whether to log the build process flow_name: Optional name for the flow request: FastAPI request object (needed for cookie access) queue_service: Queue service for job management event_delivery: Optional event delivery type - default is streaming

Returns: Dict with job_id that can be used to poll for build status

Path Parameters  
---  
uuid — **REQUIRED**  
Query Parameters  
---  
Stop Component Id  
Start Component Id  
Log Builds  
Flow Name  
EventDeliveryType**Possible values:** [, , ]  
Request Body   
---  
Files  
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