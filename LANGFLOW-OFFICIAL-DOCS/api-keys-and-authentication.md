# API keys and authentication | Langflow Documentation

warning

Never expose Langflow ports directly to the internet without proper security measures. Set , use a non-default , and deploy your Langflow server behind a reverse proxy with authentication enabled. For more information, see Start a Langflow server with authentication enabled.

Authentication credentials help prevent unauthorized access to your Langflow server, flows, and services connected through components.

There are three types of credentials that you use in Langflow:

  * Langflow API keys: For authentication with the Langflow API and authorizing server-side Langflow actions like running flows and uploading files.
  * Component API keys: For authentication between Langflow and a service connected through a component, such as a model provider or third-party API.
  * Authentication environment variables: These environment variables configure how Langflow handles user authentication and authorization.

## Langflow API keys​

You can use Langflow API keys to interact with Langflow programmatically.

In Langflow version 1.5 and later, most API endpoints require a Langflow API key, even when is . For more information, see .

### Langflow API key permissions​

A Langflow API key adopts the privileges of the user who created it. This means that API keys you create have the same permissions and access that you do, including access to your flows, components, and Langflow database. A Langflow API key cannot be used to access resources outside of your own Langflow server.

In single-user environments, you are always a superuser, and your Langflow API keys always have superuser privileges.

In multi-user environments, users who aren't superusers cannot use their API keys to access other users' resources. You must start your Langflow server with authentication enabled to allow user management and creation of non-superuser accounts.

### Create a Langflow API key​

You can generate a Langflow API key in your Langflow **Settings** or with the Langflow CLI.

The CLI option is required if your Langflow server is running in mode.

  * Langflow Settings
  * Langflow CLI

  1. In the Langflow header, click your profile icon, and then select **Settings**.
  2. Click **Langflow API Keys** , and then click **Add New**.
  3. Name your key, and then click **Create API Key**.
  4. Copy the API key and store it securely.

If you're serving your flow with , you can't create API keys in your Langflow **Settings** because the frontend isn't running. In this case, you must create API keys with the Langflow CLI.

  1. Recommended: Start your Langflow server with authentication enabled.

This configuration is recommended for security reasons to prevent unauthorized API key and superuser creation, especially in production environments.

