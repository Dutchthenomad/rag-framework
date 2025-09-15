# Environment variables | Langflow Documentation

Langflow uses environment variables to configure certain settings. You can also import environment variables for use in your deployment, such as environment variables used by certain components in your flows.

You can set Langflow environment variables in your terminal, in , and with the [Langflow CLI](/configuration-cli).

Environment variables versus global variables

[Environment variables](/environment-variables) like or configure how Langflow runs, while [global variables](/configuration-global-variables) are user-defined values stored in Langflow's database for reuse across flows, like .

Some environment variables are automatically converted to global variables when Langflow starts. For more information, see [Default environment variables](/configuration-global-variables#default-environment-variables).

To add custom global variables, see [Add custom global variables from the environment](/configuration-global-variables#add-custom-global-variables-from-the-environment).

## Precedence​

If an environment variable is set in multiple places, the following hierarchy applies:

  1. Langflow CLI options override all other sources.

  2. The file overrides system environment variables.

  3. System environment variables are used only if not set elsewhere.

When running a Langflow Docker image, the flag sets system environment variables.

For example:

     * If you set in your system environment and in , Langflow uses from .
     * If you run with in , Langflow uses from the CLI option.

## Configure environment variables​

Langflow recognizes supported environment variables from the following sources:

  * Environment variables that you've set in your terminal.
  * Environment variables that you've imported from a file when starting Langflow or using the option in the Langflow CLI.

You can choose to use one or both sources. However, environment variables imported from a file take precedence over those set in your terminal.

### Set environment variables in your terminal​

Run the following commands to set environment variables for your current terminal session:

  * Linux or macOS
  * Windows
  * Docker

When you start Langflow, it looks for environment variables that you've set in your terminal. If it detects a supported environment variable, then it automatically adopts the specified value, subject to precedence rules.

### Import environment variables from a .env file​

  1. If Langflow is running, quit Langflow.

  2. Create a file, and then open it in your preferred editor.

  3. Define Langflow environment variables in the file. For example:

For additional examples, see the [](https://github.com/langflow-ai/langflow/blob/main/.env.example) file in the Langflow repository.

  4. Save and close .

  5. Start Langflow with your file:

     * Local
     * Docker

If your file isn't in the same directory, provide the path to your file.

On startup, Langflow imports the environment variables from your file, as well as any others that you set in your terminal, and then adopts their specified values.

## Supported environment variables​

The following tables list the environment variables supported by Langflow.

### Authentication and security​

Variable| Format| Default| Description  
---|---|---|---  
| Boolean| True| See [Authentication variables](/api-keys-and-authentication#authentication-environment-variables).  
| Boolean| True| See [Authentication variables](/api-keys-and-authentication#authentication-environment-variables).  
| String| Automated| See [Authentication variables](/api-keys-and-authentication#authentication-environment-variables).  
| String| | See [Authentication variables](/api-keys-and-authentication#authentication-environment-variables).  
| String| | See [Authentication variables](/api-keys-and-authentication#authentication-environment-variables).  
| Boolean| True| See [Authentication variables](/api-keys-and-authentication#authentication-environment-variables).  
| Boolean| False| See [Authentication variables](/api-keys-and-authentication#authentication-environment-variables).  
| Boolean| False| When , automatically removes API keys and tokens from flow data before saving to the database. Fields that contain , , or in their names AND are marked as password fields will have their values set to . This prevents credentials from being stored in the database.  
| Boolean| False| Whether to track API key usage. If true, disables tracking of API key usage ( and ) to avoid database contention under high concurrency.  
| Boolean| False| Enable API key authentication for webhook endpoints. If false, webhooks run as flow owner without authentication.  
  
For detailed information about authentication configuration, see [API keys and authentication](/api-keys-and-authentication).

### Caching configuration​

Variable| Format| Default| Description  
---|---|---|---  
| String| | Set the cache type for Langflow. Possible values: , , , . If you set the type to , then you must also set the following environment variables: , , , and . See also [](/configuration-cli#langflow-run).  
| String| | Type of cache storage to use, separate from . Possible values: , . See [Cache configuration](/memory#configure-cache-memory).  
| String| | Redis host for cache. See .  
| String| | Redis port for cache. See .  
| Integer| | Redis database number for cache. See .  
| String| Not set| Password for Redis authentication when using Redis cache type.  
| Integer| | Cache expiration time in seconds. See .  
  
For detailed information about cache configuration, see [Memory management options](/memory#configure-cache-memory).

### Database configuration​

Variable| Format| Default| Description  
---|---|---|---  
| String| Not set| Set the database URL for Langflow. If not provided, Langflow uses a SQLite database. See [Database configuration](/memory#configure-external-memory).  
| Boolean| False| Whether to retry lost connections to the Langflow database. If true, Langflow tries to connect to the database again if the connection fails.  
| Integer| | The number of seconds to wait before giving up on a lock to be released or establishing a connection to the database.  
| JSON| Not set| A JSON dictionary to centralize database connection parameters. Example: . See [Database configuration](/memory#configure-the-external-database-connection).  
| Integer| | **DEPRECATED:** Use instead. The number of connections to keep open in the connection pool.  
| Integer| | **DEPRECATED:** Use instead. The number of connections to allow that can be opened beyond the pool size.  
| Boolean| False| If false (default), the Langflow database is saved in the root directory. This means the database isn't shared between different virtual environments, and the database is deleted when you uninstall Langflow. If true, the database is saved in the .  
| Boolean| False| If true, disables all database operations and uses a no-op session. Useful for testing.  
  
For detailed information about database configuration, see [Memory management options](/memory).

### File and data management​

Variable| Format| Default| Description  
---|---|---|---  
| String| Varies| Set the Langflow configuration directory where files, logs, and the Langflow database are stored. Default path depends on your installation. See [Flow storage and logs](/concepts-flows#flow-storage-and-logs).  
| String| Not set| Path to the directory containing custom components.  
| String| | Path to the frontend directory containing build files. This is for development purposes only. See [](/configuration-cli#langflow-run).  
| Integer| | Set the maximum file size for the upload in megabytes. See [](/configuration-cli#langflow-run).  
| Integer| | Maximum number of items to store and display in the visual editor. Lists longer than this will be truncated when displayed in the visual editor. Doesn't affect data passed between components nor outputs.  
| Integer| | Maximum number of characters to store and display in the visual editor. Responses longer than this will be truncated when displayed in the visual editor. Doesn't truncate responses between components nor outputs.  
| String| | Type of storage to use for file uploads and data.  
| Integer| | Maximum number of transactions to keep in the database.  
| Integer| | Maximum number of vertex builds to keep in the database.  
| Integer| | Maximum number of builds to keep per vertex. Older builds will be deleted.  
  
### Flow and project management​

Variable| Format| Default| Description  
---|---|---|---  
| Boolean| True| Enable flow auto-saving.  
| Integer| | Set the interval for flow auto-saving in milliseconds.  
| List[String]| | A list of URLs from which to load component bundles and flows. Supports GitHub URLs. If LANGFLOW_AUTO_LOGIN is enabled, flows from these bundles are loaded into the database.  
| String| Not set| Path to a directory containing flow JSON files to be loaded on startup. Note that this feature only works if is enabled.  
| Boolean| True| Whether to create templates during initialization. If false, Langflow doesn't create templates, and is treated as false.  
| Boolean| True| Whether to update templates with the latest component versions when initializing after an upgrade.  
| Boolean| False| If true, Langflow only partially loads components at startup and fully loads them on demand. This significantly reduces startup time but may cause a slight delay when a component is first used.  
| String| | How to deliver build events to the frontend. Can be 'polling', 'streaming' or 'direct'.  
  
### Global variables and environment variables interaction​

For detailed information about how global and environment variables interact, see [Global variables](/configuration-global-variables).

### Logging configuration​

For detailed information about logging configuration, including environment variables, see [Configure log options](/logging#configure-log-options).

### MCP (Model Context Protocol)​

The following environment variables set behaviors related to your Langflow projects' MCP servers. For detailed information about MCP server configuration, see [Use Langflow as an MCP server](/mcp-server#mcp-server-configuration).

Variable| Format| Default| Description  
---|---|---|---  
| Boolean| True| If this option is set to False, Langflow doesn't enable the MCP server.  
| Boolean| False| If this option is set to True, Langflow sends progress notifications in the MCP server.  
| Integer| | The number of seconds to wait before timing out MCP server operations.  
| Integer| | Maximum number of MCP sessions to keep per unique server.  
  
### Monitoring and metrics​

For environment variables for specific monitoring service providers, see the Langflow monitoring integration guides, such as [Langfuse](/integrations-langfuse).

Variable| Format| Default| Description  
---|---|---|---  
| Boolean| False| Expose Prometheus metrics.  
| Integer| | Set the port on which Langflow exposes Prometheus metrics.  
  
### Other environment variables​

Variable| Format| Default| Description  
---|---|---|---  
| Boolean| True| Whether to enable the Langflow Store features.  
| String| | URL for the Langflow Store API.  
| String| Not set| Webhook URL for download events.  
| String| Not set| Webhook URL for like events.  
| Boolean| False| Enable development mode.  
| Boolean| False| Deactivate tracing functionality.  
| Boolean| False| Enable Celery for distributed task processing.  
  
### Public flow settings​

Public flows are flows that are exposed in shared Langflow playgrounds. For detailed information about shared Playground configuration, see [Share a flow's Playground](/concepts-playground#share-a-flows-playground).

Variable| Format| Default| Description  
---|---|---|---  
| Integer| | The interval in seconds at which public temporary flows will be cleaned up. Default is 1 hour (3600 seconds). Minimum is 600 seconds (10 minutes).  
| Integer| | The time in seconds after which a public temporary flow will be considered expired and eligible for cleanup. Default is 24 hours (86400 seconds). Minimum is 600 seconds (10 minutes).  
  
### Server configuration​

Variable| Format| Default| Description  
---|---|---|---  
| String| | The host on which the Langflow server will run. See [](/configuration-cli#langflow-run).  
| Integer| | The port on which the Langflow server runs. The server automatically selects a free port if the specified port is in use.  
| Boolean| False| Run only the Langflow backend service (no frontend).  
| Boolean| False| Open the system web browser on startup.  
| Integer| | Set the maximum number of retries for the health check. See [](/configuration-cli#langflow-run).  
| Integer| | Number of worker processes.  
| Integer| | Worker timeout in seconds.  
| String| Not set| Path to the SSL certificate file on the local system.  
| String| Not set| Path to the SSL key file on the local system.  
  
### Telemetry​

For telemetry configuration options, see [Telemetry](/contributing-telemetry).

## Configure .env, override.conf, and tasks.json files​

The following examples show how to configure Langflow using environment variables in different scenarios.

  * .env file
  * Systemd service
  * VSCode tasks.json

The file is a text file that contains key-value pairs of environment variables.

Create or edit a file in the root directory of your application or Langflow environment, and then add your configuration variables to the file:

A systemd service configuration file configures Linux system services.

To add environment variables, create or edit a service configuration file and add an file. This file allows you to override the default environment variables for the service.

For more information on systemd, see the [Red Hat documentation](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/9/html/using_systemd_unit_files_to_customize_and_optimize_your_system/assembly_working-with-systemd-unit-files_working-with-systemd).

The file located in is a configuration file for development environments using Visual Studio Code.

Create or edit the file in your project root:

To run Langflow using the above VSCode file, in the VSCode command palette, select **Tasks: Run Task** > **langflow backend**.

## Set environment variables for Langflow Desktop​

Environment variables set in your terminal aren't automatically available to GUI-based applications like Langflow Desktop when you launch them from the Windows or macOS GUI.

For Windows, this means any GUI-based app launched from the Start menu, desktop shortcuts, or Windows Explorer.

For macOS, this means any GUI-based app launched from Finder, Spotlight, Launchpad, or the Dock.

To set environment variables for Langflow Desktop, you need to use specific commands or files, depending on your OS.

  * macOS
  * Window System Properties
  * Powershell

Langflow Desktop for macOS cannot automatically use variables set in your terminal, such as those in or , when launched from the macOS GUI.

To make environment variables available to GUI apps on macOS, you need to use with a file:

  1. Create the directory if it doesn't exist:

  2. In the directory, create a file called .

  3. Add the following content to , and then add, change, or remove Langflow environment variables as needed for your configuration.

This example sets multiple environmental variables for all GUI apps launched from the macOS GUI.

  4. Load the file with :

Langflow Desktop for Windows cannot automatically use variables set in your terminal, such as those defined with in or in PowerShell, when launched from the Windows GUI.

To make environment variables available to the Langflow Desktop app, you must set them at the user or system level using the **System Properties** interface or the Terminal.

To set environment variables using the System Properties interface, do the following:

  1. Press `Win + R`, enter , and then press `Enter`.

  2. Click **Environment Variables**.

  3. Under **User variables** , click **New**.

tip

To apply the setting to all users, select **System variables**.

  4. Enter the name of the Langflow variable you want to set, such as , and the desired value, such as .

  5. Click **OK** to save the variable.

  6. Repeat until you have set all necessary Langflow environment variables.

  7. Launch or restart Langflow Desktop to apply the environment variables.

To define environment variables for Windows using PowerShell, do the following:

  1. Enter the name of the Langflow variable you want to set, such as , and the desired value, such as .

To set an environment variable for the current user:

To set an environment variable for all users (you must have Administrator priveleges):

  2. Repeat until you have set all necessary Langflow environment variables.

  3. Launch or restart Langflow Desktop to apply the environment variables.

  * Precedence
  * Configure environment variables
    * Set environment variables in your terminal
    * Import environment variables from a .env file
  * Supported environment variables
    * Authentication and security
    * Caching configuration
    * Database configuration
    * File and data management
    * Flow and project management
    * Global variables and environment variables interaction
    * Logging configuration
    * MCP (Model Context Protocol)
    * Monitoring and metrics
    * Other environment variables
    * Public flow settings
    * Server configuration
    * Telemetry
  * Configure .env, override.conf, and tasks.json files
  * Set environment variables for Langflow Desktop