# Deploy Langflow on Docker | Langflow Documentation

Running applications in Docker containers ensures consistent behavior across different systems and eliminates dependency conflicts.

You can use the Langflow Docker image to start a Langflow container.

This guide demonstrates several ways to deploy Langflow with [Docker](https://docs.docker.com/) and [Docker Compose](https://docs.docker.com/compose/):

  * Quickstart: Start a Langflow container with default values.
  * Use Docker Compose: Clone the Langflow repo, and then use Docker Compose to build the Langflow Docker container. This option provides more control over the configuration, including a persistent PostgreSQL database service, while still using the base Langflow Docker image.
  * Create a custom flow image: Use a Dockerfile to package a flow as a Docker image.
  * Create a custom Langflow image: Use a Dockerfile to package a custom Langflow Docker image that includes your own code, custom dependencies, or other modifications.

## Quickstart: Start a Langflow container with default values​

With Docker installed and running on your system, run the following command:

Then, access Langflow at .

This container runs a pre-built Docker image with default settings. For more control over the configuration, see Clone the repo and run the Langflow Docker container.

## Clone the repo and run the Langflow Docker container​

Cloning the Langflow repository and using Docker Compose gives you more control over your configuration, allowing you to customize environment variables, use a persistent PostgreSQL database service (instead of the default SQLite database), and include custom dependencies.

The default deployment with Docker Compose includes the following:

  * **Langflow service** : Runs the latest Langflow image with PostgreSQL as the database.
  * **PostgreSQL service** : Provides persistent data storage for flows, users, and settings.
  * **Persistent volumes** : Ensures your data survives container restarts.

The complete Docker Compose configuration is available in .

  1. Clone the Langflow repository:

  2. Navigate to the directory:

  3. Run the Docker Compose file:

  4. Access Langflow at .

### Customize your deployment​

You can customize the Docker Compose configuration to fit your specific deployment.

For example, to configure the container's database credentials using a file, do the following:

  1. Create a file with your database credentials in the same directory as :

  2. Modify the file to reference the file for both the and services:

For a complete list of available environment variables, see [Langflow environment variables](/environment-variables).

For more customization options, see Customize the Langflow Docker image with your own code.

## Package your flow as a Docker image​

This section shows you how to create a Dockerfile that builds a Docker image containing your Langflow flow. This approach is useful when you want to distribute a specific flow as a standalone container or deploy it to environments like Kubernetes.

Unlike the previous sections that use pre-built images, this method builds a custom image with your flow embedded inside it.

  1. Create a project directory, and change directory into it.

  2. Add your flow's JSON file to the directory. You can download an example, or use your own:

  3. Create a Dockerfile to build your custom image:

This Dockerfile uses the official Langflow image as the base, creates a directory for your flows, copies your JSON flow files into the directory, and sets the environment variable to tell Langflow where to find the flows.

  4. Build and test your custom image:

  5. Push your image to Docker Hub (optional):

Your custom image now contains your flow and can be deployed anywhere Docker runs. For Kubernetes deployment, see [Deploy the Langflow production environment on Kubernetes](/deployment-kubernetes-prod).

## Customize the Langflow Docker image with your own code​

While the previous section showed how to package a flow with a Docker image, this section shows how to customize the Langflow application itself. This is useful when you need to add custom Python packages or dependencies, modify Langflow's configuration or settings, include custom components or tools, or add your own code to extend Langflow's functionality.

This example demonstrates how to customize the **Message History** component, but the same approach can be used for any code modifications.

To use this custom Dockerfile, do the following:

  1. Create a directory for your custom Langflow setup:

  2. Create the necessary directory structure for your custom code. In this example, Langflow expects to exist in the directory, so you create a directory in that location.

  3. Place your modified file in the directory.

  4. Create a new file named in your directory, and then copy the Dockerfile contents shown above into it.

  5. Build and run the image:

This approach can be adapted for any other components or custom code you want to add to Langflow by modifying the file paths and component names.

  * Quickstart: Start a Langflow container with default values
  * Clone the repo and run the Langflow Docker container
    * Customize your deployment
  * Package your flow as a Docker image
  * Customize the Langflow Docker image with your own code