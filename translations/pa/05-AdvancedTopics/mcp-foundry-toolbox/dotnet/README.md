# .NET ਨਮੂਨਾ: Foundry Toolbox ਨਾਲ ਹੋਸਟ ਕੀਤਾ ਏਜੰਟ

**ਵਿਕਲਪਿਕ – ਕਲਾਉਡ ਲੋੜੀਂਦਾ.** ਇਹ ਨਮੂਨਾ ਇਸ ਦਾ ਹਿੱਸਾ ਹੈ
[ਪਾਠ 5.18](../README.md), ਜੋ ਮੁਫ਼ਤ ਸ਼ੁਰੂਆਤੀ ਟਰੈਕ ਤੋਂ ਬਾਹਰ ਹੈ।

> [!WARNING]
> **Azure ਦੀ ਲੋੜ (ਭੁਗਤਾਨਯੋਗ ਸਰੋਤ).** ਤੁਹਾਨੂੰ ਇੱਕ Azure ਸਬਸਕ੍ਰਿਪਸ਼ਨ, ਇੱਕ
> toolbox ਵਾਲਾ Microsoft Foundry ਪ੍ਰੋਜੈਕਟ, ਅਤੇ ਤੈਨਾਤ ਕੀਤਾ ਮਾਡਲ ਚਾਹੀਦਾ ਹੈ। ਇਹ
> ਸਰੋਤ ਮੌਜੂਦ ਰਹਿਣ ਤੱਕ ਪੈਸਾ ਖਰਚ ਕਰ ਸਕਦੇ ਹਨ। ਪਾਲਣਾ ਕਰੋ
> [ਸਾਫ਼-ਸਫ਼ਾਈ](#clean-up) ਜਦੋਂ ਤੁਸੀਂ ਪੂਰਾ ਕਰ ਲਵੋ।

<!-- Separate callouts. -->

> ਇਹ ਪਾਠ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ [MCP ਨਿਰਧਾਰਨ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ਹੋਸਟ ਕੀਤੇ ਐਂਡਪੌਇੰਟ ਬਾਰੇ ਸਾਵਧਾਨੀ:** ਇਹ ਨਿਸ਼ਾਨਾ ਇਸ ਕੋਰਸ ਦੇ ਸਥਾਨਕ ਕੋਡ
ਅਤੇ ਟੂਲਿੰਗ 'ਤੇ ਲਾਗੂ ਹੁੰਦਾ ਹੈ, ਹੋਸਟ ਕੀਤੇ Foundry Toolbox ਐਂਡਪੌਇੰਟ 'ਤੇ ਨਹੀਂ। ਇਹ ਨਮੂਨਾ ਇਹ
ਪੁਸ਼ਟੀ ਨਹੀਂ ਕਰਦਾ ਕਿ ਉਹ ਐਂਡਪੌਇੰਟ MCP ਦਾ ਕਿਹੜਾ ਰੀਵਿਜ਼ਨ ਬੋਲਦਾ ਹੈ। ਭਰੋਸਾ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ
[ਪਾਠ 5.18](../README.md) ਕਿਸੇ ਵੀ `2026-07-28` ਵਿਹਾਰ 'ਤੇ ਭਰੋਸਾ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ, ਅਤੇ
ਤਰੱਕੀ ਦਾ ਰਿਕਾਰਡ ਰੱਖੋ [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## ਇੱਥੇ ਕੀ ਹੈ

| ਪ੍ਰੋਜੈਕਟ | ਉਦੇਸ਼ |
| --- | --- |
| [`HostedAgent`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | ਹੋਸਟ ਕੀਤਾ ਏਜੰਟ `http://localhost:8088`. ਇਸਨੂੰ ਆਪਣੇ ਟੂਲ ਇੱਕ ਅਜਿਹੇ toolbox ਤੋਂ ਮਿਲਦੇ ਹਨ ਜਿਸ ਵਿੱਚ `AddFoundryToolboxes`. |
| [`Caller`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | ਏਜੰਟ ਨੂੰ ਸਵਾਲ ਭੇਜਦਾ ਹੈ ਅਤੇ ਮਨਜ਼ੂਰੀ ਦੀ ਲੋੜ ਵਾਲਾ ਕੋਈ ਵੀ ਟੂਲ ਚੱਲਣ ਤੋਂ ਪਹਿਲਾਂ ਤੁਹਾਨੂੰ ਪੁੱਛਦਾ ਹੈ। |
| [`Caller/ApprovalGate.cs`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) | ਮਨਜ਼ੂਰੀ ਜਾਂਚ। ਕੋਈ ਪੈਕੇਜ ਨਿਰਭਰਤਾਵਾਂ ਨਹੀਂ, ਇਸ ਲਈ ਜਾਂਚਣਾ ਆਸਾਨ ਹੈ। |
| [`tests`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/tests/Program.cs) | ਮਨਜ਼ੂਰੀ ਜਾਂਚ ਦੇ ਔਫਲਾਈਨ ਸਮੋਕ ਟੈਸਟ। Azure ਦੀ ਲੋੜ ਨਹੀਂ। |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/.env.example) | ਤੁਹਾਡੀਆਂ ਸੈਟਿੰਗਾਂ ਲਈ ਟੈਂਪਲੇਟ। ਇਸਨੂੰ `.env`ਵਿੱਚ ਕਾਪੀ ਕਰੋ; ਕਦੇ ਕਮਿਟ ਨਾ ਕਰੋ `.env`. |

`HostedAgent` ਵਰਤਦਾ ਹੈ `Microsoft.Agents.AI.Foundry` ਅਤੇ
`Microsoft.Agents.AI.Foundry.Hosting` `1.28.0-preview.261106.1`, ਜੋ ਹਨ
ਪੂਰਵ-ਰਿਲੀਜ਼ ਪੈਕੇਜ।

## ਪੂਰਵ-ਲੋੜਾਂ

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0).
- ਇੱਕ Azure ਸਬਸਕ੍ਰਿਪਸ਼ਨ, ਇੱਕ Foundry ਪ੍ਰੋਜੈਕਟ, ਇੱਕ ਤੈਨਾਤ ਕੀਤਾ ਚੈਟ ਮਾਡਲ ਅਤੇ ਇੱਕ
  toolbox। ਮਨਜ਼ੂਰੀ ਡੈਮੋ ਲਈ, toolbox ਦੇ ਇੱਕ ਟੂਲ ਨੂੰ
  `require_approval=always`ਵਜੋਂ ਚਿੰਨ੍ਹਿਤ ਕਰੋ। ਵੇਖੋ
  [toolbox ਐਂਡਪੌਇੰਟ ਪ੍ਰਾਪਤ ਕਰੋ](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- ਇਹ [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  ਨਾਲ ਸਾਈਨ ਇਨ ਕੀਤਾ ਹੋਇਆ `az login`, ਅਤੇ ਪ੍ਰੋਜੈਕਟ ਤੱਕ ਪਹੁੰਚ ਹੋਣੀ ਚਾਹੀਦੀ ਹੈ।

## ਸੈੱਟਅੱਪ

ਇਹ ਕਮਾਂਡਾਂ ਇਸ `dotnet` ਫੋਲਡਰ ਤੋਂ ਚਲਾਓ:

```bash
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

ਸੋਧੋ `.env` ਅਤੇ ਇਹ ਸੈੱਟ ਕਰੋ:

- `FOUNDRY_PROJECT_ENDPOINT`: ਤੁਹਾਡਾ ਪ੍ਰੋਜੈਕਟ ਐਂਡਪੌਇੰਟ,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `FOUNDRY_MODEL`: ਤੁਹਾਡੇ ਮਾਡਲ ਡਿਪਲੌਇਮੈਂਟ ਦਾ ਨਾਮ।
- `TOOLBOX_NAME`: ਤੁਹਾਡੇ toolbox ਦਾ ਨਾਮ।

ਜੇ ਇਹਨਾਂ ਵਿੱਚੋਂ ਕੋਈ ਵੀ ਚੀਜ਼ ਮੌਜੂਦ ਨਾ ਹੋਵੇ, ਤਾਂ ਏਜੰਟ ਇੱਕ ਗਲਤੀ ਨਾਲ ਰੁਕ ਜਾਂਦਾ ਹੈ। `AddFoundryToolboxes`
toolbox ਦੇ ਖਪਤਕਾਰ ਐਂਡਪੌਇੰਟ ਨਾਲ ਜੁੜਦਾ ਹੈ, ਇਸ ਲਈ ਇਹ ਨਮੂਨਾ ਹਮੇਸ਼ਾ
toolbox ਦੇ ਡਿਫਾਲਟ ਵਰਜਨ ਦੀ ਵਰਤੋਂ ਕਰਦਾ ਹੈ। ਨਵਾਂ ਵਰਜਨ ਵਰਤਣ ਲਈ, ਇਸਨੂੰ ਪ੍ਰਮੋਟ ਕਰੋ; ਵੇਖੋ
[toolbox ਵਰਜਨ ਨੂੰ ਪਿੰਨ ਕਰੋ](../README.md#pin-a-toolbox-version).

## ਔਫਲਾਈਨ ਟੈਸਟ ਚਲਾਓ

```bash
dotnet run --project tests
```

ਚਲਾਉਣ 'ਤੇ ਹਰ ਜਾਂਚ ਲਈ `PASS` ਛਪਦਾ ਹੈ ਅਤੇ ਜੇ ਕੋਈ ਵੀ
ਜਾਂਚ ਅਸਫਲ ਹੋਵੇ ਤਾਂ ਗੈਰ-ਜ਼ੀਰੋ ਕੋਡ ਨਾਲ ਬੰਦ ਹੁੰਦਾ ਹੈ।

## ਏਜੰਟ ਅਤੇ ਕਾਲਰ ਚਲਾਓ

1. ਇੱਕ ਟਰਮੀਨਲ ਵਿੱਚ ਹੋਸਟ ਕੀਤਾ ਏਜੰਟ ਸ਼ੁਰੂ ਕਰੋ:

   ```bash
   dotnet run --project HostedAgent
   ```

2. ਦੂਜੇ ਟਰਮੀਨਲ ਵਿੱਚ, ਅਜਿਹਾ ਸਵਾਲ ਪੁੱਛੋ ਜਿਸ ਲਈ ਤੁਹਾਡੇ ਮਨਜ਼ੂਰੀ ਟੂਲ ਦੀ ਲੋੜ ਹੋਵੇ:

   ```bash
   dotnet run --project Caller -- "Use the toolbox to answer: what's on my calendar today?"
   ```

3. ਜਦੋਂ ਏਜੰਟ ਨੂੰ ਮਨਜ਼ੂਰੀ ਦੀ ਲੋੜ ਵਾਲਾ ਟੂਲ ਚਾਹੀਦਾ ਹੋਵੇ, ਤਾਂ ਕਾਲਰ ਟੂਲ ਦਾ
   ਨਾਮ ਅਤੇ ਆਰਗੂਮੈਂਟ ਦਿਖਾਉਂਦਾ ਹੈ ਅਤੇ ਪੁੱਛਦਾ ਹੈ `Approve this MCP tool call? (y/N):`। ਲਿਖੋ `n`
   (ਜਾਂ Enter ਦਬਾਓ) ਅਤੇ ਪੁਸ਼ਟੀ ਕਰੋ ਕਿ ਟੂਲ ਨਹੀਂ ਚੱਲਦਾ। ਕਾਲਰ ਨੂੰ
   ਦੁਬਾਰਾ ਚਲਾਓ ਅਤੇ ਲਿਖੋ `y` ਤਾਂ ਜੋ ਇਸਨੂੰ ਚੱਲਣ ਦਿਓ।

ਜੇ ਤੁਸੀਂ ਕਾਲਰ ਵਿੱਚ ਇਨਪੁੱਟ ਰੀਡਾਇਰੈਕਟ ਕਰਦੇ ਹੋ, ਤਾਂ ਇਹ ਬਿਨਾਂ ਪੁੱਛੇ ਹਰ ਮਨਜ਼ੂਰੀ ਬੇਨਤੀ ਨੂੰ
ਰੱਦ ਕਰ ਦਿੰਦਾ ਹੈ। ਕਾਲਰ ਕਦੇ ਵੀ `"store": false`ਨਹੀਂ ਭੇਜਦਾ, ਕਿਉਂਕਿ ਹੋਸਟ ਨੂੰ
ਤੁਹਾਡੇ ਜਵਾਬ ਨੂੰ ਇਸਦੀ ਬੇਨਤੀ ਨਾਲ ਮਿਲਾਉਣ ਲਈ ਸਟੋਰ ਕੀਤੀ ਸਥਿਤੀ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ। ਵੇਖੋ
[ਮਨਜ਼ੂਰੀ ਦੇਣਾ ਤੁਹਾਡੇ ਕੋਡ ਦੀ ਜ਼ਿੰਮੇਵਾਰੀ ਹੈ](../README.md#approval-is-your-codes-job).

## ਸਾਫ਼-ਸਫ਼ਾਈ

1. ਏਜੰਟ ਨੂੰ Ctrl+C ਨਾਲ ਰੋਕੋ ਅਤੇ ਮਿਟਾਓ `.env`.
2. toolbox ਅਤੇ ਤੁਹਾਡੇ ਬਣਾਏ ਹੋਰ ਸਰੋਤ ਮਿਟਾਓ। ਪਾਲਣਾ ਕਰੋ
   [ਪੂਰਾ ਕਰਨ 'ਤੇ ਸਾਫ਼-ਸਫ਼ਾਈ ਕਰੋ](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->