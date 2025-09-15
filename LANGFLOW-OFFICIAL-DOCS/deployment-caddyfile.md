# Deploy Langflow on a remote server | Langflow Documentation

Learn how to deploy Langflow on your own remote server with secure web access. This guide walks you through setting up Langflow on a remote server using [Docker](https://docs.docker.com/) and configuring secure web access with [Caddy](https://caddyserver.com/docs/).

## Prerequisites​

  * A server with a dual-core CPU and at least 2 GB of RAM. This example uses [Hetzner cloud](https://www.hetzner.com/) for hosting. Your deployment may vary.

## Connect to your remote server with SSH​

  1. Create an SSH key. This key allows you to connect to your server remotely. Replace with the email address you want to associate with the SSH key.

  2. In your terminal, follow the instructions to create your SSH key pair. This creates both a private and public key. To copy the public key from your terminal, enter the following command:

  3. In your remote server, add the SSH key you copied in the previous step. For example, if you are using a Hetzner cloud server, click **Server** , and then select **SSH keys** to add an SSH key.

  4. To connect to your server with SSH, enter the following command.

Replace the following:

     * : The path to your private SSH key file that matches the public key you added to your server
     * : Your server's IP address
  5. When prompted for a key fingerprint, type . The terminal output indicates if the connection succeeds or fails. The following response was returned after connecting to a Hetzner cloud server:

## Deploy Langflow on your server​

Now that your local machine is connected to your remote server with SSH, you can install Docker, create a file, and serve it publicly with a reverse proxy, such as Caddy.

  1. Install Docker on your server. Since this example server is an Ubuntu server, it can install snap packages. If you aren't using Ubuntu or you prefer a different installation method, see the [official Docker installation guide](https://docs.docker.com/get-started/get-docker/) for instructions for your operating system.

  2. Create a file called , and then open it in a text editor:

The following example defines the Langflow service from the image and a Caddy service to expose Langflow through a reverse proxy.

tip

The [host-langflow](https://github.com/datastax/host-langflow) repository offers pre-built copies of this and , if you prefer to fork the repository to your server.

  3. Add the following values to , and then save the file.

  4. Create a file called .

  5. Add the following values to , and then save the file. The Caddyfile configures Caddy to listen on port 80, and forward all incoming requests to port 80 to the Langflow service at port 7860.

  6. To deploy your server, run . When the message appears, Langflow is running and accessible internally at inside the Docker network.

  7. To access your Langflow server over the public internet, navigate to your server's public IP address, such as . This address uses HTTP because HTTPS isn't enabled yet.

  8. Recommended: Enable HTTPS:

     1. Modify your domain's A record to point to your server's IP address. For example:

     2. Stop your server.

     3. Modify your Caddyfile to include port so Caddy can forward both HTTP (port 80) and HTTPS (port 443) requests to the Langflow service:

     4. Start your server.

When users visit your domain, Caddy recognizes the incoming traffic and automatically routes it to your server with a secure, encrypted connection.

  9. To exit your SSH session, type .

## See also​

To package your local flows into a custom Docker image, see [Containerize a Langflow application](/develop-application).

For a step-by-step guide to deploying Langflow, including deployments to [fly.io](https://fly.io/) and [Flightcontrol.dev](https://www.flightcontrol.dev/), see [How to Host Langflow Anywhere](https://www.youtube.com/watch?v=q4qt5hSnte4).

  * Prerequisites
  * Connect to your remote server with SSH
  * Deploy Langflow on your server
  * See also