# Langflow CLI | Langflow Documentation

The Langflow command line interface is the main interface for managing and running the Langflow server.

The Langflow CLI is automatically installed when you [install the Langflow package](/get-started-installation). It isn't available for Langflow Desktop.

## How to use the CLI​

The Langflow CLI can be invoked in several ways, depending on your installation method and environment.

The recommended approach is to run the CLI with from within a virtual environment where Langflow is installed.

For example, to start Langflow on the default port, run the following command:

If Langflow is installed globally or added to your PATH, you can execute the CLI directly with .

## Precedence​

Langflow CLI options override the values of [environment variables](/environment-variables) set in your terminal or primary file.

For example, if you have defined as an environment variable, and you run the CLI with , then Langflow sets the port to because the CLI option overrides the environment variable.

This also applies to Boolean environment variables. For example, if you set in your file, then you can change it to by running the CLI with .

## Langflow CLI options​

All Langflow CLI commands support options that modify the command's behavior or set environment variables.

To set values for options, you can use either of the following syntax styles:

  *   * 

Values with spaces must be surrounded by quotation marks:

  *   * 

### Boolean options​

Boolean options enable and disable settings. They have a true (enabled) and false (disabled) form:

  * Enabled (true): 
  * Disabled (false): 

The following examples compare Boolean option forms for .

  * True
  * False

is equivalent to setting in :

is equivalent to in :

In the following command references, default values for Booleans include both the CLI flag and the equivalent Boolean evaluation, such as " (true)" and " (false)".

### Universal options​

The following options are available for all Langflow CLI commands:

  * , : Show the version and exit.
  * : Install auto-completion for the current shell.
  * : Show the location of the auto-completion config file, if installed.
  * : Print information about command usage, options, and arguments.

## CLI commands​

The following sections describe the available CLI commands and any additional options (beyond the universal options) available for each command.

### langflow​

Running the CLI without any arguments prints a list of available options and commands.

  * uv (recommended)
  * Direct

### langflow api-key​

Creates a Langflow API key.

You must be a superuser to create API keys with the CLI. For more information, see [Langflow API keys](/api-keys-and-authentication#langflow-api-keys).

  * uv (recommended)
  * Direct

#### Options​

Option| Default| Type| Description  
---|---|---|---  
| | String| The logging level. One of , , , , or .  
  
### langflow copy-db​

Copies the Langflow database files from the cache directory to the current Langflow installation directory, which is the directory containing . You can find the copy target directory by running .

The following files are copied if they exist in the cache directory:

  * : The main Langflow database, stored in the user cache directory
  * : The pre-release database, if it exists

  * uv (recommended)
  * Direct

### langflow migration​

Manages Langflow database schema changes using [Alembic](https://alembic.sqlalchemy.org/en/latest/), a database migration tool for SQLAlchemy.

The command has two modes:

  * **Test mode (default)** : Checks if migrations can be applied safely without actually running the migrations. Use this mode to previews the changes that would be made to the database schema before proceeding with the migrations.

  * **Fix mode** : Applies the migrations to update the database schema.

warning

is a destructive operation that can delete data. Always run first to preview the changes.

  * uv (recommended)
  * Global

  1. Run test mode:

  2. Preview the changes returned by the test to determine if it's safe to proceed with the migration.

  3. Run fix mode to apply the changes:

  1. Run test mode:

  2. Preview the changes returned by the test to determine if it's safe to proceed with the migration.

  3. Run fix mode to apply the changes:

### langflow run​

Starts the Langflow server.

  * uv (recommended)
  * Direct

#### Options​

This command supports some common and non-sensitive configuration options for your Langflow server. Other options must be set in the or your terminal. For more information Langflow configuration options, see [Langflow environment variables](/environment-variables).

Option| Default| Type| Description  
---|---|---|---  
|  (true)| Boolean| Whether to enable flow auto-saving. Use to disable flow auto-saving.  
| | Integer| The interval for flow auto-saving in milliseconds.  
|  (false)| Boolean| Whether to run Langflow's backend service only (no frontend). Omit or use to start both the frontend and backend. See Start Langflow in headless mode.  
| | String| The type of cache to use. One of , , , or .  
| Not set| String| The path to the directory containing custom components.  
|  (false)| Boolean| Whether to run in development mode (may contain bugs).  
| Not set| String| The path to the file containing Langflow environment variables. See Start Langflow with a specific .env file.  
| Not set| String| The path to the frontend directory containing build files. This is only used when [contributing to the Langflow codebase](/contributing-how-to-contribute) or developing a custom Langflow image that includes customized frontend code.  
| | Integer| The maximum number of retries for the health check.  
| | String| The host on which the Langflow server will run.  
| | String| The path to the log file for Langflow.  
| | String| The logging level as one of , , , , or .  
| Not set| String| The log rotation (Time/Size).  
| | Integer| The maximum size in megabytes for file uploads.  
|  (false)| Boolean| Whether to open the system web browser on startup. Use to open the system's default web browser when Langflow starts.  
| | Integer| The port on which the Langflow server will run. The server automatically selects a free port if the specified port is in use.  
|  (false)| Boolean| Whether to remove API keys from projects saved in the Langflow database.  
| Not set| String| The path to the SSL certificate file on the local system.  
| Not set| String| The path to the SSL key file on the local system.  
|  (true)| Boolean| Whether to enable the Langflow Store features. Use to disable the Langflow Store features.  
| | Integer| The worker timeout in seconds.  
| | Integer| The number of worker processes.  
  
#### Start Langflow with a specific .env file​

The option starts Langflow using the configuration defined in the given file. Additional options appended to this command override the values in the file if there are duplicates.

If is omitted or doesn't include all required variables, Langflow uses the default values for those variables.

  * uv (recommended)
  * Direct

#### Start Langflow in headless mode​

The option starts Langflow's backend service only. This headless mode has no frontend (visual editor), and you can only access the server programmatically with the Langflow API and CLI.

  * uv (recommended)
  * Direct

### langflow superuser​

Creates a superuser account with the given username and password.

  * uv (recommended)
  * Direct

#### Options​

Option| Default| Type| Description  
---|---|---|---  
| | String| The logging level. One of , , , , or .  
  
For this command, and aren't optional, and they have no default value. The command fails if you don't provide these arguments. For more information, see [ and ](/api-keys-and-authentication#langflow-superuser).

#### Disable CLI superuser creation​

The command is controlled by the [](/api-keys-and-authentication#langflow-enable-superuser-cli) environment variable:

  * **(default)** : The command is available, and superuser creation is unrestricted.
  * **(recommended)** : Disables the command. For security reasons, this is recommended to prevent unauthorized superuser creation, especially in production environments.

To disable the command, you must set in your Langflow file, and then start Langflow with your file.

  * How to use the CLI
  * Precedence
  * Langflow CLI options
    * Boolean options
    * Universal options
  * CLI commands
    * langflow
    * langflow api-key
    * langflow copy-db
    * langflow migration
    * langflow run
    * langflow superuser