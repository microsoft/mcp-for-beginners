# Tasks ਐਕਸਟੈਂਸ਼ਨ: ਪ੍ਰੌਮਿਸ ਦੀ ਬਜਾਏ ਟਾਸਕ ਵਾਪਸ ਕਰੋ

ਇਹ ਪਾਠ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ [MCP ਨਿਰਧਾਰਨ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ਕੁਝ ਟੂਲ ਕਾਲਾਂ ਨੂੰ ਪੂਰਾ ਹੋਣ ਵਿੱਚ ਉਸ ਸਮੇਂ ਤੋਂ ਵੱਧ ਲੱਗਦਾ ਹੈ ਜਿੰਨਾ ਕਲਾਇੰਟ ਨੂੰ ਉਡੀਕ ਕਰਨੀ ਚਾਹੀਦੀ ਹੈ। Tasks
ਐਕਸਟੈਂਸ਼ਨ ਨਾਲ, ਸਰਵਰ ਇੱਕ `tools/call` ਦੀ ਬਜਾਏ ਟਾਸਕ ਹੈਂਡਲ ਦੇ ਨਾਲ ਜਵਾਬ ਦੇ ਸਕਦਾ ਹੈ
ਨਤੀਜਾ। ਤੁਹਾਡਾ ਕਲਾਇੰਟ ਉਹ ਹੈਂਡਲ ਸੰਭਾਲਦਾ ਹੈ, ਡਿਸਕਨੈਕਟ ਕਰਦਾ ਹੈ ਅਤੇ ਬਾਅਦ ਵਿੱਚ ਮੁੜ ਪੁੱਛਦਾ ਹੈ।
ਇਹ ਮੁੜ ਚਾਲੂ ਹੋਣ ਤੋਂ ਬਾਅਦ ਵੀ ਪੁੱਛ ਸਕਦਾ ਹੈ।

ਟਾਸਕ ਨੂੰ ਕੱਪੜੇ ਜਮ੍ਹਾਂ ਕਰਵਾਉਣ ਵਾਲੀ ਟਿਕਟ ਵਾਂਗ ਸਮਝੋ। ਤੁਸੀਂ ਆਪਣਾ ਕੋਟ ਦਿੰਦੇ ਹੋ ਅਤੇ ਕਾਊਂਟਰ ਉੱਤੇ ਉਡੀਕ ਕਰਨ ਦੀ ਬਜਾਏ
ਇੱਕ ਟਿਕਟ ਲੈਂਦੇ ਹੋ। ਤੁਸੀਂ ਜਾ ਸਕਦੇ ਹੋ, ਸਿਰਫ਼
ਟਿਕਟ ਨਾਲ ਵਾਪਸ ਆ ਸਕਦੇ ਹੋ ਅਤੇ ਪੁੱਛ ਸਕਦੇ ਹੋ ਕਿ ਤੁਹਾਡਾ ਕੋਟ ਤਿਆਰ ਹੈ ਜਾਂ ਨਹੀਂ। ਪਰ ਟਿਕਟ ਇਹ ਸਾਬਤ ਨਹੀਂ ਕਰਦੀ ਕਿ
ਕੋਟ ਤੁਹਾਡਾ ਹੈ, ਇਸ ਲਈ ਕਰਮਚਾਰੀ ਫਿਰ ਵੀ ਤੁਹਾਡੀ ਪਛਾਣ ਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ।

> [!IMPORTANT]
> Tasks ਇੱਕ ਅਧਿਕਾਰਤ MCP **ਐਕਸਟੈਂਸ਼ਨ**, ਹੈ, ਕੋਰ ਪ੍ਰੋਟੋਕੋਲ ਦਾ ਹਿੱਸਾ ਨਹੀਂ।
> [ਐਕਸਟੈਂਸ਼ਨਾਂ ਦੀ ਝਲਕ](https://modelcontextprotocol.io/extensions/overview)
> ਇਸਨੂੰ **ਬੀਟਾ**, ਕੋਰ ਵੱਲ ਰਾਹ ਵਿੱਚ (ਜਾਂਚ 2026-12-04 ਨੂੰ ਕੀਤੀ ਗਈ; ਪੰਨਾ
> ਇਸ ਪੜਾਅ ਲਈ ਕੋਈ ਤਾਰੀਖ ਨਹੀਂ ਦਿੰਦਾ). ਕਲਾਇੰਟ ਅਤੇ ਸਰਵਰ ਇਸਨੂੰ ਸਿਰਫ਼
> ਆਪਸੀ ਗੱਲਬਾਤ ਰਾਹੀਂ ਸਹਿਮਤੀ ਹੋਣ ਤੋਂ ਬਾਅਦ ਹੀ ਵਰਤਦੇ ਹਨ। Python SDK 2.3.0 ਵਿੱਚ Tasks ਦਾ ਕੋਈ ਬਿਲਟ-ਇਨ ਲਾਗੂਕਰਨ ਨਹੀਂ ਹੈ।
> ਇਸ ਵਿੱਚ ਸਿਰਫ਼ ਪੁਰਾਣੀਆਂ 2025-11-25 ਪ੍ਰਯੋਗਾਤਮਕ ਟਾਸਕ ਕਿਸਮਾਂ ਹਨ। ਇਹ ਲੈਬ
> SDK ਦੇ ਐਕਸਟੈਂਸ਼ਨ
> ਹੁੱਕਾਂ ਦੀ ਵਰਤੋਂ ਕਰਦੇ ਹੋਏ, ਐਕਸਟੈਂਸ਼ਨ ਦੇ ਵਾਇਰ ਇਕਰਾਰਨਾਮੇ ਨੂੰ ਖੁਦ ਲਾਗੂ ਕਰਦੀ ਹੈ: `Extension` ਅਤੇ `MethodBinding` ਸਰਵਰ ਉੱਤੇ, ਅਤੇ `ClientExtension`
> ਅਤੇ `ResultClaim` ਕਲਾਇੰਟ ਉੱਤੇ।

## ਸਿੱਖਣ ਦੇ ਉਦੇਸ਼

- ਹਰ ਬੇਨਤੀ ਲਈ `io.modelcontextprotocol/tasks` ਦੀ ਸਹਿਮਤੀ ਦਿਓ, ਅਤੇ ਦਿਖਾਓ ਕਿ
  ਸਰਵਰ ਉਸ ਕਲਾਇੰਟ ਲਈ ਕਦੇ ਵੀ Tasks ਨਹੀਂ ਵਰਤਦਾ ਜਿਸ ਨੇ ਸਹਿਮਤੀ ਨਹੀਂ ਦਿੱਤੀ।
- ਇੱਕੋ ਟੂਲ ਤੋਂ ਨਤੀਜੇ ਦੇ ਦੋਵੇਂ ਰੂਪ ਸੰਭਾਲੋ: ਤੁਰੰਤ `CallToolResult` ਅਤੇ
  ਇੱਕ `CreateTaskResult` ਦੇ ਨਾਲ `resultType: "task"`.
- ਟਾਸਕ ਹੈਂਡਲ ਸੰਭਾਲੋ, ਕਲਾਇੰਟ ਅਤੇ ਸਰਵਰ ਨੂੰ ਮੁੜ ਚਾਲੂ ਕਰੋ, ਅਤੇ ਉਸੇ
  ਹੈਂਡਲ ਨੂੰ `tasks/get`.
- ਸਰਵਰ ਵੱਲੋਂ ਸੁਝਾਏ ਗਏ `pollIntervalMs`ਦੀ ਪਾਲਣਾ ਕਰੋ, ਅਤੇ ਜੇ ਸਰਵਰ ਕੋਈ ਅੰਤਰਾਲ ਨਾ ਸੁਝਾਏ ਤਾਂ ਜਿਟਰ
  ਸਮੇਤ ਬੈਕਆਫ਼ ਵਰਤੋ।
- ਚੱਲ ਰਹੇ ਟਾਸਕ ਦੀ ਇਨਪੁੱਟ ਬੇਨਤੀ ਦਾ ਜਵਾਬ `tasks/update`.
- ਅੰਤਿਮ ਨਤੀਜੇ ਅਤੇ ਗਲਤੀਆਂ ਪੜ੍ਹੋ, ਅਤੇ `tasks/cancel` ਨੂੰ ਬੇਨਤੀ
  ਵਜੋਂ ਲਵੋ, ਗਾਰੰਟੀ ਵਜੋਂ ਨਹੀਂ।
- ਕਿਸੇ ਹੋਰ ਕਾਲਰ ਨੂੰ ਟਾਸਕ ਹੈਂਡਲ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕਰੋ।
- SEP-2133 ਦੇ ਆਮ ਐਕਸਟੈਂਸ਼ਨ ਗੱਲਬਾਤ ਨਿਯਮ ਕਿਸੇ ਵੀ
  ਐਕਸਟੈਂਸ਼ਨ ਉੱਤੇ ਲਾਗੂ ਕਰੋ, ਸਿਰਫ਼ Tasks ਉੱਤੇ ਨਹੀਂ।

## ਪੂਰਵ-ਲੋੜਾਂ

ਪੂਰਾ ਕਰੋ [ਸਟੇਟਲੈੱਸ ਬੇਨਤੀਆਂ](../../03-GettingStarted/17-stateless-core/README.md),
[ਕਈ ਰਾਊਂਡਾਂ ਵਾਲੀਆਂ ਬੇਨਤੀਆਂ](../../03-GettingStarted/18-multi-round-trip/README.md),
ਅਤੇ [ਉੱਨਤ ਪ੍ਰੋਟੋਕੋਲ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ](../mcp-protocol-features/README.md).
ਕਈ ਰਾਊਂਡਾਂ ਵਾਲੇ ਪਾਠ ਵਿੱਚ `inputRequests` ਅਤੇ `inputResponses`ਦੀ ਵਿਆਖਿਆ ਹੈ, ਜਿਨ੍ਹਾਂ ਨੂੰ
Tasks ਮੁੜ ਵਰਤਦਾ ਹੈ।

| ਭਾਸ਼ਾ | ਰਨਟਾਈਮ | ਨਿਰਧਾਰਤ SDK | ਹਦਾਇਤਾਂ |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python ਹੱਲ](solution/python/README.md) |

ਕਲਾਉਡ ਸਰੋਤਾਂ ਜਾਂ ਮਾਡਲ ਪ੍ਰਮਾਣ-ਪੱਤਰਾਂ ਦੀ ਲੋੜ ਨਹੀਂ ਹੈ। ਡੈਮੋ
stdio ਟ੍ਰਾਂਸਪੋਰਟ ਵਰਤਦਾ ਹੈ। ਟੈਸਟ ਦੋ ਡੈਮੋ ਕਾਲਰਾਂ ਨਾਲ ਸਰਵਰ ਨੂੰ Streamable HTTP ਉੱਤੇ,
ਮੈਮੋਰੀ ਵਿੱਚ ਵੀ ਚਲਾਉਂਦੇ ਹਨ। ਲਗਭਗ 60 ਤੋਂ 75 ਮਿੰਟ ਰੱਖੋ।

## ਜਾਣੋ ਕਿ ਟਾਸਕ ਕਦੋਂ ਵਰਤਣਾ ਹੈ

MCP ਦੀਆਂ ਕਈ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ "ਇਸ ਵਿੱਚ ਸਮਾਂ ਲੱਗੇਗਾ" ਵਾਲੀ ਸਥਿਤੀ ਨਾਲ ਸੰਬੰਧਿਤ ਹਨ। ਇਹ ਵੱਖ-ਵੱਖ
ਸਵਾਲਾਂ ਦੇ ਜਵਾਬ ਦਿੰਦੀਆਂ ਹਨ।

| ਤਰੀਕਾ | ਇਹ ਕਿਹੜੇ ਸਵਾਲ ਦਾ ਜਵਾਬ ਦਿੰਦਾ ਹੈ | ਇਹ ਕਿੰਨਾ ਸਮਾਂ ਚੱਲਦਾ ਹੈ |
| --- | --- | --- |
| ਤਰੱਕੀ ਸੂਚਨਾਵਾਂ | "ਇਹ ਬੇਨਤੀ ਕਿਵੇਂ ਚੱਲ ਰਹੀ ਹੈ?" | ਸਿਰਫ਼ ਉਦੋਂ ਤੱਕ ਜਦੋਂ ਬੇਨਤੀ ਦੀ ਜਵਾਬ ਸਟ੍ਰੀਮ ਖੁੱਲ੍ਹੀ ਹੋਵੇ। ਵੇਖੋ [ਉੱਨਤ ਪ੍ਰੋਟੋਕੋਲ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ](../mcp-protocol-features/README.md#progress-and-cancellation). |
| ਸਬਸਕ੍ਰਿਪਸ਼ਨਾਂ | "ਕੈਟਾਲਾਗ ਵਿੱਚ ਤਬਦੀਲੀ ਹੋਵੇ ਤਾਂ ਮੈਨੂੰ ਦੱਸੋ।" | ਸਿਰਫ਼ ਉਦੋਂ ਤੱਕ ਜਦੋਂ `subscriptions/listen` ਸਟ੍ਰੀਮ ਖੁੱਲ੍ਹੀ ਹੋਵੇ। ਵੇਖੋ [ਸਬਸਕ੍ਰਿਪਸ਼ਨਾਂ](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | "ਮੈਂ ਬਾਅਦ ਵਿੱਚ ਮੁੜ ਪੁੱਛਾਂਗਾ।" | ਸਰਵਰ ਟਾਸਕ ਦੀ ਸਥਿਤੀ ਰੱਖਦਾ ਹੈ, ਇਸ ਲਈ ਇਹ ਡਿਸਕਨੈਕਸ਼ਨ ਤੋਂ ਬਾਅਦ ਵੀ ਇਸਦੀ TTL ਮੁੱਕਣ ਤੱਕ ਕਾਇਮ ਰਹਿੰਦੀ ਹੈ। |
| ਆਈਡੈਂਪੋਟੈਂਸੀ ਕੁੰਜੀ ਜਾਂ ਓਪਰੇਸ਼ਨ ਕੁੰਜੀ | "ਕੀ ਤੁਸੀਂ ਇਹ ਪਹਿਲਾਂ ਹੀ ਕੀਤਾ ਹੈ?" | ਜਿੰਨਾ ਚਿਰ ਤੁਹਾਡੀ ਐਪਲੀਕੇਸ਼ਨ ਇਸਨੂੰ ਸੰਭਾਲ ਕੇ ਰੱਖਦੀ ਹੈ। ਇਹ ਐਪਲੀਕੇਸ਼ਨ ਡਿਜ਼ਾਇਨ ਦੀ ਚੋਣ ਹੈ, MCP ਵਿਸ਼ੇਸ਼ਤਾ ਨਹੀਂ। |

ਆਈਡੈਂਪੋਟੈਂਸੀ ਕੁੰਜੀ ਦੁਬਾਰਾ ਭੇਜੀ ਗਈ ਕਾਲ ਨੂੰ ਸਾਈਡ ਇਫੈਕਟ ਮੁੜ ਕਰਨ ਤੋਂ ਰੋਕਦੀ ਹੈ। ਟੂਲ ਵੱਲੋਂ ਟੈਕਸਟ ਵਜੋਂ ਵਾਪਸ ਕੀਤਾ ਗਿਆ ਜੌਬ
ID ਸਧਾਰਨ ਨਤੀਜੇ ਵਿੱਚ ਸਿਰਫ਼ ਸਮੱਗਰੀ ਹੁੰਦੀ ਹੈ। ਦੋਹਾਂ
ਮਾਮਲਿਆਂ ਵਿੱਚ, ਆਮ MCP ਕਲਾਇੰਟ ਨਤੀਜੇ ਲਈ ਪੋਲ ਨਹੀਂ ਕਰ ਸਕਦਾ, ਅਤੇ ਸਰਵਰ ਕਦੇ ਵੀ
ਵਾਪਸ ਨਹੀਂ ਕਰਦਾ `resultType: "task"`. Tasks ਨਾਲ, ਪ੍ਰੋਟੋਕੋਲ ਖੁਦ
ਹੈਂਡਲ, ਪੋਲਿੰਗ ਵਿਧੀ, ਇਨਪੁੱਟ ਅਦਲਾ-ਬਦਲੀ ਅਤੇ ਅੰਤਿਮ ਸਥਿਤੀਆਂ ਪਰਿਭਾਸ਼ਿਤ ਕਰਦਾ ਹੈ, ਇਸ ਲਈ
ਐਕਸਟੈਂਸ਼ਨ ਦਾ ਸਮਰਥਨ ਕਰਨ ਵਾਲਾ ਕੋਈ ਵੀ ਕਲਾਇੰਟ ਟਾਸਕ ਨੂੰ ਸੰਭਾਲ ਸਕਦਾ ਹੈ।

## ਕਿਸੇ ਐਕਸਟੈਂਸ਼ਨ ਨਾਲ ਗੱਲਬਾਤ ਕਰੋ

ਤੁਸੀਂ ਜੋ ਵੀ ਐਕਸਟੈਂਸ਼ਨ ਵਰਤੋ, ਉਸ ਲਈ ਨਿਯਮ ਇੱਕੋ ਜਿਹੇ ਹਨ।
[ਵਰਜ਼ਨਿੰਗ ਪੰਨਾ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
ਕਹਿੰਦਾ ਹੈ:

- ਐਕਸਟੈਂਸ਼ਨ ਪਛਾਣਕਰਤਾਵਾਂ **ਲਾਜ਼ਮੀ ਤੌਰ 'ਤੇ** ਇਹਨਾਂ ਦੀ ਪਾਲਣਾ ਕਰਨ `_meta` ਕੁੰਜੀ ਨਾਮਕਰਨ ਦੇ ਨਿਯਮਾਂ ਦੀ, ਅਤੇ ਇਹਨਾਂ ਵਿੱਚ ਇੱਕ
  ਲਾਜ਼ਮੀ ਪ੍ਰੀਫਿਕਸ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ। ਸਿਰਫ਼ `tasks` ਵਰਗਾ ਪਛਾਣਕਰਤਾ ਵੈਧ ਨਹੀਂ ਹੈ।
- ਜੇ ਇੱਕ ਧਿਰ ਕਿਸੇ ਐਕਸਟੈਂਸ਼ਨ ਦਾ ਸਮਰਥਨ ਕਰਦੀ ਹੈ ਅਤੇ ਦੂਜੀ ਨਹੀਂ, ਤਾਂ ਸਮਰਥਨ ਕਰਨ ਵਾਲੀ
  ਧਿਰ ਨੂੰ **ਲਾਜ਼ਮੀ ਤੌਰ 'ਤੇ** ਕੋਰ ਪ੍ਰੋਟੋਕੋਲ ਦੇ ਵਿਹਾਰ ਵੱਲ ਮੁੜਨਾ ਚਾਹੀਦਾ ਹੈ ਜਾਂ
  ਉਚਿਤ ਗਲਤੀ ਨਾਲ ਬੇਨਤੀ ਰੱਦ ਕਰਨੀ ਚਾਹੀਦੀ ਹੈ।
- ਐਕਸਟੈਂਸ਼ਨਾਂ ਨੂੰ **ਚਾਹੀਦਾ ਹੈ ਕਿ ਉਹ** ਉਮੀਦ ਕੀਤੇ ਫਾਲਬੈਕ ਵਿਹਾਰ ਦਾ ਦਸਤਾਵੇਜ਼ੀਕਰਨ ਕਰਨ।

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) ਇਹ ਵੀ ਕਹਿੰਦਾ ਹੈ ਕਿ
ਵੈਂਡਰ ਪ੍ਰੀਫਿਕਸ **ਨੂੰ** ਉਲਟੇ ਡੋਮੇਨ ਨਾਮ ਦੇ ਰੂਪ ਵਿੱਚ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ, ਜਿਵੇਂ ਕਿ
`io.modelcontextprotocol` ਜਾਂ `com.example`. ਅਧਿਕਾਰਤ ਐਕਸਟੈਂਸ਼ਨਾਂ
`io.modelcontextprotocol` ਪ੍ਰੀਫਿਕਸ ਵਰਤਦੀਆਂ ਹਨ।

2026-07-28 ਵਿੱਚ ਹੈਂਡਸ਼ੇਕ ਨਹੀਂ ਹੈ, ਇਸ ਲਈ ਹਰ ਬੇਨਤੀ ਉੱਤੇ ਗੱਲਬਾਤ ਹੁੰਦੀ ਹੈ।
ਕਲਾਇੰਟ ਬੇਨਤੀ ਦੇ `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

ਅਧੀਨ ਸਰਵਰ ਉਹੀ ਪਛਾਣਕਰਤਾ ਦੱਸਦਾ ਹੈ `capabilities.extensions` ਵਿੱਚ
ਆਪਣੇ `server/discover` ਨਤੀਜੇ ਵਿੱਚ। ਮੁੱਲ `{}` ਦਾ ਅਰਥ ਹੈ "ਸਮਰਥਿਤ, ਕੋਈ ਸੈਟਿੰਗ ਨਹੀਂ।"

ਇਹ ਲੈਬ ਆਪਣੇ ਫਾਲਬੈਕ ਦਾ ਦਸਤਾਵੇਜ਼ੀਕਰਨ ਇਸ ਤਰ੍ਹਾਂ ਕਰਦੀ ਹੈ:

| ਕਲਾਇੰਟ Tasks ਦਾ ਐਲਾਨ ਨਹੀਂ ਕਰਦਾ ਅਤੇ ਕਾਲ ਕਰਦਾ ਹੈ... | ਸਰਵਰ... | ਕਾਰਨ |
| --- | --- | --- |
| `generate_report` | ਰਿਪੋਰਟ ਨੂੰ ਸਮਕਾਲੀ ਤੌਰ 'ਤੇ ਚਲਾਉਂਦਾ ਹੈ ਅਤੇ ਆਮ ਪੂਰਾ ਨਤੀਜਾ ਵਾਪਸ ਕਰਦਾ ਹੈ। | ਕੋਰ ਵਿਹਾਰ ਵੱਲ ਮੁੜਨਾ ਕੰਮ ਕਰਦਾ ਹੈ, ਇਸ ਲਈ ਸਰਵਰ ਸੁਚਾਰੂ ਢੰਗ ਨਾਲ ਘੱਟ ਸਮਰੱਥਾ ਉੱਤੇ ਚਲਦਾ ਹੈ। |
| `generate_report` ਦੇ ਨਾਲ `require_approval: true` | ਗਲਤੀ ਵਾਪਸ ਕਰਦਾ ਹੈ `-32021` ਦੇ ਨਾਲ `data.requiredCapabilities.extensions`. | ਚੱਲ ਰਹੀ ਮਨਜ਼ੂਰੀ ਲਈ ਟਾਸਕ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ, ਇਸ ਲਈ ਸਰਵਰ ਨੂੰ ਬੇਨਤੀ ਰੱਦ ਕਰਨੀ ਪਵੇਗੀ। |
| `tasks/get`, `tasks/update`, ਜਾਂ `tasks/cancel` | ਗਲਤੀ ਵਾਪਸ ਕਰਦਾ ਹੈ `-32021`. | Tasks ਨਿਰਧਾਰਨ ਇਸਦੀ ਮੰਗ ਉਹਨਾਂ ਕਲਾਇੰਟਾਂ ਲਈ ਕਰਦਾ ਹੈ ਜਿਨ੍ਹਾਂ ਨੇ ਐਕਸਟੈਂਸ਼ਨ ਦਾ ਐਲਾਨ ਨਹੀਂ ਕੀਤਾ। |

SDK ਪ੍ਰੀਫਿਕਸ ਨਿਯਮ ਵੀ ਲਾਗੂ ਕਰਦਾ ਹੈ। ਇੱਕ `Extension` ਸਬਕਲਾਸ ਪਰਿਭਾਸ਼ਿਤ ਕਰਨ ਨਾਲ
ਬਿਨਾਂ ਪ੍ਰੀਫਿਕਸ ਵਾਲੇ ਪਛਾਣਕਰਤਾ ਲਈ `TypeError` ਗਲਤੀ ਆਉਂਦੀ ਹੈ
ਜਦੋਂ Python ਕਲਾਸ ਪੜ੍ਹਦਾ ਹੈ।

## ਟਾਸਕ ਕਿਵੇਂ ਕੰਮ ਕਰਦਾ ਹੈ

```mermaid
sequenceDiagram
    autonumber
    participant C1 as Client, first run
    participant S as Server
    participant DB as SQLite task store
    participant C2 as Client, after restart

    C1->>S: tools/call generate_report, _meta declares io.modelcontextprotocol/tasks
    S->>DB: Insert the task and its owner, then commit
    S-->>C1: resultType task, taskId, status working, pollIntervalMs 250
    C1->>C1: Save handle.json and exit
    C2->>S: tasks/get with taskId, Mcp-Name header set to taskId
    S->>DB: Load the task for this caller only
    S-->>C2: status input_required, inputRequests approval-1
    C2->>S: tasks/update with inputResponses approval-1
    S-->>C2: Empty acknowledgment
    C2->>S: tasks/get with taskId
    S-->>C2: status completed, result holds the CallToolResult
```

ਟਾਸਕ ਹਮੇਸ਼ਾ ਪੰਜ ਵਿੱਚੋਂ ਕਿਸੇ ਇੱਕ ਸਥਿਤੀ ਵਿੱਚ ਹੁੰਦਾ ਹੈ।

| ਸਥਿਤੀ | ਅੰਤਿਮ | ਕੀ `tasks/get` ਸ਼ਾਮਲ ਹੈ |
| --- | --- | --- |
| `working` | ਨਹੀਂ | `pollIntervalMs` ਜਦੋਂ ਸਰਵਰ ਕੋਈ ਅੰਤਰਾਲ ਸੁਝਾਉਂਦਾ ਹੈ |
| `input_required` | ਨਹੀਂ | `inputRequests`, ਹਰ ਬਕਾਇਆ ਬੇਨਤੀ ਨੂੰ ਸੰਭਾਲਦੇ ਹੋਏ |
| `completed` | ਹਾਂ | `result`, ਮੂਲ ਬੇਨਤੀ ਦਾ ਨਤੀਜਾ, ਭਾਵੇਂ ਇਸ ਵਿੱਚ `isError: true` |
| `failed` | ਹਾਂ | `error`, ਉਹ JSON-RPC ਗਲਤੀ ਜਿਸ ਨੇ ਟਾਸਕ ਸਮਾਪਤ ਕੀਤਾ |
| `cancelled` | ਹਾਂ | ਕੋਈ ਵਾਧੂ ਚੀਜ਼ ਨਹੀਂ |

## ਲੈਬ ਚਲਾਓ

ਸੈੱਟਅੱਪ ਕਰੋ [Python ਹੱਲ](solution/python/README.md)ਫਿਰ ਇਸਨੂੰ ਇੱਥੋਂ ਚਲਾਓ
`solution/python`:

```powershell
python -W error client.py
```

ਕਲਾਇੰਟ stdio ਰਾਹੀਂ ਤਿੰਨ ਵੱਖਰੇ ਸਰਵਰ ਪ੍ਰਕਿਰਿਆਵਾਂ ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ। ਤਿੰਨੇ
ਇੱਕੋ SQLite ਫ਼ਾਈਲ ਵਰਤਦੇ ਹਨ। ਤੁਹਾਨੂੰ ਇਸ ਤਰ੍ਹਾਂ ਦਾ ਆਉਟਪੁੱਟ ਦਿਸੇਗਾ:

```text
1. Call without opting in to Tasks
2. Call with Tasks, save the handle, and disconnect
3. New client and new server process resume from the saved handle
  input requested (approval-1): Publish the report on 'quarterly incidents'? -> approve
{
  "protocolVersion": "2026-07-28",
  "withoutExtension": {
    "resultType": "complete",
    "text": "Report on quarterly incidents: 3 findings, 0 blockers."
  },
  "approvalWithoutExtension": {
    "code": -32021,
    "message": "Client did not declare required extension 'io.modelcontextprotocol/tasks'"
  },
  "handle": {
    "resultType": "task",
    "status": "working"
  },
  "resumed": {
    "status": "completed",
    "text": "Report on quarterly incidents: 3 findings, 0 blockers."
  }
}
```

| ਆਉਟਪੁੱਟ | ਇਹ ਕੀ ਦਿਖਾਉਂਦਾ ਹੈ |
| --- | --- |
| `protocolVersion` | ਕਲਾਇੰਟ ਅਤੇ ਸਰਵਰ ਨੇ 2026-07-28 ਵਰਤਿਆ। |
| `withoutExtension` | ਸਹਿਮਤੀ ਦਿੱਤੇ ਬਿਨਾਂ, ਉਸੇ ਟੂਲ ਨੇ ਆਮ ਨਤੀਜਾ ਵਾਪਸ ਕੀਤਾ। ਕੋਈ ਟਾਸਕ ਨਹੀਂ ਬਣਾਇਆ ਗਿਆ। |
| `approvalWithoutExtension` | ਜੋ ਕਾਲ ਟਾਸਕ ਤੋਂ ਬਿਨਾਂ ਪੂਰੀ ਨਹੀਂ ਹੋ ਸਕਦੀ, ਉਸਨੂੰ `-32021`. |
| `handle` | ਸਹਿਮਤੀ ਦੇਣ ਤੋਂ ਬਾਅਦ, ਸਰਵਰ ਨੇ ਟਾਸਕ ਹੈਂਡਲ ਵਾਪਸ ਕੀਤਾ। ਕਲਾਇੰਟ ਨੇ ਇਸਨੂੰ ਸੰਭਾਲਿਆ ਅਤੇ ਡਿਸਕਨੈਕਟ ਕਰ ਦਿੱਤਾ। |
| `input requested` | ਇੱਕ ਨਵੇਂ ਸਰਵਰ ਪ੍ਰਕਿਰਿਆ ਨਾਲ ਗੱਲ ਕਰਦੇ ਨਵੇਂ ਕਲਾਇੰਟ ਨੇ ਸੰਭਾਲੇ ਹੋਏ ਹੈਂਡਲ ਨੂੰ ਪੋਲ ਕੀਤਾ ਅਤੇ ਪਤਾ ਲਗਾਇਆ ਕਿ ਟਾਸਕ ਨੂੰ ਮਨਜ਼ੂਰੀ ਦੀ ਲੋੜ ਸੀ। |
| `resumed` | ਮਨਜ਼ੂਰੀ ਤੋਂ ਬਾਅਦ, ਟਾਸਕ ਉਸੇ ਰਿਪੋਰਟ ਟੈਕਸਟ ਨਾਲ ਪੂਰਾ ਹੋਇਆ। |

### ਵਾਇਰ ਟ੍ਰੇਸ ਪੜ੍ਹੋ

Streamable HTTP ਉੱਤੇ ਚਲਾਈ ਗਈ ਇੱਕ ਦੌੜ ਇੱਥੇ ਸੰਭਾਲੀ ਗਈ ਹੈ
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
ਇਸ ਵਿੱਚ ਅੱਠ ਅਦਲਾ-ਬਦਲੀਆਂ ਦਿਖਾਈਆਂ ਗਈਆਂ ਹਨ: `server/discover`, `tools/call` ਜੋ ਇੱਕ
ਟਾਸਕ ਵਾਪਸ ਕਰਦਾ ਹੈ, ਚਾਰ `tasks/get` ਪੋਲ, ਇੱਕ `tasks/update`, ਅਤੇ ਅੰਤਿਮ `tasks/get`.
ਹਰ ਬੇਨਤੀ ਨਾਲ `io.modelcontextprotocol/protocolVersion: 2026-07-28`
ਵਿੱਚ `_meta`ਜੁੜਿਆ ਹੁੰਦਾ ਹੈ। ਟਾਸਕ ID ਦੀ ਥਾਂ `<taskId>`ਵਰਤਿਆ ਗਿਆ ਹੈ। ਇਹ ਪੋਲ ਉਸ ਵੇਲੇ ਦਾ ਹੈ ਜਦੋਂ ਟਾਸਕ
ਇਨਪੁੱਟ ਦੀ ਉਡੀਕ ਕਰ ਰਿਹਾ ਹੈ:

```json
{
  "request": {
    "headers": {
      "mcp-protocol-version": "2026-07-28",
      "mcp-method": "tasks/get",
      "mcp-name": "<taskId>"
    },
    "body": {
      "jsonrpc": "2.0",
      "id": 6,
      "method": "tasks/get",
      "params": {
        "taskId": "<taskId>",
        "_meta": {
          "io.modelcontextprotocol/protocolVersion": "2026-07-28",
          "io.modelcontextprotocol/clientInfo": { "name": "mcp", "version": "0.1.0" },
          "io.modelcontextprotocol/clientCapabilities": {
            "extensions": { "io.modelcontextprotocol/tasks": {} }
          }
        }
      }
    }
  },
  "response": {
    "status": 200,
    "body": {
      "jsonrpc": "2.0",
      "id": 6,
      "result": {
        "resultType": "complete",
        "taskId": "<taskId>",
        "status": "input_required",
        "statusMessage": "Waiting for approval to publish.",
        "pollIntervalMs": 1000,
        "inputRequests": {
          "approval-1": {
            "method": "elicitation/create",
            "params": { "mode": "form", "message": "Publish the report on 'quarterly incidents'?" }
          }
        }
      }
    }
  }
}
```

ਇਸ ਅੰਸ਼ ਵਿੱਚ ਕੁਝ ਫ਼ੀਲਡ ਸ਼ਾਮਲ ਨਹੀਂ ਹਨ, ਜਿਵੇਂ ਕਿ `createdAt`, `ttlMs`,
ਇਲੀਸਿਟੇਸ਼ਨ ਦਾ `requestedSchema`, ਅਤੇ ਸਰਵਰ ਦਾ `_meta`। ਧਿਆਨ ਦਿਓ ਕਿ
`tasks/get` ਨਤੀਜਾ `resultType: "complete"`ਵਰਤਦਾ ਹੈ। ਸਿਰਫ਼ `CreateTaskResult`
ਵੱਲੋਂ `tools/call` ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ `"task"`.

ਕਮਿਟ ਕੀਤੀ ਟ੍ਰੇਸ ਦੀ ਜਾਂਚ ਕਰਨ ਲਈ, ਚਲਾਓ `python -W error wire_trace.py --check`
ਇੱਥੋਂ `solution/python`.

## ਨਿਯਮ ਜਾਣੋ

ਇਹ ਨਿਯਮ ਇੱਥੋਂ ਆਉਂਦੇ ਹਨ
[Tasks ਨਿਰਧਾਰਨ](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
ਜਦੋਂ ਤੱਕ ਸਾਰਣੀ ਹੋਰ ਕੁਝ ਨਾ ਕਹੇ। ਕੀਵਰਡ ਨਿਰਧਾਰਨ ਨਾਲ ਬਿਲਕੁਲ ਮੇਲ ਖਾਂਦੇ ਹਨ।

| ਨਿਯਮ | ਕੀਵਰਡ | ਲੈਬ ਵਿੱਚ ਇਹ ਕਿੱਥੇ ਦਿਸਦਾ ਹੈ | ਸਰੋਤ |
| --- | --- | --- | --- |
| ਸਰਵਰ ਵਾਪਸ ਕਰਦਾ ਹੈ `CreateTaskResult` ਉਸ ਕਲਾਇੰਟ ਨੂੰ ਜਿਸ ਨੇ ਇਸ ਬੇਨਤੀ ਵਿੱਚ ਐਕਸਟੈਂਸ਼ਨ ਸ਼ਾਮਲ ਨਹੀਂ ਕੀਤੀ | **ਬਿਲਕੁਲ ਨਹੀਂ ਕਰਨਾ ਚਾਹੀਦਾ** | `intercept_tool_call` ਪਹਿਲਾਂ ਬੇਨਤੀ ਵਿੱਚ ਐਲਾਨ ਕੀਤੀਆਂ ਐਕਸਟੈਂਸ਼ਨਾਂ ਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ। | [ਸਮਰੱਥਾ ਗੱਲਬਾਤ][spec-negotiation] |
| ਸਰਵਰ ਵਾਪਸ ਕਰਦਾ ਹੈ `CreateTaskResult` ਆਪਣੀ ਮਰਜ਼ੀ ਨਾਲ, ਹਰ ਬੇਨਤੀ ਲਈ | **ਕਰ ਸਕਦਾ ਹੈ** | `word_count` ਹਮੇਸ਼ਾ ਤੁਰੰਤ ਜਵਾਬ ਦਿੰਦਾ ਹੈ। `generate_report` ਟਾਸਕ ਵਾਪਸ ਕਰਦਾ ਹੈ। | [ਸਮਰੱਥਾ ਗੱਲਬਾਤ][spec-negotiation] |
| ਐਲਾਨ ਕਰਨ ਵਾਲਾ ਕਲਾਇੰਟ ਦੋਹਾਂ ਵਿੱਚੋਂ ਕਿਸੇ ਨੂੰ ਵੀ ਸੰਭਾਲਣ ਲਈ ਤਿਆਰ ਹੁੰਦਾ ਹੈ `CallToolResult` ਜਾਂ `CreateTaskResult` | **ਲਾਜ਼ਮੀ ਹੈ** | `TasksClientExtension` ਦਾਅਵਾ ਕਰਦਾ ਹੈ `resultType: "task"`. | [ਸਮਰੱਥਾ ਗੱਲਬਾਤ][spec-negotiation] |
| ਜੋ ਸਰਵਰ ਟਾਸਕ ਤੋਂ ਬਿਨਾਂ ਗੈਰ-ਐਲਾਨ ਕਰਨ ਵਾਲੇ ਕਲਾਇੰਟ ਦੀ ਸੇਵਾ ਨਹੀਂ ਕਰ ਸਕਦਾ, ਉਹ ਵਾਪਸ ਕਰਦਾ ਹੈ `-32021` ਅਤੇ ਐਕਸਟੈਂਸ਼ਨ ਦਾ ਨਾਮ ਦਿੰਦਾ ਹੈ | **ਲਾਜ਼ਮੀ ਹੈ** | `require_approval` ਸਹਿਮਤੀ ਤੋਂ ਬਿਨਾਂ | [ਸਮਰੱਥਾ ਗੱਲਬਾਤ][spec-negotiation] |
| `resultType` ਹੈ `"task"` ਉੱਤੇ `CreateTaskResult` ਅਤੇ ਕਿਸੇ ਹੋਰ ਨਤੀਜੇ ਉੱਤੇ ਕਦੇ ਨਹੀਂ | **ਲਾਜ਼ਮੀ ਹੈ**, **ਬਿਲਕੁਲ ਨਹੀਂ ਕਰਨਾ ਚਾਹੀਦਾ** | ਹੈਂਡਲ ਵਰਤਦੇ ਹਨ `"task"`. `tasks/*` ਨਤੀਜੇ ਵਰਤਦੇ ਹਨ `"complete"`. | [ਬਹੁ-ਰੂਪੀ ਨਤੀਜੇ][spec-polymorphic] |
| ਸਰਵਰ ਵਾਪਸ ਕਰਦਾ ਹੈ `CreateTaskResult` ਸਿਰਫ਼ ਟਾਸਕ ਨੂੰ ਟਿਕਾਊ ਤੌਰ 'ਤੇ ਬਣਾਉਣ ਤੋਂ ਬਾਅਦ | **ਬਿਲਕੁਲ ਨਹੀਂ ਕਰਨਾ ਚਾਹੀਦਾ** | ਹੈਂਡਲ ਵਾਪਸ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ SQLite ਇਨਸਰਟ ਕਮਿਟ ਹੁੰਦਾ ਹੈ। | [ਟਾਸਕ ਬਣਾਉਣਾ][spec-creation] |
| ਕਲਾਇੰਟ ਇਸਦੀ ਪਾਲਣਾ ਕਰਦੇ ਹਨ `pollIntervalMs`, ਜੋ ਟਾਸਕ ਦੌਰਾਨ ਬਦਲ ਸਕਦਾ ਹੈ | **ਕਰਨਾ ਚਾਹੀਦਾ ਹੈ**, **ਕਰ ਸਕਦਾ ਹੈ** | `TaskClient.wait` ਨਵੀਨਤਮ ਅੰਤਰਾਲ ਵਰਤਦਾ ਹੈ: ਕੰਮ ਦੌਰਾਨ 250 ms, ਇਨਪੁੱਟ ਦੀ ਉਡੀਕ ਦੌਰਾਨ 1000 ms। | [ਟਾਸਕ ਪੋਲਿੰਗ][spec-polling] |
| ਕਲਾਇੰਟ ਟਾਸਕ ID ਸੰਭਾਲ ਕੇ ਰੱਖਦੇ ਹਨ ਤਾਂ ਜੋ ਮੁੜ ਚਾਲੂ ਹੋਣ ਤੋਂ ਬਾਅਦ ਪੋਲਿੰਗ ਮੁੜ ਸ਼ੁਰੂ ਹੋ ਸਕੇ | **ਕਰਨਾ ਚਾਹੀਦਾ ਹੈ** | `save_handle` ਅਤੇ `load_handle` | [ਟਾਸਕ ਪੋਲਿੰਗ][spec-polling] |
| ਲਈ `input_required`, `inputRequests` ਹਰ ਬਕਾਇਆ ਬੇਨਤੀ ਸ਼ਾਮਲ ਹੁੰਦੀ ਹੈ | **ਲਾਜ਼ਮੀ ਹੈ** | `tasks/get` ਵਾਪਸ ਕਰਦਾ ਹੈ `approval-1` ਜਦੋਂ ਤੱਕ ਇਸਦਾ ਜਵਾਬ ਨਹੀਂ ਦਿੱਤਾ ਜਾਂਦਾ। | [ਟਾਸਕ ਪੋਲਿੰਗ][spec-polling] |
| ਕਲਾਇੰਟ ਹਰ `inputRequests` ਐਂਟਰੀ ਨੂੰ ਉਸਦੇ ਬਰਾਬਰ ਦੀ ਇਕੱਲੀ ਬੇਨਤੀ ਵਾਂਗ ਲੈਂਦੇ ਹਨ | **ਲਾਜ਼ਮੀ ਹੈ** | ਮੂਲ ਜਵਾਬ ਨੀਤੀ, `decline_all`, ਉਹ ਹਰ ਉਸ ਚੀਜ਼ ਤੋਂ ਇਨਕਾਰ ਕਰਦੀ ਹੈ ਜਿਸਦੀ ਕਿਸੇ ਵਿਅਕਤੀ ਨੇ ਸਮੀਖਿਆ ਨਹੀਂ ਕੀਤੀ। | [ਟਾਸਕ ਅੱਪਡੇਟ ਬੇਨਤੀਆਂ][spec-update] |
| ਹਰ `inputRequests` ਕੁੰਜੀ ਟਾਸਕ ਦੀ ਪੂਰੀ ਮਿਆਦ ਦੌਰਾਨ ਵਿਲੱਖਣ ਹੁੰਦੀ ਹੈ | **ਲਾਜ਼ਮੀ ਹੈ** | `approval-1` ਇੱਕ ਵਾਰ ਜਾਰੀ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਕਲਾਇੰਟ ਹਰ ਕੁੰਜੀ ਦਾ ਇੱਕ ਵਾਰ ਜਵਾਬ ਦਿੰਦਾ ਹੈ। | [ਟਾਸਕ ਅੱਪਡੇਟ ਬੇਨਤੀਆਂ][spec-update] |
| ਇੱਕ ਸਰਵਰ ਸਵੀਕਾਰ ਕਰਦਾ ਹੈ `tasks/update` ਖਾਲੀ ਨਤੀਜੇ ਨਾਲ, ਅਤੇ ਉਹਨਾਂ ਕੁੰਜੀਆਂ ਨੂੰ ਅਣਡਿੱਠਾ ਕਰਦਾ ਹੈ ਜੋ ਲੰਬਿਤ ਨਹੀਂ ਹਨ | **MUST**, **SHOULD** | ਅਣਜਾਣ ਅਤੇ ਦੁਹਰਾਈਆਂ ਕੁੰਜੀਆਂ ਸਵੀਕਾਰ ਕੀਤੀਆਂ ਜਾਂਦੀਆਂ ਹਨ, ਪਰ ਉਹਨਾਂ ਦਾ ਕੋਈ ਅਸਰ ਨਹੀਂ ਹੁੰਦਾ। | [ਟਾਸਕ ਅੱਪਡੇਟ ਬੇਨਤੀਆਂ][spec-update] |
| ਰੱਦ ਕਰਨ ਲਈ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ `tasks/cancel`, ਕਦੇ ਨਹੀਂ `notifications/cancelled` | **MUST NOT** | `TaskClient.cancel` | [ਟਾਸਕ ਰੱਦ ਕਰਨਾ][spec-cancel] |
| ਰੱਦ ਕਰਨ ਦੀ ਪੁਸ਼ਟੀ ਤੋਂ ਬਾਅਦ, ਸਥਿਤੀ `working` ਰਹਿ ਸਕਦੀ ਹੈ ਅਤੇ `cancelled` | **MAY** | ਚੱਲਦਾ ਟਾਸਕ ਆਪਣੇ ਅਗਲੇ ਪੜਾਅ 'ਤੇ ਰੁਕ ਜਾਂਦਾ ਹੈ। ਪੂਰਾ ਹੋਇਆ ਟਾਸਕ `completed`. | [ਟਾਸਕ ਰੱਦ ਕਰਨਾ][spec-cancel] |
| `failed` ਕਿਸੇ ਟੂਲ ਨਤੀਜੇ ਲਈ ਕਦੇ ਨਹੀਂ ਵਰਤਿਆ ਜਾਂਦਾ ਜਿਸ ਵਿੱਚ `isError: true`ਹੋਵੇ। ਅਸਫਲ ਟਾਸਕ ਵਿੱਚ `error`ਹੁੰਦਾ ਹੈ, ਅਤੇ ਇਸ ਵਿੱਚ `statusMessage` | **MUST NOT**, **MUST**, **SHOULD** | ਅਸਵੀਕਾਰ ਕੀਤੀ ਮਨਜ਼ੂਰੀ `completed` ਨਾਲ `isError`ਹੁੰਦੀ ਹੈ। ਰੈਂਡਰਰ ਦੀ ਖ਼ਰਾਬੀ `failed` ਨਾਲ `-32603`. | [ਟਾਸਕ ਐਗਜ਼ਿਕਿਊਸ਼ਨ ਦੀਆਂ ਗ਼ਲਤੀਆਂ][spec-exec-errors] |
| Streamable HTTP 'ਤੇ, ਕਲਾਇੰਟ ਸੈੱਟ ਕਰਦਾ ਹੈ `Mcp-Name` ਨੂੰ `params.taskId` ਲਈ `tasks/get`, `tasks/update`ਲਈ, ਅਤੇ `tasks/cancel` | **MUST** | ਬੇਨਤੀ ਮਾਡਲ ਸੈੱਟ ਕਰਦੇ ਹਨ `name_param = "taskId"`ਨੂੰ, ਇਸ ਲਈ SDK ਹੈਡਰ ਭਰ ਦਿੰਦਾ ਹੈ। | [ਰੂਟਿੰਗ ਹੈਡਰ][spec-routing] |
| ਅਵੈਧ ਜਾਂ ਅਣਜਾਣ `taskId` ਵਾਪਸ ਕਰਦਾ ਹੈ `-32602` | **MUST** ਲਈ `tasks/get`, **SHOULD** ਅੱਪਡੇਟ ਅਤੇ ਰੱਦ ਕਰਨ ਲਈ | ਤਿੰਨੇ ਢੰਗ ਵਾਪਸ ਕਰਦੇ ਹਨ `-32602` "Failed to retrieve task: Task not found"। | [ਪ੍ਰੋਟੋਕੋਲ ਦੀਆਂ ਗ਼ਲਤੀਆਂ][spec-protocol-errors] |
| ਕੋਈ ਕਲਾਇੰਟ ਜੋ ਘੋਸ਼ਿਤ ਨਹੀਂ ਕਰਦਾ, ਜੇ ਉਹ ਭੇਜੇ `tasks/get`, `tasks/update`, ਜਾਂ `tasks/cancel` ਤਾਂ ਉਸਨੂੰ ਮਿਲਦਾ ਹੈ `-32021` | **MUST** | `_load` SDK ਦੇ `require_client_extension`. | [ਪ੍ਰੋਟੋਕੋਲ ਦੀਆਂ ਗ਼ਲਤੀਆਂ][spec-protocol-errors] |
| ਟਾਸਕ ID ਵਿੱਚ ਇੰਨੀ ਐਂਟਰੋਪੀ ਹੁੰਦੀ ਹੈ ਕਿ ਕੋਈ ਤੀਜੀ ਧਿਰ ਉਹਨਾਂ ਦਾ ਅੰਦਾਜ਼ਾ ਨਹੀਂ ਲਗਾ ਸਕਦੀ | **MUST** | `secrets.token_urlsafe(32)` | [ਸੁਰੱਖਿਆ ਸੰਬੰਧੀ ਵਿਚਾਰ][spec-security] |
| ਸਰਵਰ ਹਰ ਟਾਸਕ ਬੇਨਤੀ ਨੂੰ ਪ੍ਰਮਾਣਿਤ ਕਰਦਾ ਹੈ ਅਤੇ ਉਸ ਦੀ ਅਧਿਕਾਰਤਾ ਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ | **MUST** | ਹਰੇਕ ਟਾਸਕ ਨੂੰ ਉਸਦੇ ਮਾਲਕ ਨਾਲ ਜੋੜ ਕੇ ਸਟੋਰ ਕੀਤਾ ਜਾਂਦਾ ਹੈ ਅਤੇ ਸਿਰਫ਼ ਉਸੇ ਮਾਲਕ ਲਈ ਲੋਡ ਕੀਤਾ ਜਾਂਦਾ ਹੈ। | [ਸੁਰੱਖਿਆ ਸੰਬੰਧੀ ਵਿਚਾਰ][spec-security] |
| TTL ਪੂਰਾ ਹੋਣ ਤੋਂ ਬਾਅਦ, ਸਰਵਰ ਟਾਸਕ ਨੂੰ `failed` ਚਿੰਨ੍ਹਿਤ ਕਰ ਸਕਦਾ ਹੈ ਅਤੇ ਇਸਨੂੰ ਮਿਟਾ ਸਕਦਾ ਹੈ | **MAY** | ਲੈਬ ਮਿਆਦ ਪੁੱਗ ਚੁੱਕਾ ਟਾਸਕ ਮਿਟਾ ਦਿੰਦੀ ਹੈ ਅਤੇ ਵਾਪਸ ਕਰਦੀ ਹੈ `-32602` "Task has expired"। | [ਟਾਸਕ ਪੋਲਿੰਗ][spec-polling] |
| HTTP 'ਤੇ, ਸਰਵਰ ਅਜਿਹਾ `Mcp-Name` ਹੈਡਰ ਰੱਦ ਕਰਦਾ ਹੈ ਜੋ ਬੌਡੀ ਨਾਲ ਮੇਲ ਨਹੀਂ ਖਾਂਦਾ; ਇਸ ਲਈ HTTP 400 ਅਤੇ `-32020` | **MUST** (ਮੁੱਖ) | `check_routing_header` | [Streamable HTTP ਸਰਵਰ ਦੀ ਜਾਂਚ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### ਇਸ ਲੈਬ ਵਿੱਚ ਅਭਿਆਸ

ਇਹ ਚੋਣਾਂ ਸਪੈੱਕ ਦੀਆਂ ਲੋੜਾਂ ਨਹੀਂ ਹਨ। ਇਹ ਇੰਜੀਨੀਅਰਿੰਗ ਦੇ ਅਜਿਹੇ ਅਭਿਆਸ ਹਨ ਜੋ
ਲੈਬ ਨੂੰ ਵਧੇਰੇ ਸੁਰੱਖਿਅਤ ਜਾਂ ਸਮਝਣ ਵਿੱਚ ਆਸਾਨ ਬਣਾਉਂਦੇ ਹਨ।

- **ਕਿਸੇ ਹੋਰ ਕਾਲਰ ਦੇ ਟਾਸਕ ਲਈ ਉਹੀ ਗ਼ਲਤੀ.** ਸਪੈੱਕ ਵਿੱਚ
  ਹਰ ਟਾਸਕ ਬੇਨਤੀ 'ਤੇ ਅਧਿਕਾਰਤਾ ਦੀ ਜਾਂਚ ਲਾਜ਼ਮੀ ਹੈ, ਪਰ
  ਗ਼ਲਤ ਕਾਲਰ ਲਈ ਕੋਈ ਗ਼ਲਤੀ ਪਰਿਭਾਸ਼ਿਤ ਨਹੀਂ ਕੀਤੀ ਗਈ। ਲੈਬ ਉਹੀ `-32602` "Task not found" ਗ਼ਲਤੀ ਵਾਪਸ ਕਰਦੀ ਹੈ ਜੋ
  ਗੁੰਮ ਟਾਸਕ ਲਈ ਦਿੱਤੀ ਜਾਂਦੀ ਹੈ, ਤਾਂ ਜੋ ਕਾਲਰ ਇਹ ਪਤਾ ਨਾ ਲਗਾ ਸਕੇ ਕਿ ਕਿਸੇ ਹੋਰ ਦਾ ਟਾਸਕ
  ਮੌਜੂਦ ਹੈ ਜਾਂ ਨਹੀਂ।
- **ਜਿਟਰ ਨਾਲ ਬੈਕਆਫ਼.** ਜਦੋਂ ਸਰਵਰ ਕੋਈ ਅੰਤਰਾਲ ਸੁਝਾਉਂਦਾ ਹੈ, ਕਲਾਇੰਟ
  ਉਨੇ ਸਮੇਂ ਲਈ ਉਡੀਕ ਕਰਦਾ ਹੈ, ਨਾਲ ਹੀ ਵੱਧ ਤੋਂ ਵੱਧ 10% ਬੇਤਰਤੀਬ ਜਿਟਰ; ਇਸ ਨਾਲ ਬਹੁਤ ਸਾਰੇ
  ਕਲਾਇੰਟਾਂ ਦੀਆਂ ਬੇਨਤੀਆਂ ਫੈਲ ਜਾਂਦੀਆਂ ਹਨ। ਸੁਝਾਅ ਨਾ ਹੋਣ 'ਤੇ, ਇਹ 1 ਸਕਿੰਟ ਤੋਂ ਸ਼ੁਰੂ ਕਰਕੇ ਵੱਧ ਤੋਂ ਵੱਧ 30
  ਸਕਿੰਟਾਂ ਤੱਕ ਬੈਕਆਫ਼ ਕਰਦਾ ਹੈ।
- **`Mcp-Name` ਦੀ ਜਾਂਚ `tasks/*`.** ਮੁੱਖ ਹੈਡਰ ਸਾਰਣੀ ਵਿੱਚ
  `Mcp-Name` ਸਿਰਫ਼ `tools/call`, `resources/read`ਲਈ `prompts/get`ਅਤੇ
  ਦਿੱਤਾ ਗਿਆ ਹੈ, ਅਤੇ SDK ਸਿਰਫ਼ ਉਨ੍ਹਾਂ ਤਰੀਕਿਆਂ ਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ। ਕਿਉਂਕਿ Tasks ਸਪੈੱਕ ਕਲਾਇੰਟਾਂ ਨੂੰ
  ਭੇਜਣ ਲਈ ਕਹਿੰਦਾ ਹੈ `Mcp-Name` ਰੂਟਿੰਗ ਲਈ, ਲੈਬ ਮੁੱਖ Server Validation
  ਨਿਯਮ ਨੂੰ `tasks/*` 'ਤੇ ਵੀ ਲਾਗੂ ਕਰਦੀ ਹੈ, ਤਾਂ ਜੋ ਰਾਊਟਰ ਅਤੇ ਸਰਵਰ ਇਸ ਗੱਲ 'ਤੇ ਕਦੇ ਅਸਹਿਮਤ ਨਾ ਹੋਣ ਕਿ
  ਬੇਨਤੀ ਕਿਸ ਟਾਸਕ ਲਈ ਹੈ।
- **ਆਲਸੀ ਵਰਕਰ.** ਨਕਲੀ ਰਿਪੋਰਟ ਹਰ ਵਾਰ
  ਘੜੀ ਦੇ ਆਧਾਰ 'ਤੇ ਟਾਸਕ ਲੋਡ ਹੋਣ 'ਤੇ ਇੱਕ ਪੜਾਅ ਅੱਗੇ ਵਧਦੀ ਹੈ। ਇਸ ਨਾਲ ਟੈਸਟ ਨਿਰਧਾਰਤ ਰਹਿੰਦੇ ਹਨ।
  ਅਸਲ ਸਰਵਰ ਕੰਮ ਨੂੰ ਬੈਕਗ੍ਰਾਊਂਡ ਵਿੱਚ ਜਾਂ ਕਤਾਰ 'ਤੇ ਚਲਾਉਂਦਾ ਹੈ।
- **SQLite ਸਟੋਰੇਜ.** ਇਹ ਸਾਬਤ ਕਰਨ ਲਈ SQLite ਕਾਫ਼ੀ ਹੈ ਕਿ ਟਾਸਕ
  ਰੀਸਟਾਰਟ ਤੋਂ ਬਾਅਦ ਵੀ ਕਾਇਮ ਰਹਿੰਦਾ ਹੈ। ਕਈ ਸਰਵਰ ਇੰਸਟੈਂਸਾਂ ਵਾਲੀ ਡਿਪਲੌਇਮੈਂਟ ਲਈ ਸਾਂਝੀ ਸਟੋਰੇਜ
  ਜਾਂ `Mcp-Name` ਰਾਹੀਂ ਉਸ ਇੰਸਟੈਂਸ ਵੱਲ ਰੂਟਿੰਗ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ ਜਿਸ ਕੋਲ ਟਾਸਕ ਹੈ।
- **stdio 'ਤੇ ਸਥਾਨਕ ਪ੍ਰਿੰਸੀਪਲ.** Stdio ਵਿੱਚ ਪ੍ਰਮਾਣੀਕਰਨ ਨਹੀਂ ਹੁੰਦਾ, ਇਸ ਲਈ ਹਰ
  stdio ਟਾਸਕ ਸਥਾਨਕ ਵਰਤੋਂਕਾਰ ਦਾ ਹੁੰਦਾ ਹੈ। HTTP 'ਤੇ, ਟਾਸਕ
  ਪ੍ਰਮਾਣਿਤ ਕਾਲਰ ਦੇ ਹੁੰਦੇ ਹਨ।
- **ਨਿਸ਼ਚਿਤ ਡੈਮੋ ਟੋਕਨ.** HTTP ਟੈਸਟ ਸਵੀਕਾਰ ਕਰਦੇ ਹਨ `alice-token` ਅਤੇ
  `bob-token`। ਅਸਲ ਸਰਵਰ ਉਹਨਾਂ ਟੋਕਨਾਂ ਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ ਜੋ ਅਧਿਕਾਰਤਾ ਸਰਵਰ
  ਜਾਰੀ ਕਰਦਾ ਹੈ।

> [!WARNING]
> ਟਾਸਕ ID ਇਸ ਗੱਲ ਦਾ ਸਬੂਤ ਨਹੀਂ ਕਿ ਕਾਲਰ ਨੂੰ ਟਾਸਕ ਦੇਖਣ ਦੀ ਇਜਾਜ਼ਤ ਹੈ। ਸਪੈੱਕ
> ਸਰਵਰ ਨੂੰ ਟਾਸਕ ID ਨੂੰ ਆਪਣੇ ਸਟੋਰ ਕੀਤੇ ਸਟੇਟ ਲਈ ਬੇਅਰਰ ਟੋਕਨ ਵਜੋਂ ਵਰਤਣ ਦਿੰਦਾ ਹੈ, ਪਰ
> ਫਿਰ ਵੀ ਹਰ ਟਾਸਕ ਬੇਨਤੀ 'ਤੇ ਪ੍ਰਮਾਣੀਕਰਨ ਅਤੇ ਅਧਿਕਾਰਤਾ ਦੀ ਜਾਂਚ ਲਾਜ਼ਮੀ ਕਰਦਾ ਹੈ।
> ਹਰੇਕ ਟਾਸਕ ਨੂੰ ਉਸ ਕਾਲਰ ਨਾਲ ਜੋੜੋ ਜਿਸਨੇ ਇਸਨੂੰ ਬਣਾਇਆ ਸੀ।

## ਸਰਵਰ ਨੂੰ ਸਮਝੋ

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) ਇੱਕ ਐਕਸਟੈਂਸ਼ਨ ਕਲਾਸ ਪਰਿਭਾਸ਼ਿਤ ਕਰਦਾ ਹੈ।
`intercept_tool_call` SDK ਦੇ ਆਮ ਟੂਲ ਹੈਂਡਲਿੰਗ ਤੋਂ ਪਹਿਲਾਂ ਚੱਲਦਾ ਹੈ, ਇਸ ਲਈ ਇਹ
ਨਤੀਜੇ ਦਾ ਰੂਪ ਚੁਣ ਸਕਦਾ ਹੈ:

```python
if not client_declared_tasks(ctx):
    if arguments.require_approval:
        # Mid-flight approval needs a task, so reject with -32021.
        require_client_extension(ctx, TASKS_EXTENSION)
    # Graceful degradation: run synchronously and return a core result.
    return await call_next(ctx)
record = self._create(principal_of(ctx), arguments)
return {"resultType": "task", **self._task_view(record)}
```

`methods()` ਰਜਿਸਟਰ ਕਰਦਾ ਹੈ `tasks/get`, `tasks/update`, ਅਤੇ `tasks/cancel` ਨੂੰ
`MethodBinding` ਵਜੋਂ, ਜਿਨ੍ਹਾਂ ਨੂੰ SDK ਸਿਰਫ਼ ਪ੍ਰੋਟੋਕੋਲ ਵਰਜਨ
2026-07-28 'ਤੇ ਸੇਵਾ ਦਿੰਦਾ ਹੈ। ਹਰ ਟਾਸਕ ਵਿਧੀ ਟਾਸਕ ਨੂੰ ਇੱਕੋ ਕ੍ਰਮ ਵਿੱਚ ਲੋਡ ਕਰਦੀ ਹੈ:

1. ਜਾਂਚੋ ਕਿ `Mcp-Name` ਮੇਲ ਖਾਂਦਾ ਹੈ `params.taskId` HTTP 'ਤੇ।
2. ਜਾਂਚੋ ਕਿ ਇਸ ਬੇਨਤੀ ਨੇ ਐਕਸਟੈਂਸ਼ਨ ਘੋਸ਼ਿਤ ਕੀਤੀ ਹੈ।
3. ਟਾਸਕ ਸਿਰਫ਼ ਉਸ ਕਾਲਰ ਲਈ ਲੋਡ ਕਰੋ ਜੋ ਇਸਦਾ ਮਾਲਕ ਹੈ।
4. ਜੇ ਟਾਸਕ ਦੀ TTL ਪੂਰੀ ਹੋ ਗਈ ਹੈ ਤਾਂ ਇਸਨੂੰ ਮਿਟਾਓ ਅਤੇ ਗ਼ਲਤੀ ਵਾਪਸ ਕਰੋ।
5. ਨਕਲੀ ਕੰਮ ਨੂੰ ਮੌਜੂਦਾ ਸਮੇਂ ਤੱਕ ਅੱਗੇ ਵਧਾਓ।

`tasks/cancel` ਸਿਰਫ਼ ਇਰਾਦਾ ਦਰਜ ਕਰਦਾ ਹੈ। ਚੱਲਦਾ ਟਾਸਕ ਆਪਣੇ ਅਗਲੇ
ਪੜਾਅ ਦੀ ਹੱਦ 'ਤੇ ਰੁਕ ਜਾਂਦਾ ਹੈ। ਇਨਪੁੱਟ ਦੀ ਉਡੀਕ ਕਰ ਰਹੇ ਟਾਸਕ ਦਾ ਕੋਈ ਕੰਮ ਚੱਲ ਨਹੀਂ ਰਿਹਾ ਹੁੰਦਾ, ਇਸ ਲਈ ਇਸਨੂੰ
ਤੁਰੰਤ ਰੱਦ ਕਰ ਦਿੱਤਾ ਜਾਂਦਾ ਹੈ। ਜਿਹੜਾ ਟਾਸਕ ਪਹਿਲਾਂ ਹੀ ਖ਼ਤਮ ਹੋ ਚੁੱਕਾ ਹੈ, ਉਹ ਆਪਣੀ ਅੰਤਿਮ ਸਥਿਤੀ ਵਿੱਚ ਰਹਿੰਦਾ ਹੈ।

ਲੈਬ ਲਾਗੂ ਨਹੀਂ ਕਰਦੀ `tasks/result` ਜਾਂ `tasks/list`। ਇਹ
ਪੁਰਾਣੇ ਪ੍ਰਯੋਗਾਤਮਕ Tasks API ਦਾ ਹਿੱਸਾ ਹਨ ਅਤੇ ਇਸ ਐਕਸਟੈਂਸ਼ਨ ਵਿੱਚ ਮੌਜੂਦ ਨਹੀਂ ਹਨ।

## ਕਲਾਇੰਟ ਨੂੰ ਸਮਝੋ

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) ਤੁਹਾਨੂੰ ਟਾਸਕ ਵਰਤਣ ਦੇ ਦੋ ਤਰੀਕੇ ਦਿੰਦਾ ਹੈ।

- **ਪਾਰਦਰਸ਼ੀ.** `TasksClientExtension` ਐਕਸਟੈਂਸ਼ਨ ਘੋਸ਼ਿਤ ਕਰਦਾ ਹੈ ਅਤੇ
  ਨਤੀਜਿਆਂ ਨੂੰ `resultType: "task"`. `Client.call_tool` ਫਿਰ ਤੁਹਾਡੇ ਲਈ ਟਾਸਕ ਪੋਲ ਕਰਦਾ ਹੈ
  ਅਤੇ ਅੰਤਿਮ `CallToolResult`ਵਾਪਸ ਕਰਦਾ ਹੈ, ਇਸ ਲਈ ਤੁਹਾਡਾ ਕੋਡ ਬਿਲਕੁਲ ਉਸੇ ਤਰ੍ਹਾਂ ਦਿਖਦਾ ਹੈ
  ਜਿਵੇਂ ਕਿਸੇ ਅਜਿਹੀ ਕਾਲ ਵਿੱਚ ਜੋ ਟਾਸਕ ਦੀ ਵਰਤੋਂ ਨਹੀਂ ਕਰਦੀ।
- **ਸਪਸ਼ਟ.** `session.call_tool(..., allow_claimed=True)` ਕੱਚਾ
  ਹੈਂਡਲ ਵਾਪਸ ਕਰਦਾ ਹੈ। ਇਸਨੂੰ ਸੰਭਾਲੋ, ਅਤੇ ਬਾਅਦ ਵਿੱਚ ਇਸਨੂੰ `TaskClient.wait`ਨੂੰ ਦਿਓ, ਜੋ ਪੋਲ ਕਰਦਾ ਹੈ, ਜਵਾਬ ਦਿੰਦਾ ਹੈ
  ਹਰ ਇਨਪੁੱਟ ਬੇਨਤੀ ਨੂੰ ਇੱਕ ਵਾਰ, ਅਤੇ ਅੰਤਿਮ ਸਥਿਤੀ ਵਾਪਸ ਕਰਦਾ ਹੈ।

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` ਇੱਕ ਅੰਤਿਮ ਟਾਸਕ ਨੂੰ ਉਸ ਚੀਜ਼ ਵਿੱਚ ਬਦਲਦਾ ਹੈ ਜੋ `tools/call` ਵਾਪਸ
ਕੀਤਾ ਹੁੰਦਾ। ਇਹ `MCPError` ਲਈ `failed` ਅਤੇ `TaskCancelledError` ਲਈ
`cancelled`.

> [!NOTE]
> ਡੈਮੋ ਇਨਪੁੱਟ ਬੇਨਤੀ ਨੂੰ ਆਪਣੇ ਆਪ ਮਨਜ਼ੂਰ ਕਰਦਾ ਹੈ, ਤਾਂ ਜੋ ਇਹ ਤੁਹਾਡੇ ਬਿਨਾਂ
> ਚੱਲ ਸਕੇ। ਅਸਲ ਹੋਸਟ ਵਿੱਚ, ਐਲੀਸਿਟੇਸ਼ਨ ਕਿਸੇ ਵਿਅਕਤੀ ਨੂੰ ਦਿਖਾਓ, ਬਿਲਕੁਲ ਉਸੇ ਤਰ੍ਹਾਂ ਜਿਵੇਂ ਤੁਸੀਂ
> ਸਿੱਧੀ `elicitation/create` ਬੇਨਤੀ ਦਿਖਾਉਂਦੇ। ਟਾਸਕ ਵਧੇਰੇ ਭਰੋਸੇ ਵਾਲਾ ਚੈਨਲ ਨਹੀਂ ਹੁੰਦਾ।

## ਵਿਹਾਰ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ

ਇੱਥੋਂ [`solution/python`](solution/python/README.md)ਵਿੱਚ,
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

ਜ਼ਿਆਦਾਤਰ ਟੈਸਟ ਇੱਕ ਨਕਾਰਾਤਮਕ ਕੇਸ ਵੀ ਜਾਂਚਦੇ ਹਨ, ਇਸ ਲਈ ਵਿਹਾਰ ਖ਼ਰਾਬ ਹੋਣ 'ਤੇ ਉਹ ਸਹੀ ਕਾਰਨ ਕਰਕੇ ਅਸਫਲ ਹੁੰਦੇ ਹਨ।
।

| ਟੈਸਟ | ਇਹ ਕੀ ਸਾਬਤ ਕਰਦਾ ਹੈ |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | ਆਪਟ-ਇਨ ਤੋਂ ਬਿਨਾਂ, ਕਾਲ ਪੂਰਾ ਨਤੀਜਾ ਵਾਪਸ ਕਰਦੀ ਹੈ ਅਤੇ ਟਾਸਕ ਸਟੋਰ ਖਾਲੀ ਰਹਿੰਦਾ ਹੈ। ਆਪਟ-ਇਨ ਨਾਲ ਉਹੀ ਕਾਲ ਇੱਕ ਟਾਸਕ ਬਣਾਉਂਦੀ ਹੈ। |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`, ਅਤੇ `tasks/cancel` ਕਿਸੇ ਅਜਿਹੇ ਕਲਾਇੰਟ ਤੋਂ ਜੋ ਘੋਸ਼ਣਾ ਨਹੀਂ ਕਰਦਾ, ਵਾਪਸ ਕਰਦੇ ਹਨ `-32021` ਅਤੇ ਐਕਸਟੈਂਸ਼ਨ ਦਾ ਨਾਮ ਦੱਸਦੇ ਹਨ। ਰੱਦ ਕਰਨ ਦੀ ਅਸਵੀਕਾਰ ਕੀਤੀ ਬੇਨਤੀ ਦਾ ਕੋਈ ਅਸਰ ਨਹੀਂ ਹੁੰਦਾ। |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | ਜਿਹੜੀ ਕਾਲ ਟਾਸਕ ਤੋਂ ਬਿਨਾਂ ਨਹੀਂ ਚੱਲ ਸਕਦੀ, ਉਹ ਰੱਦ ਕਰ ਦਿੱਤੀ ਜਾਂਦੀ ਹੈ ਅਤੇ ਕੋਈ ਟਾਸਕ ਨਹੀਂ ਬਣਦਾ। |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` ਐਕਸਟੈਂਸ਼ਨ ਨੂੰ 2026-07-28 'ਤੇ ਇਸ਼ਤਿਹਾਰਦਾ ਹੈ। ਬਿਨਾਂ ਪ੍ਰੀਫਿਕਸ ਵਾਲਾ ਪਛਾਣਕਰਤਾ ਅਸਵੀਕਾਰ ਕੀਤਾ ਜਾਂਦਾ ਹੈ। |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | ਆਪਟ-ਇਨ ਕੀਤਾ ਕਲਾਇੰਟ `word_count` ਤੋਂ ਤੁਰੰਤ ਨਤੀਜਾ ਅਤੇ `generate_report`ਤੋਂ ਟਾਸਕ ਪ੍ਰਾਪਤ ਕਰਦਾ ਹੈ। ਅਵੈਧ ਆਰਗੂਮੈਂਟ ਟੂਲ ਗ਼ਲਤੀ ਵਾਪਸ ਕਰਦੇ ਹਨ, ਟਾਸਕ ਨਹੀਂ। |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` ਟਾਸਕ ਦਾ ਅੰਤਿਮ ਨਤੀਜਾ ਵਾਪਸ ਕਰਦਾ ਹੈ। |
| `test_task_survives_client_and_server_restart` | ਉਸੇ SQLite ਫ਼ਾਈਲ 'ਤੇ ਨਵਾਂ ਸਰਵਰ ਅਤੇ ਨਵਾਂ ਕਲਾਇੰਟ ਸੰਭਾਲੇ ਹੋਏ ਹੈਂਡਲ ਨੂੰ ਮੁੜ ਚਲਾ ਕੇ ਪੂਰਾ ਕਰਦੇ ਹਨ। ਸੰਭਾਲੇ ਹੋਏ ਹੈਂਡਲ ਵਿੱਚ ਕੋਈ ਮਾਲਕ ਨਹੀਂ ਹੁੰਦਾ। ਖਾਲੀ ਸਟੋਰ "Task not found" ਵਾਪਸ ਕਰਦਾ ਹੈ। |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | ਜਿਟਰ ਬੰਦ ਅਤੇ ਨਕਲੀ ਘੜੀ ਹੋਣ 'ਤੇ, ਕਲਾਇੰਟ ਬਿਲਕੁਲ ਸੁਝਾਏ ਗਏ ਅੰਤਰਾਲਾਂ ਜਿੰਨੀ ਉਡੀਕ ਕਰਦਾ ਹੈ (250 ms, ਫਿਰ ਇਨਪੁੱਟ ਦੀ ਉਡੀਕ ਕਰਦੇ ਸਮੇਂ 1000 ms)। ਹਰ `tasks/*` ਬੇਨਤੀ ਵਿੱਚ ਇਸਦੀ ਟਾਸਕ ID `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | ਹੁੰਦੀ ਹੈ। ਅਭਿਆਸ: ਜਿਟਰ ਸਿਰਫ਼ ਸਮਾਂ ਵਧਾਉਂਦਾ ਹੈ ਅਤੇ 10% ਤੋਂ ਘੱਟ ਰਹਿੰਦਾ ਹੈ। ਸੁਝਾਅ ਨਾ ਹੋਣ 'ਤੇ, ਦੇਰੀ ਦੁੱਗਣੀ ਹੁੰਦੀ ਹੋਈ 30 ਸਕਿੰਟ ਤੱਕ ਜਾਂਦੀ ਹੈ। |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | ਗ਼ਲਤ ਜਾਂ ਗੁੰਮ `Mcp-Name` HTTP 400 ਅਤੇ `-32020`ਵਾਪਸ ਕਰਦਾ ਹੈ। ਸਹੀ ਹੈਡਰ ਟਾਸਕ ਵਾਪਸ ਕਰਦਾ ਹੈ। |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` ਜਵਾਬ ਦਿੰਦਾ ਹੈ `approval-1`, ਅਤੇ ਟਾਸਕ ਮੁੜ ਸ਼ੁਰੂ ਹੋ ਕੇ ਪੂਰਾ ਹੋ ਜਾਂਦਾ ਹੈ। ਅਣਜਾਣ ਅਤੇ ਦੁਹਰਾਈਆਂ ਕੁੰਜੀਆਂ ਅਣਡਿੱਠੀਆਂ ਕੀਤੀਆਂ ਜਾਂਦੀਆਂ ਹਨ। |
| `test_declined_input_completes_with_tool_error_not_failed` | ਅਸਵੀਕਾਰ ਕੀਤੀ ਮਨਜ਼ੂਰੀ ਦਾ ਅੰਤ `completed` ਵਜੋਂ ਹੁੰਦਾ ਹੈ, ਜਿਸ ਵਿੱਚ `isError: true`ਹੁੰਦਾ ਹੈ, ਨਾ ਕਿ `failed`. |
| `test_completed_task_carries_the_tool_result` | ਪੂਰਾ ਹੋਇਆ ਟਾਸਕ ਟੂਲ ਨਤੀਜਾ ਰੱਖਦਾ ਹੈ। ਚੱਲਦੇ ਟਾਸਕ ਦਾ ਹਾਲੇ ਕੋਈ ਨਤੀਜਾ ਨਹੀਂ ਹੁੰਦਾ। |
| `test_failed_task_carries_the_json_rpc_error` | ਅਸਫਲ ਟਾਸਕ ਵਿੱਚ `-32603` ਅਤੇ ਸਥਿਤੀ ਸੁਨੇਹਾ ਹੁੰਦਾ ਹੈ। `final_result` ਇਸਨੂੰ ਉਭਾਰਦਾ ਹੈ। |
| `test_cancel_is_intent_and_task_stops_at_next_step` | ਰੱਦ ਕਰਨ ਦੀ ਪੁਸ਼ਟੀ ਤੋਂ ਬਾਅਦ ਵੀ ਟਾਸਕ `working`ਹੀ ਰਹਿੰਦਾ ਹੈ। ਇਹ `cancelled` ਆਪਣੇ ਅਗਲੇ ਪੜਾਅ ਤੋਂ ਬਾਅਦ ਹੀ |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | ਪੂਰਾ ਹੋਇਆ ਟਾਸਕ ਰੱਦ ਕਰਨ ਨਾਲ ਉਹ `completed`ਰਹਿੰਦਾ ਹੈ। ਇਨਪੁੱਟ ਦੀ ਉਡੀਕ ਕਰਦਾ ਟਾਸਕ ਤੁਰੰਤ ਰੱਦ ਹੋ ਜਾਂਦਾ ਹੈ। |
| `test_different_principal_is_denied_the_handle` | ਸਹੀ ਟਾਸਕ ID ਵਾਲੇ ਕਿਸੇ ਹੋਰ ਕਾਲਰ ਨੂੰ ਤਿੰਨਾਂ ਟਾਸਕ ਤਰੀਕਿਆਂ ਤੋਂ "Task not found" ਮਿਲਦਾ ਹੈ। ਮਾਲਕ ਦਾ ਟਾਸਕ ਫਿਰ ਵੀ ਪੂਰਾ ਹੋ ਜਾਂਦਾ ਹੈ। |
| `test_unknown_and_expired_task_ids_are_invalid_params` | ਅਣਜਾਣ ਅਤੇ ਮਿਆਦ ਪੁੱਗੇ ਟਾਸਕ ID `-32602`ਵਾਪਸ ਕਰਦੇ ਹਨ, ਅਤੇ ਮਿਆਦ ਪੁੱਗਿਆ ਟਾਸਕ ਮਿਟਾ ਦਿੱਤਾ ਜਾਂਦਾ ਹੈ। |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | ਦਰਜ ਕੀਤੇ ਟ੍ਰੇਸ ਨੇ ਹਰ ਬੇਨਤੀ 'ਤੇ 2026-07-28 ਭੇਜਿਆ। ਘੱਟ ਕੀਤੇ ਵਰਜਨ ਜਾਂ ਗੁੰਮ `Mcp-Name` ਦਾ ਪਤਾ ਲੱਗ ਜਾਂਦਾ ਹੈ। |
| `test_fresh_capture_matches_the_committed_trace` | ਨਵੀਂ ਕੈਪਚਰ ਦਰਜ ਕੀਤੇ ਟ੍ਰੇਸ ਨਾਲ ਮੇਲ ਖਾਂਦੀ ਹੈ। |
| `test_documented_client_resumes_in_new_processes` | `client.py` ਅਸਲ ਸਬ-ਪ੍ਰੋਸੈੱਸਾਂ ਵਿੱਚ ਚੱਲਦਾ ਹੈ, ਪਹਿਲਾਂ ਦਿਖਾਈ ਰਿਪੋਰਟ ਛਾਪਦਾ ਹੈ ਅਤੇ ਆਪਣੀ ਸਟੇਟ ਡਾਇਰੈਕਟਰੀ ਹਟਾ ਦਿੰਦਾ ਹੈ। |

## ਸਮੱਸਿਆ ਨਿਵਾਰਨ

| ਲੱਛਣ | ਕਾਰਨ ਅਤੇ ਹੱਲ |
| --- | --- |
| `-32021` "Client did not declare required extension" | ਬੇਨਤੀ ਨੇ `io.modelcontextprotocol/tasks`ਘੋਸ਼ਿਤ ਨਹੀਂ ਕੀਤਾ। `extensions=[TasksClientExtension()]` ਨੂੰ `Client`ਦਿਓ। ਘੋਸ਼ਣਾ ਹਰ ਬੇਨਤੀ ਲਈ ਵੱਖਰੀ ਹੁੰਦੀ ਹੈ, ਇਸ ਲਈ ਹਰ ਟਾਸਕ ਬੇਨਤੀ ਵਿੱਚ ਇਹ ਸ਼ਾਮਲ ਹੋਣੀ ਚਾਹੀਦੀ ਹੈ। |
| `-32602` "Failed to retrieve task: Task not found" | ID ਗ਼ਲਤ ਹੈ, ਟਾਸਕ ਕਿਸੇ ਹੋਰ ਕਾਲਰ ਦਾ ਹੈ, ਜਾਂ ਸਰਵਰ ਕਿਸੇ ਵੱਖਰੀ `--db` ਫ਼ਾਈਲ ਨਾਲ ਸ਼ੁਰੂ ਕੀਤਾ ਗਿਆ ਸੀ। |
| `-32602` "Failed to retrieve task: Task has expired" | ਟਾਸਕ ਦੀ 15-ਮਿੰਟ TTL ਪੂਰੀ ਹੋ ਗਈ ਹੈ। ਨਵਾਂ ਟਾਸਕ ਸ਼ੁਰੂ ਕਰੋ। |
| HTTP 400, ਜਿਸ ਵਿੱਚ `-32020` | `Mcp-Name` ਮੇਲ ਨਹੀਂ ਖਾਂਦਾ `params.taskId`। ਟਾਸਕ ਬੇਨਤੀ ਮਾਡਲ `client.py`ਵਿੱਚੋਂ ਭੇਜੋ, ਜੋ ਤੁਹਾਡੇ ਲਈ ਹੈਡਰ ਸੈੱਟ ਕਰਦੇ ਹਨ। |
| `UnexpectedClaimedResult` | ਤੁਸੀਂ `session.call_tool` ਨੂੰ ਅਜਿਹੇ ਟਾਸਕ ਨਤੀਜੇ 'ਤੇ ਕਾਲ ਕੀਤਾ ਜਿਸ ਵਿੱਚ `allow_claimed=True`ਨਹੀਂ ਹੈ। ਵਰਤੋ `Client.call_tool`, ਜਾਂ `allow_claimed=True` ਦਿਓ ਅਤੇ ਹੈਂਡਲ ਨੂੰ ਖੁਦ ਸੰਭਾਲੋ। |
| `test_fresh_capture_matches_the_committed_trace` SDK ਅੱਪਗ੍ਰੇਡ ਤੋਂ ਬਾਅਦ ਅਸਫਲ ਹੁੰਦਾ ਹੈ | ਟ੍ਰੇਸ SDK ਦਾ ਕਲਾਇੰਟ ਨਾਮ ਅਤੇ ਵਰਜਨ ਦਰਜ ਕਰਦੀ ਹੈ। ਇਸਨੂੰ ਮੁੜ ਬਣਾਉਣ ਲਈ `python -W error wire_trace.py` ਅਤੇ ਅੰਤਰ ਦੀ ਸਮੀਖਿਆ ਕਰੋ। |

## ਇਹ ਕਿਸ ਦੀ ਥਾਂ ਲੈਂਦਾ ਹੈ

2025-11-25 ਦੀ ਵਿਸ਼ੇਸ਼ਤਾ ਵਿੱਚ ਇੱਕ ਪ੍ਰਯੋਗਾਤਮਕ
[ਟਾਸਕਸ ਯੂਟਿਲਿਟੀ](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
ਮੁੱਖ ਪ੍ਰੋਟੋਕੋਲ ਵਿੱਚ ਸੀ। ਇਸ ਵਿੱਚ ਬੇਨਤੀ ਉੱਤੇ ਇੱਕ `task` ਪੈਰਾਮੀਟਰ, ਇੱਕ ਬਲਾਕ ਕਰਨ ਵਾਲੀ
`tasks/result` ਵਿਧੀ, ਅਤੇ `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) ਨੇ
ਟਾਸਕਸ ਨੂੰ ਇਸ ਐਕਸਟੈਂਸ਼ਨ ਵਿੱਚ ਲਿਆਂਦਾ ਅਤੇ ਡਿਜ਼ਾਈਨ ਬਦਲਿਆ:

- ਸਰਵਰ ਹਰ ਬੇਨਤੀ ਲਈ ਫ਼ੈਸਲਾ ਕਰਦਾ ਹੈ ਕਿ ਟਾਸਕ ਵਾਪਸ ਕਰਨਾ ਹੈ ਜਾਂ ਨਹੀਂ। ਕਲਾਇੰਟ ਸਿਰਫ਼
  ਇਹ ਘੋਸ਼ਿਤ ਕਰਦਾ ਹੈ ਕਿ ਉਹ ਟਾਸਕ ਸੰਭਾਲ ਸਕਦਾ ਹੈ।
- `tasks/get` ਅੰਤਿਮ ਨਤੀਜਾ ਸਿੱਧਾ ਵਾਪਸ ਕਰਦਾ ਹੈ, ਇਸ ਲਈ ਕੋਈ `tasks/result`.
- ਕੋਈ `tasks/list`ਨਹੀਂ ਹੈ, ਇਸ ਲਈ ਇੱਕ ਕਾਲਰ ਦੂਜੇ ਕਾਲਰ ਦੇ
  ਟਾਸਕਸ ਨਹੀਂ ਲੱਭ ਸਕਦਾ।
- ਚੱਲਦੇ ਕੰਮ ਦੌਰਾਨ ਇਨਪੁੱਟ ਲਈ `inputRequests` ਅਤੇ `tasks/update`ਵਰਤੇ ਜਾਂਦੇ ਹਨ, ਜੋ ਉਹੀ ਰੂਪ ਹਨ
  ਜਿਵੇਂ ਕਈ ਰਾਊਂਡ-ਟ੍ਰਿਪ ਵਾਲੀਆਂ ਬੇਨਤੀਆਂ ਵਿੱਚ।

ਇਹ ਐਕਸਟੈਂਸ਼ਨ ਵਾਇਰ-ਪੱਧਰ ਉੱਤੇ ਪ੍ਰਯੋਗਾਤਮਕ ਵਰਜਨ ਦੇ ਅਨੁਕੂਲ ਨਹੀਂ ਹੈ। ਪੁਰਾਣੀਆਂ
ਨਕਲਾਂ `tasks/result` ਜਾਂ `tasks/list` ਉਦਾਹਰਨਾਂ ਨੂੰ ਮੌਜੂਦਾ
ਲਾਗੂਕਰਨ ਵਿੱਚ ਨਾ ਵਰਤੋ। ਇਸ ਲੈਬ ਦਾ ਸਰਵਰ ਦੋਵੇਂ ਵਿਧੀਆਂ ਲਈ ਜਵਾਬ ਦਿੰਦਾ ਹੈ: `-32601` ਵਿਧੀ
ਨਹੀਂ ਮਿਲੀ।

ਇਹ ਲੈਬ
[ਉੱਨਤ ਪ੍ਰੋਟੋਕੋਲ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ](../mcp-protocol-features/README.md#logging-and-extensions),
ਵਿੱਚ ਟਾਸਕਸ ਵਾਲੇ ਪੈਰੇ ਦੀ ਹੱਥੀਂ ਅਭਿਆਸ ਕਰਨ ਵਾਲੀ ਅਗਲੀ ਕੜੀ ਹੈ, ਜਿਸ ਵਿੱਚ ਜਾਣ-ਬੁੱਝ ਕੇ ਟਾਸਕਸ ਦਾ ਪ੍ਰਚਾਰ ਨਹੀਂ ਕੀਤਾ ਗਿਆ। ਹੋਰ ਬੀਟਾ ਐਕਸਟੈਂਸ਼ਨਾਂ ਲਈ ਵੇਖੋ
[ਬੀਟਾ ਐਕਸਟੈਂਸ਼ਨਾਂ](../mcp-beta-extensions/README.md).

## ਸੀਮਾਵਾਂ

ਇਨ੍ਹਾਂ ਹਿੱਸਿਆਂ ਦੀ ਜਾਂਚ ਨਹੀਂ ਕੀਤੀ ਗਈ। ਇਨ੍ਹਾਂ ਨੂੰ **ਗੈਰ-ਪ੍ਰਮਾਣਿਤ**.

- ਹੋਰ ਭਾਸ਼ਾਵਾਂ। ਇੱਥੇ ਸਿਰਫ਼ Python ਹੱਲ ਦਾ ਦਸਤਾਵੇਜ਼ੀਕਰਨ ਕੀਤਾ ਗਿਆ ਹੈ।
- ਅਸਲ OAuth, TLS ਅਤੇ ਨੈੱਟਵਰਕ ਲਿਸਨਰ। HTTP ਟੈਸਟ ਇਨ-ਮੈਮੋਰੀ
  ASGI ਟ੍ਰਾਂਸਪੋਰਟ ਅਤੇ ਨਿਰਧਾਰਤ ਡੈਮੋ ਟੋਕਨਾਂ ਦੀ ਵਰਤੋਂ ਕਰਦੇ ਹਨ।
- `notifications/tasks` ਉੱਤੇ `subscriptions/listen`। ਇੱਕ ਸਰਵਰ **ਕਰ ਸਕਦਾ ਹੈ** ਭੇਜ
  ਇਸ ਤਰੀਕੇ ਨਾਲ ਟਾਸਕ ਦੀ ਸਥਿਤੀ, ਪਰ ਇਹ ਲੈਬ ਸਿਰਫ਼ ਪੋਲ ਕਰਦੀ ਹੈ।
- ਉਨ੍ਹਾਂ ਕਲਾਇੰਟਾਂ ਲਈ ਸਰਵਰ-ਪੱਧਰੀ ਦਰ-ਸੀਮਾ ਨਿਰਧਾਰਤ ਕਰਨਾ ਜੋ ਇਸ ਤੋਂ ਵੱਧ ਤੇਜ਼ੀ ਨਾਲ ਪੋਲ ਕਰਦੇ ਹਨ
  `pollIntervalMs`.
- ਇਸ ਰਾਹੀਂ ਰਾਊਟਿੰਗ `Mcp-Name` ਕਈ ਸਰਵਰ ਇੰਸਟੈਂਸਾਂ ਵਿੱਚ।
- ਦੀਆਂ `-32601` ਜਵਾਬਾਂ ਦੀ `tasks/result` ਅਤੇ `tasks/list` ਜਾਂਚ
  ਇੱਕ ਹੱਥੀਂ ਕੀਤੀ ਬੇਨਤੀ ਨਾਲ ਕੀਤੀ ਗਈ ਸੀ, ਟੈਸਟ ਨਾਲ ਨਹੀਂ।

## ਸਰੋਤ ਦੀ ਉਤਪੱਤੀ

- [ਟਾਸਕਸ ਐਕਸਟੈਂਸ਼ਨ ਦੀ ਜਾਣ-ਪਛਾਣ](https://modelcontextprotocol.io/extensions/tasks/overview)
  ਅਤੇ [ਐਕਸਟੈਂਸ਼ਨਾਂ ਦੀ ਜਾਣ-ਪਛਾਣ](https://modelcontextprotocol.io/extensions/overview),
  ਜੋ ਬੀਟਾ ਪੜਾਅ ਦੱਸਦੀ ਹੈ। ਪੜਾਅ ਇੱਥੇ ਪਰਿਭਾਸ਼ਿਤ ਕੀਤੇ ਗਏ ਹਨ:
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- ਟਾਸਕਸ ਵਿਸ਼ੇਸ਼ਤਾ ਅਤੇ ਸਕੀਮਾ, ਇਸ ਕਮਿਟ ਨਾਲ ਨਿਸ਼ਚਿਤ `modelcontextprotocol/ext-tasks`
  ਕਮਿਟ `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  ਅਤੇ
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: ਟਾਸਕਸ ਐਕਸਟੈਂਸ਼ਨ](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  ਅਤੇ [SEP-2133: ਐਕਸਟੈਂਸ਼ਨ](https://modelcontextprotocol.io/seps/2133-extensions).
- ਮੁੱਖ 2026-07-28 ਪੰਨੇ:
  [ਐਕਸਟੈਂਸ਼ਨ ਗੱਲਬਾਤ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [ਗਲਤੀ ਕੋਡ](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  ਅਤੇ [Streamable HTTP ਸਰਵਰ ਪ੍ਰਮਾਣਿਕਤਾ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (ਇੰਸਟਾਲ ਕੀਤੇ ਵ੍ਹੀਲ): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` ਸੰਭਾਲ),
  `mcp/server/request_state.py` (`authenticated_principal`)ਅਤੇ
  `mcp_types/_types.py` (ਸਿਰਫ਼ 2025-11-25 ਵਾਲੀਆਂ ਟਾਸਕ ਕਿਸਮਾਂ).

ਵਾਪਸ ਜਾਓ [ਮੋਡੀਊਲ ਸਿੱਖਣ ਦੇ ਰਾਹ ਉੱਤੇ](../README.md#lessons-and-sample-projects).

[spec-negotiation]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#capability-negotiation
[spec-polymorphic]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#polymorphic-results
[spec-creation]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-creation
[spec-polling]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling
[spec-update]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-update-requests
[spec-cancel]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation
[spec-exec-errors]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-execution-errors
[spec-routing]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#streamable-http-routing-headers
[spec-protocol-errors]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors
[spec-security]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->