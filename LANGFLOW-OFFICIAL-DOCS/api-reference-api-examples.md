# Get started with the Langflow API | Langflow Documentation

You can use the Langflow API for programmatic interactions with Langflow, such as the following:

  * Create and edit flows, including file management for flows.
  * Develop applications that use your flows.
  * Develop custom components.
  * Build Langflow as a dependency of a larger application, codebase, or service.
  * Contribute to the overall Langflow codebase.

To view and test all available endpoints, you can access the Langflow API's OpenAPI specification at your Langflow deployment's endpoint, such as .

Try it

For an example of the Langflow API in a script, see the [Langflow quickstart](/get-started-quickstart).

The quickstart demonstrates how to get automatically generated code snippets for your flows, use a script to run a flow, and extract data from the Langfow API response.

## Form Langflow API requests​

While individual options vary by endpoint, all Langflow API requests share some commonalities, like a URL, method, parameters, and authentication.

As an example of a Langflow API request, the following curl command calls the endpoint, and it passes a runtime override () to the flow's **Chat Output** component:

### Base URL​

By default, local deployments serve the Langflow API at .

Remotely hosted Langflow deployments are available at the domain set by the hosting service, such as or .

You can configure the Langflow port number in the [environment variable](/environment-variables).

  *   *   * 

### Authentication​

In Langflow versions 1.5 and later, most API endpoints require authentication with a Langflow API key in either an header or query parameter. For more information, see [API keys and authentication](/api-keys-and-authentication).

As with any API, follow industry best practices for storing and referencing sensitive credentials. For example, you can set environment variables for your API keys, and then reference those environment variables in your API requests.

### Methods, paths, and parameters​

Langflow API requests use various methods, paths, path parameters, query parameters, and body parameters. The specific requirements and options depend on the endpoint that you want to call.

For example, to create a flow, you pass a JSON-formatted flow definition to . Then, to run your flow, you call with optional run parameters in the request body.

### API versions​

The Langflow API serves and endpoints.

Some endpoints only exist under a single version and some exist under both the and versions.

If a request fails or has an unexpected result, make sure your endpoint path has the correct version.

## Set environment variables​

You can store commonly used values in environment variables to facilitate reuse, simplify token rotation, and securely reference sensitive values.

You can use any method you prefer to set environment variables, such as , , , or . Then, reference those environment variables in your API requests. For example:

