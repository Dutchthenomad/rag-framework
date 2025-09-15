# xAI | Langflow Documentation

[Bundles](/components-bundle-components) contain custom components that support specific third-party integrations with Langflow.

This page describes the components that are available in the **xAI** bundle.

For more information about xAI features and functionality used by xAI components, see the [xAI documentation](https://x.ai/).

## xAI text generation​

The **xAI** component generates text using xAI models like [Grok](https://x.ai/grok).

It can output either a **Model Response** ([](/data-types#message)) or a **Language Model** ([](/data-types#languagemodel)).

Use the **Language Model** output when you want to use an xAI model as the LLM for another LLM-driven component, such as an **Agent** or **Smart Function** component.

For more information, see [**Language Model** components](/components-models).

### xAI text generation parameters​

Some parameters are hidden by default in the visual editor. You can modify all parameters through the **Controls** in the [component's header menu](/concepts-components#component-menus).

Name| Type| Description  
---|---|---  
max_tokens| Integer| Input parameter. Maximum number of tokens to generate. Set to for unlimited. Range: .  
model_kwargs| Dictionary| Input parameter. Additional keyword arguments for the model.  
json_mode| Boolean| Input parameter. If true, outputs JSON regardless of passing a schema.  
model_name| String| Input parameter. The xAI model to use. Default: .  
base_url| String| Input parameter. Base URL for API requests. Default: .  
api_key| SecretString| Input parameter. Your xAI API key for authentication.  
temperature| Float| Input parameter. Controls randomness in the output. Range: . Default: .  
seed| Integer| Input parameter. Controls reproducibility of the job.  
  
  * xAI text generation
    * xAI text generation parameters