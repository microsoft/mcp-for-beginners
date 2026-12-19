# Go ਅਤੇ Ruby ਸੰਦਰਭ ਨੋਟਸ

> ਇਹ ਪਾਠ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ਇਹ ਸੰਦਰਭ ਨੋਟਸ ਹਨ, ਕੋਈ ਟਰੈਕ ਨਹੀਂ। ਕੋਰਸ ਵਿੱਚ Go ਜਾਂ Ruby ਦਾ ਕੋਈ
ਹੱਲ ਨਹੀਂ ਹੈ, ਇਸ ਲਈ ਸਾਂਝੇ ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ ਦੇ ਆਧਾਰ ’ਤੇ ਚਲਾਉਣ ਲਈ ਇੱਥੇ ਕੁਝ ਨਹੀਂ। ਹਰ
ਨੋਟ ਇੱਕ ਅਜਿਹੇ ਸਵਾਲ ਦਾ ਜਵਾਬ ਦਿੰਦਾ ਹੈ ਜੋ ਮਾਈਗ੍ਰੇਸ਼ਨ ਟੀਮ ਅਕਸਰ ਪੁੱਛਦੀ ਹੈ, ਅਤੇ ਉਸ
ਰਿਲੀਜ਼ ਦਾ ਲਿੰਕ ਦਿੰਦਾ ਹੈ ਜੋ ਇਸਦਾ ਜਵਾਬ ਦਿੰਦੀ ਹੈ।

> [!NOTE]
> **ਅਪ੍ਰਮਾਣਿਤ:** ਇਸ ਲੈਬ ਲਈ ਨਾ ਤਾਂ Go ਅਤੇ ਨਾ ਹੀ Ruby ਇੰਸਟਾਲ ਕੀਤਾ ਗਿਆ ਜਾਂ ਚਲਾਇਆ ਗਿਆ। ਹੇਠਾਂ ਦਿੱਤਾ ਹਰ
> ਬਿਆਨ ਟੈਗ ਕੀਤੇ ਸਰੋਤ ਅਤੇ ਉਹਨਾਂ ਰਿਲੀਜ਼
> ਨੋਟਸ ਵਿੱਚੋਂ ਹਵਾਲਾ ਹੈ ਜਾਂ ਉਹਨਾਂ ਦਾ ਪੁਨਰ-ਬਿਆਨ ਹੈ ਜਿਨ੍ਹਾਂ ਦੇ ਲਿੰਕ ਦਿੱਤੇ ਹਨ।

## Go 1.9.0: stateful HTTP ਬਿਨਾਂ ਦੱਸੇ ਹੇਠਲੇ ਵਰਜਨ ’ਤੇ ਗੱਲਬਾਤ ਕਰਦਾ ਹੈ

Go SDK 1.9.0 ਸੁਧਾਰਾਂ ਅਤੇ ਮਜ਼ਬੂਤੀਕਰਨ ਵਾਲੀ ਰਿਲੀਜ਼ ਹੈ। ਇਸਦੇ
[ਰਿਲੀਜ਼ ਨੋਟਸ](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0)
ਕਹਿੰਦੇ ਹਨ ਕਿ ਇਹ “ਕੋਈ ਨਵਾਂ ਪ੍ਰੋਟੋਕੋਲ ਰਿਵਿਜ਼ਨ ਨਹੀਂ ਜੋੜਦਾ: `2026-07-28` ਸਭ ਤੋਂ ਨਵਾਂ ਵਰਜਨ ਬਣਿਆ ਹੋਇਆ ਹੈ
ਜਿਸ ’ਤੇ SDK ਗੱਲਬਾਤ ਕਰਦਾ ਹੈ”। 2026-07-28 ਲਈ ਸਮਰਥਨ
[1.7.0](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.7.0),
ਵਿੱਚ ਆਇਆ, ਅਤੇ ਉਸ ਰਿਲੀਜ਼ ਵਿੱਚ ਜਾਂਚਣ ਵਾਲੀ ਸੈਟਿੰਗ ਦਾ ਨਾਮ ਦਿੱਤਾ ਗਿਆ ਹੈ:

