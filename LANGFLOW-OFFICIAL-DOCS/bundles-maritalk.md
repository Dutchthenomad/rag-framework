# MariTalk | Langflow Documentation

[Bundles](/components-bundle-components) contain custom components that support specific third-party integrations with Langflow.

This page describes the components that are available in the **MariTalk** bundle.

For more information, see the [MariTalk documentation](https://www.maritalk.com/).

## MariTalk text generation​

The **MariTalk** component generates text using MariTalk LLMs.

It can output either a **Model Response** ([](/data-types#message)) or a **Language Model** ([](/data-types#languagemodel)).

Use the **Language Model** output when you want to use a MariTalk model as the LLM for another LLM-driven component, such as an **Agent** or **Smart Function** component.

For more information, see [**Language Model** components](/components-models).

### MariTalk text generation parameters​

Some parameters are hidden by default in the visual editor. You can modify all parameters through the **Controls** in the [component's header menu](/concepts-components#component-menus).

Name| Type| Description  
---|---|---  
max_tokens| Integer| Input parameter. The maximum number of tokens to generate. Set to for unlimited tokens. Default: .  
model_name| String| Input parameter. The name of the MariTalk model to use. Options: , . Default: .  
api_key| SecretString| Input parameter. The MariTalk API Key to use for authentication.  
temperature| Float| Input parameter. Controls randomness in the output. Range: . Default: .  
endpoint_url| String| Input parameter. The MariTalk API endpoint. Default: .  
  
  * MariTalk text generation
    * MariTalk text generation parameters