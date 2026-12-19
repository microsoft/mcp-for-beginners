# Foundry Toolbox ਨਾਲ ਹੋਸਟ ਕੀਤਾ ਏਜੰਟ ਬਣਾਓ

**ਵਿਕਲਪਿਕ – ਕਲਾਊਡ ਲੋੜੀਂਦਾ ਹੈ.** ਇਹ ਪਾਠ ਮੁਫ਼ਤ ਸ਼ੁਰੂਆਤੀ ਟ੍ਰੈਕ ਤੋਂ ਬਾਹਰ ਹੈ।

**ਪੜਾਅ 5 · ਉੱਨਤ · ਵਿਕਲਪਿਕ.** **ਅੰਦਾਜ਼ਨ ਸਮਾਂ:** 60–90 ਮਿੰਟ,
ਕਲਾਊਡ ਦੀ ਵਿਵਸਥਾ ਕਰਨ ਦਾ ਸਮਾਂ ਛੱਡ ਕੇ। **ਪੂਰਵ-ਲੋੜ:**
[Foundry Toolbox ਕੀ ਹੈ?](../../03-GettingStarted/16-foundry-toolbox/README.md)
(ਪਾਠ 3.16) ਅਤੇ
[Foundry ਏਜੰਟਾਂ ਨਾਲ MCP ਨੂੰ ਇੰਟੀਗ੍ਰੇਟ ਕਰੋ](../mcp-foundry-agent-integration/README.md)
(ਪਾਠ 5.13).