> ਸਟ੍ਰੀਮੇਬਲ HTTP ਟ੍ਰਾਂਸਪੋਰਟ ਪ੍ਰੋਟੋਕੋਲ ਵਰਜਨ ’ਤੇ ਬੇਨਤੀਆਂ ਸਵੀਕਾਰ ਕਰਦਾ ਹੈ
> `2026-07-28` ਕੇਵਲ ਉਦੋਂ ਜਦੋਂ `StreamableHTTPOptions.Stateless = true`। ਜੇ ਤੁਸੀਂ
> HTTP ਰਾਹੀਂ ਨਵਾਂ ਪ੍ਰੋਟੋਕੋਲ ਉਪਲਬਧ ਕਰਵਾਉਣਾ ਚਾਹੁੰਦੇ ਹੋ, ਤਾਂ ਸੈੱਟ ਕਰੋ `Stateless = true`; ਜੇ ਤੁਸੀਂ
> stateful ਸੈਸ਼ਨ ਜਾਰੀ ਰੱਖਣਾ ਚਾਹੁੰਦੇ ਹੋ, ਤਾਂ ਤੁਹਾਡੇ ਕਲਾਇੰਟ ਹੇਠਾਂ ਦਿੱਤੇ ਵਰਜਨ ’ਤੇ ਗੱਲਬਾਤ ਕਰਨਗੇ `2025-11-25`.

