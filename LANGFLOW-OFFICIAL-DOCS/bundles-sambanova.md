# SambaNova | Langflow Documentation

[Bundles](/components-bundle-components) contain custom components that support specific third-party integrations with Langflow.

This page describes the components that are available in the **SambaNova** bundle.

For more information about SambaNova features and functionality used by SambaNova components, see the [SambaNova Cloud documentation](https://cloud.sambanova.ai/).

## SambaNova text generation​

This component generates text using SambaNova LLMs.

It can output either a **Model Response** ([](/data-types#message)) or a **Language Model** ([](/data-types#languagemodel)).

Use the **Language Model** output when you want to use a SambaNova model as the LLM for another LLM-driven component, such as an **Agent** or **Smart Function** component.

For more information, see [**Language Model** components](/components-models).

### SambaNova text generation parameters​

Some parameters are hidden by default in the visual editor. You can modify all parameters through the **Controls** in the [component's header menu](/concepts-components#component-menus).

Name| Type| Description  
---|---|---  
sambanova_url| String| Input parameter. Base URL path for API requests. Default: .  
sambanova_api_key| SecretString| Input parameter. Your SambaNova API Key.  
model_name| String| Input parameter. The name of the SambaNova model to use. Options include various Llama models.  
max_tokens| Integer| Input parameter. The maximum number of tokens to generate. Set to 0 for unlimited tokens.  
temperature| Float| Input parameter. Controls randomness in the output. Range: [0.0, 1.0]. Default: 0.07.  
  
  * SambaNova text generation
    * SambaNova text generation parameters