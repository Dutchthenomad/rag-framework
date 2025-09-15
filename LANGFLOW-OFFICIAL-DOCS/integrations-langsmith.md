# LangSmith | Langflow Documentation

LangSmith is a full-lifecycle DevOps service from LangChain that provides monitoring and observability. To integrate with Langflow, add your LangChain API key and configuration as Langflow environment variables, and then start Langflow.

  1. Obtain your LangChain API key from [https://smith.langchain.com](https://smith.langchain.com/)

  2. Set the following environment variables in your Langflow file, replacing and with your own values:

Alternatively, you can export the environment variables in your terminal instead of adding them to the file:

  3. Restart Langflow with your modified file or from the terminal where you set your environment variables:

If you set the environment variables in your terminal, you can omit . However, Langflow can source environment variables from _and_ your terminal. For more information, see [Langflow environment variables](/environment-variables).

  4. Run a flow in Langflow to generate some activity.

  5. View the LangSmith dashboard for monitoring and observability.