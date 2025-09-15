# Deploy the Langflow development environment on Kubernetes | Langflow Documentation

The [Langflow integrated development environment (IDE) Helm chart](https://github.com/langflow-ai/langflow-helm-charts/tree/main/charts/langflow-ide) is designed to provide a complete environment for developers to create, test, and debug their flows. It includes both the Langflow API and visual editor.

## Prerequisites​

  * A [Kubernetes](https://kubernetes.io/docs/setup/) cluster
  * [kubectl](https://kubernetes.io/docs/tasks/tools/#kubectl)
  * [Helm](https://helm.sh/docs/intro/install/)

## Prepare a Kubernetes cluster​

This example uses [Minikube](https://minikube.sigs.k8s.io/docs/start/), but you can use any Kubernetes cluster.

  1. Create a Kubernetes cluster on Minikube:

  2. Set to use Minikube:

## Install the Langflow IDE Helm chart​

  1. Add the repository to Helm, and then update it:

  2. Install Langflow with the default options in the namespace:

  3. Check the status of the pods:

## Access the Langflow IDE​

Enable local port forwarding to access Langflow from your local machine:

  1. Make the Langflow API accessible from your local machine at port 7860:

  2. Make the visual editor accessible from your local machine at port 8080:

Now you can do the following:

  * Access the Langflow API at .
  * Access the visual editor at .

## Modify your Langflow IDE deployment​

You can modify the Langflow IDE Helm chart's [](https://github.com/langflow-ai/langflow-helm-charts/blob/main/charts/langflow-ide/values.yaml) file to customize your deployment. The following sections describe some common modifications.

If you need to set secrets, Kubernetes secrets are recommended.

### Deploy a different Langflow version​

The Langflow IDE Helm chart deploys the latest Langflow version by default.

To specify a different Langflow version, set the and values to your preferred version. For example:

### Use external storage for the Langflow database​

The Langflow IDE Helm chart uses the default Langflow database configuration, specifically a SQLite database stored in a local persistent disk.

If you want to use an [external PostgreSQL database](/configuration-custom-database), use chart or to configure the database connection in .

  * postgresql
  * externalDatabase

Use the built-in PostgreSQL chart:

If you don't want to use the built-in PostgreSQL chart, set to , and then configure the database connection in :

### Configure scaling​

To configure scaling for the Langflow IDE Helm chart deployment, you must set (horizontal scaling) and (vertical scaling) for both the and .

If your flows rely on a shared state, such as [built-in chat memory](/memory), you must also set up a shared database when scaling horizontally.

## See also​

  * [Best practices for Langflow on Kubernetes](/deployment-prod-best-practices)
  * [Deploy the Langflow production environment on Kubernetes](/deployment-kubernetes-prod)
  * [Langflow Helm Charts repository](https://github.com/langflow-ai/langflow-helm-charts)

  * Prerequisites
  * Prepare a Kubernetes cluster
  * Install the Langflow IDE Helm chart
  * Access the Langflow IDE
  * Modify your Langflow IDE deployment
    * Deploy a different Langflow version
    * Use external storage for the Langflow database
    * Configure scaling
  * See also