# Exa | Langflow Documentation

[Bundles](/components-bundle-components) contain custom components that support specific third-party integrations with Langflow.

This page describes the components that are available in the **Exa** bundle.

## Exa Search​

This component provides an [Exa Search](https://exa.ai/) toolkit for search and content retrieval by a Langflow [**Agent** component](/agents) or [MCP client](/mcp-client).

The output is exclusively [](/data-types#tool).

### Exa Search parameters​

Name| Type| Description  
---|---|---  
Exa Search API Key ()| SecretString| Input parameter. An API key for Exa Search.  
Use Autoprompt ()| Boolean| Input parameter. Whether to use the autoprompt feature. Default: true.  
Search Number of Results ()| Integer| Input parameter. The number of results to return for search. Default: 5.  
Similar Number of Results ()| Integer| Input parameter. The number of similar results to return. Default: 5.  
  
  * Exa Search
    * Exa Search parameters