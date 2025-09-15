# Configure an external PostgreSQL database | Langflow Documentation

Langflow's default database is [SQLite](https://www.sqlite.org/docs.html), but you can configure Langflow to use PostgreSQL instead.

This guide walks you through setting up an external database for Langflow by replacing the default SQLite connection string with PostgreSQL, both in local and containerized environments.

In this configuration, all structured application data from Langflow, including flows, message history, and logs, is instead managed by PostgreSQL. PostgreSQL is better suited for production environments due to its robust support for concurrent users, advanced data integrity features, and scalability. Langflow can more efficiently handle multiple users and larger workloads by using PostgreSQL as the database.

## Prerequisites​

  * A [PostgreSQL](https://www.pgadmin.org/download/) database

## Connect Langflow to a local PostgreSQL database​

  1. If Langflow is running, stop Langflow with `Ctrl+C`.

  2. Find your PostgreSQL database's connection string in the format .

The hostname in your connection string depends on how you're running PostgreSQL:

     * If you're running PostgreSQL directly on your machine, use .
     * If you're running PostgreSQL in Docker Compose, use the service name, such as .
     * If you're running PostgreSQL in a separate Docker container with , use the container's IP address or network alias.
     * If you're running a cloud-hosted PostgreSQL, your provider will share your connection string, which includes a username and password.
  3. Create a Langflow file:

You can use the [](https://github.com/langflow-ai/langflow/blob/main/.env.example) file in the Langflow repository as a template for your own file.

  4. In your file, set to your PostgreSQL connection string:

  5. Save your changes, and then start Langflow with your file:

  6. In Langflow, run any flow to create traffic.

  7. Inspect your PostgreSQL database's tables and activity to verify that new tables and traffic were created after you ran a flow.

## Deploy Langflow and PostgreSQL containers with docker-compose.yml​

Launching Langflow and PostgreSQL containers in the same Docker network ensures proper connectivity between services. For an example, see the [](https://github.com/langflow-ai/langflow/blob/main/docker_example/docker-compose.yml) file in the Langflow repository.

The configuration in the example also sets up persistent volumes for both Langflow and PostgreSQL data. Persistent volumes map directories inside of containers to storage on the host machine, so data persists through container restarts.

Docker Compose creates an isolated network for all services defined in . This ensures that the services can communicate with each other using their service names as hostnames, such as in the database URL. In contrast, if you run PostgreSQL separately with , it launches in a different network than the Langflow container, and this prevents Langflow from connecting to PostgreSQL using the service name.

To start the Langflow and PostgreSQL services with the example Docker Compose file, navigate to the directory, and then run . If you're using a different file, run the command from the same directory as your file.

## Deploy multiple Langflow instances with a shared PostgreSQL database​

To configure multiple Langflow instances that share the same PostgreSQL database, modify your file to include multiple Langflow services.

This example populates the values in with values from your Langflow file. This approach means you only have to manage deployment variables in one file, instead of copying values across multiple files.

  1. Update your file with values for your PostgreSQL database:

  2. Reference these variables in your . For example:

  3. Deploy the file with . You can access the first Langflow instance at , and the second Langflow instance at .

  4. To confirm both instances are using the same database, run the command to start in your PostgreSQL container. Your container name may vary.

  5. Query the database for active connections:

  6. Examine the query results for multiple connections with different values, for example and . Since each Langflow instance runs in its own container on the Docker network, using different incoming IP addresses confirms that both instances are actively connected to the PostgreSQL database.

  7. To quit psql, type .

## See also​

  * [Langflow database guide for enterprise DBAs](/enterprise-database-guide)
  * [Memory management options](/memory)
  * [Logs](/logging)

  * Prerequisites
  * Connect Langflow to a local PostgreSQL database
  * Deploy Langflow and PostgreSQL containers with docker-compose.yml
  * Deploy multiple Langflow instances with a shared PostgreSQL database
  * See also