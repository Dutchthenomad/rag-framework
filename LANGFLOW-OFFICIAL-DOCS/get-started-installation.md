# Install Langflow | Langflow Documentation

Langflow can be installed in multiple ways:

  * **Langflow Desktop (Recommended)**: Download and install the standalone desktop application for the least complicated setup experience. This option includes dependency management and facilitated upgrades.

  * **Docker**: Pull and run the Langflow Docker image to start a Langflow container and run Langflow in isolation.

  * **Python package**: Install and run the Langflow OSS Python package. This option offers more control over the environment, dependencies, and versioning.

  * [**Install from source**](/contributing-how-to-contribute#install-langflow-from-source): Use this option if you want to contribute to the Langflow codebase or documentation.

## Install and run Langflow Desktop​

Langflow Desktop is a desktop version of Langflow that simplifies dependency management and upgrades. However, some features aren't available for Langflow Desktop, such as the **Shareable Playground**.

  * macOS
  * Windows

Langflow Desktop requires macOS 13 or later.

  1. Navigate to [Langflow Desktop](https://www.langflow.org/desktop).
  2. Click **Download Langflow** , enter your contact information, and then click **Download**.
  3. Mount and install the Langflow application.
  4. When the installation completes, open the Langflow application, and then create your first flow with the [Quickstart](/get-started-quickstart).

  1. Navigate to [Langflow Desktop](https://www.langflow.org/desktop).

  2. Click **Download Langflow** , enter your contact information, and then click **Download**.

  3. Open the **File Explorer** , and then navigate to **Downloads**.

  4. Double-click the downloaded file, and then use the install wizard to install Langflow Desktop.

important

Windows installations of Langflow Desktop require a C++ compiler that may not be present on your system. If you receive a error, follow the on-screen prompt to install Microsoft C++ Build Tools, or [install Microsoft Visual Studio](https://visualstudio.microsoft.com/downloads/).

  5. When the installation completes, open the Langflow application, and then create your first flow with the [Quickstart](/get-started-quickstart).

For upgrade information, see the [Release notes](/release-notes).

To manage dependencies in Langflow Desktop, see [Install custom dependencies in Langflow Desktop](/install-custom-dependencies#langflow-desktop).

## Install and run Langflow with Docker​

You can use the Langflow Docker image to start a Langflow container. For more information, see [Deploy Langflow on Docker](/deployment-docker).

  1. Install and start [Docker](https://docs.docker.com/).

  2. Pull the latest [Langflow Docker image](https://hub.docker.com/r/langflowai/langflow) and start it:

  3. To access Langflow, navigate to .

  4. Create your first flow with the [Quickstart](/get-started-quickstart).

## Install and run the Langflow OSS Python package​

  1. Make sure you have the required dependencies and infrastructure:

     * [Python](https://www.python.org/downloads/release/python-3100/)
       * macOS and Linux: Version 3.10 to 3.13
       * Windows: Version 3.10 to 3.12
     * [uv](https://docs.astral.sh/uv/getting-started/installation/)
     * Sufficient infrastructure:
       * Minimum: Dual-core CPU and 2 GB RAM
       * Recommended: Multi-core CPU and at least 4 GB RAM
  2. Create a virtual environment with [uv](https://docs.astral.sh/uv/pip/environments).

Need help with virtual environments?

Virtual environments ensure Langflow is installed in an isolated, fresh environment. To create a new virtual environment, do the following.

     * Linux or macOS
     * Windows

     1. Navigate to where you want your virtual environment to be created, and then create it with :

Replace with a name for your virtual environment.

     2. Start the virtual environment:

Your shell's prompt changes to display that you're currently working in a virtual environment:

     3. To deactivate the virtual environment and return to your regular shell, type .

When activated, the virtual environment temporarily modifies your variable to prioritize packages installed within the virtual environment. To avoid conflicts with other projects, it's a good idea to deactivate your virtual environment when you're done working in it.

To delete the virtual environment, type . This completely removes the virtual environment directory and its contents.

     1. Navigate to where you want your virtual environment to be created, and create it with .

Replace with a name for your virtual environment.

     2. Start the virtual environment:

Your shell's prompt changes to display that you're currently working in a virtual environment:

     3. To deactivate the virtual environment and return to your regular shell, type .

When activated, the virtual environment temporarily modifies your variable to prioritize packages installed within the virtual environment. To avoid conflicts with other projects, it's a good idea to deactivate your virtual environment when you're done working in it.

To delete the virtual environment, type . This completely removes the virtual environment directory and its contents.

  3. In your virtual environment, install Langflow:

To install a specific version of the Langflow package by adding the required version to the command, such as .

Reinstall or upgrade Langflow

To reinstall Langflow and all of its dependencies, run .

To upgrade Langflow to the latest version, run . However, the Langflow team recommends taking steps to backup your existing installation before you upgrade Langflow. For more information, see [Prepare to upgrade](/release-notes#prepare-to-upgrade).

  4. Start Langflow:

It can take a few minutes for Langflow to start.

  5. To confirm that a local Langflow instance is running, navigate to the default Langflow URL .

  6. Create your first flow with the [Quickstart](/get-started-quickstart).

For upgrade information, see the [Release notes](/release-notes).

For information about optional dependency groups and support for custom dependencies to extend Langflow OSS functionality, see [Install custom dependencies](/install-custom-dependencies).

## Next steps​

  * [Quickstart](/get-started-quickstart): Build and run your first flow in minutes.
  * [Build flows](/concepts-flows): Learn about building flows.
  * [Troubleshoot Langflow](/troubleshoot): Get help with common Langflow install and startup issues.

  * Install and run Langflow Desktop
  * Install and run Langflow with Docker
  * Install and run the Langflow OSS Python package
  * Next steps