However, if authentication isn't enabled (), all users are effectively superusers, and they can create API keys with the Langflow CLI.

  2. Create an API key with [](/configuration-cli#langflow-api-key):

All API keys created with the Langflow CLI have superuser privileges because the command requires superuser authentication, and Langflow API keys adopt the privileges of the user who created them.

### Use a Langflow API key​

To authenticate Langflow API requests, pass your Langflow API key an header or query parameter.

  * HTTP header
  * Query parameter

For more information about forming Langflow API requests, see [Get started with the Langflow API](/api-reference-api-examples) and [Trigger flows with the Langflow API](/concepts-publish).

### Revoke an API key​

To revoke and delete an API key, do the following:

  1. In the Langflow header, click your profile icon, and then select **Settings**.
  2. Click **Langflow API Keys**.
  3. Select the keys you want to delete, and then click **Delete**.

This action immediately invalidates the key and prevents it from being used again.

## Component API keys​

Component API keys authorize access to external services that are called by components in your flows, such as model providers, databases, or third-party APIs. These aren't Langflow API keys or general application credentials.

In Langflow, you can store component API keys in global variables in your **Settings** or import them from your Langflow file. When creating global variables, use the **Credential** type for secure handling of sensitive information. For more information, see [Global variables](/configuration-global-variables).

You create and manage component API keys within the service provider's platform. Langflow only stores the encrypted key value or a secure reference to a key stored elsewhere; it doesn't manage the actual credentials at the source. This means that deleting a global variable from Langflow doesn't delete or invalidate the actual API key in the service provider's system. You must delete or rotate component API keys directly using the service provider's interface or API.

## Authentication environment variables​

This section describes the available authentication configuration variables.

You can use the [](https://github.com/langflow-ai/langflow/blob/main/.env.example) file in the Langflow repository as a template for your own file.

### LANGFLOW_AUTO_LOGIN​

This variable controls whether authentication is required to access your Langflow server, including the visual editor and API:

  * If , automatic login is disabled. Users must sign in to the visual editor and use a Langflow API key for Langflow API requests. If false, you must also set  and .

  * If , Langflow bypasses authentication for the visual editor and API requests. All users can access the same environment without password protection. If you don't have user management enabled, all users are effectively superusers.

Langflow doesn't allow users to simultaneously edit the same flow in real time. If two users edit the same flow, Langflow saves only the work of the most recent editor based on the state of that user's [workspace](/concepts-overview#workspace). Any changes made by the other user in the interim are overwritten.

#### AUTO_LOGIN and API authentication in version 1.5 and later​

In Langflow versions 1.5 and later, most API endpoints require a Langflow API key, even when is true. The only exceptions are the MCP endpoints , , and , which never require authentication.

LANGFLOW_AUTO_LOGIN and LANGFLOW_SKIP_AUTH_AUTO_LOGIN options

In Langflow versions earlier than 1.5, if , then Langflow automatically logs users in as a superuser without requiring authentication. In this case, API requests don't require a Langflow API key.

In Langflow version 1.5, you can set _and_ to skip authentication for API requests _and_ allow automatic login as a superuser for all users. This is a temporary bypass for backwards compatibility, and the option will be removed in a future release.

If either or are false, then authentication is required.

### LANGFLOW_ENABLE_SUPERUSER_CLI​

Controls the availability of the command in the Langflow CLI. The default is true, but false is recommended to prevent unrestricted superuser creation. For more information, see [](/configuration-cli#langflow-superuser).

### LANGFLOW_SUPERUSER and LANGFLOW_SUPERUSER_PASSWORD​

These variables specify the username and password for the Langflow server's superuser.

They are required if . Otherwise, they aren't relevant.

When you start a Langflow server with authentication enabled, if these variables are required but _not_ set, then Langflow uses the default values of and . These defaults don't apply when using the Langflow CLI command [](/configuration-cli#langflow-superuser).

### LANGFLOW_SECRET_KEY​

This environment variable stores a secret key used for encrypting sensitive data like API keys. Langflow uses the [Fernet](https://pypi.org/project/cryptography/) library for secret key encryption.

If no secret key is provided, Langflow automatically generates one.

However, you should generate and explicitly set your own key in production environments. This is particularly important for multi-instance deployments like Kubernetes to ensure consistent encryption across instances.

To generate a secret encryption key for , do the following:

  1. Run the command to generate and copy a secret to the clipboard.

     * macOS or Linux
     * Windows

     * **macOS** : Generate a secret key and copy it to the clipboard:

     * **Linux** : Generate a secret key and copy it to the clipboard:

     * **Unix** : Generate a secret key and print it to the terminal to manually copy it:

     * Generate a secret key and copy it to the clipboard:

     * Generate a secret key and print it to the terminal to manually copy it:

  2. Paste the value into your file:

If you're running Langflow on Docker, reference the from your file in the file like this:

### LANGFLOW_NEW_USER_IS_ACTIVE​

When (default), a superuser must explicitly activate a new user's account before they can sign in to the visual editor. The superuser can also deactivate a user's account as needed.

When , new user accounts are automatically activated.

Only superusers can manage user accounts for a Langflow server, but user management only matters if your server has authentication enabled. For more information, see Start a Langflow server with authentication enabled.

## Start a Langflow server with authentication enabled​

This section shows you how to use the [authentication environment variables](/api-keys-and-authentication#authentication-environment-variables) to deploy a Langflow server with authentication enabled. This involves disabling automatic login, setting superuser credentials, generating a secret encryption key, and enabling user management.

This configuration is recommended for any deployment where Langflow is exposed to a shared or public network, or where multiple users access the same Langflow server.

With authentication enabled, all users must sign in to the visual editor with valid credentials, and API requests require authentication with a Langflow API key. Additionally, you must sign in as a superuser to manage users and create a Langflow API key with superuser privileges.

### Start the Langflow server​

  1. Create a file with the following variables:

Your file can have other environment variables. This example focuses on authentication variables.

  2. Set and to your desired superuser credentials.

For a one-time test, you can use basic credentials like and . Strong, securely-stored credentials are recommended in genuine development and production environments.

  3. Recommended: Generate and set a for encrypting sensitive data.

If you don't set a secret key, Langflow generates one automatically, but this isn't recommended for production environments.

For instructions on generating at setting a secret key, see .

  4. Save your file with the populated variables. For example:

  5. Start Langflow with the configuration from your file:

Starting Langflow with a file automatically authenticates you as the superuser set in and . If you don't explicitly set these variables, the default values are and for system auto-login.

  6. Verify the server is running. The default location is .

Next, you can add users to your Langflow server to collaborate with others on flows.

### Manage users as an administrator​

  1. To complete your first-time login as a superuser, go to .

If you aren't using the default location, replace with your server's address.

  2. Log in with the superuser credentials you set in your ( and ).

  3. To manage users on your server, navigate to , such as , click your profile icon, and then click **Admin Page**.

As a superuser, you can add users, set permissions, reset passwords, and delete accounts.

  4. To add a user, click **New User** , and then complete the user account form:

     1. Enter a username and password.
     2. To activate the account immediately, select **Active**. Inactive users cannot sign in or access flows they created before becoming inactive.
     3. Deselect **Superuser** if you don't want the user to have full administrative privileges.
     4. Click **Save**. The new user appears in the **Admin Page**.
  5. To test the new user's access, sign out of Langflow, and then sign in with the new user's credentials.

Try to access the page. You are redirected to the page if the new user isn't a superuser.

  * Langflow API keys
    * Langflow API key permissions
    * Create a Langflow API key
    * Use a Langflow API key
    * Revoke an API key
  * Component API keys
  * Authentication environment variables
    * LANGFLOW_AUTO_LOGIN
    * LANGFLOW_ENABLE_SUPERUSER_CLI
    * LANGFLOW_SUPERUSER and LANGFLOW_SUPERUSER_PASSWORD
    * LANGFLOW_SECRET_KEY
    * LANGFLOW_NEW_USER_IS_ACTIVE
  * Start a Langflow server with authentication enabled
    * Start the Langflow server
    * Manage users as an administrator