ਫੀਲਡ `Stateless bool` ’ਤੇ ਹੈ `StreamableHTTPOptions`
([`mcp/streamable.go` v1.9.0 ’ਤੇ L146-163](https://github.com/modelcontextprotocol/go-sdk/blob/v1.9.0/mcp/streamable.go#L146-L163)).
ਇਸਦੀ ਟਿੱਪਣੀ ਇਸਨੂੰ sessionless MCP ਨਾਲ ਜੋੜਦੀ ਹੈ
([SEP-2567](https://modelcontextprotocol.io/seps/2567-sessionless-mcp))।
stateless ਮੋਡ ਵਿੱਚ ਹੈਂਡਲਰ ਸਿਰਫ਼ `POST`ਸਵੀਕਾਰ ਕਰਦਾ ਹੈ, ਅਤੇ `GET` ਅਤੇ `DELETE` ਪ੍ਰਾਪਤ ਕਰਦੇ ਹਨ
`405 Method Not Allowed` (L157, L414-423).

**ਇਸ ਲੈਬ ਲਈ ਇਹ ਕਿਉਂ ਮਹੱਤਵ ਰੱਖਦਾ ਹੈ.** ਇੱਕ stateful Go ਸਰਵਰ ਆਧੁਨਿਕ
ਕਲਾਇੰਟ ਨੂੰ ਫੇਲ੍ਹ ਨਹੀਂ ਕਰਦਾ। ਇਹ ਜਵਾਬ ਦਿੰਦਾ ਹੈ, ਅਤੇ ਕਲਾਇੰਟ 2025-11-25 ’ਤੇ ਪਹੁੰਚ ਜਾਂਦਾ ਹੈ। Python SDK 2.3.0 ਵਿੱਚ ਇਸ ਸਥਿਤੀ ਲਈ ਇੱਕ ਟਿੱਪਣੀ ਵੀ
ਹੈ: ਅਜਿਹਾ ਸਰਵਰ ਜੋ ਜਵਾਬ ਦਿੰਦਾ ਹੈ `server/discover` ਪਰ
ਕੋਈ ਆਧੁਨਿਕ ਵਰਜਨ ਇਸ਼ਤਿਹਾਰਿਤ ਨਹੀਂ ਕਰਦਾ (“go-sdk ਦਾ stateful streamable ਡਿਫਾਲਟ
ਇਹੀ ਕਰਦਾ ਹੈ”) ਨੂੰ `initialize` ਫਾਲਬੈਕ (`mcp/client/_probe.py` L104-111)ਮਿਲਦਾ ਹੈ। ਇਹ
ਉਹ ਬਿਨਾਂ ਦੱਸੇ ਹੇਠਲੇ ਵਰਜਨ ’ਤੇ ਜਾਣਾ ਹੈ ਜਿਸਨੂੰ ਇਸ ਲੈਬ ਦਾ `require_modern()` ਗਾਰਡ ਫੜ ਲੈਂਦਾ ਹੈ। ਜੇ ਤੁਸੀਂ
Go HTTP ਸਰਵਰ ਮਾਈਗ੍ਰੇਟ ਕਰਦੇ ਹੋ, ਤਾਂ ਸੈੱਟ ਕਰੋ `Stateless = true` ਅਤੇ ਸਿਰਫ਼ ਬਿਲਡ ਨਹੀਂ, ਸਗੋਂ ਟ੍ਰੇਸ ਵੀ ਜਾਂਚੋ
।

## Ruby 1.13.0: ਇੱਕ ਤੋਂ ਵੱਧ ਪ੍ਰਕਿਰਿਆਵਾਂ ਲਈ ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਬੱਸ

Ruby SDK
[1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.13.0)
ਇੱਕ ਪਲੱਗ-ਇਨ ਕਰਨ ਯੋਗ ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਬੱਸ
([ਜੋੜਦਾ ਹੈ #744](https://github.com/modelcontextprotocol/ruby-sdk/pull/744))। ਇਹ
ਜਿਸ ਸਮੱਸਿਆ ਦਾ ਹੱਲ ਕਰਦਾ ਹੈ, ਉਹ ਸਕੇਲਿੰਗ ਨਾਲ ਜੁੜੀ ਹੈ: ਇੱਕ `subscriptions/listen` ਸਟ੍ਰੀਮ ਉਸ
ਪ੍ਰਕਿਰਿਆ ਵਿੱਚ ਰਹਿੰਦੀ ਹੈ ਜਿਸਨੇ ਇਸਨੂੰ ਸਵੀਕਾਰ ਕੀਤਾ ਸੀ, ਇਸ ਲਈ ਕਿਸੇ ਹੋਰ ਵਰਕਰ ਜਾਂ
ਰੈਪਲਿਕਾ ਵੱਲੋਂ ਪ੍ਰਕਾਸ਼ਿਤ ਕੀਤਾ ਬਦਲਾਅ ਉੱਥੇ ਕਦੇ ਨਹੀਂ ਪਹੁੰਚਿਆ। PR ਇਸਨੂੰ “ਆਧੁਨਿਕ ਲਾਈਫ਼ਸਾਈਕਲ ਵਿੱਚ ਬਚਿਆ ਹੋਇਆ ਇੱਕੋ
ਕਰਾਸ-ਪ੍ਰੋਸੈਸ ਸਟੇਟ” ਕਹਿੰਦਾ ਹੈ।

- ਸਟ੍ਰੀਮੇਬਲ HTTP ਟ੍ਰਾਂਸਪੋਰਟ ਨੂੰ ਬੱਸ ਦਿਓ ਅਤੇ ਨਾਲ `subscription_bus:`
  ਕੀਵਰਡ
  ([`streamable_http_transport.rb` v1.13.0 ’ਤੇ L262](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/transports/streamable_http_transport.rb#L262)).
  ਇਸਨੂੰ ਜਵਾਬ ਦੇਣਾ ਲਾਜ਼ਮੀ ਹੈ `publish` ਅਤੇ `subscribe`ਨਹੀਂ ਤਾਂ ਟ੍ਰਾਂਸਪੋਰਟ ਇਹ ਉਠਾਉਂਦਾ ਹੈ
  `ArgumentError` (L380-382).
- ਡਿਫਾਲਟ `MCP::Server::SubscriptionBus` ਪ੍ਰਕਿਰਿਆ ਦੇ ਅੰਦਰ ਹੀ ਹੁੰਦਾ ਹੈ
  ([`subscription_bus.rb` L30-50](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/subscription_bus.rb#L30-L50)).
- ਇਹ [ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਗਾਈਡ](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/docs/_server/subscriptions.md#scaling-past-one-process)
  Redis-ਅਧਾਰਿਤ ਬੱਸ ਦੀ ਰੂਪਰੇਖਾ ਦਿੰਦੀ ਹੈ। SDK ਨਾਲ ਕੋਈ ਬ੍ਰੋਕਰ ਅਡੈਪਟਰ ਨਹੀਂ ਆਉਂਦਾ।

**ਇਸਦੀ Python ਨਾਲ ਤੁਲਨਾ ਕਰੋ.** ਇਹ
[ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਪਾਠ](../../19-subscriptions/README.md) Python ਦਾ
`InMemorySubscriptionBus` ਵਰਤਦਾ ਹੈ ਅਤੇ ਨੋਟ ਕਰਦਾ ਹੈ ਕਿ ਲੋਡ ਬੈਲੈਂਸਰ ਦੇ ਪਿੱਛੇ ਰੈਪਲਿਕਾਵਾਂ ਨੂੰ
ਇੱਕ `SubscriptionBus` ਸਾਂਝੀ ਪਬਲਿਸ਼-ਸਬਸਕ੍ਰਾਈਬ ਸੇਵਾ ’ਤੇ ਆਧਾਰਿਤ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ। Ruby PR
ਕਹਿੰਦਾ ਹੈ ਕਿ ਇਹ Python ਦੇ `SubscriptionBus` ਅਤੇ TypeScript ਦੇ
`ServerEventBus`ਵਾਂਗ ਉਹੀ ਜੋੜਨ ਵਾਲਾ ਬਿੰਦੂ ਲਿਆਉਂਦਾ ਹੈ। ਤਿੰਨਾਂ ਵਿੱਚ ਡਿਜ਼ਾਇਨ ਦਾ ਸਵਾਲ ਇੱਕੋ ਹੈ: ਕਿਹੜੀ
ਪ੍ਰਕਿਰਿਆ ਸਟ੍ਰੀਮ ਨੂੰ ਸੰਭਾਲਦੀ ਹੈ, ਅਤੇ ਹੋਰ ਕਿਤੇ ਕੀਤਾ ਬਦਲਾਅ ਉਸ ਤੱਕ ਕਿਵੇਂ ਪਹੁੰਚਦਾ ਹੈ?

## ਟੀਅਰ ਫੀਚਰਾਂ ਦੇ ਵਾਅਦੇ ਨਹੀਂ ਹੁੰਦੇ

SDK [ਸੂਚੀ ’ਤੇ](https://modelcontextprotocol.io/docs/sdk), Go ਅਤੇ Ruby
ਦੋਵੇਂ Tier 1 ਹਨ। [SDK ਟੀਅਰਜ਼ ਵਾਲਾ ਪੰਨਾ](https://modelcontextprotocol.io/community/sdk-tiers)
ਕਹਿੰਦਾ ਹੈ ਕਿ Tasks ਵਰਗੇ ਪ੍ਰੋਟੋਕੋਲ ਐਕਸਟੈਂਸ਼ਨ “ਕਿਸੇ ਵੀ ਟੀਅਰ ਲਈ ਲਾਜ਼ਮੀ ਨਹੀਂ ਹਨ”। ਜਾਂਚੋ
ਕਿ ਹਰ ਰਿਲੀਜ਼ ਦੇ ਨੋਟਸ ਵਿੱਚ ਤੁਹਾਨੂੰ ਲੋੜੀਂਦਾ ਫੀਚਰ ਦਿੱਤਾ ਹੋਇਆ ਹੈ।

ਵਾਪਸ ਜਾਓ [ਪਾਠ ਦੀ ਝਲਕ ’ਤੇ](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->