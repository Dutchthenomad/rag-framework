# Integrate NVIDIA NIMs with Langflow | Langflow Documentation

Connect Langflow with NVIDIA NIM on an RTX Windows system with [Windows Subsystem for Linux 2 (WSL2)](https://learn.microsoft.com/en-us/windows/wsl/install) installed.

[NVIDIA NIM (NVIDIA Inference Microservices)](https://docs.nvidia.com/nim/index.html) provides containers to self-host GPU-accelerated inferencing microservices. In this example, you connect a Language Model component in Langflow to a deployed NIM on an **RTX Windows system** with **WSL2**.

For more information on NVIDIA NIM, see the [NVIDIA documentation](https://docs.nvidia.com/nim/index.html).

## Prerequisites​

  * [NVIDIA NIM WSL2 installed](https://docs.nvidia.com/nim/wsl2/latest/getting-started.html)

  * A NIM container deployed according to the model's instructions

Prerequisites vary between models. For example, to deploy the NIM, follow the instructions for **Windows on RTX AI PCs (Beta)** on your [model's deployment overview](https://build.nvidia.com/nv-mistralai/mistral-nemo-12b-instruct/deploy?environment=wsl2.md).

  * Windows 11 build 23H2 or later

  * At least 12 GB of RAM

## Use the NVIDIA NIM in a flow​

To connect the deployed NIM to Langflow, add the **NVIDIA** language model component to a flow:

  1. Create a flow based on the **Basic Prompting** template.
  2. Replace the **OpenAI** model component with the **NVIDIA** component.
  3. In the **NVIDIA** component's **Base URL** field, add the URL where your NIM is accessible. If you followed your model's [deployment instructions](https://build.nvidia.com/nv-mistralai/mistral-nemo-12b-instruct/deploy?environment=wsl2.md), the value is .
  4. In the **NVIDIA** component's **NVIDIA API Key** field, add your NVIDIA API Key.
  5. Select your model from the **Model Name** field.
  6. Open the **Playground** and chat with your **NIM** model.

  * Prerequisites
  * Use the NVIDIA NIM in a flow