# Deploy the Langflow production environment on Kubernetes | Langflow Documentation

The [Langflow runtime Helm chart](https://github.com/langflow-ai/langflow-helm-charts/blob/main/charts/langflow-runtime) is tailored for deploying applications in a production environment. It is focused on stability, performance, isolation, and security to ensure that applications run reliably and efficiently.

important

For security reasons, the default Langflow runtime Helm chart sets [](https://github.com/langflow-ai/langflow-helm-charts/blob/main/charts/langflow-runtime/values.yaml#L46). This setting prevents modifications to the container's root filesystem at runtime, which is a recommended security measure in production environments.

If is disabled (false), it degrades your deployment's security posture. Only disable this setting if you understand the security implications and you have implemented other security measures.

For more information, see the [Kubernetes documentation](https://kubernetes.io/docs/tasks/configure-pod-container/security-context/).

## Prerequisites​

  * A [Kubernetes](https://kubernetes.io/docs/setup/) server
  * [kubectl](https://kubernetes.io/docs/tasks/tools/#kubectl)
  * [Helm](https://helm.sh/docs/intro/install/)

## Install the Langflow runtime Helm chart​

  1. Add the repository to Helm:

  2. Install the Langflow app with the default options in the namespace.

     * Install chart with custom image
     * Install chart and download flow

If you have a [custom image with packaged flows](/deployment-docker#package-your-flow-as-a-docker-image), you can deploy Langflow by overriding the default [](https://github.com/langflow-ai/langflow-helm-charts/blob/main/charts/langflow-runtime/values.yaml) with the flag:

Install the chart and download flows from a URL with the flag:

If your shell requires escaping square brackets, modify the path as needed. For example, .

  3. Check the status of the pods:

## Access the Langflow runtime​

  1. Get your service name:

The service name is your release name suffixed by . For example, if you used , then the service name is .

  2. Enable port forwarding to access Langflow from your local machine:

  3. Confirm you can access the API by calling :

A successful request returns a list of flows.

  4. Run a packaged flow. The following example gets the first flow ID from the flows list, and then runs the flow:

## Configure secrets and environment variables​

Use the section of the Langflow runtime Helm chart's [](https://github.com/langflow-ai/langflow-helm-charts/blob/main/charts/langflow-runtime/values.yaml) file to define environment variables for your Langflow deployment. This includes built-in [Langflow environment variables](/environment-variables), as well as [global variables](/configuration-global-variables) used by your flows.

Langflow can source global variables from your runtime environment, such as Kubernetes secrets referenced in . For example, the Langflow runtime Helm chart's [example flow JSON](https://raw.githubusercontent.com/langflow-ai/langflow-helm-charts/refs/heads/main/examples/flows/basic-prompting-hello-world.json) uses a global variable that is a secret. If you want to run this flow in your Langflow deployment on Kubernetes, you need to include the secret in your runtime configuration.

tip

When you export flows as JSON files, it's recommended to omit secrets. Whether or not a secret is included depends on how you declare the secret in your flow and whether you use the **Save with my API keys** option. For more information, see [Import and export flows](/concepts-flows-import).

### Set secrets​

Kubernetes secrets are the recommended way to store sensitive values and credentials.

Use to reference a Kubernetes secret in :

Create and set secrets with and 

You can use and commands to create and set secrets:

  1. Create a secret:

  2. Verify the secret exists:

The result is encrypted.

  3. Upgrade the Helm release to use the secret:

Escape square brackets if required by your shell.

### Set the log level and other configuration variables​

For non-sensitive variables, such as , you can set the value directly in :

## Configure scaling​

Use and in the Langflow runtime Helm chart's [](https://github.com/langflow-ai/langflow-helm-charts/blob/main/charts/langflow-runtime/values.yaml) file to configure scaling:

  * **Horizontal scaling** : Use to set the number of replicas for your Langflow deployment.

  * **Vertical scaling** : Use the section to adjust pod resources depending on your application's needs.

## See also​

  * [Best practices for Langflow on Kubernetes](/deployment-prod-best-practices)
  * [Langflow Helm Charts repository](https://github.com/langflow-ai/langflow-helm-charts)

  * Prerequisites
  * Install the Langflow runtime Helm chart
  * Access the Langflow runtime
  * Configure secrets and environment variables
    * Set secrets
    * Set the log level and other configuration variables
  * Configure scaling
  * See also