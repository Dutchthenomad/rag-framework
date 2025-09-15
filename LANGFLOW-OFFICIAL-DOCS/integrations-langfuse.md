# Langfuse | Langflow Documentation

[Langfuse](https://langfuse.com) is an open-source platform for LLM observability. It provides tracing and monitoring capabilities for AI applications, helping developers debug, analyze, and optimize their AI systems. Langfuse integrates with various tools and frameworks, including workflow builders and runtimes like Langflow.

This guide explains how to configure Langflow to collect [tracing](https://langfuse.com/docs/tracing) data about your flow executions and automatically send the data to Langfuse.

## Prerequisites​

  * An account in a [Langfuse Cloud](https://cloud.langfuse.com) or [Langfuse self-hosted](https://langfuse.com/self-hosting) instance
  * A [running Langflow server](/get-started-installation) with a [flow](/concepts-flows) that you want to trace

tip

If you need a flow to test the Langfuse integration, see the [Langflow quickstart](/get-started-quickstart).

## Set Langfuse credentials as environment variables​

  1. Create a set of [Langfuse API keys](https://langfuse.com/faq/all/where-are-langfuse-api-keys).

  2. Copy the following API key information:

     * Secret Key
     * Public Key
     * Host URL
  3. Set your Langfuse project credentials as environment variables in the same environment where you run Langflow.

In the following examples, replace , , and with your API key details from Langfuse.

     * Linux or macOS
     * Windows

These commands set the environment variables in a Linux or macOS terminal session:

These commands set the environment variables in a Windows command prompt session:

## Start Langflow and view traces in Langfuse​

  1. Start Langflow in the same environment where you set the Langfuse environment variables:

  2. Run a flow.

Langflow automatically collects and sends tracing data about the flow execution to Langfuse.

  3. View the collected data in your [Langfuse dashboard](https://langfuse.com/docs/analytics/overview).

Langfuse also provides a [public live trace example dashboard](https://cloud.langfuse.com/project/cm0nywmaa005c3ol2msoisiho/traces/f016ae6d-4527-43f5-93ba-9d78388cd3d9).

## Disable Langfuse tracing​

To disable the Langfuse integration, remove the Langfuse environment variables, and then restart Langflow.

## Run Langfuse and Langflow with Docker Compose​

As an alternative to the previous setup, particularly for self-hosted Langfuse, you can run both services with Docker Compose.

  1. Create a set of [Langfuse API keys](https://langfuse.com/faq/all/where-are-langfuse-api-keys).

  2. Copy the following API key information:

     * Secret Key
     * Public Key
     * Host URL
  3. Add your Langflow credentials to your Langflow file in the section.

The following example is based on the [example ](https://github.com/langflow-ai/langflow/blob/main/docker_example/docker-compose.yml).

  4. Start the Docker container:

  5. To confirm Langfuse is connected to your Langflow container, run the following command:

If there is an error, make sure you have set the environment variable in your terminal session.

Output similar to the following indicates success:

## See also​

  * [Langfuse GitHub repository](https://github.com/langfuse/langfuse)

  * Prerequisites
  * Set Langfuse credentials as environment variables
  * Start Langflow and view traces in Langfuse
  * Disable Langfuse tracing
  * Run Langfuse and Langflow with Docker Compose
  * See also