> [!WARNING]
> **Azure ਦੀ ਲੋੜ ਹੈ (ਭੁਗਤਾਨਯੋਗ ਸਰੋਤ).** ਤੁਹਾਨੂੰ Azure ਸਬਸਕ੍ਰਿਪਸ਼ਨ, ਇੱਕ
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> ਇੱਕ toolbox ਵਾਲਾ ਪ੍ਰੋਜੈਕਟ ਅਤੇ ਇੱਕ ਡਿਪਲੌਇ ਕੀਤਾ ਮਾਡਲ ਚਾਹੀਦਾ ਹੈ। ਇਹ ਸਰੋਤ ਮੌਜੂਦ ਰਹਿਣ ਦੌਰਾਨ ਪੈਸੇ ਖਰਚ ਸਕਦੇ ਹਨ।
> ਜੇ ਤੁਸੀਂ ਮੁਫ਼ਤ ਸ਼ੁਰੂਆਤੀ ਟ੍ਰੈਕ ਕਰ ਰਹੇ ਹੋ, ਤਾਂ ਇਹ ਪਾਠ ਛੱਡ ਦਿਓ;
> ਕੋਰਸ ਦਾ ਕੋਈ ਅਗਲਾ ਹਿੱਸਾ ਇਸ 'ਤੇ ਨਿਰਭਰ ਨਹੀਂ ਕਰਦਾ। ਪੂਰਾ ਕਰਨ ਤੋਂ ਬਾਅਦ, ਇਹਨਾਂ ਹਦਾਇਤਾਂ ਦੀ ਪਾਲਣਾ ਕਰੋ:
> [ਪੂਰਾ ਹੋਣ 'ਤੇ ਸਰੋਤ ਸਾਫ਼ ਕਰੋ](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> ਇਹ ਪਾਠ ਇਸ ਨੂੰ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ [MCP ਨਿਰਧਾਰਨ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ਹੋਸਟ ਕੀਤੇ ਐਂਡਪੌਇੰਟ ਬਾਰੇ ਧਿਆਨਯੋਗ ਗੱਲ:** ਇਹ ਨਿਸ਼ਾਨਾ ਇਸ ਕੋਰਸ ਦੇ ਸਥਾਨਕ ਕੋਡ ਅਤੇ
ਟੂਲਿੰਗ 'ਤੇ ਲਾਗੂ ਹੁੰਦਾ ਹੈ, Microsoft ਦੀ ਹੋਸਟ ਕੀਤੀ ਸੇਵਾ 'ਤੇ ਨਹੀਂ। ਇਹ ਪਾਠ ਇਹ ਪ੍ਰਮਾਣਿਤ ਨਹੀਂ ਕਰਦਾ ਕਿ ਹੋਸਟ ਕੀਤਾ Foundry Toolbox ਐਂਡਪੌਇੰਟ MCP ਦਾ ਕਿਹੜਾ
ਸੰਸ਼ੋਧਨ ਵਰਤਦਾ ਹੈ, ਅਤੇ ਕੋਰਸ ਨੇ ਇਸ ਐਂਡਪੌਇੰਟ ਦੀ
ਜਾਂਚ ਨਹੀਂ ਕੀਤੀ `2026-07-28`ਨਾਲ। ਇੱਥੇ ਦਿੱਤੇ ਨਮੂਨੇ toolbox ਨੂੰ
Microsoft ਦੀਆਂ ਏਜੰਟ ਲਾਇਬ੍ਰੇਰੀਆਂ ਰਾਹੀਂ ਕਾਲ ਕਰਦੇ ਹਨ, ਇਸ ਲਈ ਉਹ ਪ੍ਰੋਟੋਕੋਲ ਦਾ ਵਰਜਨ ਨਹੀਂ ਦਿਖਾਉਂਦੇ।
ਕਿਸੇ ਵੀ `2026-07-28` ਵਿਹਾਰ 'ਤੇ ਭਰੋਸਾ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ,
[Foundry Toolbox ਦਾ ਦਸਤਾਵੇਜ਼ੀਕਰਨ](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
ਦੇਖੋ ਅਤੇ ਚਲਾਓ
[ਪਾਠ 3.16 ਦੀ ਸੂਚੀ ਸਕ੍ਰਿਪਟ](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
ਜੋ ਤੁਹਾਡੇ toolbox ਵੱਲੋਂ ਗੱਲਬਾਤ ਵਿੱਚ ਤੈਅ ਕੀਤਾ ਵਰਜਨ ਦਿਖਾਉਂਦੀ ਹੈ। ਤਰੱਕੀ ਇੱਥੇ ਦਰਜ ਕਰੋ:
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## ਤੁਸੀਂ ਕੀ ਸਿੱਖੋਗੇ

ਇਸ ਪਾਠ ਦੇ ਅੰਤ ਤੱਕ, ਤੁਸੀਂ ਇਹ ਕਰ ਸਕੋਗੇ:

- Python ਜਾਂ .NET ਵਿੱਚ ਹੋਸਟ ਕੀਤਾ ਏਜੰਟ ਚਲਾਉਣਾ, ਜਿਸ ਨੂੰ ਆਪਣੇ ਟੂਲ Foundry
  toolbox ਤੋਂ ਮਿਲਦੇ ਹਨ।
- ਦਿਖਾਉਣਾ ਕਿ `require_approval=always` ਆਪਣੇ ਆਪ ਟੂਲ ਕਾਲ ਨੂੰ ਨਹੀਂ ਰੋਕਦਾ, ਅਤੇ
  ਉਪਭੋਗਤਾ ਤੋਂ ਪਹਿਲਾਂ ਪੁੱਛਣ ਵਾਲੀ ਕਾਲਰ-ਪਾਸੇ ਦੀ ਮਨਜ਼ੂਰੀ ਜਾਂਚ ਜੋੜਨਾ।
- ਏਜੰਟ ਨੂੰ ਇੱਕ toolbox ਵਰਜਨ ਨਾਲ ਨਿਰਧਾਰਤ ਕਰਨਾ ਅਤੇ ਸਮਝਾਉਣਾ ਕਿ ਅੱਪਗ੍ਰੇਡ ਕਿਵੇਂ ਹੁੰਦਾ ਹੈ।
- ਸਮਝਾਉਣਾ ਕਿ ਵੱਡੇ toolbox ਲਈ ਟੂਲ ਖੋਜ ਕਦੋਂ ਚਾਲੂ ਕਰਨੀ ਹੈ।
- ਦੱਸਣਾ ਕਿ toolbox ਉਪਭੋਗਤਾ ਦੀ ਥਾਂ ਕਿਸੇ ਅਗਲੇ ਟੂਲ ਵਿੱਚ ਕਿਵੇਂ ਸਾਈਨ ਇਨ ਕਰਦਾ ਹੈ।

## Toolkit, Toolbox ਅਤੇ bridge ਵੱਖ-ਵੱਖ ਚੀਜ਼ਾਂ ਹਨ

**Foundry Toolkit** VS Code ਐਕਸਟੈਂਸ਼ਨ ਹੈ, ਜੋ
toolbox ਲਈ ਸ਼ੁਰੂਆਤੀ ਕੋਡ ਬਣਾ ਸਕਦੀ ਹੈ। **Foundry Toolbox** ਇਸ ਪਾਠ ਵਿੱਚ ਵਰਤਿਆ ਗਿਆ ਪ੍ਰਬੰਧਿਤ MCP ਐਂਡਪੌਇੰਟ ਹੈ।
**MCP bridge** ਜੋ [ਪਾਠ 5.13](../mcp-foundry-agent-integration/README.md) ਵਿੱਚ ਹੈ,
ਇੱਕ ਕੋਰਸ ਪੈਟਰਨ ਹੈ ਜਿਸ ਵਿੱਚ ਤੁਹਾਡਾ ਆਪਣਾ ਕੋਡ MCP ਟੂਲ ਏਜੰਟ ਨੂੰ ਦਿੰਦਾ ਹੈ।
[ਤੁਲਨਾ ਸਾਰਣੀ](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
ਅਤੇ ਸ਼ਬਦਾਵਲੀ ਦੀਆਂ ਐਂਟਰੀਆਂ ਵੇਖੋ:
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) ਅਤੇ
[MCP bridge](../../00-Introduction/glossary.md#mcp-bridge).

## ਨਮੂਨਾ ਕਿਵੇਂ ਕੰਮ ਕਰਦਾ ਹੈ

ਹਰ ਨਮੂਨੇ ਵਿੱਚ ਦੋ ਪ੍ਰੋਗਰਾਮ ਹਨ:

- ਇੱਕ **ਹੋਸਟ ਕੀਤਾ ਏਜੰਟ** ਜੋ Responses ਪ੍ਰੋਟੋਕੋਲ ਨੂੰ
  `http://localhost:8088`'ਤੇ ਸਰਵ ਕਰਦਾ ਹੈ। ਇਹ MCP ਰਾਹੀਂ ਤੁਹਾਡੇ toolbox ਨਾਲ ਜੁੜਦਾ ਹੈ,
  Microsoft Entra ਟੋਕਨ ਵਰਤਦਾ ਹੈ ਅਤੇ ਮਾਡਲ ਨੂੰ ਟੂਲ ਚੁਣਨ ਦਿੰਦਾ ਹੈ।
- ਇੱਕ ਛੋਟਾ **ਕਾਲਰ** ਜੋ ਏਜੰਟ ਨੂੰ ਸਵਾਲ ਭੇਜਦਾ ਹੈ। ਜਦੋਂ ਏਜੰਟ ਕਿਸੇ ਅਜਿਹੇ ਟੂਲ ਨੂੰ
  ਚਲਾਉਣਾ ਚਾਹੁੰਦਾ ਹੈ ਜਿਸ ਲਈ ਮਨਜ਼ੂਰੀ ਚਾਹੀਦੀ ਹੈ, ਤਾਂ ਕਾਲਰ ਟੂਲ ਦਾ ਨਾਮ ਅਤੇ
  ਆਰਗੂਮੈਂਟ ਦਿਖਾਉਂਦਾ ਹੈ ਅਤੇ ਤੁਹਾਡੇ ਤੋਂ ਪੁੱਛਦਾ ਹੈ `y/N` ਕਿ ਕੁਝ ਵੀ ਚੱਲਣ ਤੋਂ ਪਹਿਲਾਂ ਮਨਜ਼ੂਰੀ ਦਿਓ।

```mermaid
sequenceDiagram
    participant U as You
    participant C as Caller
    participant A as Hosted agent
    participant T as Foundry toolbox
    U->>C: Question
    C->>A: POST /responses
    A->>T: tools/list (Entra token)
    A-->>C: mcp_approval_request (tool name, arguments)
    C->>U: Approve this MCP tool call? (y/N)
    U-->>C: y or anything else
    C->>A: mcp_approval_response (approve true/false)
    A->>T: tools/call (only if approved)
    A-->>C: Final answer
```

*ਟੈਕਸਟ ਰੂਪ ਵਿੱਚ ਵਰਣਨ:* ਤੁਸੀਂ ਕਾਲਰ ਨੂੰ ਸਵਾਲ ਪੁੱਛਦੇ ਹੋ, ਅਤੇ ਕਾਲਰ ਉਹ ਸਵਾਲ
ਹੋਸਟ ਕੀਤੇ ਏਜੰਟ ਨੂੰ ਭੇਜਦਾ ਹੈ। ਏਜੰਟ toolbox ਦੇ ਟੂਲਾਂ ਦੀ ਸੂਚੀ ਲੈਂਦਾ ਹੈ। ਜਦੋਂ ਮਾਡਲ ਅਜਿਹਾ
ਟੂਲ ਚੁਣਦਾ ਹੈ ਜਿਸ ਲਈ ਮਨਜ਼ੂਰੀ ਚਾਹੀਦੀ ਹੈ, ਤਾਂ ਏਜੰਟ ਇਸ ਨੂੰ ਕਾਲ ਕਰਨ ਦੀ ਬਜਾਏ ਮਨਜ਼ੂਰੀ ਦੀ ਬੇਨਤੀ ਵਾਪਸ ਕਰਦਾ ਹੈ।
ਕਾਲਰ ਤੁਹਾਨੂੰ ਟੂਲ ਦਾ ਨਾਮ ਅਤੇ ਆਰਗੂਮੈਂਟ ਦਿਖਾਉਂਦਾ ਹੈ ਅਤੇ ਮਨਜ਼ੂਰੀ ਲਈ ਪੁੱਛਦਾ ਹੈ। `y`.
ਇਹ ਤੁਹਾਡਾ ਜਵਾਬ ਉਸੇ ਗੱਲਬਾਤ ਵਿੱਚ ਵਾਪਸ ਭੇਜਦਾ ਹੈ। ਏਜੰਟ ਟੂਲ ਨੂੰ ਸਿਰਫ਼
ਤੁਹਾਡੀ ਮਨਜ਼ੂਰੀ ਤੋਂ ਬਾਅਦ ਕਾਲ ਕਰਦਾ ਹੈ; ਨਹੀਂ ਤਾਂ ਟੂਲ ਤੋਂ ਬਿਨਾਂ ਜਵਾਬ ਦਿੰਦਾ ਹੈ।

| ਭਾਸ਼ਾ | ਹੋਸਟ ਕੀਤਾ ਏਜੰਟ | ਕਾਲਰ | ਮਨਜ਼ੂਰੀ ਜਾਂਚ |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

ਸੈੱਟਅੱਪ ਅਤੇ ਚਲਾਉਣ ਦੇ ਕਦਮ ਇੱਥੇ ਹਨ: [Python README](python/README.md) ਅਤੇ
[.NET README](dotnet/README.md).

## ਮਨਜ਼ੂਰੀ ਦੇਣਾ ਤੁਹਾਡੇ ਕੋਡ ਦੀ ਜ਼ਿੰਮੇਵਾਰੀ ਹੈ

toolbox ਵਿੱਚ, ਤੁਸੀਂ ਕਿਸੇ ਟੂਲ ਨੂੰ `require_approval=always`
([Configure require_approval ਕਰਨ ਲਈ ਚਿੰਨ੍ਹਿਤ ਕਰ ਸਕਦੇ ਹੋ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
ਇਹ ਸੈਟਿੰਗ **ਮੈਟਾਡੇਟਾ**. ਹੈ। Toolbox ਦਾ MCP ਐਂਡਪੌਇੰਟ **ਉਸ ਟੂਲ ਲਈ**
`tools/call` ਬੇਨਤੀ ਨੂੰ ਰੋਕਦਾ ਨਹੀਂ, ਇਸ ਲਈ ਏਜੰਟ ਫਿਰ ਵੀ ਕਿਸੇ ਤੋਂ ਪੁੱਛੇ ਬਿਨਾਂ ਇਸ ਨੂੰ ਕਾਲ ਕਰ ਸਕਦਾ ਹੈ।
ਸਿਸਟਮ ਪ੍ਰੌਮਪਟ ਵਿੱਚ "ਹਮੇਸ਼ਾ ਪਹਿਲਾਂ ਪੁੱਛੋ" ਵਰਗਾ ਵਾਕ ਵੀ ਕਿਸੇ ਚੀਜ਼ ਨੂੰ ਲਾਗੂ
ਨਹੀਂ ਕਰਦਾ। ਏਜੰਟ ਚਲਾਉਣ ਵਾਲੇ ਕੋਡ ਨੂੰ ਰੁਕਣਾ, ਉਪਭੋਗਤਾ ਤੋਂ ਪੁੱਛਣਾ ਅਤੇ
ਸਿਰਫ਼ ਹਾਂ ਮਿਲਣ ਤੋਂ ਬਾਅਦ ਮੁੜ ਚੱਲਣਾ ਪਵੇਗਾ। ਵੇਖੋ:
[ਟੂਲ ਦੀ ਮਨਜ਼ੂਰੀ ਲਾਗੂ ਕਰੋ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

ਏਜੰਟ ਫਰੇਮਵਰਕ ਮਦਦ ਕਰਦੇ ਹਨ, ਪਰ ਜਾਂਚ ਦਾ ਕੰਮ ਉਹ ਨਹੀਂ ਕਰਦੇ:

- Python ਵਿੱਚ, `FoundryToolbox` ਜਦੋਂ ਤੁਸੀਂ `require_approval` ਮੈਟਾਡੇਟਾ
  ਸੈੱਟ ਨਹੀਂ ਕਰਦੇ, ਤਾਂ ਟੂਲ ਦਾ ਮੈਟਾਡੇਟਾ ਪੜ੍ਹਦਾ ਹੈ `approval_mode`ਅਤੇ ਉਸ ਟੂਲ ਦੀ ਕਾਲ ਨੂੰ ਮਨਜ਼ੂਰੀ ਦੀ ਬੇਨਤੀ ਵਿੱਚ ਬਦਲ ਦਿੰਦਾ ਹੈ।
  `mcp_approval_request`.
- .NET ਵਿੱਚ, `AddFoundryToolboxes` ਟੂਲਾਂ ਨੂੰ `always` ਇਸ ਤਰ੍ਹਾਂ ਲਪੇਟਦਾ ਹੈ ਕਿ ਉਹ
  ਚਲਾਉਣ ਦੀ ਬਜਾਏ ਮਨਜ਼ੂਰੀ ਦੀ ਬੇਨਤੀ ਦੇਣ।

ਦੋਵੇਂ ਸਿਰਫ਼ **ਬੇਨਤੀ** ਬਣਾਉਂਦੇ ਹਨ। ਫਿਰ ਵੀ ਕਿਸੇ ਨੂੰ ਇਹ ਉਪਭੋਗਤਾ ਨੂੰ ਦਿਖਾਉਣੀ ਅਤੇ
ਜਵਾਬ ਵਾਪਸ ਭੇਜਣਾ ਪੈਂਦਾ ਹੈ। ਇਹਨਾਂ ਨਮੂਨਿਆਂ ਵਿੱਚ ਇਹ ਕੰਮ ਕਾਲਰ ਕਰਦਾ ਹੈ, ਅਤੇ ਫ਼ੈਸਲਾ
ਇੱਕ ਛੋਟੇ ਫੰਕਸ਼ਨ ਰਾਹੀਂ ਹੁੰਦਾ ਹੈ ਜਿਸ ਦੀ ਤੁਸੀਂ ਜਾਂਚ ਕਰ ਸਕਦੇ ਹੋ:

- ਇਹ ਸਿਰਫ਼ ਉਦੋਂ ਮਨਜ਼ੂਰੀ ਦਿੰਦਾ ਹੈ ਜਦੋਂ ਤੁਸੀਂ `y` ਲਿਖਦੇ ਹੋ, ਜਾਂ `yes`.
- ਇਹ **ਰੱਦ** ਕਰ ਦਿੰਦਾ ਹੈ, ਜਿਸ ਵਿੱਚ ਖਾਲੀ ਲਾਈਨ ਵੀ ਸ਼ਾਮਲ ਹੈ।
- ਇਹ **ਰੱਦ** ਕਰ ਦਿੰਦਾ ਹੈ ਜਦੋਂ ਪੁੱਛਣ ਲਈ ਕੋਈ ਮੌਜੂਦ ਨਾ ਹੋਵੇ (ਉਦਾਹਰਨ ਲਈ, ਇਨਪੁੱਟ ਪਾਈਪ ਰਾਹੀਂ ਦਿੱਤਾ ਜਾਵੇ ਜਾਂ
  ਪ੍ਰੋਗਰਾਮ CI ਵਿੱਚ ਚੱਲ ਰਿਹਾ ਹੋਵੇ).
- ਇਹ **ਰੱਦ** ਕਰ ਦਿੰਦਾ ਹੈ, ਜੇ ਬੇਨਤੀ ਪ੍ਰਾਪਤ ਨਾ ਹੋਈ ਹੋਵੇ, ਜਾਂ ਉਸ ਵਿੱਚ ਟੂਲ ਦਾ ਨਾਮ ਗੁੰਮ ਹੋਵੇ ਜਾਂ
  ਆਰਗੂਮੈਂਟ JSON ਆਬਜੈਕਟ ਨਾ ਹੋਣ।
- ਇਹ ਜਵਾਬ ਇੱਕ `mcp_approval_response` ਵਜੋਂ, ਮੇਲ ਖਾਂਦੇ
  `approval_request_id`ਨਾਲ, ਉਸੇ ਗੱਲਬਾਤ ਵਿੱਚ ਭੇਜਦਾ ਹੈ। (`previous_response_id`).

Python (`approval.py`, ਸੰਖੇਪ ਰੂਪ; ਪੂਰਾ ਵਰਜਨ ਇਹ ਵੀ ਦਿਖਾਉਂਦਾ ਹੈ ਕਿ ਇਸ ਨੇ ਕਿਉਂ ਰੱਦ ਕੀਤਾ):

```python
def decide(pending, request_id, *, ask, interactive, show=print):
    request = pending.get(request_id)
    if request is None:
        return False  # not a request the agent sent: deny
    if not request.name:
        return False  # no tool name: deny
    if _parse_arguments(request.arguments) is None:
        return False  # arguments aren't a JSON object: deny
    if not interactive:
        return False  # nobody to ask: deny
    show(describe(request))
    try:
        answer = ask(PROMPT)
    except (EOFError, KeyboardInterrupt):
        return False
    return answer.strip().lower() in {"y", "yes"}
```

.NET (`ApprovalGate.cs`) ਵਿੱਚ ਵੀ ਇਹੀ ਨਿਯਮ ਹਨ `ApprovalGate.Decide`.

> [!IMPORTANT]
> **ਜਵਾਬਾਂ ਦੀ ਸਟੋਰੇਜ ਬੰਦ ਨਾ ਕਰੋ.** ਹੋਸਟ ਕੀਤਾ ਏਜੰਟ ਹਰ ਬਕਾਇਆ
> ਮਨਜ਼ੂਰੀ ਬੇਨਤੀ ਨੂੰ ਸੰਭਾਲ ਕੇ ਰੱਖਦਾ ਹੈ ਤਾਂ ਜੋ ਤੁਹਾਡੇ ਜਵਾਬ ਨੂੰ ਉਸ ਨਾਲ ਜੋੜ ਸਕੇ। ਜੇ ਕਾਲਰ
> `"store": false`ਭੇਜਦਾ ਹੈ, ਤਾਂ Python ਹੋਸਟ ਉਹ ਸਥਿਤੀ ਸੰਭਾਲਦਾ ਨਹੀਂ, ਅਤੇ ਤੁਹਾਡੀ
> `mcp_approval_response` ਨਾਲ ਮੇਲ ਨਹੀਂ ਬੈਠ ਸਕਦੀ। ਨਮੂਨੇ ਕਦੇ ਵੀ `store`.

Learn, `require_approval: never` ਵਰਤਣ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕਰਦਾ ਹੈ
ਜਦੋਂ ਤੱਕ ਤੁਹਾਡਾ ਰਨਟਾਈਮ ਰੁਕਣ, ਜਵਾਬ ਲੈਣ ਅਤੇ ਮੁੜ ਚੱਲਣ ਦੇ ਯੋਗ ਨਾ ਹੋਵੇ। ਇਹ ਨਮੂਨੇ ਇਹ ਕਰ ਸਕਦੇ ਹਨ, ਇਸੇ ਲਈ ਇਹ
`always`ਨੂੰ ਕਾਇਮ ਰੱਖਦੇ ਹਨ। ਕੋਰਸ ਦੀ ਹੋਰ ਮਨਜ਼ੂਰੀ ਸਮੱਗਰੀ ਨਾਲ ਤੁਲਨਾ ਕਰੋ:

- ਇਸ ਵਿੱਚ ਮਨਜ਼ੂਰੀ ਸੰਬੰਧੀ ਹਦਾਇਤਾਂ [ਆਪਣੇ ਕਲਾਇੰਟ ਵਿੱਚ LLM ਸ਼ਾਮਲ ਕਰੋ](../../03-GettingStarted/03-llm-client/README.md).
- ਟਾਈਪ ਕੀਤੀ`yes` ਮਨਜ਼ੂਰੀ [ਪਾਠ 5.13](../mcp-foundry-agent-integration/README.md).
- [ਮਨਜ਼ੂਰੀ ਤੁਹਾਡੇ ਏਜੰਟ ਦੀ ਜ਼ਿੰਮੇਵਾਰੀ ਹੈ](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  ਪਾਠ 3.16 ਵਿੱਚ।
- ਸੁਰੱਖਿਆ [ਮੌਡਿਊਲ](../../02-Security/README.md).

## Toolbox ਦਾ ਵਰਜਨ ਨਿਰਧਾਰਤ ਕਰੋ

Toolbox ਵਿੱਚ ਹਰ ਤਬਦੀਲੀ ਇੱਕ ਨਵਾਂ, ਅਬਦਲਣਯੋਗ **ਵਰਜਨ**
([ਬਣਾਉਂਦੀ ਹੈ। Toolbox ਦੇ ਵਰਜਨਾਂ ਦਾ ਪ੍ਰਬੰਧ ਕਰੋ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
ਪਹਿਲਾ ਵਰਜਨ toolbox ਦਾ `default_version`ਬਣ ਜਾਂਦਾ ਹੈ। ਬਾਅਦ ਵਾਲੇ ਵਰਜਨ ਏਜੰਟਾਂ ਤੱਕ ਨਹੀਂ
ਪਹੁੰਚਦੇ, ਜਦੋਂ ਤੱਕ ਤੁਸੀਂ ਕਿਸੇ ਇੱਕ ਨੂੰ
[ਡਿਫ਼ਾਲਟ ਵਜੋਂ ਪ੍ਰਮੋਟ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

ਨਾ ਕਰੋ। Toolbox ਦੇ ਦੋ ਐਂਡਪੌਇੰਟ ਹੁੰਦੇ ਹਨ
([Toolbox MCP ਐਂਡਪੌਇੰਟ ਪ੍ਰਾਪਤ ਕਰੋ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| ਭੂਮਿਕਾ | ਐਂਡਪੌਇੰਟ | ਵਿਹਾਰ |
| --- | --- | --- |
| ਉਪਭੋਗਤਾ | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | ਹਮੇਸ਼ਾ ਮੌਜੂਦਾ `default_version` |
| ਵਿਕਾਸਕਾਰ | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | ਬਿਲਕੁਲ ਉਹੀ ਵਰਜਨ ਸਰਵ ਕਰਦਾ ਹੈ |

ਆਪਣੀ ਲੋੜ ਮੁਤਾਬਕ ਚੁਣੋ
([Toolbox ਐਂਡਪੌਇੰਟ ਚੁਣੋ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- **ਡਿਫ਼ਾਲਟ ਦੀ ਪਾਲਣਾ ਕਰੋ** (ਉਪਭੋਗਤਾ ਐਂਡਪੌਇੰਟ). ਨਵੇਂ ਵਰਜਨ ਨੂੰ ਪ੍ਰਮੋਟ ਕਰਨ ਨਾਲ
  ਤੁਹਾਡੇ ਏਜੰਟ ਦੇ ਟੂਲ ਮੁੜ ਡਿਪਲੌਇ ਕੀਤੇ ਬਿਨਾਂ ਬਦਲ ਜਾਂਦੇ ਹਨ। ਦੋਵੇਂ ਨਮੂਨੇ ਮੂਲ ਰੂਪ ਵਿੱਚ ਇਸੇ ਤਰ੍ਹਾਂ ਕਰਦੇ ਹਨ।
- **ਇੱਕ ਵਰਜਨ ਨਿਰਧਾਰਤ ਕਰੋ** (ਵਿਕਾਸਕਾਰ ਐਂਡਪੌਇੰਟ). ਤੁਹਾਡੇ ਏਜੰਟ ਦੇ ਟੂਲ ਉਹੀ ਰਹਿੰਦੇ ਹਨ
  ਜਦੋਂ ਤੱਕ ਤੁਸੀਂ ਇਸ ਦੀ ਸੰਰਚਨਾ ਨਹੀਂ ਬਦਲਦੇ। ਵਰਜਨ ਨੂੰ ਪ੍ਰਮੋਟ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਜਾਂਚਣ ਲਈ, ਜਾਂ
  ਇੱਕ-ਇੱਕ ਏਜੰਟ 'ਤੇ ਤਬਦੀਲੀਆਂ ਲਾਗੂ ਕਰਨ ਲਈ ਇਹ ਵਰਤੋ।

Python ਨਮੂਨੇ ਵਿੱਚ, `TOOLBOX_ENDPOINT` ਨੂੰ
ਵਿਕਾਸਕਾਰ ਐਂਡਪੌਇੰਟ 'ਤੇ ਸੈੱਟ ਕਰਕੇ ਵਰਜਨ ਨਿਰਧਾਰਤ ਕਰੋ; ਇਸ ਨੂੰ `TOOLBOX_NAME`ਤਰਜੀਹ ਮਿਲਦੀ ਹੈ। .NET ਨਮੂਨਾ
ਵਰਤਦਾ ਹੈ `AddFoundryToolboxes` toolbox ਨਾਮ ਨਾਲ, ਜੋ ਉਪਭੋਗਤਾ ਐਂਡਪੌਇੰਟ ਨਾਲ ਜੁੜਦਾ ਹੈ
ਅਤੇ ਡਿਫ਼ਾਲਟ ਵਰਜਨ ਦੀ ਪਾਲਣਾ ਕਰਦਾ ਹੈ।

## ਵੱਡੇ toolbox ਵਿੱਚ ਟੂਲ ਲੱਭੋ

ਜਦੋਂ toolbox ਵਿੱਚ ਬਹੁਤ ਸਾਰੇ ਟੂਲ ਹੁੰਦੇ ਹਨ, ਤਾਂ ਉਹਨਾਂ ਦੇ ਸਾਰੇ ਵੇਰਵੇ ਮਾਡਲ ਨੂੰ ਭੇਜਣਾ
ਸੰਦਰਭ ਦੀ ਬਰਬਾਦੀ ਕਰਦਾ ਹੈ ਅਤੇ ਗ਼ਲਤ ਚੋਣਾਂ ਦੀ ਸੰਭਾਵਨਾ ਵਧਾਉਂਦਾ ਹੈ।
[ਟੂਲ ਖੋਜ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
ਇਸ ਸਮੱਸਿਆ ਦਾ ਹੱਲ ਕਰਦੀ ਹੈ। `{"type": "toolbox_search"}` ਨੂੰ toolbox ਵਿੱਚ ਸ਼ਾਮਲ ਕਰੋ, ਜਾਂ **Tool
ਖੋਜ** Foundry Toolkit ਵਿੱਚ ਚੁਣੋ। ਫਿਰ `tools/list` toolbox ਦੇ ਟੂਲ ਲੁਕਾ ਦਿੰਦਾ ਹੈ ਅਤੇ
ਇਸ ਦੀ ਬਜਾਏ ਦੋ ਸਹਾਇਕ ਟੂਲ ਵਾਪਸ ਕਰਦਾ ਹੈ
([ਟੂਲ ਖੋਜ ਕਿਵੇਂ ਕੰਮ ਕਰਦੀ ਹੈ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` ਕੁਦਰਤੀ ਭਾਸ਼ਾ ਵਿੱਚ ਇੱਕ `query` ਅਤੇ ਵਿਕਲਪਿਕ `limit`
  (ਡਿਫ਼ਾਲਟ 5, ਵੱਧ ਤੋਂ ਵੱਧ 10) ਲੈਂਦਾ ਹੈ ਅਤੇ ਸਭ ਤੋਂ ਢੁੱਕਵੀਆਂ ਟੂਲ ਪਰਿਭਾਸ਼ਾਵਾਂ ਵਾਪਸ ਕਰਦਾ ਹੈ,
  ਜੋ BM25 ਰਾਹੀਂ ਦਰਜਾਬੱਧ ਹੁੰਦੀਆਂ ਹਨ।
- `call_tool` ਖੋਜੇ ਗਏ ਟੂਲ ਨੂੰ ਨਾਮ ਰਾਹੀਂ ਚਲਾਉਂਦਾ ਹੈ।

Learn ਸੁਝਾਅ ਦਿੰਦਾ ਹੈ ਕਿ ਜਦੋਂ toolbox ਵਿੱਚ 10–15 ਤੋਂ ਵੱਧ ਟੂਲ ਹੋਣ ਤਾਂ ਟੂਲ ਖੋਜ ਵਰਤੀ ਜਾਵੇ। ਮਹੱਤਵਪੂਰਨ ਟੂਲ ਆਸਾਨੀ ਨਾਲ ਲੱਭਣ ਲਈ,
ਨੂੰ ਸੈੱਟ ਕਰੋ `pin` ਜਾਂ `additional_search_text` ਕਿਸੇ ਟੂਲ 'ਤੇ।
([ਟੂਲ ਖੋਜ ਨੂੰ ਸੁਧਾਰੋ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

ਮਨਜ਼ੂਰੀ ਫਿਰ ਵੀ ਲਾਗੂ ਹੁੰਦੀ ਹੈ: ਕਾਲਰ ਦੀ ਜਾਂਚ ਨੂੰ **ਅਸਲ** ਟੂਲ ਦਾ ਨਾਮ ਅਤੇ
ਮਨਜ਼ੂਰੀ ਬੇਨਤੀ ਵਿੱਚ ਦਿੱਤੇ ਆਰਗੂਮੈਂਟ ਦਿਖਾਈ ਦਿੰਦੇ ਹਨ, ਇਸ ਲਈ ਮਨਜ਼ੂਰੀ ਦੇਣ ਤੋਂ ਪਹਿਲਾਂ ਉਹਨਾਂ ਨੂੰ ਧਿਆਨ ਨਾਲ ਪੜ੍ਹੋ।
`call_tool` ਟੂਲ ਖੋਜ ਵਰਤਣ ਲਈ ਨਮੂਨਿਆਂ ਦੇ ਕੋਡ ਵਿੱਚ ਕੋਈ ਤਬਦੀਲੀ ਲੋੜੀਂਦੀ ਨਹੀਂ।

## ਉਪਭੋਗਤਾ ਦੀ ਥਾਂ ਸਾਈਨ ਇਨ ਕਰੋ

ਤੁਹਾਡਾ ਏਜੰਟ ਹਮੇਸ਼ਾ ਆਪਣੀ Entra ਪਛਾਣ ਨਾਲ toolbox ਵਿੱਚ ਸਾਈਨ ਇਨ ਕਰਦਾ ਹੈ (ਤੁਹਾਡੇ
ਵਿਕਾਸਕਾਰ ਕ੍ਰੈਡੈਂਸ਼ਲ ਦੀ ਵਰਤੋਂ ਕਰਕੇ, ਜਦੋਂ ਤੁਸੀਂ ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਚਲਾਉਂਦੇ ਹੋ). ਕੁਝ ਅਗਲੇ ਟੂਲਾਂ ਨੂੰ ਇਹ ਵੀ
ਜਾਣਨਾ ਹੁੰਦਾ ਹੈ **ਕਿਹੜਾ ਉਪਭੋਗਤਾ** ਬੇਨਤੀ ਕਰ ਰਿਹਾ ਹੈ, ਉਦਾਹਰਨ ਲਈ ਸਿਰਫ਼ ਉਸ ਉਪਭੋਗਤਾ ਦੀ ਈਮੇਲ ਜਾਂ
ਫ਼ਾਈਲਾਂ ਪੜ੍ਹਨ ਲਈ। ਤੁਸੀਂ ਇਹ ਟੂਲ ਦੇ **ਪ੍ਰੋਜੈਕਟ ਕਨੈਕਸ਼ਨ**, ਵਿੱਚ ਸੈੱਟ ਕਰਦੇ ਹੋ, ਏਜੰਟ ਦੇ
ਕੋਡ ਵਿੱਚ ਨਹੀਂ। ([Microsoft Entra ਉਪਭੋਗਤਾ ਡੈਲੀਗੇਸ਼ਨ ਸੰਰਚਿਤ ਕਰੋ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

ਕਨੈਕਸ਼ਨ ਲਈ ਪ੍ਰਮਾਣੀਕਰਨ ਦੀ ਕਿਸਮ ਚੁਣੋ
([ਪ੍ਰਮਾਣੀਕਰਨ ਦੀ ਕਿਸਮ ਚੁਣੋ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| ਪ੍ਰਮਾਣੀਕਰਨ ਦੀ ਕਿਸਮ | ਕੌਣ ਕਾਰਵਾਈ ਕਰਦਾ ਹੈ | ਨੋਟਸ |
| --- | --- | --- |
| `UserEntraToken` | ਉਪਭੋਗਤਾ ਦੀ ਥਾਂ Foundry ਜਾਂ ਏਜੰਟ ਦੀ ਪਛਾਣ | ਆਉਣ ਵਾਲੀ ਏਜੰਟ ਬੇਨਤੀ ਵਿੱਚੋਂ ਉਪਭੋਗਤਾ ਦਾ ਸੰਦਰਭ ਵਰਤਦਾ ਹੈ |
| `AgentOnBehalfOfUser` (**ਪੂਰਵਦਰਸ਼ਨ**) | ਉਪਭੋਗਤਾ ਦੀ ਥਾਂ ਏਜੰਟ ਦੀ ਪਛਾਣ | ਇਸ ਦੀ ਲੋੜ ਹੈ `AgentBlueprint` ਐਂਡਪੌਇੰਟ ਸਕੀਮ |
| `OAuth2` | ਗੱਲਬਾਤ ਦੌਰਾਨ ਉਪਭੋਗਤਾ ਟੂਲ ਵਿੱਚ ਸਾਈਨ ਇਨ ਕਰਦਾ ਹੈ | ਉਪਭੋਗਤਾ ਵੱਖਰੇ OAuth ਸਹਿਮਤੀ ਕਦਮ ਨੂੰ ਪੂਰਾ ਕਰਦਾ ਹੈ |

```mermaid
sequenceDiagram
    participant U as User
    participant C as Client app
    participant A as Hosted agent
    participant T as Foundry toolbox
    participant D as Downstream tool
    U->>C: Sign in with Microsoft Entra ID
    C->>A: Request with the user's context
    A->>T: tools/call (agent token + call ID)
    T->>T: Look up the connection's authentication type
    T->>D: Call with a delegated token for that user
    D-->>T: Result the user is allowed to see
    T-->>A: Tool result
    A-->>C: Answer
```

*ਟੈਕਸਟ ਰੂਪ ਵਿੱਚ ਵਰਣਨ:* ਉਪਭੋਗਤਾ ਕਲਾਇੰਟ ਐਪ ਵਿੱਚ ਸਾਈਨ ਇਨ ਕਰਦਾ ਹੈ, ਜੋ
ਬੇਨਤੀ ਹੋਸਟ ਕੀਤੇ ਏਜੰਟ ਨੂੰ ਭੇਜਦੀ ਹੈ। ਏਜੰਟ ਆਪਣੇ ਟੋਕਨ ਅਤੇ
ਬੇਨਤੀ ਦੇ ਕਾਲ ID ਨਾਲ toolbox ਨੂੰ ਕਾਲ ਕਰਦਾ ਹੈ। Toolbox ਟੂਲ ਦਾ ਕਨੈਕਸ਼ਨ ਲੱਭਦਾ ਹੈ, ਉਸ ਉਪਭੋਗਤਾ ਲਈ
ਡੈਲੀਗੇਟ ਕੀਤਾ ਟੋਕਨ ਲੈਂਦਾ ਹੈ ਅਤੇ ਅਗਲੇ ਟੂਲ ਨੂੰ ਕਾਲ ਕਰਦਾ ਹੈ। ਟੂਲ
ਸਿਰਫ਼ ਉਹੀ ਡਾਟਾ ਵਾਪਸ ਕਰਦਾ ਹੈ ਜੋ ਉਸ ਉਪਭੋਗਤਾ ਨੂੰ ਦੇਖਣ ਦੀ ਇਜਾਜ਼ਤ ਹੈ।

ਇਹ ਨਿਯਮ ਯਾਦ ਰੱਖੋ:

- ਹੋਸਟ ਕੀਤੇ ਏਜੰਟ ਦੇ ਇੰਟੀਗ੍ਰੇਸ਼ਨ ਬੇਨਤੀ ਦਾ ਕਾਲ ID ਤੁਹਾਡੀ ਥਾਂ toolbox ਨੂੰ ਭੇਜਦੇ ਹਨ
  ਤੁਹਾਡੇ ਲਈ (ਇਸ `x-agent-foundry-call-id` ਹੈਡਰ ਵਿੱਚ)। ਇਸ ਨੂੰ ਕਦੇ ਵੀ ਹਾਰਡ-ਕੋਡ ਨਾ ਕਰੋ ਜਾਂ ਦੁਬਾਰਾ ਵਰਤੋ
  ਕਿਸੇ ਹੋਰ ਬੇਨਤੀ ਤੋਂ।
- [OpenAPI ਟੂਲ OAuth ਪਛਾਣ ਪਾਸਥਰੂ ਦਾ ਸਮਰਥਨ ਨਹੀਂ ਕਰਦੇ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  toolbox ਵਿੱਚ ਵੀ ਨਹੀਂ। ਉਹਨਾਂ ਲਈ ਬੇਨਾਮ, ਕੁੰਜੀ-ਅਧਾਰਿਤ ਜਾਂ ਪ੍ਰਬੰਧਿਤ ਪਛਾਣ ਵਾਲਾ
  ਪ੍ਰਮਾਣੀਕਰਨ ਵਰਤੋ।
- ਦੋ ਵੱਖਰੇ ਉਪਭੋਗਤਾਵਾਂ ਨਾਲ ਜਾਂਚ ਕਰੋ ਅਤੇ ਪੁਸ਼ਟੀ ਕਰੋ ਕਿ ਹਰ ਇੱਕ ਨੂੰ ਸਿਰਫ਼ ਆਪਣਾ ਡਾਟਾ ਹੀ ਦਿਖਦਾ ਹੈ।
  ਟੋਕਨ ਜਾਂ ਸਹਿਮਤੀ ਲਿੰਕਾਂ ਨੂੰ ਲੌਗ ਨਾ ਕਰੋ।

ਇਹ ਧਾਰਨਾਵਾਂ ਵੇਖੋ:
[ਉਪਭੋਗਤਾ ਡੈਲੀਗੇਸ਼ਨ ਦੇ ਵਿਕਲਪ](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
ਅਤੇ
[ਏਜੰਟ ਨੂੰ toolbox ਨਾਲ ਕਨੈਕਟ ਕਰੋ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## ਪੂਰਵਦਰਸ਼ਨ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ

ਇਹ toolbox ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ **ਪੂਰਵਦਰਸ਼ਨ**. ਵਿੱਚ ਹਨ। ਇਹ ਬਦਲ ਸਕਦੀਆਂ ਹਨ ਅਤੇ ਸ਼ਾਇਦ
ਹਰ ਖੇਤਰ ਵਿੱਚ ਉਪਲਬਧ ਨਾ ਹੋਣ:

- **ਹੁਨਰ** (**ਪੂਰਵਦਰਸ਼ਨ**):
  [ਹੁਨਰ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **ਪ੍ਰਬੰਧਿਤ ਕਨੈਕਟਰ** (**ਪੂਰਵਦਰਸ਼ਨ**): ਇਹਨਾਂ ਨਾਲ ਸੰਚਾਲਿਤ ਪ੍ਰਬੰਧਿਤ MCP ਸਰਵਰ
  [ਕਨੈਕਟਰ ਨੇਮਸਪੇਸ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- **ਲੰਬੇ ਸਮੇਂ ਤੱਕ ਚੱਲਣ ਵਾਲੇ ਕਾਰਜ** (**ਪੂਰਵਦਰਸ਼ਨ**):
  [ਲੰਬੇ ਸਮੇਂ ਤੱਕ ਚੱਲਣ ਵਾਲੀਆਂ ਕਾਰਵਾਈਆਂ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  Learn ਇਸ ਵਿਸ਼ੇਸ਼ਤਾ ਨੂੰ MCP ਵਿਸ਼ੇਸ਼ਤਾ ਨਾਲ ਜੋੜਦਾ ਹੈ `2025-11-25`. ਇਸ ਕੋਰਸ
  ਵਿਰੁੱਧ ਇਸਦੀ ਜਾਂਚ ਨਹੀਂ ਕੀਤੀ `2026-07-28`; ਵੇਖੋ
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** ਪ੍ਰਮਾਣੀਕਰਨ (**ਪੂਰਵਦਰਸ਼ਨ**): ਵੇਖੋ
  [ਵਰਤੋਂਕਾਰ ਦੀ ਥਾਂ ਸਾਈਨ ਇਨ ਕਰੋ](#sign-in-on-the-users-behalf).

ਨਮੂਨੇ ਕਿਸੇ ਵੀ ਪੂਰਵਦਰਸ਼ਨ ਵਿਸ਼ੇਸ਼ਤਾ 'ਤੇ ਨਿਰਭਰ ਨਹੀਂ ਕਰਦੇ।

## ਨਮੂਨੇ ਚਲਾਓ

1. ਘੱਟੋ-ਘੱਟ ਇੱਕ ਟੂਲ ਵਾਲਾ ਟੂਲਬਾਕਸ ਬਣਾਓ ਜਾਂ ਮੌਜੂਦਾ ਟੂਲਬਾਕਸ ਵਰਤੋ। ਮਨਜ਼ੂਰੀ ਦੀ ਜਾਂਚ ਨੂੰ
   ਕੰਮ ਕਰਦਾ ਦੇਖਣ ਲਈ, ਇੱਕ ਟੂਲ ਨੂੰ `require_approval=always`ਚਿੰਨ੍ਹਿਤ ਕਰੋ। ਪਾਲਣਾ ਕਰੋ
   [ਟੂਲਬਾਕਸ ਦਾ ਐਂਡਪੌਇੰਟ ਪ੍ਰਾਪਤ ਕਰੋ](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   ਪਾਠ 3.16 ਵਿੱਚ।
2. ਦੀ ਪਾਲਣਾ ਕਰੋ [Python README](python/README.md) ਜਾਂ
   [.NET README](dotnet/README.md) ਸੈੱਟ ਅੱਪ ਕਰਨ ਲਈ `.env`, ਏਜੰਟ ਸ਼ੁਰੂ ਕਰੋ ਅਤੇ ਚਲਾਓ
   ਕਾਲਰ ਨੂੰ।
3. ਅਜਿਹਾ ਸਵਾਲ ਪੁੱਛੋ ਜਿਸ ਲਈ ਮਨਜ਼ੂਰੀ ਵਾਲੇ ਟੂਲ ਦੀ ਲੋੜ ਹੋਵੇ। ਜਵਾਬ ਦਿਓ `n` ਪਹਿਲਾਂ ਅਤੇ ਪੁਸ਼ਟੀ ਕਰੋ ਕਿ
   ਟੂਲ ਨਹੀਂ ਚੱਲਦਾ। ਫਿਰ ਦੁਬਾਰਾ ਪੁੱਛੋ ਅਤੇ ਜਵਾਬ ਦਿਓ `y`.
4. ਆਫ਼ਲਾਈਨ ਟੈਸਟ ਚਲਾਓ। ਇਹ Azure ਤੋਂ ਬਿਨਾਂ ਮਨਜ਼ੂਰੀ ਦੇ ਨਿਯਮਾਂ ਦੀ ਜਾਂਚ ਕਰਦੇ ਹਨ।

## ਹੋਰ ਭਾਸ਼ਾਵਾਂ

Microsoft ਸਿਰਫ਼ **Python ਅਤੇ .NET** ਲਈ ਟੂਲਬਾਕਸ ਏਕੀਕਰਨ ਸੰਭਾਲਦਾ ਹੈ, ਇਸ ਲਈ ਇਸ
ਪਾਠ ਵਿੱਚ TypeScript, Java ਜਾਂ Rust ਦੇ ਨਮੂਨੇ ਸ਼ਾਮਲ ਨਹੀਂ ਹਨ। ਕਿਸੇ ਹੋਰ ਭਾਸ਼ਾ
ਨੂੰ ਇੱਕ ਸਧਾਰਨ MCP Streamable HTTP ਕਲਾਇੰਟ, ਆਪਣਾ Entra ਸਾਈਨ-ਇਨ
`https://ai.azure.com/.default`ਲਈ, ਅਤੇ ਹੋਸਟ ਕੀਤੇ ਏਜੰਟ ਦੇ
ਰਨਟਾਈਮ ਇਕਰਾਰਨਾਮੇ
([ਨਾਲ ਟੂਲਬਾਕਸ ਦੀ ਲੋੜ ਹੋਵੇਗੀ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
ਹੋਰ ਭਾਸ਼ਾਵਾਂ ਦੇ ਨਮੂਨਿਆਂ ਦੀ ਯੋਜਨਾ ਬਣਾਈ ਗਈ ਹੈ। ਇਹਨਾਂ ਦੀ ਜਾਂਚ ਦੀ ਉਡੀਕ ਹੈ
MCP ਵਿਸ਼ੇਸ਼ਤਾ ਦੇ ਵਿਰੁੱਧ `2026-07-28`; ਤਰੱਕੀ ਇੱਥੇ ਵੇਖੋ
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## ਕੰਮ ਪੂਰਾ ਹੋਣ 'ਤੇ ਸਾਫ਼-ਸਫ਼ਾਈ ਕਰੋ

ਤੁਸੀਂ ਜੋ ਬਣਾਇਆ ਹੈ, ਉਸਨੂੰ ਮਿਟਾਓ ਤਾਂ ਜੋ ਇਸਦਾ ਖ਼ਰਚਾ ਦੇਣਾ ਬੰਦ ਹੋ ਜਾਵੇ। ਵਰਤੋ
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` 1.25 ਜਾਂ ਇਸ ਤੋਂ ਬਾਅਦ ਦਾ ਸੰਸਕਰਣ, ਨਾਲ `microsoft.foundry` ਐਕਸਟੈਂਸ਼ਨ):

1. ਸਥਾਨਕ ਏਜੰਟ ਬੰਦ ਕਰੋ (Ctrl+C) ਅਤੇ ਆਪਣੀ `.env`
   ਫ਼ਾਈਲ ਮਿਟਾਓ। ਜੇ ਤੁਸੀਂ Python ਹੋਸਟ ਚਲਾਇਆ ਸੀ, ਤਾਂ ਤੁਸੀਂ ਇਸਦਾ ਸਥਾਨਕ ਸਟੇਟ ਫੋਲਡਰ ਵੀ ਮਿਟਾ ਸਕਦੇ ਹੋ
   (`~/.agentserver/state_stores`, ਜਾਂ ਇਸ ਫੋਲਡਰ ਨੂੰ `AGENTSERVER_STATE_ROOT`).
2. ਟੂਲਬਾਕਸ ਮਿਟਾਓ। ਇਸ ਤੋਂ ਬਾਅਦ ਇਸਦਾ ਐਂਡਪੌਇੰਟ ਕੰਮ ਨਹੀਂ ਕਰੇਗਾ:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   ਜੇ ਟੂਲਬਾਕਸ ਤੁਹਾਡੀ `azure.yaml`, `azd deploy --all`
   ਵਿੱਚ ਘੋਸ਼ਿਤ ਹੈ, ਤਾਂ ਇਹ ਇਸਨੂੰ ਮੁੜ ਬਣਾਉਂਦਾ ਹੈ; ਇਸਨੂੰ `azure.yaml` ਵਿੱਚੋਂ ਵੀ ਹਟਾਓ।
3. ਸਿਰਫ਼ ਇਸ ਪਾਠ ਲਈ ਬਣਾਏ ਕਨੈਕਸ਼ਨ ਮਿਟਾਓ:

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. ਜੇ `azd` ਤੁਸੀਂ ਇਸ ਪਾਠ ਲਈ Foundry ਪ੍ਰੋਜੈਕਟ ਬਣਾਇਆ ਸੀ, ਤਾਂ ਚਲਾਓ `azd down` ਉਸ ਫੋਲਡਰ ਤੋਂ
   । ਇਹ ਪ੍ਰੋਜੈਕਟ ਦੇ ਸਰੋਤ ਸਮੂਹ ਅਤੇ ਉਸ ਵਿੱਚ ਮੌਜੂਦ
   ਹਰ ਚੀਜ਼ ਨੂੰ ਪੱਕੇ ਤੌਰ 'ਤੇ ਮਿਟਾ ਦਿੰਦਾ ਹੈ, ਇਸ ਲਈ ਇਸਨੂੰ ਸਾਂਝੇ ਪ੍ਰੋਜੈਕਟ 'ਤੇ ਨਾ ਚਲਾਓ। ਜੇ ਤੁਸੀਂ ਚੁਣਿਆ ਸੀ
   ਕੋਈ **ਮੌਜੂਦਾ** ਪ੍ਰੋਜੈਕਟ, `azd down` ਤਾਂ ਪ੍ਰੋਜੈਕਟ ਅਤੇ ਇਸਦਾ ਸਰੋਤ ਸਮੂਹ
   ਅਤੇ ਤੁਹਾਡੇ ਵੱਲੋਂ ਤੈਨਾਤ ਕੀਤਾ ਕੋਈ ਵੀ ਹੋਸਟ ਕੀਤਾ ਏਜੰਟ ਜਿਉਂ ਦਾ ਤਿਉਂ ਰਹਿੰਦਾ ਹੈ; ਜਿਨ੍ਹਾਂ ਦੀ ਹੁਣ ਲੋੜ ਨਹੀਂ, ਉਹਨਾਂ ਨੂੰ
   ਵੱਖਰੇ ਤੌਰ 'ਤੇ (ਉਦਾਹਰਨ ਲਈ, Foundry ਪੋਰਟਲ ਵਿੱਚ).
5. ਜੇ ਤੁਸੀਂ ਸਿਰਫ਼ ਇਸ ਪਾਠ ਲਈ ਕੋਈ ਸਰੋਤ ਸਮੂਹ ਬਣਾਇਆ ਸੀ, ਤਾਂ ਤੁਸੀਂ ਇਸਨੂੰ
   ਇਸ ਦੀ ਬਜਾਏ Azure ਪੋਰਟਲ ਵਿੱਚ ਮਿਟਾ ਸਕਦੇ ਹੋ।

ਵੇਖੋ [ਸਰੋਤਾਂ ਦੀ ਸਾਫ਼-ਸਫ਼ਾਈ ਕਰੋ](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## ਸਮੱਸਿਆ-ਨਿਵਾਰਣ

| ਲੱਛਣ | ਕੀ ਜਾਂਚਣਾ ਹੈ |
| --- | --- |
| ਸੈਟਿੰਗ ਗੁੰਮ ਹੋਣ ਦੀ ਗ਼ਲਤੀ ਨਾਲ ਏਜੰਟ ਬੰਦ ਹੋ ਜਾਂਦਾ ਹੈ | ਕਾਪੀ ਕਰੋ `.env.example` ਵਿੱਚ `.env` ਅਤੇ ਹਰ ਮੁੱਲ ਭਰੋ। |
| ਟੂਲਬਾਕਸ ਤੋਂ HTTP 401 ਜਾਂ 403 | ਦੁਬਾਰਾ ਸਾਈਨ ਇਨ ਕਰੋ `az login`, ਅਤੇ ਪ੍ਰੋਜੈਕਟ 'ਤੇ ਆਪਣੀ ਭੂਮਿਕਾ ਦੀ ਜਾਂਚ ਕਰੋ। ਵੇਖੋ [ਏਜੰਟ ਨੂੰ ਟੂਲਬਾਕਸ ਨਾਲ ਪ੍ਰਮਾਣਿਤ ਕਰੋ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| ਏਜੰਟ ਸ਼ੁਰੂ ਹੁੰਦਾ ਹੈ ਪਰ ਇਸਦੇ ਕੋਲ ਕੋਈ ਟੂਲ ਨਹੀਂ | ਜਾਂਚੋ `TOOLBOX_NAME` ਅਤੇ ਇਹ ਵੀ ਕਿ ਡਿਫ਼ਾਲਟ ਸੰਸਕਰਣ ਵਿੱਚ ਟੂਲ ਹਨ। ਵੇਖੋ [ਕਨੈਕਸ਼ਨ ਦੀ ਸਮੱਸਿਆ-ਨਿਵਾਰਣ ਕਰੋ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| ਮਨਜ਼ੂਰੀ ਦਾ ਪ੍ਰੌਂਪਟ ਨਹੀਂ ਦਿਸਦਾ | ਟੂਲ ਨੂੰ `require_approval=always` ਉਸ ਸੰਸਕਰਣ ਵਿੱਚ ਚਿੰਨ੍ਹਿਤ ਨਹੀਂ ਕੀਤਾ ਗਿਆ ਜੋ ਤੁਹਾਡਾ ਏਜੰਟ ਵਰਤਦਾ ਹੈ। ਸੰਸਕਰਣ ਜਾਂਚੋ, ਜਾਂ ਇਸਨੂੰ ਪੱਕਾ ਨਿਰਧਾਰਤ ਕਰੋ। |
| ਮਨਜ਼ੂਰੀ ਵਾਲਾ ਜਵਾਬ ਰੱਦ ਕੀਤਾ ਜਾਂਦਾ ਹੈ | ਕਾਲਰ ਨੇ ਜਵਾਬ ਨਵੀਂ ਗੱਲਬਾਤ ਵਿੱਚ ਭੇਜਿਆ, ਜਾਂ ਸਟੋਰੇਜ ਬੰਦ ਸੀ। ਇਸਨੂੰ ਇਸ ਨਾਲ ਭੇਜੋ `previous_response_id` ਅਤੇ `store` ਨੂੰ ਸੈੱਟ ਨਾ ਕਰੋ `false`. |
| ਕਾਲਰ ਬਿਨਾਂ ਪੁੱਛੇ ਇਨਕਾਰ ਕਰਦਾ ਹੈ | ਇਨਪੁੱਟ ਇੰਟਰਐਕਟਿਵ ਨਹੀਂ ਹੈ (ਪਾਈਪ ਰਾਹੀਂ ਦਿੱਤਾ ਗਿਆ ਹੈ ਜਾਂ CI ਵਿੱਚ ਹੈ)ਕਾਲਰ ਨੂੰ ਟਰਮੀਨਲ ਵਿੱਚ ਚਲਾਓ। |
| ਹੋਰ ਕੁਝ | ਵੇਖੋ [ਪਾਠ 3.16 ਦੀ ਸਮੱਸਿਆ-ਨਿਵਾਰਣ](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) ਅਤੇ [ਸਮੱਸਿਆ-ਨਿਵਾਰਣ ਕਰੋ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot)। ਸਹਾਇਤਾ ਬੇਨਤੀਆਂ ਵਿੱਚ ਕਦੇ ਵੀ ਟੋਕਨ ਸ਼ਾਮਲ ਨਾ ਕਰੋ। |

## ਆਪਣੀ ਸਮਝ ਦੀ ਜਾਂਚ ਕਰੋ

1. ਇੱਕ ਟੂਲ ਨੂੰ `require_approval=always`ਚਿੰਨ੍ਹਿਤ ਕੀਤਾ ਗਿਆ ਹੈ। ਮਨਜ਼ੂਰੀ ਤੋਂ ਬਿਨਾਂ ਹੋਣ ਵਾਲੀ ਕਾਲ ਨੂੰ ਕੀ ਰੋਕਦਾ ਹੈ?
   *ਤੁਹਾਡਾ ਕੋਡ: ਕਾਲਰ ਵਰਤੋਂਕਾਰ ਨੂੰ ਪੁੱਛਦਾ ਹੈ ਅਤੇ ਸਿਰਫ਼ ਸਪਸ਼ਟ ਹਾਂ ਕਹਿਣ 'ਤੇ ਮਨਜ਼ੂਰੀ ਦਿੰਦਾ ਹੈ।
   ਟੂਲਬਾਕਸ ਐਂਡਪੌਇੰਟ ਕਾਲ ਨੂੰ ਨਹੀਂ ਰੋਕਦਾ.*
2. ਤੁਹਾਡਾ ਕਾਲਰ CI ਵਿੱਚ ਬਿਨਾਂ ਟਰਮੀਨਲ ਦੇ ਚੱਲਦਾ ਹੈ। ਮਨਜ਼ੂਰੀ ਦੀ ਜਾਂਚ ਨੂੰ ਕੀ ਕਰਨਾ ਚਾਹੀਦਾ ਹੈ?
   *ਕਾਲ ਤੋਂ ਇਨਕਾਰ ਕਰੋ.*
3. ਤੁਸੀਂ ਟੂਲਬਾਕਸ ਦਾ ਸੰਸਕਰਣ 3 ਬਣਾਇਆ, ਪਰ ਏਜੰਟ ਹਾਲੇ ਵੀ ਸੰਸਕਰਣ 2 ਵਰਤਦੇ ਹਨ। ਕਿਉਂ?
   *ਸੰਸਕਰਣ 3 ਨੂੰ ਡਿਫ਼ਾਲਟ ਵਜੋਂ ਤਰੱਕੀ ਨਹੀਂ ਦਿੱਤੀ ਗਈ। ਇਸਨੂੰ ਤਰੱਕੀ ਦਿਓ, ਜਾਂ ਏਜੰਟਾਂ ਨੂੰ ਇਸ ਨਾਲ ਪੱਕਾ ਜੋੜੋ
   ਸੰਸਕਰਣ 3 ਦਾ ਡਿਵੈਲਪਰ ਐਂਡਪੌਇੰਟ.*
4. ਤੁਹਾਨੂੰ ਟੂਲ ਖੋਜ ਕਦੋਂ ਚਾਲੂ ਕਰਨੀ ਚਾਹੀਦੀ ਹੈ? *ਜਦੋਂ ਟੂਲਬਾਕਸ ਵਿੱਚ ਬਹੁਤ ਸਾਰੇ ਟੂਲ ਹੋਣ (Learn
   10–15 ਤੋਂ ਵੱਧ ਦਾ ਸੁਝਾਅ ਦਿੰਦਾ ਹੈ).*

## ਸਾਰ ਅਤੇ ਅਗਲਾ ਕਦਮ

ਤੁਸੀਂ ਇੱਕ ਹੋਸਟ ਕੀਤਾ ਏਜੰਟ ਚਲਾਇਆ ਜੋ Foundry ਟੂਲਬਾਕਸ ਤੋਂ ਆਪਣੇ ਟੂਲ ਲੈਂਦਾ ਹੈ, ਅਤੇ ਤੁਸੀਂ
ਆਪਣੇ ਕੋਡ ਵਿੱਚ ਮਨਜ਼ੂਰੀ ਦੀ ਜਾਂਚ ਸ਼ਾਮਲ ਕੀਤੀ ਕਿਉਂਕਿ ਟੂਲਬਾਕਸ ਇਸਨੂੰ ਲਾਗੂ ਨਹੀਂ ਕਰਦਾ
`require_approval`। ਤੁਸੀਂ ਇਹ ਵੀ ਦੇਖਿਆ ਕਿ ਸੰਸਕਰਣਾਂ ਨੂੰ ਕਿਵੇਂ ਪੱਕਾ ਕਰਨਾ ਹੈ, ਵੱਡੇ ਟੂਲਬਾਕਸਾਂ ਵਿੱਚ ਖੋਜ ਕਿਵੇਂ ਕਰਨੀ ਹੈ,
ਅਤੇ ਵਰਤੋਂਕਾਰ ਦੀ ਥਾਂ ਸਾਈਨ ਇਨ ਕਿਵੇਂ ਕਰਨਾ ਹੈ। ਯਾਦ ਰੱਖੋ ਕਿ [ਸਾਫ਼-ਸਫ਼ਾਈ ਕਰੋ](#clean-up-when-you-finish),
ਫਿਰ ਵਾਪਸ ਜਾਓ [ਉੱਨਤ ਵਿਸ਼ਿਆਂ ਦੀ ਝਲਕ](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->