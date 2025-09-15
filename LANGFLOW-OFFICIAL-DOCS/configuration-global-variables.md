# Global variables | Langflow Documentation

Global variables let you store and reuse generic input values and credentials across your [Langflow projects](/concepts-flows#projects). You can use a global variable in any text input field that displays the **Globe** icon.

Langflow stores global variables in its internal database, and encrypts the values using a secret key.

Environment variables versus global variables

[Environment variables](/environment-variables) like or configure how Langflow runs, while [global variables](/configuration-global-variables) are user-defined values stored in Langflow's database for reuse across flows, like .

Some environment variables are automatically converted to global variables when Langflow starts. For more information, see [Default environment variables](/configuration-global-variables#default-environment-variables).

To add custom global variables, see [Add custom global variables from the environment](/configuration-global-variables#add-custom-global-variables-from-the-environment).

## Create a global variable​

To create a new global variable, follow these steps.

  1. In the Langflow header, click your profile icon, and then select **Settings**.

  2. Click **Global Variables**.

  3. Click **Add New**.

  4. In the **Create Variable** dialog, enter a name for your variable in the **Variable Name** field.

  5. Optional: Select a **Type** for your global variable. The available types are **Generic** (default) and **Credential**.

Langflow encrypts both **Generic** and **Credential** type global variables. The difference is in how the variables are displayed in the visual editor:

     * Global variables of the **Generic** type are displayed in a standard input field with no masking.
     * Global variables of the **Credential** type are hidden in the visual editor and entered in a password-style input field that masks the value. This type isn't allowed in session ID fields where the value is exposed.

All default environment variables and variables sourced from the environment using are automatically set as **Credential** type. For more information, see Default environment variables.

  6. Enter the **Value** for your global variable.

  7. Optional: Use the **Apply To Fields** menu to select one or more fields that you want Langflow to automatically apply your global variable to. For example, if you select **OpenAI API Key** , Langflow automatically applies the variable to any **OpenAI API Key** field.

  8. Click **Save Variable**.

You can now select your global variable from any text input field that displays the **Globe** icon.

## Edit a global variable​

  1. In the Langflow header, click your profile icon, and then select **Settings**.

  2. Click **Global Variables**.

  3. Click on the global variable you want to edit.

  4. In the **Update Variable** dialog, you can edit the following fields: **Variable Name** , **Value** , and **Apply To Fields**.

  5. Click **Update Variable**.

## Delete a global variable​

Deleting a global variable permanently deletes the value from the database. Flows that reference the deleted global variable will fail.

  1. In the Langflow header, click your profile icon, and then select **Settings**.

  2. Click **Global Variables**.

  3. Click the checkbox next to the global variable that you want to delete.

  4. Click **Delete**.

The global variable is deleted from the database.

## Add custom global variables from the environment​

You can use the [environment variable](/environment-variables#global-variables-and-environment-integration) to source custom global variables from your runtime environment. All global variables sourced from the environment are automatically set as **Credential** type global variables.

Langflow's default global variables are already included in this list and are automatically sourced when detected. You can extend this list by setting with your additional variables.

  * Local
  * Docker

If you installed Langflow locally, you must define the environment variable in a file.

  1. Create a file and open it in your preferred editor.

  2. Add the environment variable as follows:

You can specify the variables either as a comma-separated string with no spaces, or as a JSON list:

Replace with your additional variables that you want Langflow to source from the environment, such as or . These are added to the default list of variables that Langflow already monitors, which includes common API keys like , , and .

  3. Save and close the file.

  4. Start Langflow with the file:

Alternatively, you can set environment variables directly in the command line:

The command-line variables will override any values in the file. Expose your environment variables to Langflow in a manner that best suits your own environment.

  5. Confirm that Langflow successfully sourced the global variables from the environment:

     1. In the Langflow header, click your profile icon, and then select **Settings**.

     2. Click **Global Variables** , and then make sure that your environment variables appear in the **Global Variables** list.

If you're using Docker, you can pass directly from the command line or from a file.

To pass directly from the command line:

To pass from a file:

When adding global variables from the environment, the following limitations apply:

  * You can only source the **Name** and **Value** from the environment.

To add additional parameters, such as the **Apply To Fields** parameter, you must edit the global variables in your Langflow **Settings**.

  * Global variables that you add from the environment always have the **Credential** type.

## Disallow global variables from the environment​

If you want to explicitly prevent Langflow from sourcing global variables from the environment, set in your file.

## Use environment variables for missing global variables​

If you want to automatically set fallback values for your global variables to environment variables, set in your file. When this setting is enabled, if a global variable isn't found, Langflow attempts to use an environment variable with the same name as a backup.

## Global variables automatically set by environment variables​

Langflow automatically detects and converts some environment variables into global variables of the type **Credential** , which are applied to the specific fields in components that require them.

The supported variables are listed in [constants.py](https://github.com/langflow-ai/langflow/blob/main/src/lfx/src/lfx/services/settings/constants.py).

## Configure global variable and environment variable handling​

These environment variables configure how Langflow handles the relationship between environment variables and global variables.

Variable| Format| Default| Description  
---|---|---|---  
| Boolean| True| Whether to store environment variables as [global variables](/configuration-global-variables) in the database.  
| String| Not set| Comma-separated list of environment variables to get from the environment and store as [global variables](/configuration-global-variables).  
| Boolean| True| If enabled, [global variables](/configuration-global-variables) set in your Langflow **Settings** can use an environment variable with the same name if Langflow can't retrieve the variable value from the global variables.  
  
  * Create a global variable
  * Edit a global variable
  * Delete a global variable
  * Add custom global variables from the environment
  * Disallow global variables from the environment
  * Use environment variables for missing global variables
  * Global variables automatically set by environment variables
  * Configure global variable and environment variable handling