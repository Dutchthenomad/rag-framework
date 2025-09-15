# Install custom dependencies | Langflow Documentation

Langflow provides optional dependency groups and support for custom dependencies to extend Langflow functionality. This guide covers how to add dependencies for different Langflow installations, including Langflow Desktop and Langflow OSS.

The Langflow codebase uses two files to manage dependencies, with one for and one for :

  * The package is managed by the root level , and it includes end-user features and main application code, such as Langchain and OpenAI.
  * The package is managed at , and it includes core infrastructure, such as the FastAPI web framework.

## Install custom dependencies in Langflow Desktop​

To add dependencies to Langflow Desktop, add an entry for the package to the application's file:

  * On macOS, the file is located at .
  * On Windows, the file is located at .

Add each dependency to on its own line in the format , such as .

Restart Langflow Desktop to install the dependencies.

If you need to change or uninstall custom dependencies, edit the file, and then restart Langflow Desktop.

## Install custom dependencies in Langflow OSS​

To install your own custom dependencies in your Langflow environment, add them with your package manager.

If you're working within a cloned Langflow repository, add dependencies with because there is already a file for uv to reference:

### Install optional dependency groups​

Langflow OSS provides optional dependency groups that extend its functionality.

These dependencies are listed in the [pyproject.toml](https://github.com/langflow-ai/langflow/blob/main/pyproject.toml#L194) file under .

Install dependency groups using pip's syntax. For example, to install Langflow with the dependency group, enter the following command:

To install multiple extras, use commas to separate each dependency group:

### Use a virtual environment to test custom dependencies​

When testing locally, use a virtual environment to isolate your dependencies and prevent conflicts with other Python projects.

For example, if you want to experiment with with Langflow:

If you're working within a cloned Langflow repository, add dependencies with to reference the existing files:

The commands automatically update the file in the appropriate location.

## Add dependencies to the Langflow codebase​

When contributing to the Langflow codebase, you might need to add dependencies to Langflow.

Langflow uses a workspace with two packages, each with different types of dependencies.

To add a dependency to the package, run from the project root. For example:

Dependencies can be added to the package as regular dependencies at or optional dependencies at .

To add a dependency to the package, navigate to and run:

To add a development dependency for testing, linting, or debugging, navigate to and run:

Dependencies can be added to the package as regular dependencies at , development dependencies at , or optional dependencies at .

You can optionally use instead of :

Alternatively, you can add these dependencies manually to the appropriate file:

Or as an optional dependency in the main package:

Or as a development dependency in the base package:

## See also​

  * [Containerize a Langflow application](/develop-application)
  * [Create custom Python components](/components-custom-components)
  * [**Docling** bundle](/integrations-docling)

  * Install custom dependencies in Langflow Desktop
  * Install custom dependencies in Langflow OSS
    * Install optional dependency groups
    * Use a virtual environment to test custom dependencies
  * Add dependencies to the Langflow codebase
  * See also