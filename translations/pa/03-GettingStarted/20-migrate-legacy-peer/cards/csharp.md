# C# ਮਾਈਗ੍ਰੇਸ਼ਨ ਕਾਰਡ

> ਇਹ ਪਾਠ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ਇਸ ਕਾਰਡ ਦੀ ਵਰਤੋਂ C# MCP ਪੀਅਰ ਨੂੰ 2025-11-25 ਰੀਵਿਜ਼ਨ ਤੋਂ
ਅਧਿਕਾਰਤ C ਨਾਲ 2026-07-28 ਤੱਕ ਲਿਆਉਣ ਲਈ ਕਰੋ# SDK 2.4.1। ਇਸ ਵਿੱਚ 2.4.0 ਤੋਂ 2.4.1 ਤੱਕ ਦਾ
ਪੈਚ, stateless HTTP, discovery-first ਕਲਾਇੰਟ, deprecated APIs ਅਤੇ ਇਹ ਸ਼ਾਮਲ ਹੈ ਕਿ
Tasks ਐਕਸਟੈਂਸ਼ਨ ਕਿੱਥੇ ਹੈ।

## ਲਾਇਬ੍ਰੇਰੀ ਚੁਣੋ

- **ਅਧਿਕਾਰਤ SDK.** C ਵਰਤੋ# SDK 2.4.1, .NET SDK 10.0.404 ਨਾਲ (runtime 10.0.15),
  ਨੂੰ ਟਾਰਗੇਟ ਕਰਦੇ ਹੋਏ `net10.0`. C# ਦਾ
  [SDK ਸੂਚੀ](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1: hosting, dependency injection ਅਤੇ stdio।
  - `ModelContextProtocol.AspNetCore` 2.4.1: Streamable HTTP ਸਰਵਰ
    (`WithHttpTransport` ਅਤੇ `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1 ਦੋਹਾਂ ਪੈਕੇਜਾਂ ਰਾਹੀਂ ਮਿਲਦਾ ਹੈ।
- **ਇੱਕ ਪੈਕੇਜ, ਦੋਵੇਂ ਰੀਵਿਜ਼ਨ.** Java ਤੋਂ ਉਲਟ, ਕੋਈ ਵੱਖਰਾ “modern”
  ਪੈਕੇਜ ਨਹੀਂ ਹੈ। ਤੁਸੀਂ ਰੀਵਿਜ਼ਨ ਚੁਣਦੇ ਹੋ `ProtocolVersion` ਸਰਵਰ ਉੱਤੇ ਅਤੇ
  ਕਲਾਇੰਟ ਵਿਕਲਪਾਂ ਰਾਹੀਂ।

## 2.4.0 ਤੋਂ 2.4.1 ਤੱਕ

[ਵਰਜ਼ਨ 2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
2026-12-04 ਨੂੰ ਜਾਰੀ ਹੋਇਆ। ਇਹ serialization ਪੈਚ ਹੈ, ਪ੍ਰੋਟੋਕੋਲ ਵਿੱਚ ਤਬਦੀਲੀ ਨਹੀਂ।
[ਤੁਲਨਾ ਦ੍ਰਿਸ਼](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
ਕਲਾਇੰਟ ਦੇ discovery ਜਾਂ negotiation ਕੋਡ ਨੂੰ ਨਹੀਂ ਛੂੰਹਦਾ। ਤਿੰਨ ਤਬਦੀਲੀਆਂ ਇਹ ਹਨ:

- **ਐਨੋਟੇਟ ਕੀਤੀ ਸਮੱਗਰੀ
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  2.4.0 ਵਿੱਚ, ਇਹ ਸਮੱਗਰੀ ਜਿਸ ਵਿੱਚ `annotations` ਅਤੇ ਸਰੋਤ ਲਿੰਕ ਜਿਨ੍ਹਾਂ ਵਿੱਚ `icons`
  serialize ਨਹੀਂ ਹੋ ਸਕੇ। ਕਲਾਇੰਟ ਨੂੰ ਮਿਲਿਆ `-32603` “ਇੱਕ ਗਲਤੀ ਆਈ।” 2.4.1
  ਇਸ ਨੂੰ ਠੀਕ ਕਰਦਾ ਹੈ।
- **Null ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  ਹੁਣ ਡਿਫ਼ਾਲਟ serializer ਵਿਕਲਪ ਲਿਖਦੇ ਹਨ `null` ਯੂਜ਼ਰ ਵੱਲੋਂ ਪਰਿਭਾਸ਼ਿਤ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ,
  ਵਿੱਚ `structuredContent` ਅਤੇ ਕਲਾਇੰਟਾਂ ਵੱਲੋਂ ਭੇਜੇ ਟੂਲ ਆਰਗੂਮੈਂਟਾਂ ਵਿੱਚ ਵੀ। ਪ੍ਰੋਟੋਕੋਲ
  ਕਿਸਮਾਂ ਵਿੱਚੋਂ null ਮੈਂਬਰ ਹਾਲੇ ਵੀ ਛੱਡੇ ਜਾਂਦੇ ਹਨ। ਹੁਣ Tasks ਸਰਵਰ ਹਮੇਸ਼ਾ ਲਿਖਦਾ ਹੈ `ttlMs`
  (`null` ਦਾ ਮਤਲਬ ਹੈ ਅਸੀਮਿਤ), ਅਤੇ 2.4.0 Tasks ਕਲਾਇੰਟ ਨਹੀਂ ਪੜ੍ਹ ਸਕਦਾ
  `"ttlMs": null`। ਪਹਿਲਾਂ Tasks ਕਲਾਇੰਟ ਅੱਪਗ੍ਰੇਡ ਕਰੋ, ਜਾਂ ਸਟੋਰ ਨੂੰ ਇੱਕ ਸੀਮਿਤ
  `DefaultTimeToLive`.
- **Sampling ਮੀਡੀਆ
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  Sampling ਚਿੱਤਰ ਅਤੇ ਆਡੀਓ ਡੇਟਾ ਹੁਣ ਦੋ ਵਾਰ base64-encode ਨਹੀਂ ਹੁੰਦਾ।

ਇਨ੍ਹਾਂ ਵਿੱਚੋਂ ਕਿਸੇ ਤਬਦੀਲੀ ਦਾ ਪਾਠ ਵਿੱਚ ਵਰਤੀਆਂ ਕਾਲਾਂ ਉੱਤੇ ਅਸਰ ਨਹੀਂ ਪੈਂਦਾ। ਹਰ C# ਨਮੂਨਾ
ਇਸ ਨਾਲ ਬਣਾਇਆ ਗਿਆ `0 Warning(s)` ਅਤੇ `0 Error(s)` ਅਤੇ ਦੋਹਾਂ
ਵਰਜ਼ਨਾਂ ਉੱਤੇ ਇਸ ਦੀ ਟੈਸਟ-ਸੂਟ ਪਾਸ ਹੋਈ।
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) ਸਾਬਤ ਕਰਦੇ ਹਨ ਕਿ ਦੋਵੇਂ
ਠੀਕੀਆਂ। 2.4.0 ਉੱਤੇ ਇਹ ਸਹੀ ਕਾਰਨ ਕਰਕੇ ਫੇਲ੍ਹ ਹੁੰਦੇ ਹਨ:

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## ਸਰਵਰ: stateless HTTP ਡਿਫ਼ਾਲਟ ਹੈ

`HttpServerTransportOptions.SessionMode` ਡਿਫ਼ਾਲਟ ਹੈ
`HttpServerSessionMode.Stateless` 2026-07-28 ਤੋਂ (SEP-2567). `Stateless` ਇੱਕ
ਉੱਤੇ ਸੁਵਿਧਾਜਨਕ ਪ੍ਰਾਪਰਟੀ ਹੈ `SessionMode`: `Stateless = true` ਚੁਣਦਾ ਹੈ
`HttpServerSessionMode.Stateless`। ਪਾਠ ਦੇ ਨਮੂਨੇ ਇਸਨੂੰ ਸਪਸ਼ਟ ਤੌਰ ’ਤੇ ਸੈੱਟ ਕਰਦੇ ਹਨ ਤਾਂ ਜੋ
ਇਰਾਦਾ ਸਾਫ਼ ਦਿਸੇ:

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | 2026-07-28 ਬੇਨਤੀਆਂ | `initialize` ਕਲਾਇੰਟ |
| --- | --- | --- |
| `Stateless` (ਡਿਫ਼ਾਲਟ) | ਹਰ ਬੇਨਤੀ ਲਈ ਸੇਵਾ ਦਿੱਤੀ ਜਾਂਦੀ ਹੈ। ਕੋਈ `Mcp-Session-Id`ਨਹੀਂ; GET, DELETE ਅਤੇ `/sse` ਬੰਦ ਹਨ। | ਕੋਈ ਸੈਸ਼ਨ ਨਹੀਂ; ਹਰ ਬੇਨਤੀ ਆਪਣੇ ਆਪ ਵਿੱਚ ਪੂਰੀ ਹੈ। |
| `Stateful` | ਇਨਕਾਰ ਕੀਤਾ ਜਾਂਦਾ ਹੈ `-32022`, ਇਸ ਲਈ ਦੋਹਰੇ-ਰਸਤੇ ਵਾਲਾ ਕਲਾਇੰਟ ਹੇਠਲੇ ਸੰਸਕਰਣ ’ਤੇ ਆ ਜਾਂਦਾ ਹੈ। | ਇੱਕ ਸੈਸ਼ਨ ਲਵੋ। |
| `StatefulForInitializeClients` | ਉਸੇ endpoint ਉੱਤੇ ਹਰ ਬੇਨਤੀ ਲਈ ਸੇਵਾ ਦਿੱਤੀ ਜਾਂਦੀ ਹੈ। | ਇੱਕ ਸੈਸ਼ਨ ਲਵੋ। ਕਲਾਇੰਟਾਂ ਨੂੰ ਹੌਲੀ-ਹੌਲੀ ਮਾਈਗ੍ਰੇਟ ਕਰਨ ਲਈ ਇਸਦੀ ਵਰਤੋਂ ਕਰੋ। |

Stateless ਮੋਡ ਸਰਵਰ ਤੋਂ ਕਲਾਇੰਟ ਵੱਲ ਬੇਨਤੀਆਂ ਨਹੀਂ ਭੇਜ ਸਕਦਾ। ਇਸ ਦੀ ਥਾਂ ਕਈ ਰਾਊਂਡ-ਟ੍ਰਿਪ ਵਾਲੀਆਂ
ਬੇਨਤੀਆਂ (`input_required`) ਵਰਤੋ; ਵੇਖੋ
[ਪਾਠ 18](../../18-multi-round-trip/README.md)। ਉਹ ਵਿਕਲਪ ਜੋ ਸਿਰਫ਼ ਸੈਸ਼ਨਾਂ ਨਾਲ
ਮਾਇਨੇ ਰੱਖਦੇ ਹਨ, ਜਿਵੇਂ `IdleTimeout`, `MaxIdleSessionCount`ਅਤੇ
`EventStreamStore`, ਹੁਣ `MCP9006`.

`McpServerOptions.ProtocolVersion` ਤੈਅ ਕਰਦਾ ਹੈ ਕਿ ਸਰਵਰ ਕੀ ਸਵੀਕਾਰ ਕਰਦਾ ਹੈ:

- `null`: ਸਾਰੇ ਪੰਜ ਰੀਵਿਜ਼ਨ। `initialize` ਕਲਾਇੰਟਾਂ ਨੂੰ ਉਹ ਵਰਜ਼ਨ ਮਿਲਦਾ ਹੈ ਜੋ ਉਹ ਮੰਗਦੇ ਹਨ
  ਲਈ, ਜਾਂ `2025-11-25`। Discovery ਕਲਾਇੰਟਾਂ ਨੂੰ ਮਿਲਦਾ ਹੈ `2026-07-28`.
- `"2026-07-28"`: ਸਰਵਰ ਰੱਦ ਕਰਦਾ ਹੈ `initialize`.
- ਪਹਿਲਾਂ ਵਾਲਾ ਮੁੱਲ: ਸਰਵਰ 2026-07-28 ਦੀ ਪ੍ਰਤੀ-ਬੇਨਤੀ ਮੈਟਾਡਾਟਾ ਨੂੰ ਰੱਦ ਕਰਦਾ ਹੈ।

## ਕਲਾਇੰਟ: ਪਹਿਲਾਂ discovery, ਫਿਰ fallback

`McpClientOptions.ProtocolVersion` negotiation ਨੂੰ ਨਿਯੰਤਰਿਤ ਕਰਦਾ ਹੈ:

- **`null` (ਡਿਫ਼ਾਲਟ).** ਕਲਾਇੰਟ 2026-07-28 ਨੂੰ ਤਰਜੀਹ ਦਿੰਦਾ ਹੈ ਅਤੇ ਜਾਂਚ ਲਈ ਭੇਜਦਾ ਹੈ
  `server/discover`। ਜੇ ਜਾਂਚ ਵਿੱਚ ਗਲਤੀ ਆਵੇ ਜਾਂ ਸਮਾਂ ਮੁੱਕ ਜਾਵੇ, ਤਾਂ ਇਹ
  `initialize` handshake ’ਤੇ ਵਾਪਸ ਜਾਂਦਾ ਹੈ ਅਤੇ ਸਰਵਰ ਵੱਲੋਂ ਦਿੱਤੇ ਵਰਜ਼ਨ ’ਤੇ ਆ ਜਾਂਦਾ ਹੈ।
- **`"2026-07-28"`.** ਇਹ ਮੰਗਿਆ ਗਿਆ ਵਰਜ਼ਨ ਵੀ ਹੈ ਅਤੇ ਘੱਟੋ-ਘੱਟ ਵਰਜ਼ਨ ਵੀ।
  ਕਲਾਇੰਟ ਕਦੇ ਵੀ ਪੁਰਾਣੇ ਵਰਜ਼ਨ ’ਤੇ ਵਾਪਸ ਨਹੀਂ ਜਾਂਦਾ; ਇਸ ਦੀ ਥਾਂ ਇਹ ਗਲਤੀ ਸੁੱਟਦਾ ਹੈ `McpException` । ਹਰ
  ਬੇਨਤੀ ਨਾਲ ਇਹ ਜਾਂਦਾ ਹੈ `io.modelcontextprotocol/protocolVersion` ਵਿੱਚ `_meta`.
- **ਪੁਰਾਣਾ ਵਰਜ਼ਨ, ਜਿਵੇਂ `"2025-11-25"`.** ਕਲਾਇੰਟ ਜਾਂਚ ਛੱਡ ਦਿੰਦਾ ਹੈ
  ਅਤੇ ਵਰਤਦਾ ਹੈ `initialize`.

ਜਾਂਚ ਉਡੀਕ ਕਰਦੀ ਹੈ `DiscoverProbeTimeout`, ਡਿਫ਼ਾਲਟ ਤੌਰ ’ਤੇ 5 ਸਕਿੰਟ। ਠੰਢੀ ਸ਼ੁਰੂਆਤ ਵਾਲਾ
stdio ਚਾਈਲਡ, ਜਿਵੇਂ `dotnet` ਵਿਅਸਤ build agent ਉੱਤੇ DLL ਲੋਡ ਕਰਨ ਸਮੇਂ,
ਇਸ ਤੋਂ ਖੁੰਝ ਸਕਦਾ ਹੈ। ਫਿਰ pinned ਕਲਾਇੰਟ ਇਹ ਗਲਤੀ ਸੁੱਟਦਾ ਹੈ: “ਸਰਵਰ ਮੰਗੇ ਗਏ
ਪ੍ਰੋਟੋਕੋਲ ਵਰਜ਼ਨ '2026-07-28' ਨੂੰ ਸਮਰਥਨ ਨਹੀਂ ਦਿੰਦਾ”, ਅਤੇ unpinned ਕਲਾਇੰਟ ਚੁੱਪਚਾਪ ਵਾਪਸ
`initialize`ਚਲਾ ਜਾਂਦਾ ਹੈ। ਠੰਢੀ ਸ਼ੁਰੂਆਤ ਵਾਲੇ ਪੀਅਰਾਂ ਲਈ ਸਮਾਂ-ਸੀਮਾ ਵਧਾਓ:

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

ਇਹ 2.4.1 ਦੀ ਜਾਂਚ ਕਰਦੇ ਸਮੇਂ ਹੋਇਆ। ਕਈ ਟੈਸਟ-ਸੂਟ ਇੱਕੋ ਵੇਲੇ ਚੱਲਣ ਕਰਕੇ,
ਪਾਠ 17 ਅਤੇ 18 ਦੇ stdio SDK ਕਲਾਇੰਟ ਟੈਸਟ ਇਸ ਗਲਤੀ ਨਾਲ ਫੇਲ੍ਹ ਹੋਏ। ਇਕੱਲੇ ਚਲਾਉਣ ’ਤੇ,
ਦੋਵੇਂ ਟੈਸਟ-ਸੂਟ ਦੋ ਵਾਰ ਪਾਸ ਹੋਏ।

## Deprecated APIs ਕੰਪਾਈਲ ਸਮੇਂ ਚੇਤਾਵਨੀ ਦਿੰਦੇ ਹਨ

Roots, sampling ਅਤੇ logging ਇੱਕੋ diagnostic `MCP9005`ਸਾਂਝਾ ਕਰਦੇ ਹਨ। ਹਰ ਸੁਨੇਹਾ ਇਹ ਕਹਿੰਦਾ ਹੈ
“ *ਫੀਚਰ* ਫੀਚਰ specification ਵਰਜ਼ਨ 2026-07-28 ਤੋਂ deprecated ਹੈ
ਅਤੇ ਭਵਿੱਖ ਦੇ ਕਿਸੇ ਵਰਜ਼ਨ ਵਿੱਚ ਹਟਾਇਆ ਜਾ ਸਕਦਾ ਹੈ। ਹੋਰ ਜਾਣਕਾਰੀ ਲਈ SEP-2577 ਵੇਖੋ।”
ਪ੍ਰਭਾਵਿਤ ਮੈਂਬਰ:

- Roots: `McpClientHandlers.RootsHandler` ਅਤੇ `McpServer.RequestRootsAsync`.
- Sampling: `McpClientHandlers.SamplingHandler`, ਦੋਵੇਂ `McpServer.SampleAsync`
  overloads, `McpServer.AsSamplingChatClient`, ਅਤੇ
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging: `McpServer.AsClientLoggerProvider`.

ਹਰ ਚੇਤਾਵਨੀ ਨੂੰ ਮਾਈਗ੍ਰੇਸ਼ਨ ਦਾ ਕੰਮ ਸਮਝੋ। ਚੇਤਾਵਨੀ ਨੂੰ ਦਬਾਉਣ ਦੀ ਬਜਾਏ ਸਰਵਰ ਤੋਂ ਕਲਾਇੰਟ ਵੱਲ ਬੇਨਤੀਆਂ ਨੂੰ
ਕਈ ਰਾਊਂਡ-ਟ੍ਰਿਪ ਵਾਲੀਆਂ ਬੇਨਤੀਆਂ ਵਿੱਚ ਬਦਲੋ। ਜੇ ਤੁਹਾਨੂੰ
ਪੁਰਾਣੇ ਪੀਅਰਾਂ ਲਈ ਕਾਲ ਰੱਖਣੀ ਲਾਜ਼ਮੀ ਹੋਵੇ, ਤਾਂ ਸਿਰਫ਼ ਉਸ ਕਾਲ ਦੇ ਆਲੇ-ਦੁਆਲੇ `MCP9005` ਨੂੰ ਦਬਾਓ। ਹੋਰ
deprecated APIs ਜਿਨ੍ਹਾਂ ਦੀ ਭਾਲ ਕਰਨੀ ਹੈ: `MCP9004` (legacy SSE), `MCP9006` (ਸਿਰਫ਼-ਸੈਸ਼ਨ ਵਾਲੇ
HTTP ਵਿਕਲਪ), ਅਤੇ `MCP9007` (`AuthorizationRedirectDelegate`; ਇਸ ਦੀ ਥਾਂ ਵਰਤੋ
`AuthorizationCallbackHandler`)। ਵੇਖੋ
[diagnostics ਦੀ ਸੂਚੀ](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
ਇਸ ਰਿਪੋਜ਼ਟਰੀ ਦੇ C# ਨਮੂਨੇ ਬਿਨਾਂ ਚੇਤਾਵਨੀਆਂ ਦੇ ਬਣਦੇ ਹਨ, ਇਸ ਲਈ ਇਨ੍ਹਾਂ ਵਿੱਚੋਂ ਕੋਈ ਵੀ
ਇਹ APIs ਨਹੀਂ ਵਰਤਦਾ।

## Tasks ਇੱਕ ਵੱਖਰਾ ਪੈਕੇਜ ਹੈ

Tasks ਐਕਸਟੈਂਸ਼ਨ ਇਸ ਰੂਪ ਵਿੱਚ ਜਾਰੀ ਹੁੰਦੀ ਹੈ
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
ਇਸਦਾ ਪੈਕੇਜ ਬਿਲਕੁਲ `ModelContextProtocol [2.4.1]`ਉੱਤੇ ਨਿਰਭਰ ਕਰਦਾ ਹੈ, ਇਸ ਲਈ ਦੋਹਾਂ ਨੂੰ
ਇਕੱਠੇ ਅੱਪਗ੍ਰੇਡ ਕਰੋ। ਇਸਨੂੰ experimental ਵਜੋਂ ਚਿੰਨ੍ਹਿਤ ਨਹੀਂ ਕੀਤਾ ਗਿਆ।

- ਸਰਵਰ: `WithTasks(store)` ਦਾ ਐਲਾਨ ਕਰਦਾ ਹੈ `io.modelcontextprotocol/tasks` ਅਤੇ
  ਸੇਵਾ ਦਿੰਦਾ ਹੈ `tasks/get`, `tasks/update`, ਅਤੇ `tasks/cancel`.
- ਕਲਾਇੰਟ: `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`, ਅਤੇ
  `CallToolWithPollingAsync`.

ਦੋ ਕਮੀਆਂ ਤੁਹਾਨੂੰ ਖੁਦ ਦੂਰ ਕਰਨੀਆਂ ਹਨ:

- `InMemoryMcpTaskStore` ਕਿਸੇ task ਨੂੰ ਉਸਦੇ ਕਾਲਰ ਨਾਲ ਨਹੀਂ ਜੋੜਦਾ।
- ਹੈਂਡਲਰ `tasks/cancel` ਬੇਨਤੀ ਨੂੰ ਸਵੀਕਾਰ ਕਰ ਲੈਂਦਾ ਹੈ, ਭਾਵੇਂ ਸਟੋਰ
  ਇਸਨੂੰ ਰੱਦ ਕਰੇ। ਰੱਦ ਕਰਨ ਦੀ ਬੇਨਤੀ ਨੂੰ ਅਸਵੀਕਾਰ ਕਰਨ ਲਈ, ਸਟੋਰ ਨੂੰ ਗਲਤੀ ਸੁੱਟਣੀ ਪਵੇਗੀ।

ਇਹ [C# Tasks ਨਮੂਨਾ](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
ਵਿੱਚ ਚੋਣਵੇਂ ਤੌਰ ’ਤੇ ਵਰਤਣਾ, polling, cancel ਅਤੇ ਹਰ task ਨੂੰ ਉਸਦੇ ਕਾਲਰ ਨਾਲ ਜੋੜਨ ਵਾਲਾ ਸਟੋਰ ਦਿਖਾਇਆ ਗਿਆ ਹੈ।

## ਇਸਨੂੰ ਚਲਾਓ

.NET SDK 10.0.404 ਅਤੇ Python 3.13.17 ਵਰਤੋ। Python ਟੈਸਟ ਸਿਰਫ਼
ਸਟੈਂਡਰਡ ਲਾਇਬ੍ਰੇਰੀ ਵਰਤਦੇ ਹਨ। ਹਰ ਬਲਾਕ ਰਿਪੋਜ਼ਟਰੀ ਦੇ ਰੂਟ ਤੋਂ ਸ਼ੁਰੂ ਹੁੰਦਾ ਹੈ।

Stateless core
([ਪਾਠ 17](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

ਕਈ ਰਾਊਂਡ-ਟ੍ਰਿਪ
([ਪਾਠ 18](../../18-multi-round-trip/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\18-multi-round-trip\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Module 03 ਦੇ smoke tests ਅਤੇ SDK contract checks: ਸੂਚੀਬੱਧ ਸੱਤ ਪ੍ਰੋਜੈਕਟ ਬਣਾਓ
ਵਿੱਚ ਦਿੱਤੇ [.NET ਟੈਸਟ ਗਾਈਡ](../../tests/dotnet/README.md)ਅਨੁਸਾਰ, ਫਿਰ ਚਲਾਓ:

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks:

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

2.4.1 ਉੱਤੇ ਇਹ ਨਤੀਜੇ ਆਉਣੇ ਚਾਹੀਦੇ ਹਨ:

- **ਬਣਦਾ ਹੈ:** `0 Warning(s)` ਅਤੇ `0 Error(s)` ਹਰ ਪ੍ਰੋਜੈਕਟ ਲਈ।
- **ਪਾਠ 17 ਪ੍ਰੋਟੋਕੋਲ ਟੈਸਟ:** `Ran 5 tests` ਅਤੇ `OK`.
- **ਪਾਠ 17 transcript ਟੈਸਟ:** `Ran 1 test` ਅਤੇ `OK`। ਇਹ ਟੈਸਟ ਸਾਂਝੇ wire transcript ਦੇ ਸਾਰੇ
  ਨੌਂ ਕਦਮਾਂ ਨੂੰ ਮੁੜ ਚਲਾਉਂਦਾ ਹੈ,
  `first-request-without-discovery` ਤੋਂ `missing-envelope`.
- **ਪਾਠ 18 ਪ੍ਰੋਟੋਕੋਲ ਟੈਸਟ:** `Ran 5 tests` ਅਤੇ `OK`.
- **Smoke tests:** ਤਿੰਨ `PASS contract` ਲਾਈਨਾਂ (ਪ੍ਰੋਟੋਕੋਲ pin, nullable
  structured output ਅਤੇ ਐਨੋਟੇਟ ਕੀਤੀ ਸਮੱਗਰੀ), ਫਿਰ
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** ਪੰਜ `PASS` ਜਾਂਚਾਂ, ਫਿਰ
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

ਇਹ ਜਾਂਚਾਂ discovery, ਹਰ ਬੇਨਤੀ ਦੇ envelope ਅਤੇ ਵਰਜ਼ਨ ਗਲਤੀਆਂ,
cache hints, ਕਾਲਰ ਨਾਲ ਜੁੜੇ handles, ਕਈ ਰਾਊਂਡ-ਟ੍ਰਿਪ ਬੇਨਤੀਆਂ ਅਤੇ Tasks
ਐਕਸਟੈਂਸ਼ਨ ਨੂੰ ਕਵਰ ਕਰਦੀਆਂ ਹਨ। ਇਹ ਕਵਰ ਨਹੀਂ ਕਰਦੀਆਂ `subscriptions/listen` ਜਾਂ authorization ਨੂੰ।

## ਪੁਰਾਣੇ ਪੀਅਰ ਵਾਲੀ ਕਸਰਤ ਚਲਾਓ

ਇਹ [C# ਮਾਈਗ੍ਰੇਸ਼ਨ ਸਵੈ-ਟੈਸਟ](../solution/csharp/README.md) ਜਮ੍ਹੇ ਹੋਏ
Python ਪੀਅਰਾਂ ਨੂੰ [`solution/python`](../solution/python/README.md) ਵਿੱਚ SDK
2.4.1 ਨਾਲ ਚਲਾਉਂਦਾ ਹੈ। ਇਹ wire ਨੂੰ ਰਿਕਾਰਡ ਕਰਦਾ ਹੈ ਅਤੇ ਸਾਬਤ ਕਰਦਾ ਹੈ ਕਿ ਕਿਹੜਾ ਰੀਵਿਜ਼ਨ ਚੱਲਿਆ। ਤੁਹਾਡੇ ਕੋਲ ਆਪਣੇ
ਵਰਜਨ ਉੱਤੇ Python 3.10 ਜਾਂ ਇਸ ਤੋਂ ਨਵਾਂ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

ਸੱਤ `PASS` ਜਾਂਚਾਂ ਦੀ ਉਮੀਦ ਕਰੋ, ਫਿਰ
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

ਇਹ ਨਤੀਜਾ ਉੱਪਰ ਦੱਸੇ ਕਲਾਇੰਟ ਵਿਹਾਰ ਦੀ ਪੁਸ਼ਟੀ ਕਰਦਾ ਹੈ ਅਤੇ ਉਹ ਵੇਰਵੇ ਵੀ ਦਿਖਾਉਂਦਾ ਹੈ ਜਿਨ੍ਹਾਂ ਨੂੰ ਇਹ
ਕਾਰਡ ਹੋਰ ਕਿਤੇ ਕਵਰ ਨਹੀਂ ਕਰਦਾ:

- **ਜਾਂਚ ਦੌਰਾਨ ਹਰ JSON-RPC ਗਲਤੀ ’ਤੇ fallback ਹੁੰਦਾ ਹੈ,** ਇਸ ਵਿੱਚ ਸ਼ਾਮਲ ਹੈ `-32601`,
  `-32602`, `-32000`, ਅਤੇ permission ਗਲਤੀ `-32010`। stdio ਉੱਤੇ,
  unpinned ਕਲਾਇੰਟ ਭੇਜਦਾ ਹੈ `initialize` ਇੱਕ `-32010`ਤੋਂ ਬਾਅਦ। ਲੈਬ ਦਾ
  `ConnectAsync` wrapper ਇਸਨੂੰ ਰੋਕ ਲੈਂਦਾ ਹੈ `initialize` wire ਤੱਕ ਪਹੁੰਚਣ ਤੋਂ ਪਹਿਲਾਂ।
- **HTTP 401 ਅਤੇ 403 ’ਤੇ fallback ਨਹੀਂ ਹੁੰਦਾ.** ਇਹ ਗਲਤੀਆਂ ਵਜੋਂ ਸਾਹਮਣੇ ਆਉਂਦੇ ਹਨ
  `HttpRequestException`, ਅਤੇ ਸਿਰਫ਼ `server/discover` ਭੇਜਿਆ ਜਾਂਦਾ ਹੈ। ਖਾਲੀ
  HTTP 400 ’ਤੇ fallback ਹੁੰਦਾ ਹੈ।
- **ਜਾਂਚ ਦਾ ਸਮਾਂ ਮੁੱਕਣ ’ਤੇ ਭੇਜਦਾ ਹੈ `notifications/cancelled`,** ਫਿਰ `initialize`.
- **Pinned ਕਲਾਇੰਟ ਫਿਰ ਵੀ ਜਾਂਚ ਕਰਦਾ ਹੈ,** ਫਿਰ ਗਲਤੀ ਸੁੱਟਦਾ ਹੈ `McpException` ਤੋਂ ਪਹਿਲਾਂ
  `initialize`। ਇੱਕ `-32010`ਤੋਂ ਬਾਅਦ, ਸੁਨੇਹਾ ਹਾਲੇ ਵੀ ਕਹਿੰਦਾ ਹੈ ਕਿ ਸਰਵਰ “ਲੱਗਦਾ ਹੈ
  initialize handshake ਦੀ ਲੋੜ ਰੱਖਦਾ ਹੈ”, ਇਸ ਲਈ ਅਸਲ ਕਾਰਨ ਜਾਣਨ ਲਈ trace ਪੜ੍ਹੋ।
- **ਖਾਲੀ `{}` discover ਨਤੀਜਾ ਗਲਤੀ ਸੁੱਟਦਾ ਹੈ `JsonException`** ਵਾਪਸ ਜਾਣ ਦੀ ਬਜਾਏ
  ।
- **ਕਲਾਇੰਟ ਜਾਂਚ ਨਹੀਂ ਕਰਦਾ `structuredContent` ਦੇ ਮੁਕਾਬਲੇ `outputSchema`.**
  ਇਸਦੀ ਜਾਂਚ ਖੁਦ ਕਰੋ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->