# Foundry Toolbox ਕੀ ਹੈ?

**ਵਿਕਲਪਿਕ – ਕਲਾਉਡ ਲੋੜੀਂਦਾ ਹੈ.** ਇਹ ਪਾਠ ਮੁਫ਼ਤ ਸ਼ੁਰੂਆਤੀ ਟਰੈਕ ਤੋਂ ਬਾਹਰ ਹੈ।

**ਪੱਧਰ:** ਦਰਮਿਆਨਾ; ਵਿਕਲਪਿਕ। **ਯੋਜਨਾਬੱਧ ਸਮਾਂ:** ਲਈ 15 ਮਿੰਟ
ਜੇ ਤੁਹਾਡੇ ਕੋਲ ਪਹਿਲਾਂ ਹੀ toolbox ਹੈ ਤਾਂ ਅਮਲੀ ਕਦਮਾਂ ਲਈ, ਅਤੇ
ਪੜ੍ਹਨ ਸਮੇਤ 30–45 ਮਿੰਟ। **ਪੂਰਵ-ਲੋੜ:** [ਕਲਾਇੰਟ ਬਣਾਓ](../02-client/README.md),
[ਸਰਵਰ ਦੀ ਜਾਂਚ ਅਤੇ ਡੀਬੱਗ ਕਰੋ](../13-mcp-inspector/README.md), ਅਤੇ
[Toolkit ਬਨਾਮ Toolbox ਬਨਾਮ bridge](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**ਵਿਕਲਪਿਕ ਰਾਹ:** ਬਾਅਦ [ਸਰਵਰ ਦੀ ਜਾਂਚ ਅਤੇ ਡੀਬੱਗ ਕਰੋ](../13-mcp-inspector/README.md);
ਫਿਰ ਵਾਪਸ ਜਾਓ [ਸਿੱਖਣ ਦੇ ਰਾਹ 'ਤੇ](../README.md#your-learning-path).

> [!WARNING]
> **Azure ਲੋੜੀਂਦਾ ਹੈ (ਭੁਗਤਾਨਯੋਗ ਸਰੋਤ).** ਤੁਹਾਨੂੰ ਇੱਕ Azure subscription, ਇੱਕ
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> toolbox ਵਾਲਾ project, ਅਤੇ ਇੱਕ ਤੈਨਾਤ ਕੀਤਾ model ਚਾਹੀਦਾ ਹੈ। ਇਹ ਸਰੋਤ ਮੌਜੂਦ ਰਹਿਣ ਦੌਰਾਨ
> ਪੈਸੇ ਲਗ ਸਕਦੇ ਹਨ। ਜੇ ਤੁਸੀਂ ਮੁਫ਼ਤ ਸ਼ੁਰੂਆਤੀ ਟਰੈਕ ਕਰ ਰਹੇ ਹੋ ਤਾਂ ਇਹ ਪਾਠ ਛੱਡ ਦਿਓ;
> ਕੋਰਸ ਦਾ ਅੱਗੇ ਵਾਲਾ ਕੋਈ ਹਿੱਸਾ ਇਸ 'ਤੇ ਨਿਰਭਰ ਨਹੀਂ ਕਰਦਾ।

<!-- Separate callouts. -->

> ਇਹ ਪਾਠ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ਹੋਸਟ ਕੀਤੇ endpoint ਬਾਰੇ ਚੇਤਾਵਨੀ:** ਇਹ ਨਿਸ਼ਾਨਾ ਇਸ ਕੋਰਸ ਦੇ ਸਥਾਨਕ code ਅਤੇ
tooling 'ਤੇ ਲਾਗੂ ਹੁੰਦਾ ਹੈ, Microsoft ਦੀ ਹੋਸਟ ਕੀਤੀ ਸੇਵਾ 'ਤੇ ਨਹੀਂ। ਇਹ ਪਾਠ ਇਹ ਤਸਦੀਕ ਨਹੀਂ ਕਰਦਾ ਕਿ ਹੋਸਟ ਕੀਤਾ MCP
Foundry Toolbox endpoint ਕਿਹੜਾ revision ਵਰਤਦਾ ਹੈ, ਅਤੇ ਕੋਰਸ ਨੇ ਉਸ endpoint ਦੀ
ਜਾਂਚ ਇਸ ਦੇ ਖ਼ਿਲਾਫ਼ ਨਹੀਂ ਕੀਤੀ `2026-07-28`। ਕਿਸੇ ਵੀ `2026-07-28`
ਵਿਹਾਰ 'ਤੇ ਭਰੋਸਾ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ, ਵੇਖੋ
[Foundry Toolbox ਦਸਤਾਵੇਜ਼](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
ਅਤੇ ਉਹ protocol version ਜਿਸ 'ਤੇ ਤੁਹਾਡਾ ਕਲਾਇੰਟ ਅਸਲ ਵਿੱਚ ਸਹਿਮਤ ਹੁੰਦਾ ਹੈ;
[ਕਦਮ 3 ਦੀ script](#step-3-list-tools-with-python) ਇਸਨੂੰ ਦਿਖਾਉਂਦੀ ਹੈ। ਤਰੱਕੀ ਇੱਥੇ ਦਰਜ ਕਰੋ
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## ਮੁਕੰਮਲ ਹੋਣ 'ਤੇ ਸਾਫ਼-ਸਫ਼ਾਈ ਕਰੋ

ਇਹ ਪਾਠ ਸਿਰਫ਼ toolbox ਤੋਂ ਪੜ੍ਹਦਾ ਹੈ, ਇਸ ਲਈ ਕੋਈ ਸਰੋਤ ਨਹੀਂ ਬਣਾਉਂਦਾ। ਜੇ ਤੁਸੀਂ
ਸਿਰਫ਼ ਇਸ ਪਾਠ ਲਈ toolbox ਜਾਂ project ਬਣਾਇਆ ਹੈ, ਤਾਂ ਬਾਅਦ ਵਿੱਚ ਇਸਨੂੰ ਮਿਟਾ ਦਿਓ ਤਾਂ ਜੋ
ਇਸ ਲਈ ਭੁਗਤਾਨ ਕਰਨਾ ਬੰਦ ਹੋ ਜਾਵੇ:

1. ਆਪਣੇ shell ਤੋਂ access token ਹਟਾਓ (ਵੇਖੋ [ਕਦਮ 1](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` PowerShell ਵਿੱਚ, ਜਾਂ `unset TOKEN` bash ਵਿੱਚ।
2. ਇਸ ਨਾਲ toolbox ਮਿਟਾਓ
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` 1.25 ਜਾਂ ਇਸ ਤੋਂ ਬਾਅਦ ਦੇ ਵਰਜਨ ਅਤੇ `microsoft.foundry` extension)ਨਾਲ, ਜਾਂ ਇਸਨੂੰ ਮਿਟਾਓ
   Foundry Toolkit ਵਿੱਚ Toolboxes ਟੈਬ ਤੋਂ:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   toolbox ਮਿਟਾਉਣ ਤੋਂ ਬਾਅਦ, ਇਸ ਦਾ endpoint ਕੰਮ ਕਰਨਾ ਬੰਦ ਕਰ ਦਿੰਦਾ ਹੈ।
3. ਜੇ ਤੁਸੀਂ ਸਿਰਫ਼ ਇਸ ਪਾਠ ਲਈ resource group ਬਣਾਇਆ ਹੈ, ਤਾਂ Azure portal ਵਿੱਚ resource
   group ਮਿਟਾਓ, ਜਾਂ ਇਹ ਕਮਾਂਡ ਚਲਾਓ `azd down` project ਫੋਲਡਰ ਤੋਂ ਜਿਸ ਨੇ
   ਇਸਨੂੰ ਬਣਾਇਆ ਸੀ। `azd down` ਇਸ resource group ਵਿੱਚਲੀ ਹਰ ਚੀਜ਼ ਨੂੰ ਸਦਾ ਲਈ ਮਿਟਾ ਦਿੰਦਾ ਹੈ,
   ਇਸ ਲਈ ਇਸਨੂੰ ਸਾਂਝੇ ਜਾਂ ਮੌਜੂਦਾ project 'ਤੇ ਨਾ ਚਲਾਓ। ਵੇਖੋ
   [ਸਰੋਤਾਂ ਦੀ ਸਾਫ਼-ਸਫ਼ਾਈ ਕਰੋ](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## ਤੁਸੀਂ ਕੀ ਸਿੱਖੋਗੇ

ਇਸ ਪਾਠ ਦੇ ਅੰਤ ਤੱਕ, ਤੁਸੀਂ ਇਹ ਕਰ ਸਕੋਗੇ:

- ਸਮਝਾ ਸਕੋਗੇ ਕਿ Foundry toolbox ਕੀ ਹੈ ਅਤੇ ਇਹ ਕਿਹੜੀਆਂ tool ਕਿਸਮਾਂ ਨੂੰ ਇਕੱਠਾ ਕਰ ਸਕਦਾ ਹੈ।
- ਦੱਸ ਸਕੋਗੇ ਕਿ agents toolbox ਨਾਲ ਕਿਵੇਂ ਜੁੜਦੇ ਹਨ।
- Microsoft Entra ID ਨਾਲ ਸਾਈਨ ਇਨ ਕਰਕੇ MCP Inspector ਨਾਲ toolbox ਦੇ tools ਦੀ ਸੂਚੀ ਵੇਖ ਸਕੋਗੇ
  ਅਤੇ Python MCP client ਨਾਲ ਵੀ।
- ਸਮਝਾ ਸਕੋਗੇ ਕਿ ਕਿਉਂ `require_approval=always` ਆਪਣੇ ਆਪ ਕਿਸੇ tool call ਨੂੰ ਨਹੀਂ ਰੋਕਦਾ।

## Toolkit, Toolbox ਅਤੇ bridge ਵੱਖ-ਵੱਖ ਚੀਜ਼ਾਂ ਹਨ

**Foundry Toolkit** ਇੱਕ VS Code extension ਹੈ। **Foundry Toolbox** ਇੱਕ ਪ੍ਰਬੰਧਿਤ
Foundry project ਵਿੱਚ MCP endpoint ਹੈ; ਇਸ ਪਾਠ ਵਿੱਚ ਇਸੇ ਬਾਰੇ ਹੈ।
**MCP bridge** ਵਿੱਚ [ਪਾਠ 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
ਇੱਕ ਕੋਰਸ ਪੈਟਰਨ ਹੈ ਜਿਸ ਵਿੱਚ ਤੁਹਾਡਾ ਆਪਣਾ code MCP tools ਨੂੰ agent ਤੱਕ ਪਹੁੰਚਾਉਂਦਾ ਹੈ। ਵੇਖੋ
ਇਹ [ਤੁਲਨਾ ਸਾਰਣੀ](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) ਅਤੇ
ਸ਼ਬਦਾਵਲੀ [ਵਿੱਚ](../../00-Introduction/glossary.md#foundry-toolbox).

## toolbox ਕੀ ਹੈ?

ਇੱਕ [toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
tools ਦਾ ਚੁਣਿਆ ਹੋਇਆ ਸਮੂਹ ਹੈ, ਜਿਸਨੂੰ Foundry **ਇੱਕ MCP-ਅਨੁਕੂਲ
endpoint**. ਰਾਹੀਂ ਉਪਲਬਧ ਕਰਾਉਂਦਾ ਹੈ। ਤੁਸੀਂ ਇਸਨੂੰ Foundry project ਵਿੱਚ ਇੱਕ ਵਾਰ ਬਣਾਉਂਦੇ ਹੋ, ਅਤੇ ਪਹੁੰਚ ਵਾਲਾ ਕੋਈ ਵੀ agent ਜਾਂ MCP client
ਇਸ ਦੇ tools ਲੱਭ ਕੇ ਵਰਤ ਸਕਦਾ ਹੈ। ਹਰ tool ਦੇ credentials
project connections ਵਿੱਚ ਰਹਿੰਦੇ ਹਨ, ਤੁਹਾਡੇ agent ਦੇ code ਵਿੱਚ ਨਹੀਂ।

toolbox ਵਿੱਚ ਹਰ ਤਬਦੀਲੀ ਇੱਕ ਅਬਦਲਣਯੋਗ **version**. ਪਹਿਲਾ version
ਬਣ ਜਾਂਦਾ ਹੈ `default_version`; ਬਾਅਦ ਵਾਲੇ versions ਨੂੰ agents ਵੱਲੋਂ
ਵੇਖੇ ਜਾਣ ਤੋਂ ਪਹਿਲਾਂ promote ਕਰਨਾ ਲਾਜ਼ਮੀ ਹੈ।

### toolbox ਵਿੱਚ ਜੋੜੀਆਂ ਜਾ ਸਕਣ ਵਾਲੀਆਂ tool ਕਿਸਮਾਂ

ਇਸ ਮੁਤਾਬਕ [ਸਮਰਥਿਤ tools ਦੀ ਸੂਚੀ](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
ਇੱਕ toolbox ਇਹਨਾਂ ਨੂੰ ਇਕੱਠਾ ਕਰ ਸਕਦਾ ਹੈ:

- [MCP servers](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  ਜਿਨ੍ਹਾਂ ਵਿੱਚ ਸ਼ਾਮਲ ਹਨ [connector namespaces ਰਾਹੀਂ ਚੱਲਣ ਵਾਲੇ ਪ੍ਰਬੰਧਿਤ MCP servers](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**ਪੂਰਵ-ਝਲਕ**)
- [OpenAPI tools](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [Agent-to-agent (A2A) tools](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [Web search](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search), code interpreter, file search, browser
  automation, Fabric IQ, Work IQ ਅਤੇ reminder tool
- [Tool search](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  ਜੋ ਜੋੜਦਾ ਹੈ `tool_search` ਅਤੇ `call_tool` ਵੱਡੇ toolboxes ਲਈ ਸਹਾਇਕ tools
- [Skills](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**ਪੂਰਵ-ਝਲਕ**)

ਕੁਝ agent tools toolbox ਵਿੱਚ ਨਹੀਂ ਜੋੜੇ ਜਾ ਸਕਦੇ, ਜਿਨ੍ਹਾਂ ਵਿੱਚ ਸ਼ਾਮਲ ਹੈ
[function calling](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
ਹਰ tool ਕਿਸਮ ਹਰ ਖੇਤਰ ਜਾਂ ਹਰ model ਨਾਲ ਉਪਲਬਧ ਨਹੀਂ ਹੁੰਦੀ।

## toolbox agents ਨਾਲ ਕਿਵੇਂ ਜੁੜਦਾ ਹੈ

toolbox ਇੱਕ MCP server ਹੈ ਜਿਸ ਤੱਕ Streamable HTTP ਰਾਹੀਂ ਪਹੁੰਚਿਆ ਜਾਂਦਾ ਹੈ। ਕਾਲ ਕਰਨ ਵਾਲੇ ਭੇਜਦੇ ਹਨ
Microsoft Entra bearer token, scope ਲਈ `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*ਪਾਠਕ ਵਿਕਲਪ:* agent ਜਾਂ MCP client Entra
token ਨਾਲ ਇੱਕ toolbox endpoint ਨੂੰ MCP ਬੇਨਤੀਆਂ ਭੇਜਦਾ ਹੈ। toolbox ਹਰ call ਨੂੰ ਸੰਬੰਧਿਤ
MCP server, OpenAPI tool, A2A agent ਜਾਂ built-in tool ਤੱਕ ਪਹੁੰਚਾਉਂਦਾ ਹੈ, ਅਤੇ
ਇਸ ਲਈ project ਦੇ connections ਵਿੱਚ ਸਟੋਰ ਕੀਤੇ credentials ਵਰਤਦਾ ਹੈ।

ਜੁੜਨ ਦੇ ਆਮ ਤਰੀਕੇ:

- **ਹੋਸਟ ਕੀਤੇ agents** Microsoft ਵੱਲੋਂ ਸੰਭਾਲੀਆਂ ਜਾਂਦੀਆਂ
  [Python ਅਤੇ .NET integrations](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (ਵੇਖੋ [ਹੋਸਟ ਕੀਤੇ agents](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** ਦੇ ਨਾਲ [Foundry Toolbox ਨੂੰ LangChain ਨਾਲ ਵਰਤੋ](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **ਕੋਈ ਵੀ MCP client**, ਜਿਵੇਂ MCP Inspector ਜਾਂ ਇਸ
  ਪਾਠ ਵਿੱਚ Python client, ਇਹ ਜਾਂਚਣ ਲਈ ਕਿ toolbox ਕਿਹੜੇ tools ਦਿਖਾਉਂਦਾ ਹੈ।

toolbox ਦੇ ਦੋ [endpoint ਪੈਟਰਨ ਹਨ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| ਭੂਮਿਕਾ | Endpoint | ਇਸ ਦੀ ਵਰਤੋਂ |
| --- | --- | --- |
| ਉਪਭੋਗਤਾ | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | agents ਨੂੰ ਜੋੜੋ; ਹਮੇਸ਼ਾ `default_version` |
| ਵਿਕਾਸਕਾਰ | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | promote ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਕਿਸੇ ਖ਼ਾਸ version ਦੀ ਜਾਂਚ ਕਰੋ |

`{project_endpoint}` ਇਸ ਤਰ੍ਹਾਂ ਦਿਸਦਾ ਹੈ
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### ਮਨਜ਼ੂਰੀ ਦੇਣਾ ਤੁਹਾਡੇ agent ਦਾ ਕੰਮ ਹੈ

toolbox ਕਿਸੇ tool ਨੂੰ `require_approval=always`ਵਜੋਂ ਨਿਸ਼ਾਨਬੱਧ ਕਰ ਸਕਦਾ ਹੈ। endpoint **ਨਹੀਂ
ਰੋਕਦਾ** `tools/call` ਉਸ tool ਲਈ: agent ਫਿਰ ਵੀ ਕਿਸੇ ਦੀ
ਪੁੱਛੇ ਬਿਨਾਂ ਇਸਨੂੰ ਕਾਲ ਕਰ ਸਕਦਾ ਹੈ। ਤੁਹਾਡੇ agent ਦੇ ਆਪਣੇ code ਨੂੰ ਵਰਤੋਂਕਾਰ ਨੂੰ tool ਦਾ ਨਾਮ ਅਤੇ
ਦਲੀਲਾਂ ਦਿਖਾਉਣੀਆਂ, ਹਾਂ ਦੀ ਉਡੀਕ ਕਰਨੀ, ਅਤੇ ਉਸ ਤੋਂ ਬਾਅਦ ਹੀ call ਕਰਨੀ ਚਾਹੀਦੀ ਹੈ। ਸਿਰਫ਼ system prompt
ਇਸਨੂੰ ਲਾਗੂ ਨਹੀਂ ਕਰਦਾ। ਵੇਖੋ
[tool ਦੀ ਮਨਜ਼ੂਰੀ ਲਾਗੂ ਕਰੋ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
ਮਨਜ਼ੂਰੀ ਸੰਬੰਧੀ ਹਦਾਇਤਾਂ [ਆਪਣੇ client ਵਿੱਚ LLM ਜੋੜੋ](../03-llm-client/README.md),
ਅਤੇ typed-`yes` ਮਨਜ਼ੂਰੀ
[ਪਾਠ 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

tools ਦੀ ਸੂਚੀ ਵੇਖਣ ਨਾਲ ਉਹ ਚੱਲਦੇ ਨਹੀਂ। ਇਸ ਪਾਠ ਦੀਆਂ ਉਦਾਹਰਨਾਂ ਸਿਰਫ਼ tools ਦੀ ਸੂਚੀ ਵੇਖਦੀਆਂ ਹਨ।

## ਸ਼ੁਰੂ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ

ਤੁਹਾਨੂੰ ਇਹ ਚਾਹੀਦਾ ਹੈ:

- ਮੌਜੂਦਾ Foundry project ਜਿਸ ਵਿੱਚ ਪਹਿਲਾਂ ਹੀ toolbox ਹੋਵੇ। ਬਣਾਉਣ ਲਈ, ਇਹਨਾਂ ਹਦਾਇਤਾਂ ਦੀ ਪਾਲਣਾ ਕਰੋ
  [toolbox ਬਣਾਓ ਅਤੇ ਪ੍ਰਬੰਧਿਤ ਕਰੋ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  ਜਾਂ [toolbox ਦੀ ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- project 'ਤੇ **Foundry User** ਭੂਮਿਕਾ
  ([ਪੂਰਵ-ਲੋੜਾਂ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- ਇਹ [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  ਇਸ project ਦੇ ਮਾਲਕ tenant ਵਿੱਚ `az login` ਸਾਈਨ ਇਨ ਹੋਇਆ ਹੋਵੇ।
- MCP Inspector ਲਈ Node.js 26.14.0 LTS, ਅਤੇ Python client ਲਈ Python 3.13।

### toolbox endpoint ਪ੍ਰਾਪਤ ਕਰੋ

ਵਰਤੋ **ਉਪਭੋਗਤਾ ਵਾਲਾ** endpoint। ਇਹਨਾਂ ਵਿੱਚੋਂ ਕੋਈ ਇੱਕ ਤਰੀਕਾ ਵਰਤੋ:

- VS Code ਵਿੱਚ, ਚੁਣੋ **Foundry Toolkit** Activity Bar ਵਿੱਚ।
  **My Resources**, ਹੇਠਾਂ ਆਪਣਾ project ਫੈਲਾਓ, ਫਿਰ **Tools**. ਟੈਬ 'ਤੇ **Toolboxes**
  Endpoint URL **ਕਾਲਮ ਵਿੱਚ ਦਿੱਤੀ ਕੀਮਤ ਕਾਪੀ ਕਰੋ।** ਕਾਲਮ ਵਿੱਚ।
- ਜਾਂ ਚਲਾਓ `azd ai toolbox show <toolbox-name>` ਅਤੇ ਉੱਪਰ ਦਿੱਤੇ
  ਉਪਭੋਗਤਾ ਪੈਟਰਨ ਤੋਂ URL ਬਣਾਓ।

ਇਸਨੂੰ ਇੱਕ environment variable ਵਿੱਚ ਰੱਖੋ। PowerShell ਵਿੱਚ:

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

bash ਵਿੱਚ:

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## ਕਦਮ 1: ਸਾਈਨ ਇਨ ਕਰੋ ਅਤੇ token ਲਵੋ

Inspector ਨੂੰ bearer token ਚਾਹੀਦਾ ਹੈ। Foundry ਲਈ ਥੋੜ੍ਹੇ ਸਮੇਂ ਲਈ ਵਰਤਿਆ ਜਾਣ ਵਾਲਾ Entra token ਲਵੋ ਅਤੇ
ਇਸਨੂੰ environment variable ਵਿੱਚ ਰੱਖੋ। URL ਵਿੱਚ ਕਦੇ ਵੀ token ਨਾ ਪਾਓ।

PowerShell:

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

bash:

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> token ਨੂੰ password ਵਾਂਗ ਸੰਭਾਲੋ। ਇਸਨੂੰ ਨਾ ਦਿਖਾਓ, ਨਾ ਸਾਂਝਾ ਕਰੋ ਅਤੇ ਨਾ ਹੀ commit ਕਰੋ।
> ਕਮਾਂਡ ਲਾਈਨ 'ਤੇ ਲਿਖੇ tokens shell history ਜਾਂ process
> ਸੂਚੀਆਂ ਵਿੱਚ ਆ ਸਕਦੇ ਹਨ, ਇਸ ਲਈ ਕੰਮ ਮੁਕੰਮਲ ਹੋਣ 'ਤੇ variable ਸਾਫ਼ ਕਰੋ (ਵੇਖੋ
> [ਸਾਫ਼-ਸਫ਼ਾਈ ਕਰੋ](#clean-up-when-you-finish)).

## ਕਦਮ 2: MCP Inspector ਨਾਲ tools ਦੀ ਸੂਚੀ ਵੇਖੋ

toolbox ਦੇ ਖ਼ਿਲਾਫ਼ ਪਿੰਨ ਕੀਤੀ Inspector CLI ਚਲਾਓ। ਇਹ ਭੇਜਦਾ ਹੈ `tools/list` ਅਤੇ
ਨਤੀਜਾ ਦਿਖਾਉਂਦਾ ਹੈ।

PowerShell:

```powershell
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli `
  --transport http --server-url "$env:TOOLBOX_ENDPOINT" `
  --header "Authorization: Bearer $env:TOKEN" `
  --method tools/list --format json
```

bash:

```bash
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli \
  --transport http --server-url "$TOOLBOX_ENDPOINT" \
  --header "Authorization: Bearer $TOKEN" \
  --method tools/list --format json
```

ਨਤੀਜੇ ਵਿੱਚ ਹਰ tool ਕੋਲ ਇੱਕ `name`, ਇੱਕ `description`, ਇੱਕ `inputSchema`, ਅਤੇ,
toolbox tools ਲਈ, ਇੱਕ `_meta.tool_configuration.require_approval` ਕੀਮਤ ਹੁੰਦੀ ਹੈ।
Inspector ਦਿਖਾਉਂਦੇ ਸਮੇਂ ਸੰਵੇਦਨਸ਼ੀਲ headers ਨੂੰ ਲੁਕਾ ਦਿੰਦਾ ਹੈ। Inspector ਦੇ ਹੋਰ
ਵਿਕਲਪਾਂ ਲਈ ਵੇਖੋ [ਸਰਵਰ ਦੀ ਜਾਂਚ ਅਤੇ ਡੀਬੱਗ ਕਰੋ](../13-mcp-inspector/README.md).

## ਕਦਮ 3: Python ਨਾਲ tools ਦੀ ਸੂਚੀ ਵੇਖੋ

ਇਹ [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) script ਇਸ ਨਾਲ ਸਾਈਨ ਇਨ ਕਰਦੀ ਹੈ
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
ਜੋ ਤੁਹਾਡਾ `az login` session ਦੁਬਾਰਾ ਵਰਤਦਾ ਹੈ। ਇਹ toolbox ਨਾਲ ਜੁੜਦੀ ਹੈ, ਹਰ
tool ਦੀ ਸੂਚੀ ਲੈਂਦੀ ਹੈ, ਅਤੇ ਹਰ tool ਦਾ ਨਾਮ, ਮਨਜ਼ੂਰੀ ਸੈਟਿੰਗ ਅਤੇ ਵੇਰਵਾ ਦਿਖਾਉਂਦੀ ਹੈ। ਇਹ ਕਦੇ ਵੀ
ਕਿਸੇ tool ਨੂੰ ਕਾਲ ਨਹੀਂ ਕਰਦੀ ਅਤੇ token ਨਹੀਂ ਦਿਖਾਉਂਦੀ।

ਇੱਥੋਂ `16-foundry-toolbox/python` ਫੋਲਡਰ:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

script ਪੜ੍ਹਦੀ ਹੈ `TOOLBOX_ENDPOINT` environment ਤੋਂ। ਤੁਸੀਂ ਇਸ ਦੀ ਥਾਂ ਕਾਪੀ ਕਰ ਸਕਦੇ ਹੋ
`.env.example` ਵਿੱਚ `.env` ਅਤੇ ਉੱਥੇ endpoint ਪੇਸਟ ਕਰ ਸਕਦੇ ਹੋ; `.env` ਨੂੰ
Git ਵੱਲੋਂ ਅਣਡਿੱਠਾ ਕੀਤਾ ਜਾਂਦਾ ਹੈ। ਜੇ variable ਮੌਜੂਦ ਨਾ ਹੋਵੇ, ਤਾਂ script ਸਾਈਨ ਇਨ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਰੁਕ ਜਾਂਦੀ ਹੈ।

script ਦਾ ਮੁੱਖ ਹਿੱਸਾ token ਨੂੰ header ਵਜੋਂ ਭੇਜਦਾ ਹੈ ਅਤੇ tools ਮੰਗਦਾ ਹੈ:

```python
from mcp import Client
from mcp.client.streamable_http import create_mcp_http_client, streamable_http_client


async def list_tools(endpoint: str, token: str):
    headers = {"Authorization": f"Bearer {token}"}
    async with create_mcp_http_client(headers=headers) as http:
        transport = streamable_http_client(endpoint, http_client=http)
        async with Client(transport, mode="auto") as client:
            result = await client.list_tools()
            return client.protocol_version, result.tools
```

`mode="auto"` ਕਲਾਇੰਟ ਨੂੰ ਪੁਰਾਣਾ connection handshake ਵਰਤਣ ਦਾ ਵਿਕਲਪ ਦਿੰਦਾ ਹੈ, ਜਦੋਂ
ਕਿਸੇ server ਨੂੰ ਇਸ ਦੀ ਲੋੜ ਹੋਵੇ। script ਉਹ protocol version ਦਿਖਾਉਂਦੀ ਹੈ ਜਿਸ 'ਤੇ ਕਲਾਇੰਟ ਅਸਲ ਵਿੱਚ
ਸਹਿਮਤ ਹੋਇਆ, ਤਾਂ ਜੋ ਤੁਸੀਂ ਵੇਖ ਸਕੋ ਕਿ ਤੁਹਾਡੇ toolbox ਨੇ ਕੀ ਵਰਤਿਆ।

ਉਦਾਹਰਨ ਆਉਟਪੁੱਟ (ਸਿਰਫ਼ ਸਮਝਾਉਣ ਲਈ; ਤੁਹਾਡੇ tool ਨਾਂ, version ਅਤੇ ਵੇਰਵੇ
ਵੱਖਰੇ ਹੋਣਗੇ):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

ਜੇ `send_email` ਨੂੰ ਕਿਸੇ agent ਵੱਲੋਂ ਵਰਤਿਆ ਜਾਂਦਾ, ਤਾਂ agent ਦੇ code ਨੂੰ
ਇਸਨੂੰ ਕਾਲ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਵਰਤੋਂਕਾਰ ਤੋਂ ਪੁੱਛਣਾ ਪੈਂਦਾ।

## ਹੋਰ ਭਾਸ਼ਾਵਾਂ

Microsoft toolbox integrations ਸਿਰਫ਼ **Python ਅਤੇ .NET** ਲਈ ਸੰਭਾਲਦਾ ਹੈ, ਇਸ ਲਈ ਇਸ
ਪਾਠ ਵਿੱਚ TypeScript, Java ਜਾਂ Rust ਦੇ ਨਮੂਨੇ ਸ਼ਾਮਲ ਨਹੀਂ ਹਨ। ਕਿਸੇ ਹੋਰ ਭਾਸ਼ਾ ਤੋਂ toolbox ਨੂੰ ਕਾਲ ਕਰਨ ਲਈ, ਤੁਸੀਂ ਇੱਕ ਸਧਾਰਨ MCP Streamable HTTP client ਵਰਤੋਗੇ, ਆਪਣਾ
Entra token ਲਵੋਗੇ, ਅਤੇ
ਲਈ `https://ai.azure.com/.default`ਹੋਸਟ ਕੀਤੇ agent ਦਾ
runtime contract ਖ਼ੁਦ ਲਾਗੂ ਕਰੋਗੇ
([ਹੋਸਟ ਕੀਤੇ agent ਨਾਲ toolbox ਵਰਤੋ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
ਹੋਰ ਭਾਸ਼ਾਵਾਂ ਦੇ ਨਮੂਨੇ ਤਦੋਂ ਬਣਾਉਣ ਦੀ ਯੋਜਨਾ ਹੈ ਜਦੋਂ ਇਹ ਬਿਨਾਂ
custom sign-in code ਦੇ ਦਿਖਾਇਆ ਜਾ ਸਕੇ।

## ਸਮੱਸਿਆ-ਨਿਵਾਰਣ

| ਲੱਛਣ | ਕੀ ਜਾਂਚਣਾ ਹੈ |
| --- | --- |
| HTTP 401 | token ਦੀ ਮਿਆਦ ਮੁੱਕ ਗਈ ਹੈ ਜਾਂ ਗਲਤ scope ਵਰਤਿਆ ਗਿਆ ਹੈ। ਇਸ ਲਈ ਨਵਾਂ token ਲਵੋ `https://ai.azure.com/.default`. |
| HTTP 403 | ਪਹੁੰਚ ਦੀਆਂ ਦੋ ਜਾਂਚਾਂ ਹੁੰਦੀਆਂ ਹਨ: ਤੁਹਾਡੀ ਪਛਾਣ ਵੱਲੋਂ toolbox ਨੂੰ ਕਾਲ ਕਰਨਾ, ਅਤੇ toolbox ਵੱਲੋਂ ਹਰ downstream tool ਨੂੰ ਕਾਲ ਕਰਨਾ। ਪਹਿਲਾਂ project, version ਅਤੇ ਆਪਣੀ ਭੂਮਿਕਾ ਜਾਂਚੋ; ਵੇਖੋ [Toolbox authentication](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| ਕੋਈ tools ਨਹੀਂ, ਜਾਂ ਉਮੀਦ ਤੋਂ ਘੱਟ ਹਨ | toolbox ਦਾ ਨਾਮ ਜਾਂਚੋ ਅਤੇ ਯਕੀਨੀ ਬਣਾਓ ਕਿ default version ਵਿੱਚ tools ਹਨ। MCP, A2A ਜਾਂ OpenAPI tools ਲਈ, ਉਨ੍ਹਾਂ ਦੇ connections ਅਤੇ permissions ਜਾਂਚੋ। Built-in tools ਦੀ provisioning ਹਾਲੇ ਚੱਲ ਰਹੀ ਹੋ ਸਕਦੀ ਹੈ; ਕੁਝ ਸਕਿੰਟ ਉਡੀਕੋ ਅਤੇ ਫਿਰ ਕੋਸ਼ਿਸ਼ ਕਰੋ। |
| ਨਵੇਂ ਵਰਜਨ ਦੇ ਟੂਲ ਦਿਖਾਈ ਨਹੀਂ ਦਿੰਦੇ | ਕੰਜ਼ਿਊਮਰ ਐਂਡਪੌਇੰਟ ਸਿਰਫ਼ ਡਿਫਾਲਟ ਵਰਜਨ ਨੂੰ ਸਰਵ ਕਰਦਾ ਹੈ। [ਵਰਜਨ ਨੂੰ ਪ੍ਰਮੋਟ ਕਰੋ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default), ਜਾਂ ਡਿਵੈਲਪਰ ਐਂਡਪੌਇੰਟ ਨਾਲ ਇਸਦੀ ਜਾਂਚ ਕਰੋ। |
| ਹੋਰ ਕੁਝ | ਇਸਦਾ ਪਾਲਣ ਕਰੋ [ਸਮੱਸਿਆ-ਨਿਵਾਰਣ ਕਰੋ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) ਅਤੇ [ਖੋਜ ਦੀਆਂ ਨਾਕਾਮੀਆਂ ਦਾ ਨਿਦਾਨ ਕਰੋ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures). ਸਹਾਇਤਾ ਲਈ ਬੇਨਤੀਆਂ ਵਿੱਚ ਕਦੇ ਵੀ ਟੋਕਨ ਸ਼ਾਮਲ ਨਾ ਕਰੋ। |

## ਆਪਣੀ ਸਮਝ ਜਾਂਚੋ

1. ਪ੍ਰਬੰਧਿਤ MCP ਐਂਡਪੌਇੰਟ ਕਿਹੜਾ ਹੈ: Foundry Toolkit ਜਾਂ Foundry Toolbox?
   *Foundry Toolbox। Foundry Toolkit VS Code ਐਕਸਟੈਂਸ਼ਨ ਹੈ.*
2. ਇੱਕ ਟੂਲ ਨੂੰ ਚਿੰਨ੍ਹਿਤ ਕੀਤਾ ਗਿਆ ਹੈ `require_approval=always`. ਕੀ ਟੂਲਬਾਕਸ ਕਿਸੇ
   `tools/call` ਨੂੰ ਅਸਵੀਕਾਰ ਕਰੇਗਾ ਜਿਸਨੂੰ ਕਿਸੇ ਨੇ ਮਨਜ਼ੂਰੀ ਨਹੀਂ ਦਿੱਤੀ? *ਨਹੀਂ। ਤੁਹਾਡੇ ਏਜੰਟ ਦੇ ਕੋਡ ਨੂੰ ਵਰਤੋਂਕਾਰ ਤੋਂ
   ਪਹਿਲਾਂ.*
3. ਏਜੰਟਾਂ ਵਿੱਚ ਕੰਜ਼ਿਊਮਰ ਐਂਡਪੌਇੰਟ ਕਿਉਂ ਵਰਤਣਾ ਚਾਹੀਦਾ ਹੈ? *ਇਹ ਹਮੇਸ਼ਾ ਡਿਫਾਲਟ
   ਵਰਜਨ ਨੂੰ ਸਰਵ ਕਰਦਾ ਹੈ, ਇਸ ਲਈ ਤੁਸੀਂ ਏਜੰਟ ਦਾ ਕੋਡ ਬਦਲੇ ਬਿਨਾਂ ਨਵਾਂ ਵਰਜਨ ਪ੍ਰਮੋਟ ਕਰ ਸਕਦੇ ਹੋ.*

## ਸਾਰ ਅਤੇ ਅਗਲਾ ਕਦਮ

ਇੱਕ Foundry toolbox ਕਈ ਕਿਸਮਾਂ ਦੇ ਟੂਲਾਂ ਨੂੰ ਇੱਕ MCP ਐਂਡਪੌਇੰਟ ਦੇ ਪਿੱਛੇ ਰੱਖਦਾ ਹੈ, ਅਤੇ ਇਸ ਵਿੱਚ ਸਾਈਨ ਇਨ ਕੀਤਾ ਹੋਇਆ ਹੈ
Microsoft Entra ID ਨਾਲ। ਤੁਸੀਂ Inspector ਅਤੇ Python ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਇਸਦੇ ਟੂਲਾਂ ਦੀ ਸੂਚੀ ਬਣਾਈ
ਉਨ੍ਹਾਂ ਵਿੱਚੋਂ ਕੋਈ ਵੀ ਚਲਾਏ ਬਿਨਾਂ। ਯਾਦ ਰੱਖੋ ਕਿ [ਸਾਫ਼-ਸਫ਼ਾਈ ਕਰੋ](#clean-up-when-you-finish),
ਫਿਰ ਵਾਪਸ ਜਾਓ [ਸਿੱਖਣ ਦੇ ਮਾਰਗ 'ਤੇ](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->