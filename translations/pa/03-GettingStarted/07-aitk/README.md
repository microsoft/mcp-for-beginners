# Visual Studio Code ਲਈ Microsoft Foundry Toolkit ਨਾਲ ਸਰਵਰ ਦੀ ਵਰਤੋਂ ਕਰਨਾ

ਇਹ ਪਾਠ ਇਸ ਨੂੰ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ਪੱਧਰ:** ਸ਼ੁਰੂਆਤੀ; ਵਿਕਲਪਿਕ। **ਅਨੁਮਾਨਿਤ ਸਮਾਂ:** 45–90 ਮਿੰਟ, ਇਸ ਵਿੱਚ ਸ਼ਾਮਲ ਨਹੀਂ
ਸੈੱਟਅੱਪ। **ਪੂਰਵ-ਲੋੜ:** [ਤੁਹਾਡਾ ਪਹਿਲਾ ਸਰਵਰ](../01-first-server/README.md).

**ਵਿਕਲਪਿਕ ਰਾਹ:** ਤੋਂ ਸ਼ੁਰੂ ਕਰੋ [ਤੁਹਾਡਾ ਪਹਿਲਾ ਸਰਵਰ](../01-first-server/README.md);
ਫਿਰ ਵਾਪਸ ਆਓ [ਸਿੱਖਣ ਦੇ ਰਾਹ ਉੱਤੇ](../README.md#your-learning-path).

ਜਦੋਂ ਤੁਸੀਂ AI ਏਜੰਟ ਬਣਾਉਂਦੇ ਹੋ, ਤਾਂ ਗੱਲ ਸਿਰਫ਼ ਸਮਝਦਾਰ ਜਵਾਬ ਬਣਾਉਣ ਦੀ ਨਹੀਂ ਹੁੰਦੀ; ਆਪਣੇ ਏਜੰਟ ਨੂੰ ਕਾਰਵਾਈ ਕਰਨ ਦੀ ਸਮਰੱਥਾ ਦੇਣਾ ਵੀ ਮਹੱਤਵਪੂਰਨ ਹੈ। ਇੱਥੇ Model Context Protocol (MCP) ਕੰਮ ਆਉਂਦਾ ਹੈ। MCP ਏਜੰਟਾਂ ਲਈ ਬਾਹਰੀ ਟੂਲਾਂ ਅਤੇ ਸੇਵਾਵਾਂ ਤੱਕ ਇਕਸਾਰ ਤਰੀਕੇ ਨਾਲ ਪਹੁੰਚਣਾ ਆਸਾਨ ਬਣਾਉਂਦਾ ਹੈ। ਇਸਨੂੰ ਆਪਣੇ ਏਜੰਟ ਨੂੰ ਅਜਿਹੇ ਟੂਲਬਾਕਸ ਨਾਲ ਜੋੜਨ ਵਾਂਗ ਸਮਝੋ ਜਿਸਦੀ ਇਹ *ਅਸਲ ਵਿੱਚ* ਵਰਤੋਂ ਕਰ ਸਕੇ।
ਇਹ ਸਿਰਫ਼ ਇੱਕ ਉਦਾਹਰਨ ਹੈ, Microsoft Foundry Toolbox ਉਤਪਾਦ ਨਹੀਂ; ਵੇਖੋ
[Toolkit, Toolbox ਅਤੇ bridge ਵਿਚਕਾਰ ਫ਼ਰਕ](#toolkit-vs-toolbox-vs-bridge).

ਮੰਨ ਲਓ ਕਿ ਤੁਸੀਂ ਕਿਸੇ ਏਜੰਟ ਨੂੰ ਆਪਣੇ ਕੈਲਕੁਲੇਟਰ MCP ਸਰਵਰ ਨਾਲ ਜੋੜਦੇ ਹੋ। ਅਚਾਨਕ ਤੁਹਾਡਾ ਏਜੰਟ ਸਿਰਫ਼ “47 ਗੁਣਾ 89 ਕਿੰਨਾ ਹੁੰਦਾ ਹੈ?” ਵਰਗਾ ਪ੍ਰੌਮਪਟ ਮਿਲਣ 'ਤੇ ਗਣਿਤ ਦੇ ਹਿਸਾਬ ਕਰ ਸਕਦਾ ਹੈ—ਤਰਕ ਨੂੰ ਕੋਡ ਵਿੱਚ ਲਿਖਣ ਜਾਂ ਕਸਟਮ APIs ਬਣਾਉਣ ਦੀ ਲੋੜ ਨਹੀਂ।

## ਸੰਖੇਪ ਜਾਣਕਾਰੀ

ਇਸ ਪਾਠ ਵਿੱਚ ਦੱਸਿਆ ਗਿਆ ਹੈ ਕਿ ਕਿਸੇ ਏਜੰਟ ਨੂੰ ਕੈਲਕੁਲੇਟਰ MCP ਸਰਵਰ ਨਾਲ ਕਿਵੇਂ ਜੋੜਨਾ ਹੈ
[Visual Studio Code ਲਈ Microsoft Foundry Toolkit](https://aka.ms/AIToolkit),
ਤਾਂ ਜੋ ਤੁਹਾਡਾ ਏਜੰਟ ਕੁਦਰਤੀ ਭਾਸ਼ਾ ਰਾਹੀਂ ਗਣਿਤ ਦੇ ਹਿਸਾਬ ਕਰ ਸਕੇ।

Microsoft Foundry Toolkit ਜਨਰੇਟਿਵ
AI ਐਪਲੀਕੇਸ਼ਨਾਂ ਦੇ ਵਿਕਾਸ ਅਤੇ ਜਾਂਚ ਨੂੰ ਸਥਾਨਕ ਅਤੇ ਕਲਾਉਡ-ਹੋਸਟ ਕੀਤੇ ਮਾਡਲਾਂ ਨਾਲ ਸੁਚਾਰੂ ਬਣਾਉਂਦਾ ਹੈ।

*ਨੋਟ*: Toolkit ਇਸ ਵੇਲੇ Python ਅਤੇ TypeScript MCP ਟੈਂਪਲੇਟਾਂ ਦਾ ਸਮਰਥਨ ਕਰਦਾ ਹੈ।

## Toolkit, Toolbox ਅਤੇ bridge ਵਿਚਕਾਰ ਫ਼ਰਕ

ਇਹ ਤਿੰਨ ਮਿਲਦੇ-ਜੁਲਦੇ ਨਾਂ ਵੱਖ-ਵੱਖ ਚੀਜ਼ਾਂ ਲਈ ਹਨ
([ਸ਼ਬਦਾਵਲੀ](../../00-Introduction/glossary.md#foundry-toolkit)).

| ਨਾਮ | ਇਹ ਕੀ ਹੈ | ਇਸਦੀ ਵਰਤੋਂ ਕਦੋਂ ਕਰੋ | ਹੋਰ ਜਾਣੋ |
| --- | --- | --- | --- |
| **Foundry Toolkit** | VS Code ਐਕਸਟੈਂਸ਼ਨ, ਇਸ ਪਾਠ ਵਿੱਚ ਵਰਤੀ ਗਈ | ਤੁਸੀਂ ਆਪਣੇ ਐਡੀਟਰ ਵਿੱਚ ਏਜੰਟ ਅਤੇ MCP ਸਰਵਰ ਵਿਕਸਿਤ ਕਰਦੇ ਹੋ | [Toolkit ਦੀ ਸੰਖੇਪ ਜਾਣਕਾਰੀ](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code) |
| **Foundry Toolbox** | Foundry ਪ੍ਰੋਜੈਕਟ ਵਿੱਚ ਕਈ ਟੂਲਾਂ ਲਈ ਪ੍ਰਬੰਧਿਤ MCP ਐਂਡਪੌਇੰਟ: MCP ਸਰਵਰ, OpenAPI, A2A, ਵੈੱਬ ਖੋਜ ਅਤੇ ਹੋਰ | ਕਈ ਏਜੰਟਾਂ ਨੂੰ ਇੱਕ ਨਿਯੰਤਰਿਤ ਐਂਡਪੌਇੰਟ ਦੀ ਲੋੜ ਹੋਵੇ; Azure ਲਾਜ਼ਮੀ ਹੈ (ਭੁਗਤਾਨਯੋਗ ਸਰੋਤ) | [Toolbox ਦੀ ਸੰਖੇਪ ਜਾਣਕਾਰੀ](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview) |
| **MCP bridge** | ਕੋਰਸ ਦਾ ਇੱਕ ਤਰੀਕਾ: ਤੁਹਾਡਾ ਹੋਸਟ ਕੋਡ Foundry ਏਜੰਟ ਨੂੰ ਫੰਕਸ਼ਨ ਟੂਲਾਂ ਵਜੋਂ MCP ਟੂਲ ਦਿੰਦਾ ਹੈ | ਤੁਸੀਂ ਚਾਹੁੰਦੇ ਹੋ ਕਿ ਤੁਹਾਡਾ ਕੋਡ ਹਰ ਕਾਲ ਨੂੰ ਮਨਜ਼ੂਰ ਕਰੇ ਅਤੇ ਚਲਾਏ | [ਪਾਠ 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md) ਅਤੇ [ਫੰਕਸ਼ਨ ਕਾਲਿੰਗ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling) |

Toolkit Toolbox ਲਈ ਸ਼ੁਰੂਆਤੀ ਕੋਡ ਤਿਆਰ ਕਰ ਸਕਦਾ ਹੈ। Toolbox ਦਾ ਕੋਈ ਟੂਲ ਜੇਕਰ
`require_approval=always` ਰੋਕਦਾ ਨਹੀਂ `tools/call`ਨਾਲ ਚਿੰਨ੍ਹਿਤ ਹੋਵੇ, ਤਾਂ ਤੁਹਾਡੇ ਏਜੰਟ ਦੇ ਕੋਡ ਨੂੰ
[ਪਹਿਲਾਂ ਵਰਤੋਂਕਾਰ ਤੋਂ ਪੁੱਛਣਾ ਚਾਹੀਦਾ ਹੈ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

> **ਪ੍ਰੋਟੋਕੋਲ ਬਾਰੇ ਨੋਟ:** MCP 2026-07-28 ਨਾਲ Toolbox ਦੀ ਅਨੁਕੂਲਤਾ ਦੀ
> ਜਾਂਚ ਨਹੀਂ ਕੀਤੀ ਗਈ; ਇਹ ਕੋਰਸ ਅਨੁਕੂਲਤਾ ਬਾਰੇ ਕੋਈ ਦਾਅਵਾ ਨਹੀਂ ਕਰਦਾ। ਇਸਨੂੰ ਇੱਥੇ ਟ੍ਰੈਕ ਕਰੋ
> [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## ਸਿੱਖਣ ਦੇ ਉਦੇਸ਼

ਇਸ ਪਾਠ ਦੇ ਅੰਤ ਤੱਕ, ਤੁਸੀਂ ਇਹ ਕਰ ਸਕੋਗੇ:

- Microsoft Foundry Toolkit ਨਾਲ MCP ਸਰਵਰ ਦੀ ਵਰਤੋਂ ਕਰਨਾ।
- ਏਜੰਟ ਦੀ ਸੰਰਚਨਾ ਕਰਨਾ ਤਾਂ ਜੋ ਇਹ MCP ਸਰਵਰ ਵੱਲੋਂ ਦਿੱਤੇ ਟੂਲਾਂ ਨੂੰ ਖੋਜ ਅਤੇ ਵਰਤ ਸਕੇ।
- ਕੁਦਰਤੀ ਭਾਸ਼ਾ ਰਾਹੀਂ MCP ਟੂਲ ਵਰਤਣਾ।

## ਤਰੀਕਾ

ਉੱਚ ਪੱਧਰ 'ਤੇ ਸਾਨੂੰ ਇਹ ਤਰੀਕਾ ਅਪਣਾਉਣਾ ਹੈ:

- ਇੱਕ ਏਜੰਟ ਬਣਾਓ ਅਤੇ ਉਸਦਾ ਸਿਸਟਮ ਪ੍ਰੌਮਪਟ ਪਰਿਭਾਸ਼ਿਤ ਕਰੋ।
- ਕੈਲਕੁਲੇਟਰ ਟੂਲਾਂ ਵਾਲਾ ਇੱਕ MCP ਸਰਵਰ ਬਣਾਓ।
- Agent Builder ਨੂੰ MCP ਸਰਵਰ ਨਾਲ ਜੋੜੋ।
- ਕੁਦਰਤੀ ਭਾਸ਼ਾ ਰਾਹੀਂ ਏਜੰਟ ਵੱਲੋਂ ਟੂਲ ਵਰਤਣ ਦੀ ਜਾਂਚ ਕਰੋ।

ਵਧੀਆ, ਹੁਣ ਜਦੋਂ ਅਸੀਂ ਕਾਰਜ-ਪ੍ਰਵਾਹ ਸਮਝ ਲਿਆ ਹੈ, ਆਓ MCP ਰਾਹੀਂ ਬਾਹਰੀ ਟੂਲ ਵਰਤਣ ਲਈ ਇੱਕ AI ਏਜੰਟ ਸੰਰਚਿਤ ਕਰੀਏ ਅਤੇ ਇਸ ਦੀਆਂ ਸਮਰੱਥਾਵਾਂ ਵਧਾਈਏ!

## ਪੂਰਵ-ਲੋੜਾਂ

- [Visual Studio Code](https://code.visualstudio.com/)
- [Visual Studio Code ਲਈ Microsoft Foundry Toolkit](https://aka.ms/AIToolkit)
- Python 3.13.17 ਅਤੇ ਮਾਡਲ ਡਿਪਲੌਇਮੈਂਟ ਵਾਲਾ Microsoft Foundry ਪ੍ਰੋਜੈਕਟ।
  ਮਾਡਲ ਲਈ ਬੇਨਤੀਆਂ 'ਤੇ ਖ਼ਰਚਾ ਆ ਸਕਦਾ ਹੈ।

## ਅਭਿਆਸ: ਸਰਵਰ ਦੀ ਵਰਤੋਂ ਕਰਨਾ

ਇਸ ਅਭਿਆਸ ਵਿੱਚ, ਤੁਸੀਂ ਟੂਲਾਂ ਵਾਲਾ ਇੱਕ AI ਏਜੰਟ ਬਣਾਓਗੇ, ਚਲਾਓਗੇ ਅਤੇ ਬਿਹਤਰ ਬਣਾਓਗੇ
Visual Studio Code ਦੇ ਅੰਦਰ MCP ਸਰਵਰ ਤੋਂ, Microsoft Foundry Toolkit ਦੀ ਵਰਤੋਂ ਕਰਕੇ।

### -0- ਪਹਿਲਾਂ ਦਾ ਕਦਮ, Microsoft Foundry GPT-5.1 ਡਿਪਲੌਇਮੈਂਟ ਸ਼ਾਮਲ ਕਰੋ

ਇੱਕ Microsoft Foundry ਸਰੋਤ ਬਣਾਓ, ਡਿਪਲੌਇ ਕਰੋ **GPT-5.1**, ਅਤੇ ਡਿਪਲੌਇਮੈਂਟ ਸ਼ਾਮਲ ਕਰੋ
ਵਿੱਚ **My Models**. ਡਿਪਲੌਇਮੈਂਟ ਚੁਣਦੇ ਸਮੇਂ
[ਮਾਡਲ ਰਿਟਾਇਰਮੈਂਟ ਸਮਾਂ-ਸਾਰਣੀ](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
ਵੇਖੋ।

1. ਖੋਲ੍ਹੋ **Microsoft Foundry Toolkit** ਵਿੱਚੋਂ **Activity Bar**.
1. ਦੇ **Catalog** ਭਾਗ ਵਿੱਚ, ਚੁਣੋ **Models** ਖੋਲ੍ਹਣ ਲਈ **Model Catalog**. ਚੁਣਨ ਨਾਲ **Models** ਖੁੱਲ੍ਹਦਾ ਹੈ **Model Catalog** ਇੱਕ ਨਵੀਂ ਐਡੀਟਰ ਟੈਬ ਵਿੱਚ।
1. ਆਪਣੇ Microsoft Foundry ਪ੍ਰੋਜੈਕਟ ਨਾਲ ਕਨੈਕਟ ਕਰੋ ਅਤੇ ਆਪਣਾ **GPT-5.1** ਡਿਪਲੌਇਮੈਂਟ ਚੁਣੋ।
1. ਕਲਿੱਕ ਕਰੋ **+ Add** ਡਿਪਲੌਇਮੈਂਟ ਨੂੰ ਆਪਣੀ **My Models** ਸੂਚੀ ਵਿੱਚ ਸ਼ਾਮਲ ਕਰਨ ਲਈ।
1. ਵਿੱਚ **Activity Bar**, ਪੁਸ਼ਟੀ ਕਰੋ ਕਿ ਡਿਪਲੌਇਮੈਂਟ ਸੂਚੀ ਵਿੱਚ ਦਿਖਾਈ ਦਿੰਦਾ ਹੈ।

### -1- ਇੱਕ ਏਜੰਟ ਬਣਾਓ

ਇਹ **Agent (Prompt) Builder** ਤੁਹਾਨੂੰ ਆਪਣੇ AI-ਸੰਚਾਲਿਤ ਏਜੰਟ ਬਣਾਉਣ ਅਤੇ ਉਨ੍ਹਾਂ ਨੂੰ ਆਪਣੇ ਮੁਤਾਬਕ ਢਾਲਣ ਦੀ ਸਹੂਲਤ ਦਿੰਦਾ ਹੈ। ਇਸ ਭਾਗ ਵਿੱਚ, ਤੁਸੀਂ ਇੱਕ ਨਵਾਂ ਏਜੰਟ ਬਣਾਓਗੇ ਅਤੇ ਗੱਲਬਾਤ ਚਲਾਉਣ ਲਈ ਉਸਨੂੰ ਇੱਕ ਮਾਡਲ ਨਿਰਧਾਰਤ ਕਰੋਗੇ।

1. ਖੋਲ੍ਹੋ **Microsoft Foundry Toolkit** ਵਿੱਚੋਂ **Activity Bar**.
1. ਦੇ **Tools** ਭਾਗ ਵਿੱਚ, ਚੁਣੋ **Agent (Prompt) Builder**. ਚੁਣਨ ਨਾਲ **Agent (Prompt) Builder** ਖੁੱਲ੍ਹਦਾ ਹੈ **Agent (Prompt) Builder** ਇੱਕ ਨਵੀਂ ਐਡੀਟਰ ਟੈਬ ਵਿੱਚ।
1. ਕਲਿੱਕ ਕਰੋ **+ New Agent** ਬਟਨ। ਐਕਸਟੈਂਸ਼ਨ ਰਾਹੀਂ ਸੈੱਟਅੱਪ ਵਿਜ਼ਾਰਡ ਸ਼ੁਰੂ ਹੋਵੇਗਾ **Command Palette**.
1. ਨਾਮ ਦਰਜ ਕਰੋ **Calculator Agent** ਅਤੇ ਦਬਾਓ **Enter**.
1. ਵਿੱਚ **Agent (Prompt) Builder**, ਆਪਣਾ **GPT-5.1** Foundry ਡਿਪਲੌਇਮੈਂਟ ਚੁਣੋ।

### -2- ਏਜੰਟ ਲਈ ਸਿਸਟਮ ਪ੍ਰੌਮਪਟ ਬਣਾਓ

ਏਜੰਟ ਦਾ ਢਾਂਚਾ ਤਿਆਰ ਹੋਣ ਤੋਂ ਬਾਅਦ, ਹੁਣ ਉਸਦੀ ਸ਼ਖ਼ਸੀਅਤ ਅਤੇ ਮਕਸਦ ਪਰਿਭਾਸ਼ਿਤ ਕਰਨ ਦਾ ਸਮਾਂ ਹੈ। ਇਸ ਭਾਗ ਵਿੱਚ, ਤੁਸੀਂ **Generate system prompt** ਵਿਸ਼ੇਸ਼ਤਾ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਏਜੰਟ ਦੇ ਇਰਾਦੇ ਵਾਲੇ ਵਿਹਾਰ ਦਾ ਵਰਣਨ ਕਰੋਗੇ—ਇਸ ਮਾਮਲੇ ਵਿੱਚ, ਇੱਕ ਕੈਲਕੁਲੇਟਰ ਏਜੰਟ—ਅਤੇ ਮਾਡਲ ਨੂੰ ਤੁਹਾਡੇ ਲਈ ਸਿਸਟਮ ਪ੍ਰੌਮਪਟ ਲਿਖਣ ਦਿਓਗੇ।

1. ਲਈ **Prompts** ਭਾਗ ਵਿੱਚ, ਕਲਿੱਕ ਕਰੋ **Generate system prompt** ਬਟਨ। ਇਹ ਬਟਨ ਪ੍ਰੌਮਪਟ ਬਿਲਡਰ ਖੋਲ੍ਹਦਾ ਹੈ, ਜੋ ਏਜੰਟ ਲਈ ਸਿਸਟਮ ਪ੍ਰੌਮਪਟ ਬਣਾਉਣ ਵਾਸਤੇ AI ਦੀ ਵਰਤੋਂ ਕਰਦਾ ਹੈ।
1. ਵਿੱਚ **Generate a prompt** ਵਿੰਡੋ, ਹੇਠਾਂ ਦਿੱਤਾ ਦਰਜ ਕਰੋ: `You are a helpful and efficient math assistant. When given a problem involving basic arithmetic, you respond with the correct result.`
1. ਕਲਿੱਕ ਕਰੋ **Generate** ਬਟਨ। ਹੇਠਲੇ ਸੱਜੇ ਕੋਨੇ ਵਿੱਚ ਇੱਕ ਸੂਚਨਾ ਦਿਖਾਈ ਦੇਵੇਗੀ ਜੋ ਪੁਸ਼ਟੀ ਕਰੇਗੀ ਕਿ ਸਿਸਟਮ ਪ੍ਰੌਮਪਟ ਬਣਾਇਆ ਜਾ ਰਿਹਾ ਹੈ। ਪ੍ਰੌਮਪਟ ਬਣ ਜਾਣ ਤੋਂ ਬਾਅਦ, ਇਹ **System prompt** ਖੇਤਰ ਵਿੱਚ **Agent (Prompt) Builder**.
1. ਦੀ ਸਮੀਖਿਆ ਕਰੋ **System prompt** ਅਤੇ ਲੋੜ ਹੋਵੇ ਤਾਂ ਸੋਧ ਕਰੋ।

### -3- MCP ਸਰਵਰ ਬਣਾਓ

ਹੁਣ ਜਦੋਂ ਤੁਸੀਂ ਆਪਣੇ ਏਜੰਟ ਦਾ ਸਿਸਟਮ ਪ੍ਰੌਮਪਟ ਪਰਿਭਾਸ਼ਿਤ ਕਰ ਲਿਆ ਹੈ—ਜੋ ਇਸਦੇ ਵਿਹਾਰ ਅਤੇ ਜਵਾਬਾਂ ਦੀ ਦਿਸ਼ਾ ਤੈਅ ਕਰਦਾ ਹੈ—ਤਾਂ ਏਜੰਟ ਨੂੰ ਅਮਲੀ ਸਮਰੱਥਾਵਾਂ ਦੇਣ ਦਾ ਸਮਾਂ ਹੈ। ਇਸ ਭਾਗ ਵਿੱਚ, ਤੁਸੀਂ ਜੋੜ, ਘਟਾਓ, ਗੁਣਾ ਅਤੇ ਭਾਗ ਦੇ ਹਿਸਾਬ ਕਰਨ ਵਾਲੇ ਟੂਲਾਂ ਨਾਲ ਇੱਕ ਕੈਲਕੁਲੇਟਰ MCP ਸਰਵਰ ਬਣਾਓਗੇ। ਇਹ ਸਰਵਰ ਤੁਹਾਡੇ ਏਜੰਟ ਨੂੰ ਕੁਦਰਤੀ ਭਾਸ਼ਾ ਦੇ ਪ੍ਰੌਮਪਟਾਂ ਦੇ ਜਵਾਬ ਵਿੱਚ ਰੀਅਲ-ਟਾਈਮ ਗਣਿਤੀ ਹਿਸਾਬ ਕਰਨ ਦੇ ਯੋਗ ਬਣਾਏਗਾ।

![Visual Studio Code ਲਈ Microsoft Foundry Toolkit ਵਿੱਚ Calculator Agent ਇੰਟਰਫੇਸ ਦੇ ਹੇਠਲੇ ਭਾਗ ਦਾ ਸਕ੍ਰੀਨਸ਼ਾਟ।](../../../../translated_images/pa/aitk-add-mcp-server.9742cfddfe808353.webp)

Microsoft Foundry Toolkit ਵਿੱਚ MCP ਸਰਵਰ ਬਣਾਉਣ ਲਈ ਟੈਂਪਲੇਟ ਸ਼ਾਮਲ ਹਨ। ਅਸੀਂ
ਕੈਲਕੁਲੇਟਰ MCP ਸਰਵਰ ਲਈ Python ਟੈਂਪਲੇਟ ਵਰਤਾਂਗੇ।

ਇਸ ਸਥਾਨਕ ਅਭਿਆਸ ਲਈ ਸਰਵਰ ਨੂੰ loopback ਨਾਲ ਬੰਨ੍ਹ ਕੇ ਰੱਖੋ। ਸੰਵੇਦਨਸ਼ੀਲ
ਡਾਟਾ ਪ੍ਰੌਮਪਟਾਂ ਵਿੱਚ ਨਾ ਭੇਜੋ ਅਤੇ ਨਾ ਹੀ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਸਾਂਝੇ ਕਰੋ; ਮਾਡਲ ਪ੍ਰਦਾਤਾ ਨੂੰ ਪ੍ਰੌਮਪਟ ਮਿਲਦੇ ਹਨ।

*ਨੋਟ*: Toolkit ਇਸ ਵੇਲੇ Python ਅਤੇ TypeScript MCP ਟੈਂਪਲੇਟਾਂ ਦਾ ਸਮਰਥਨ ਕਰਦਾ ਹੈ।

1. ਵਿੱਚ **Tools** ਭਾਗ **Agent (Prompt) Builder**, ਵਿੱਚ, ਕਲਿੱਕ ਕਰੋ **+ MCP Server** ਬਟਨ। ਐਕਸਟੈਂਸ਼ਨ ਰਾਹੀਂ ਸੈੱਟਅੱਪ ਵਿਜ਼ਾਰਡ ਸ਼ੁਰੂ ਹੋਵੇਗਾ **Command Palette**.
1. ਚੁਣੋ **+ Add Server**.
1. ਚੁਣੋ **Create a New MCP Server**.
1. ਚੁਣੋ **python-weather** ਟੈਂਪਲੇਟ ਵਜੋਂ।
1. ਚੁਣੋ **Default folder** MCP ਸਰਵਰ ਟੈਂਪਲੇਟ ਸੰਭਾਲਣ ਲਈ।
1. ਸਰਵਰ ਲਈ ਹੇਠਾਂ ਦਿੱਤਾ ਨਾਮ ਦਰਜ ਕਰੋ: **Calculator**
1. ਇੱਕ ਨਵੀਂ Visual Studio Code ਵਿੰਡੋ ਖੁੱਲ੍ਹੇਗੀ। ਚੁਣੋ **Yes, I trust the authors**.
1. ਟਰਮੀਨਲ ਦੀ ਵਰਤੋਂ ਕਰਕੇ (**Terminal** > **New Terminal**)ਬਣਾਓ: `python -m venv .venv`
1. ਟਰਮੀਨਲ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਵਰਚੁਅਲ ਵਾਤਾਵਰਨ ਸਰਗਰਮ ਕਰੋ:
    1. Windows PowerShell - `.\.venv\Scripts\Activate.ps1`
    1. macOS/Linux - `source .venv/bin/activate`
1. ਖੋਲ੍ਹੋ **pyproject.toml** ਅਤੇ ਯਕੀਨੀ ਬਣਾਓ ਕਿ `mcp` ਨਿਰਭਰਤਾ ਇਸ ਪਾਠ ਵਿੱਚ ਵਰਤੇ Python SDK ਦੇ 2.x ਸੰਸਕਰਣ 'ਤੇ ਨਿਰਧਾਰਤ ਹੈ: `"mcp[cli]>=2.3.0,<3"`.
1. ਟਰਮੀਨਲ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਨਿਰਭਰਤਾਵਾਂ ਇੰਸਟਾਲ ਕਰੋ: `pip install -e .[dev]`
1. ਦੇ **Explorer** ਦ੍ਰਿਸ਼ ਵਿੱਚ **Activity Bar**, ਫੈਲਾਓ **src** ਡਾਇਰੈਕਟਰੀ ਅਤੇ ਚੁਣੋ **server.py** ਫ਼ਾਈਲ ਨੂੰ ਐਡੀਟਰ ਵਿੱਚ ਖੋਲ੍ਹਣ ਲਈ।
1. ਵਿੱਚ ਕੋਡ ਨੂੰ ਬਦਲੋ **server.py** ਫ਼ਾਈਲ ਵਿੱਚ ਹੇਠਾਂ ਦਿੱਤਾ ਕੋਡ ਪਾ ਕੇ ਸੰਭਾਲੋ:

    ```python
    """Calculator tools for an MCP server."""

    from mcp.server import MCPServer
    from mcp.server.mcpserver.exceptions import ToolError

    server = MCPServer("calculator")

    @server.tool()
    def add(a: float, b: float) -> float:
        """Add two numbers together and return the result."""
        return a + b

    @server.tool()
    def subtract(a: float, b: float) -> float:
        """Subtract b from a and return the result."""
        return a - b

    @server.tool()
    def multiply(a: float, b: float) -> float:
        """Multiply two numbers together and return the result."""
        return a * b

    @server.tool()
    def divide(a: float, b: float) -> float:
        """Divide a by b, or raise ToolError if b is zero."""
        if b == 0:
            raise ToolError("Cannot divide by zero")
        return a / b
    ```

1. ਖੋਲ੍ਹੋ **src/\_\_init\_\_.py**. mcp 2.x ਵਿੱਚ, `host` ਅਤੇ `port` ਨੂੰ ਦਿੱਤਾ ਜਾਂਦਾ ਹੈ `server.run()` 'ਤੇ ਸੈੱਟ ਕਰਨ ਦੀ ਬਜਾਏ `server.settings`। ਜੇ ਟੈਂਪਲੇਟ ਵਿੱਚ `server.settings.port = port` ਅਤੇ `server.settings.host = "127.0.0.1"`ਹੋਣ, ਤਾਂ ਇਹ ਦੋ ਲਾਈਨਾਂ ਹਟਾਓ ਅਤੇ `server.run(...)` ਕਾਲ ਨੂੰ ਉਸੇ ਬ੍ਰਾਂਚ ਵਿੱਚ ਬਦਲੋ ਤਾਂ ਜੋ ਸਰਵਰ Streamable HTTP ਟ੍ਰਾਂਸਪੋਰਟ (ਐਂਡਪੌਇੰਟ `/mcp`) ਦੀ ਵਰਤੋਂ ਕਰੇ, ਪੁਰਾਣੇ ਹੋ ਚੁੱਕੇ SSE ਟ੍ਰਾਂਸਪੋਰਟ ਦੀ ਨਹੀਂ:

    ```python
    server.run(transport="streamable-http", host="127.0.0.1", port=port, stateless_http=True)
    ```

1. ਖੋਲ੍ਹੋ **.aitk/mcp.json**. ਜੇ ਸਰਵਰ ਐਂਟਰੀ ਵਿੱਚ `"type": "sse"` ਅਜਿਹਾ URL ਹੋਵੇ ਜਿਸਦਾ ਅੰਤ `/sse`ਨਾਲ ਹੁੰਦਾ ਹੈ, ਤਾਂ ਇਸਨੂੰ ਬਦਲੋ ਤਾਂ ਜੋ Agent Builder Streamable HTTP ਐਂਡਪੌਇੰਟ ਨਾਲ ਜੁੜੇ (ਟੈਂਪਲੇਟ ਵੱਲੋਂ ਬਣਾਇਆ ਸਰਵਰ ਨਾਮ ਅਤੇ ਪੋਰਟ ਜਿਉਂ ਦੇ ਤਿਉਂ ਰੱਖੋ):

    ```json
    {
      "type": "http",
      "url": "http://127.0.0.1:3001/mcp"
    }
    ```

### -4- ਕੈਲਕੁਲੇਟਰ MCP ਸਰਵਰ ਨਾਲ ਏਜੰਟ ਚਲਾਓ

ਹੁਣ ਜਦੋਂ ਤੁਹਾਡੇ ਏਜੰਟ ਕੋਲ ਟੂਲ ਹਨ, ਤਾਂ ਉਨ੍ਹਾਂ ਨੂੰ ਵਰਤਣ ਦਾ ਸਮਾਂ ਹੈ! ਇਸ ਭਾਗ ਵਿੱਚ, ਤੁਸੀਂ ਏਜੰਟ ਨੂੰ ਪ੍ਰੌਮਪਟ ਭੇਜੋਗੇ ਤਾਂ ਜੋ ਜਾਂਚ ਅਤੇ ਪੁਸ਼ਟੀ ਕੀਤੀ ਜਾ ਸਕੇ ਕਿ ਇਹ ਕੈਲਕੁਲੇਟਰ MCP ਸਰਵਰ ਤੋਂ ਢੁੱਕਵਾਂ ਟੂਲ ਵਰਤਦਾ ਹੈ ਜਾਂ ਨਹੀਂ।

![Microsoft Foundry Toolkit ਵਿੱਚ MCP ਕੈਲਕੁਲੇਟਰ ਟੂਲ ਵਰਤਦੇ Calculator Agent ਦਾ ਸਕ੍ਰੀਨਸ਼ਾਟ।](../../../../translated_images/pa/aitk-agent-response-with-tools.e7c781869dc8041a.webp)

ਤੁਸੀਂ ਆਪਣੇ ਸਥਾਨਕ ਕੰਪਿਊਟਰ 'ਤੇ ਕੈਲਕੁਲੇਟਰ MCP ਸਰਵਰ ਚਲਾਓਗੇ। **Agent
Builder** ਇੱਕ MCP ਕਲਾਇੰਟ ਹੋਸਟ ਕਰਦਾ ਹੈ ਜੋ ਇਸ ਨਾਲ ਜੁੜਦਾ ਹੈ।

1. ਦਬਾਓ `F5` MCP ਸਰਵਰ ਦੀ ਡੀਬੱਗਿੰਗ ਸ਼ੁਰੂ ਕਰਨ ਲਈ। **Agent (Prompt) Builder** ਇੱਕ ਨਵੀਂ ਐਡੀਟਰ ਟੈਬ ਵਿੱਚ ਖੁੱਲ੍ਹੇਗਾ। ਸਰਵਰ ਦੀ ਸਥਿਤੀ ਟਰਮੀਨਲ ਵਿੱਚ ਦਿਖਾਈ ਦੇਵੇਗੀ।
1. ਵਿੱਚ **User prompt** ਖੇਤਰ **Agent (Prompt) Builder**, ਵਿੱਚ ਹੇਠਾਂ ਦਿੱਤਾ ਪ੍ਰੌਮਪਟ ਦਰਜ ਕਰੋ: `I bought 3 items priced at $25 each, and then used a $20 discount. How much did I pay?`
1. ਕਲਿੱਕ ਕਰੋ **Run** ਬਟਨ, ਤਾਂ ਜੋ ਏਜੰਟ ਦਾ ਜਵਾਬ ਬਣੇ।
1. ਏਜੰਟ ਦੇ ਨਤੀਜੇ ਦੀ ਸਮੀਖਿਆ ਕਰੋ। ਸਹੀ ਗਣਿਤੀ ਨਤੀਜਾ ਹੈ **$55**.
1. ਟੂਲ ਕਾਲ ਦੇ ਵੇਰਵਿਆਂ ਦੀ ਜਾਂਚ ਕਰੋ। ਮਾਡਲ ਵੱਖਰੇ ਟੂਲ ਚੁਣ ਸਕਦਾ ਹੈ ਜਾਂ
   ਕੋਈ ਟੂਲ ਵਰਤੇ ਬਿਨਾਂ ਜਵਾਬ ਦੇ ਸਕਦਾ ਹੈ। ਟੂਲ-ਅਧਾਰਿਤ ਕਾਰਜ ਇਹਨਾਂ ਕਦਮਾਂ ਅਨੁਸਾਰ ਹੋ ਸਕਦਾ ਹੈ:
    - ਏਜੰਟ ਚੁਣਦਾ ਹੈ **multiply** ਅਤੇ **subtract** ਟੂਲ।
    - ਸੰਬੰਧਿਤ `a` ਅਤੇ `b` ਮੁੱਲ ਨਿਰਧਾਰਤ ਕੀਤੇ ਜਾਂਦੇ ਹਨ **multiply** ਟੂਲ ਲਈ।
    - ਸੰਬੰਧਿਤ `a` ਅਤੇ `b` ਮੁੱਲ ਨਿਰਧਾਰਤ ਕੀਤੇ ਜਾਂਦੇ ਹਨ **subtract** ਟੂਲ ਲਈ।
    - ਹਰੇਕ ਟੂਲ ਦਾ ਜਵਾਬ ਸੰਬੰਧਿਤ **Tool Response**.
    - ਮਾਡਲ ਦਾ ਅੰਤਿਮ ਨਤੀਜਾ ਅੰਤਿਮ **Model Response**.
1. ਏਜੰਟ ਦੀ ਹੋਰ ਜਾਂਚ ਕਰਨ ਲਈ ਵਾਧੂ ਪ੍ਰੌਮਪਟ ਭੇਜੋ। ਤੁਸੀਂ ਮੌਜੂਦਾ ਪ੍ਰੌਮਪਟ ਨੂੰ **User prompt** ਖੇਤਰ ਵਿੱਚ ਕਲਿੱਕ ਕਰਕੇ ਅਤੇ ਮੌਜੂਦਾ ਪ੍ਰੌਮਪਟ ਦੀ ਥਾਂ ਨਵਾਂ ਲਿਖ ਕੇ ਸੋਧ ਸਕਦੇ ਹੋ।
1. ਏਜੰਟ ਦੀ ਜਾਂਚ ਪੂਰੀ ਕਰਨ ਤੋਂ ਬਾਅਦ, ਤੁਸੀਂ ਸਰਵਰ ਨੂੰ ਰੋਕ ਸਕਦੇ ਹੋ **ਟਰਮੀਨਲ** ਵਿੱਚ **CTRL/CMD+C** ਦਾਖ਼ਲ ਕਰਕੇ ਬੰਦ ਕਰਨ ਲਈ।

## ਸਮੱਸਿਆ-ਨਿਵਾਰਣ

ਜੇ ਨਿਰਭਰਤਾਵਾਂ ਇੰਸਟਾਲ ਕਰਨ ਵਿੱਚ ਅਸਫਲਤਾ ਆਵੇ, ਤਾਂ Python ਸੰਸਕਰਣ ਅਤੇ ਟਰਮੀਨਲ
ਆਉਟਪੁੱਟ ਦੀ ਜਾਂਚ ਕਰੋ, ਫਿਰ ਵਰਚੁਅਲ ਵਾਤਾਵਰਨ ਸਰਗਰਮ ਕਰਕੇ ਦੁਬਾਰਾ ਕੋਸ਼ਿਸ਼ ਕਰੋ। ਜੇ ਏਜੰਟ
ਕਨੈਕਟ ਨਾ ਕਰ ਸਕੇ, ਤਾਂ ਬਣੇ ਪੋਰਟ ਅਤੇ ਸਰਵਰ ਦੇ ਟਰਮੀਨਲ ਆਉਟਪੁੱਟ ਦੀ ਜਾਂਚ ਕਰੋ।

## ਅਸਾਈਨਮੈਂਟ

ਆਪਣੀ **server.py** ਫ਼ਾਈਲ ਵਿੱਚ ਇੱਕ ਹੋਰ ਟੂਲ ਐਂਟਰੀ ਸ਼ਾਮਲ ਕਰਨ ਦੀ ਕੋਸ਼ਿਸ਼ ਕਰੋ (ਉਦਾਹਰਨ ਲਈ: ਕਿਸੇ ਸੰਖਿਆ ਦਾ ਵਰਗਮੂਲ ਵਾਪਸ ਕਰਨਾ)ਅਜਿਹੇ ਵਾਧੂ ਪ੍ਰੌਮਪਟ ਭੇਜੋ ਜਿਨ੍ਹਾਂ ਲਈ ਏਜੰਟ ਨੂੰ ਤੁਹਾਡਾ ਨਵਾਂ ਟੂਲ ਵਰਤਣਾ ਪਵੇ (ਜਾਂ ਮੌਜੂਦਾ ਟੂਲ ਵਰਤਣੇ ਪੈਣ)। ਨਵੇਂ ਸ਼ਾਮਲ ਕੀਤੇ ਟੂਲ ਲੋਡ ਕਰਨ ਲਈ ਸਰਵਰ ਨੂੰ ਮੁੜ ਚਾਲੂ ਕਰਨਾ ਯਕੀਨੀ ਬਣਾਓ।

## ਹੱਲ

[ਹੱਲ](./solution/README.md)

## ਮੁੱਖ ਸਿੱਖਿਆਵਾਂ

ਇਸ ਅਧਿਆਇ ਤੋਂ ਮੁੱਖ ਸਿੱਖਿਆਵਾਂ ਇਹ ਹਨ:

- Microsoft Foundry Toolkit MCP ਸਰਵਰਾਂ ਅਤੇ ਉਨ੍ਹਾਂ ਦੇ ਟੂਲਾਂ ਦੀ ਵਰਤੋਂ ਕਰ ਸਕਦਾ ਹੈ।
- ਤੁਸੀਂ ਬਦਲਦੀਆਂ ਲੋੜਾਂ ਅਨੁਸਾਰ ਏਜੰਟ ਦੀਆਂ ਸਮਰੱਥਾਵਾਂ ਵਧਾਉਣ ਲਈ MCP ਸਰਵਰਾਂ ਵਿੱਚ ਨਵੇਂ ਟੂਲ ਜੋੜ ਸਕਦੇ ਹੋ।
- Microsoft Foundry Toolkit ਵਿੱਚ ਕਸਟਮ ਟੂਲ ਬਣਾਉਣ ਲਈ MCP ਸਰਵਰ ਟੈਂਪਲੇਟ ਸ਼ਾਮਲ ਹਨ।

## ਆਪਣੀ ਸਮਝ ਦੀ ਜਾਂਚ ਕਰੋ

ਚੱਲਦੇ ਸਰਵਰ ਵਿੱਚ ਟੂਲ ਸ਼ਾਮਲ ਕਰਨ ਤੋਂ ਬਾਅਦ, ਤੁਹਾਨੂੰ ਕੀ ਕਰਨਾ ਚਾਹੀਦਾ ਹੈ?
ਸਰਵਰ ਨੂੰ ਮੁੜ ਚਾਲੂ ਕਰੋ, ਫਿਰ ਜਾਂਚੋ ਕਿ ਹੋਸਟ ਨਵੇਂ ਟੂਲ ਨੂੰ ਖੋਜਦਾ ਅਤੇ ਵਰਤਦਾ ਹੈ।

## ਵਾਧੂ ਸਰੋਤ

- [Microsoft Foundry Toolkit ਦਸਤਾਵੇਜ਼](https://aka.ms/AIToolkit/doc)

## ਅੱਗੇ ਕੀ

ਵਾਪਸ ਜਾਓ [ਸਿੱਖਣ ਦੇ ਰਾਹ ਉੱਤੇ](../README.md#your-learning-path) ਜਾਰੀ ਰੱਖਣ ਲਈ
ਮੁੱਖ ਸਬਕ ਅਤੇ ਸੁਰੱਖਿਆ ਪੜਾਅ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->