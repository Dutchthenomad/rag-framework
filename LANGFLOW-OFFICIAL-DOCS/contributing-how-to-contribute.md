# Contribute to Langflow | Langflow Documentation

This guide is intended to help you start contributing to Langflow. As an open-source codebase in a rapidly developing field, Langflow welcomes contributions, whether it be in the form of a new feature, improved infrastructure, or better documentation.

To contribute code or documentation to Langflow, follow the pull request guide.

## Langflow services overview​

This overview will help you understand how to set up your development environment.

Langflow consists of two main services:

  * Frontend: A React/TypeScript application that provides the user interface.
  * Backend: A Python/FastAPI service that handles API requests.

During development, the frontend and backend services run separately on different ports:

  * Frontend development server: (with hot reload).
  * Backend API server: .

When you install Langflow as an end user, the backend serves the frontend internally, making both services available on a single port ( by default).

## Install Langflow from source​

Install Langflow from source by forking the repository and setting up your development environment.

### Prerequisites​

  * [uv](https://docs.astral.sh/uv/getting-started/installation/) version 0.4 or later
  * [Node.js](https://nodejs.org/en/download/package-manager)
  * [Make](https://www.gnu.org/software/make/#documentation) (Linux and macOS only)

### Clone the Langflow repository​

  1. Fork the [Langflow GitHub repository](https://github.com/langflow-ai/langflow).

  2. Add the new remote to your local repository on your local machine:

Replace the following:

  * : A name for your fork of the repository
  * : Your Git username

### Run Langflow from source​

You can run Langflow from source after cloning the repository, even if you aren't contributing to the codebase. This builds the frontend and serves it through the backend on port .

The instructions below are for running Langflow from source. For development with hot reload, see Set up development environment.

Run from source on macOS/Linux

In your terminal, navigate to the root of the Langflow directory, and then run .

This command does the following:

  * Installs frontend and backend dependencies
  * Builds the frontend static files
  * Starts the application with default settings

The Langflow frontend is served at .

Run from source with Windows CMD

To run Langflow from source on Windows, you can use the Langflow repository's included scripts, or run the commands in the terminal.

Do one of the following:

  * To install and run Langflow with the included Windows Batch file, navigate to the directory, and then run the file.

  * To run Langflow from the Windows Command Line:

    1. Build the frontend static files:

    2. Copy the contents of the built directory to .

    3. Start Langflow:

The Langflow frontend is served at .

Run from source with PowerShell

To run Langflow from source on Windows, you can use the Langflow repository's included scripts, or run the commands in the terminal.

Do one of the following:

  * To install and run Langflow with the included scripts, navigate to the directory, and then run the file.

  * To run Langflow from a PowerShell terminal:

    1. Build the frontend static files:

    2. Copy the contents of the built directory to .

    3. Start Langflow:

The Langflow frontend is served at .

### Set up your Langflow development environment​

This section is for contributors who want to develop and test code changes with hot reload enabled.

If you just want to run Langflow locally without making code changes, see Run Langflow from source.

  * Linux or macOS
  * Windows

  1. Set up the Langflow development environment:

This command sets up the development environment by doing the following:

     * Checking for uv and npm.
     * Installing backend and frontend dependencies.
     * Installing pre-commit hooks.
  2. Run the backend and frontend in separate terminals for development:

The and commands automatically install dependencies, so you don't need to run install commands separately.

The frontend is served at and the backend at .

  3. Optional: Install pre-commit hooks to help keep your changes clean and well-formatted.

With pre-commit hooks installed, you must use instead of directly.

installs pre-commit hooks automatically, or you can run the following command to install them manually:

  4. To test your changes before pushing commits, run , , and . To run all tests, including coverage, unit, and integration, tests, run .

Since Windows doesn't include , building and running Langflow from source uses and .

To set up the Langflow development environment, run the frontend and backend in separate terminals:

  1. To run the frontend development server with hot reload, run the following commands:

  2. In a separate terminal, run the following command to run the backend:

The frontend is served at and the backend at . This setup preserves hot reload for frontend development, with no need to copy build files after every edit.

### Troubleshoot frontend build issues​

If you encounter frontend build problems or are upgrading from an older version of Langflow, run once.

This command cleans the build cache and rebuilds everything from scratch, which resolves most frontend-related issues when switching between versions.

### Debug​

The repo includes a file for debugging the backend in VSCode, which is faster than debugging with Docker Compose.

For more information, see the [VSCode documentation](https://code.visualstudio.com/docs/debugtest/debugging#_start-a-debugging-session).

### Additional contribution guides​

  * [Contribute bundles](/contributing-bundles)
  * [Contribute components](/contributing-components)
  * [Contribute tests](/contributing-component-tests)
  * [Contribute templates](/contributing-templates)

## Contribute documentation​

The documentation is built using [Docusaurus](https://docusaurus.io/) and written in [Markdown](https://docusaurus.io/docs/markdown-features). For style guidance, see the [Google Developer Documentation Style Guide](https://developers.google.com/style).

  1. Install [Node.js](https://nodejs.org/en/download/package-manager) and [Yarn](https://yarnpkg.com/)

  2. Fork the [Langflow GitHub repository](https://github.com/langflow-ai/langflow).

  3. Add the new remote to your local repository on your local machine:

Replace the following:

     * : A name for your fork of the repository
     * : Your Git username
  4. From the root of your local Langflow fork, change to the directory:

If you're using a dev container, run the documentation build from outside the container on your host terminal, not from within the dev container workspace. The documentation build may not work properly when run inside the dev container.

  5. Install dependencies and start a local Docusaurus static site with hot reload:

The documentation is served at .

  6. To edit and create content, work with the files in the directory.

Create new files in format.

Navigation is defined in .

Most pages use a for shorthand cross-referencing, rather than supplying the full or relative directory path. For example, if a page has a of , you can link to it with from any other page.

  7. Recommended: After making some changes, run to build the site locally with more robust logging. This can help you find broken links before creating a PR.

## Open a pull request​

To submit a pull request, do the following:

  1. Open a new GitHub pull request with your patch against the branch.
  2. Ensure the PR title follows semantic commit conventions. For example, features are and fixes are .

Some additional guidance on pull request titles:

  * Ensure the pull request description clearly describes the problem and solution. If the PR fixes an issue, include a link to the fixed issue in the PR description with .
  * Pull request titles appear in Langflow's release notes, so they should explain what the PR does as explicitly as possible.
  * Pull requests should strive to fix one thing **only** , and should contain a good description of what is being fixed.

  3. A Langflow maintainer will review your pull request and may request changes, so ensure you pay attention to your PRs. Thanks for your contribution!

For more information, see the [Python Developer's Guide](https://devguide.python.org/getting-started/pull-request-lifecycle/index.html#making-good-commits).

  * Langflow services overview
  * Install Langflow from source
    * Prerequisites
    * Clone the Langflow repository
    * Run Langflow from source
    * Set up your Langflow development environment
    * Troubleshoot frontend build issues
    * Debug
    * Additional contribution guides
  * Contribute documentation
  * Open a pull request