Commonly used values in Langflow API requests include your Langflow server URL, Langflow API keys, flow IDs, and [project IDs](/api-projects#read-projects).

You can retrieve flow IDs from the [**API access** pane](/concepts-publish#api-access), in a flow's URL, and with [](/api-flows#read-flows).

## Try some Langflow API requests​

Once you have your Langflow server URL, try calling these endpoints that return Langflow metadata.

### Get version​

Returns the current Langflow API version:

Result

### Get configuration​

Returns configuration details for your Langflow deployment:

Result

### Get all components​

Returns a dictionary of all Langflow components:

## Available endpoints​

Because you can run Langflow as either an IDE (frontend and backend) or a runtime (headless, backend-only), it serves endpoints that support frontend and backend operations. Many endpoints are for orchestration between the frontend and backend, reading and writing to the Langflow database, or enabling frontend functionality, like the **Playground**. Unless you are contributing to the Langflow codebase, you won't directly call most of the Langflow endpoints.

For application development, the most commonly used endpoints are the and [flow trigger endpoints](/api-flows-run). For some use cases, you might use some other endpoints, such as the endpoints to use files in flows.

To help you explore the available endpoints, the following lists are sorted by primary use case, although some endpoints might support multiple use cases.

  * Application development
  * Custom components
  * MCP servers and clients
  * Codebase development
  * Deprecated

The following endpoints are useful for developing applications with Langflow and administering Langflow deployments with one or more users. You will most often use the flow trigger endpoints. Other endpoints are helpful for specific use cases, such as administration and flow management in runtime deployments that don't have a visual editor.

  * [Flow trigger endpoints](/api-flows-run):

    * POST : Run a flow.
    * POST : Advanced run with explicit , , , and optional .
    * POST : Trigger a flow via webhook payload.
  * Deployment details:

    * GET : Return Langflow version. See [Get version](/api-reference-api-examples#get-version).
    * GET : Return deployment configuration. See [Get configuration](/api-reference-api-examples#get-configuration).
  * [Projects endpoints](/api-projects):

    * POST : Create a project.
    * GET : List projects.
    * GET : Read a project (with paginated flows support).
    * PATCH : Update project info and membership.
    * DELETE : Delete a project.
    * GET : Export all flows in a project as ZIP.
    * POST : Import a project ZIP (creates project and flows).
    * GET : Return a list of templates.
  * [Files endpoints](/api-files):

    * Files (v1)
      * POST : Upload a file to a specific flow.
      * GET : Download a file from a flow.
      * GET : Stream an image from a flow.
      * GET : Get a profile picture asset.
      * GET : List available profile picture assets.
      * GET : List files for a flow.
      * DELETE : Delete a file from a flow.
    * Files (v2)
      * POST (alias ): Upload a file owned by the current user.
      * GET (alias ): List files owned by the current user.
      * DELETE : Delete multiple files by IDs.
      * POST : Download multiple files as a ZIP by IDs.
      * GET : Download a file by ID (or return raw content internally).
      * PUT : Edit a file name by ID.
      * DELETE : Delete a file by ID.
      * DELETE (alias ): Delete all files for the current user.
  * [API keys and authentication](/api-keys-and-authentication):

    * GET : List API keys for the current user.
    * POST : Create a new API key.
    * DELETE : Delete an API key.
    * POST : Save an encrypted Store API key (cookie set).
  * [Flow management endpoints](/api-flows):

    * POST : Create a flow.
    * GET : List flows (supports pagination and filters).
    * GET : Read a flow by ID.
    * GET : Read a public flow by ID.
    * PATCH : Update a flow.
    * DELETE : Delete a flow.
    * POST : Create multiple flows.
    * POST : Import flows from a JSON file.
    * DELETE : Delete multiple flows by IDs.
    * POST : Export flows to a ZIP file.
    * GET : List basic example flows.
  * [Users endpoints](/api-users):

    * POST : Add a user (superuser required when auth enabled).
    * GET : Return the current authenticated user.
    * GET : List all users (superuser required).
    * PATCH : Update a user (with role checks).
    * PATCH : Reset own password.
    * DELETE : Delete a user (cannot delete yourself).

You might use these endpoints when developing custom Langflow components for your own use or to share with the Langflow community:

  * Develop custom components:

    * GET : Return all available Langflow component types. See [Get all components](/api-reference-api-examples#get-all-components).
    * POST : Build a custom component from code and return its node.
    * POST : Update an existing custom component's build config and outputs.
    * POST : Validate a Python code snippet for a custom component.
  * Langflow Store:

    * GET : Return whether the Store feature is enabled.
    * GET : Check if a Store API key exists and is valid.
    * POST : Share a component to the Store.
    * PATCH : Update a shared component.
    * GET : List available Store components (filters supported).
    * GET : Download a component from the Store.
    * GET : List Store tags.
    * GET : List components liked by the current user.
    * POST : Like a component.

The following endpoints are for managing Langflow MCP servers, both Langflow-hosted MCP servers and external MCP server connections:

  * **MCP (global)** :

    * HEAD : Health check for MCP SSE.
    * GET : Open SSE stream for MCP server events.
    * POST : Post messages to the MCP server.
  * **MCP (project-specific)** :

    * GET : List MCP-enabled tools and project auth settings.
    * HEAD : Health check for project SSE.
    * GET : Open project-scoped MCP SSE.
    * POST : Post messages to project MCP server.
    * POST (trailing slash): Same as above.
    * PATCH : Update MCP settings for flows and project auth settings.
    * POST : Install MCP client config for Cursor/Windsurf/Claude (local only).
    * GET : Check which clients have MCP config installed.

The following endpoints are most often used when contributing to the Langflow codebase, and you need to understand or call endpoints that support frontend-to-backend orchestration or other internal functionality.

  * Base (metadata):

    * GET : Return all available Langflow component types. See [Get all components](/api-reference-api-examples#get-all-components).
    * GET : Return Langflow version. See [Get version](/api-reference-api-examples#get-version).
    * GET : Return deployment configuration. See [Get configuration](/api-reference-api-examples#get-configuration).
    * GET : Return a list of templates.
  * [Build endpoints](/api-build) (internal editor support):

    * POST : Start a flow build and return a job ID.
    * GET : Stream or fetch build events.
    * POST : Cancel a build job.
    * POST : Build a public flow without auth.
    * POST : Validate a prompt payload.
  * [API keys and authentication](/api-keys-and-authentication):

    * POST : Login and set tokens as cookies.
    * GET : Auto-login (if enabled) and set tokens.
    * POST : Refresh tokens using refresh cookie.
    * POST : Logout and clear cookies.
  * [Monitor endpoints](/api-monitor):

    * GET : Get vertex builds for a flow.
    * DELETE : Delete vertex builds for a flow.
    * GET : List message session IDs (auth required).
    * GET : List messages with optional filters.
    * DELETE : Delete messages by IDs (auth required).
    * PUT : Update a message.
    * PATCH : Change a session ID for all messages in that session.
    * DELETE : Delete messages by session.
    * GET : List transactions for a flow (paginated).
  * Variables:

    * POST : Create a variable, such as an API key, for the user.
    * GET : List variables for the user.
    * PATCH : Update a variable.
    * DELETE : Delete a variable.
  * [Use voice mode](/concepts-voice-mode):

    * WS : Bi-directional voice session exposing the flow as a tool.
    * WS : Same as above with explicit session ID.
    * WS : Voice-to-text session that runs a flow and returns TTS.
    * WS : Same as above with explicit session ID.
    * GET : List available ElevenLabs voice IDs for the user.

The following endpoints are deprecated:

  * POST : Use [](/api-flows-run) instead.
  * POST : Use [](/api-flows-run) instead.
  * GET : Deprecated functionality.
  * POST : Use [](/api-files) instead.
  * POST : Replaced by [](/api-monitor).
  * POST : Replaced by [](/api-monitor).
  * GET : Replaced by [](/api-monitor).

## Next steps​

  * Use the Langflow API to [run a flow](/api-flows-run).
  * Use the Langflow API to [upload files](/api-files).
  * Use the Langflow API to [get flow logs](/api-logs).
  * Explore all endpoints in the [Langflow API specification](/api).

  * Form Langflow API requests
    * Base URL
    * Authentication
    * Methods, paths, and parameters
    * API versions
  * Set environment variables
  * Try some Langflow API requests
    * Get version
    * Get configuration
    * Get all components
  * Available endpoints
  * Next steps