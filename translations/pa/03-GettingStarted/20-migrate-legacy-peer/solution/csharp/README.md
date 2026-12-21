# C ਨਾਲ ਨਵੰਬਰ ਦੇ ਪੀਅਰ ਨੂੰ ਮਾਈਗ੍ਰੇਟ ਕਰੋ# SDK

> ਇਹ ਪਾਠ ਇਸ ਨੂੰ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ [MCP ਨਿਰਧਾਰਨ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ਉਹੀ ਜਮਾਏ ਹੋਏ ਪੁਰਾਣੇ ਅਤੇ ਨਵੇਂ MCP ਪੀਅਰ ਚਲਾਓ ਜਿਵੇਂ
[Python ਹੱਲ](../python/README.md) ਅਧਿਕਾਰਤ C# SDK ਨਾਲ,
`ModelContextProtocol` 2.4.1, ਅਤੇ ਵਾਇਰ ਤੋਂ ਸਾਬਤ ਕਰੋ ਕਿ ਕਿਹੜਾ ਰਿਵਿਜ਼ਨ ਚੱਲਿਆ। ਪੜ੍ਹੋ
ਪਾਠ ਦੀ [ਝਲਕ](../../README.md) ਅਤੇ [C# ਕਾਰਡ](../../cards/csharp.md)
ਪਹਿਲਾਂ।

ਸਵੈ-ਜਾਂਚ C ਲਈ ਉਹੀ ਸਵਾਲਾਂ ਦੇ ਜਵਾਬ ਦਿੰਦੀ ਹੈ# ਜਿਨ੍ਹਾਂ ਦੇ ਜਵਾਬ Python ਟੈਸਟ ਦਿੰਦੇ ਹਨ
Python ਲਈ:

- ਕੀ ਕਲਾਇੰਟ ਬਿਨਾਂ `initialize` ਹੈਂਡਸ਼ੇਕ ਦੇ 2026-07-28 ਤੱਕ ਪਹੁੰਚਦਾ ਹੈ?
- ਕੀ ਇਹ 2025-11-25 'ਤੇ ਸਿਰਫ਼ ਉਦੋਂ ਵਾਪਸ ਜਾਂਦਾ ਹੈ ਜਦੋਂ ਤੁਸੀਂ ਇਸ ਦੀ ਇਜਾਜ਼ਤ ਦਿੰਦੇ ਹੋ?
- ਕੀ ਬਿਨਾਂ ਸੁਨੇਹੇ ਵਾਲਾ ਡਾਊਨਗ੍ਰੇਡ ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ ਅਸਫਲ ਹੁੰਦਾ ਹੈ?
- ਕੀ “ਅਸਮਰਥਿਤ” ਅਤੇ “ਅਸਫਲ” ਨੂੰ ਵੱਖਰਾ ਰੱਖਿਆ ਜਾਂਦਾ ਹੈ?

## ਪੂਰਵ-ਲੋੜਾਂ

- **.NET SDK 10.0.404.** ਪ੍ਰੋਜੈਕਟ ਦਾ ਟੀਚਾ ਹੈ `net10.0`.
- **Python 3.10 ਜਾਂ ਇਸ ਤੋਂ ਬਾਅਦ ਦਾ ਸੰਸਕਰਣ** ਤੁਹਾਡੇ `PATH` ਵਜੋਂ `python`. CI ਵਿੱਚ 3.13.17 ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ।
  ਪੀਅਰ ਸਿਰਫ਼ Python ਦੀ ਮਿਆਰੀ ਲਾਇਬ੍ਰੇਰੀ ਵਰਤਦੇ ਹਨ, ਇਸ ਲਈ ਕੁਝ ਵੀ ਇੰਸਟਾਲ ਕਰਨ ਦੀ ਲੋੜ ਨਹੀਂ
  pip ਨਾਲ। ਕੋਈ ਹੋਰ ਇੰਟਰਪ੍ਰੀਟਰ ਵਰਤਣ ਲਈ, ਇਹ ਸੈੱਟ ਕਰੋ `PYTHON` ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ,
  ਉਦਾਹਰਨ ਵਜੋਂ `$env:PYTHON = "py"`.

ਇਕੱਲਾ NuGet ਪੈਕੇਜ ਹੈ `ModelContextProtocol` 2.4.1। ਇਸ ਤੋਂ ਬਾਅਦ `dotnet restore`,
ਸਵੈ-ਜਾਂਚ ਲਈ ਨੈੱਟਵਰਕ ਦੀ ਲੋੜ ਨਹੀਂ: ਹਰ ਪੀਅਰ ਤੁਹਾਡੀ ਮਸ਼ੀਨ 'ਤੇ ਚੱਲਦਾ ਹੈ, ਅਤੇ HTTP
ਪੀਅਰ ਇੱਥੇ ਸੁਣਦਾ ਹੈ `127.0.0.1`.

## ਇਸ ਫੋਲਡਰ ਵਿੱਚ ਕੀ ਹੈ

| ਫ਼ਾਈਲ | ਭੂਮਿਕਾ |
| --- | --- |
| `MigrationLab.csproj` | ਕਨਸੋਲ ਐਪ। ਚੇਤਾਵਨੀਆਂ ਨੂੰ ਗਲਤੀਆਂ ਵਜੋਂ ਮੰਨਦਾ ਹੈ। |
| `Program.cs` | ਐਂਟਰੀ ਪੁਆਇੰਟ। ਸਵੈ-ਜਾਂਚ ਚਲਾਉਂਦਾ ਹੈ। `--trace-dir <folder>` ਹਰ ਦ੍ਰਿਸ਼ ਲਈ ਇੱਕ JSON Lines ਟਰੇਸ ਵੀ ਲਿਖਦਾ ਹੈ। |
| `SelfTest.cs` | ਸੱਤ ਜਾਂਚਾਂ। ਇਹ ਪ੍ਰਿੰਟ ਕਰਦਾ ਹੈ `PASS` ਜਾਂ `FAIL` ਹਰ ਇੱਕ ਲਈ ਅਤੇ ਜੇ ਕੋਈ ਵੀ ਜਾਂਚ ਅਸਫਲ ਹੋਵੇ ਤਾਂ ਕੋਡ 1 ਨਾਲ ਬਾਹਰ ਨਿਕਲਦਾ ਹੈ। |
| `LabPolicy.cs` | SDK ਉੱਤੇ ਲੈਬ ਦੇ ਨਿਯਮ: `ProveRevision`, ਟਰੇਸ ਗਾਰਡ, `RequireModern` ਅਤੇ ਇੱਕ ਛੋਟਾ `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`ਜਾਂਚਕਰਤਾ, `outputSchema` ਅਤੇ ਰਿਕਾਰਡਰ ਤੇ ਪੀਅਰ ਲਾਂਚਰ। |
| `Wire.cs` | ਰਿਕਾਰਡਰ ਅਤੇ ਪੀਅਰ ਲਾਂਚਰ। |

ਪੀਅਰਾਂ ਦੀਆਂ ਨਕਲਾਂ ਨਹੀਂ ਬਣਾਈਆਂ ਜਾਂਦੀਆਂ। ਸਵੈ-ਜਾਂਚ ਜਮਾਏ ਹੋਏ ਪੀਅਰਾਂ ਨੂੰ ਇੱਥੇ ਸ਼ੁਰੂ ਕਰਦੀ ਹੈ
[`../python`](../python/README.md) ਵਿੱਚ `python`ਦੇ ਨਾਲ, ਤਾਂ ਜੋ ਹਰ ਭਾਸ਼ਾ
ਉਹੀ ਬਾਈਟਾਂ ਨਾਲ ਗੱਲ ਕਰੇ:

| ਪੀਅਰ | ਇਸ ਤਰ੍ਹਾਂ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ |
| --- | --- |
| `auth_error_peer.py` | ਆਧੁਨਿਕ ਪੀਅਰ: ਇੱਕ ਸਖ਼ਤ 2026-07-28 ਸਰਵਰ। ਇਸ ਨਾਲ `WEATHER_TOKEN=let-me-in`, `get_forecast` ਕੰਮ ਕਰਦਾ ਹੈ। ਇਸ ਤੋਂ ਬਿਨਾਂ, ਕਾਲ ਅਸਫਲ ਹੁੰਦੀ ਹੈ `-32010`. `--guard-discover` ਜਾਂਚ ਨੂੰ ਵੀ ਰੱਦ ਕਰਦਾ ਹੈ। |
| `legacy_peer.py` | ਜਮਾਇਆ ਹੋਇਆ 2025-11-25 ਸਰਵਰ। `--discover-error` ਚੁਣਦਾ ਹੈ ਕਿ ਇਹ ਕਿਵੇਂ ਜਵਾਬ ਦੇਵੇ `server/discover`. |
| `broken_peer.py` | ਇੱਕ ਬੰਦ ਪੀਅਰ ਜੋ ਕਦੇ ਜਵਾਬ ਨਹੀਂ ਦਿੰਦਾ (`--mode silent`) ਜਾਂ ਗੈਰ-JSON ਲਿਖਦਾ ਹੈ (`--mode garbage`). |
| `http_peer.py` | ਇੱਕ ਜਮਾਇਆ ਹੋਇਆ 2025-11-25 Streamable HTTP ਸਰਵਰ ਜੋ ਜਵਾਬ ਦਿੰਦਾ ਹੈ `server/discover` 400, 401, ਜਾਂ 403 ਨਾਲ। |

## ਚਲਾਓ

ਰਿਪੋਜ਼ਟਰੀ ਦੇ ਰੂਟ ਤੋਂ:

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

ਉਮੀਦ ਕੀਤਾ ਨਤੀਜਾ। ਪਹਿਲੀ ਲਾਈਨ ਤੁਹਾਡੀ ਮਸ਼ੀਨ 'ਤੇ ਪੂਰਾ ਪਾਥ ਦਿਖਾਉਂਦੀ ਹੈ, ਅਤੇ
ਸਮਾਂ ਵੱਖ-ਵੱਖ ਹੋ ਸਕਦਾ ਹੈ:

```text
Peers: ...\03-GettingStarted\20-migrate-legacy-peer\solution\python (Python: python)
PASS 1 modern peer, no initialize: modern 2026-07-28; sent server/discover, tools/list, tools/call; structuredContent matches outputSchema
PASS 2 old peer falls back: method-not-found (-32601), invalid-params (-32602), implementation-defined (-32000) -> 2025-11-25, call works, trace guard flags it; empty-result fails loudly (JsonException, no initialize)
PASS 3 pinned client refuses downgrade: McpException before initialize; sent server/discover; proof unproven
PASS 4 silent and dead peers are bounded: silent discover -> cancelled, 2025-11-25 in 0.5s; pinned refuses in 0.5s (McpException); dead silent fails in 1.5s (TimeoutException, unproven); dead garbage fails in 1.5s (TimeoutException, unproven)
PASS 5 auth never selects an era: HTTP 401 -> HttpRequestException, no initialize; HTTP 403 -> HttpRequestException, no initialize; HTTP 400 -> 2025-11-25 (pinned refuses); stdio -32010 -> SDK sends initialize, peer answers -32022 (UnsupportedProtocolVersionException); lab wrapper stops it before initialize (PermissionDeniedException) but lets -32601 fall back; pinned SDK sends no initialize but reports a version mismatch, so the trace classifies -32010
PASS 6 unsupported is not failed: resources unsupported, get_alerts unsupported (no request sent); get_forecast without token failed (-32010), still 2026-07-28
PASS 7 output schema negative case: legacy_peer.py (2025-11-25): SDK accepted it, helper failed it; auth_error_peer.py (2026-07-28): SDK accepted it, helper failed it -> $.temperature_c: expected number; 'conditions' is missing
PASS Migration lab self-test: 7 checks in 9.6s, protocol 2026-07-28, ModelContextProtocol 2.4.1.
```

ਚੱਲਣ ਵਿੱਚ ਲਗਭਗ 10 ਸਕਿੰਟ ਲੱਗਦੇ ਹਨ, ਜ਼ਿਆਦਾਤਰ Python ਪ੍ਰਕਿਰਿਆਵਾਂ ਸ਼ੁਰੂ ਕਰਨ ਲਈ। ਹਰ ਉਡੀਕ
ਦੀ ਸਮਾਂ-ਸੀਮਾ ਨਿਰਧਾਰਤ ਹੈ: ਚੁੱਪ ਪੀਅਰਾਂ ਲਈ ਜਾਂਚ ਦਾ ਸਮਾਂ 0.5 ਸਕਿੰਟ ਹੈ, ਬੰਦ ਪੀਅਰ
6 ਸਕਿੰਟਾਂ ਵਿੱਚ ਫੇਲ੍ਹ ਹੋ ਜਾਂਦੇ ਹਨ, ਅਤੇ ਹਰ ਦ੍ਰਿਸ਼ ਦੀ ਸਮਾਂ-ਸੀਮਾ 30 ਸਕਿੰਟ ਹੈ।

ਵਾਇਰ ਟਰੇਸ ਸੰਭਾਲਣ ਲਈ, ਇੱਕ ਫੋਲਡਰ ਦਿਓ:

```powershell
dotnet run --no-build -- --trace-dir traces
```

ਹਰ ਫ਼ਾਈਲ ਵਿੱਚ ਹਰ ਸੁਨੇਹੇ ਲਈ ਇੱਕ JSON ਆਬਜੈਕਟ ਹੁੰਦਾ ਹੈ, ਜਿਸ ਵਿੱਚ `seq`, `dir`
(`client->server` ਜਾਂ `server->client`), HTTP ਦ੍ਰਿਸ਼ਾਂ ਲਈ HTTP ਸਥਿਤੀ ਕੋਡ,
ਅਤੇ JSON-RPC `message`ਹੁੰਦਾ ਹੈ। C# ਟਰੇਸ ਕਮਿਟ ਨਹੀਂ ਕੀਤੇ ਜਾਂਦੇ, ਕਿਉਂਕਿ ਹਰ ਵਾਰ ਚਲਾਉਣ 'ਤੇ
ਉਹੀ ਤੱਥ ਜਾਂਚੇ ਜਾਂਦੇ ਹਨ। ਕੰਮ ਪੂਰਾ ਹੋਣ 'ਤੇ ਫੋਲਡਰ ਮਿਟਾ ਦਿਓ।

## ਵਾਇਰ ਕਿਵੇਂ ਰਿਕਾਰਡ ਹੁੰਦਾ ਹੈ

SDK ਤੁਹਾਡੇ ਲਈ ਵਾਇਰ ਲੌਗ ਨਹੀਂ ਕਰਦਾ, ਇਸ ਲਈ ਲੈਬ ਇਸ ਨੂੰ ਕਲਾਇੰਟ ਦੇ ਹੇਠਾਂ ਰਿਕਾਰਡ ਕਰਦੀ ਹੈ:

- **stdio.** `RecordingClientTransport` ਨੂੰ ਰੈਪ ਕਰਦਾ ਹੈ `StdioClientTransport`. ਇਹ
  ਹਰ `JsonRpcMessage` ਸੁਨੇਹੇ ਨੂੰ ਰਿਕਾਰਡ ਕਰਦਾ ਹੈ ਜੋ ਕਲਾਇੰਟ ਭੇਜਦਾ ਹੈ ਅਤੇ ਹਰ ਸੁਨੇਹੇ ਨੂੰ ਜੋ SDK
  ਵਾਪਸ ਪੜ੍ਹਦਾ ਹੈ।
- **HTTP.** `RecordingHandler`, ਇੱਕ `DelegatingHandler` ਨੂੰ `HttpClient` ਵਰਤਦਾ ਹੈ, ਹਰ ਬੇਨਤੀ ਦਾ ਬਾਡੀ ਅਤੇ ਜਵਾਬ ਦਾ
  `HttpClientTransport` ਸਟੇਟਸ ਤੇ ਬਾਡੀ ਰਿਕਾਰਡ ਕਰਦਾ ਹੈ।
  ਫਿਰ ਸਿਰਫ਼ ਉਨ੍ਹਾਂ ਸੁਨੇਹਿਆਂ ਤੋਂ ਯੁੱਗ ਦਾ ਫ਼ੈਸਲਾ ਕਰਦਾ ਹੈ। ਇੱਕ ਸਫਲ

`ProveRevision` ਪੁਰਾਣੇ ਪ੍ਰੋਟੋਕੋਲ ਨੂੰ ਸਾਬਤ ਕਰਦਾ ਹੈ। ਇੱਕ ਸਫਲ
`initialize` , ਜਿਸ ਤੋਂ ਬਾਅਦ ਸਿਰਫ਼ `server/discover`ਬੇਨਤੀਆਂ ਆਉਂਦੀਆਂ ਹਨ ਜਿਨ੍ਹਾਂ ਵਿੱਚ
ਮੌਜੂਦ ਹੁੰਦਾ ਹੈ `io.modelcontextprotocol/protocolVersion` ਵਿੱਚ `_meta`,
ਆਧੁਨਿਕ ਪ੍ਰੋਟੋਕੋਲ ਨੂੰ ਸਾਬਤ ਕਰਦਾ ਹੈ। ਬਾਕੀ ਸਭ ਕੁਝ ਅਪ੍ਰਮਾਣਿਤ ਹੈ।

ਆਧੁਨਿਕ ਟਰੇਸ ਦਾ ਸੰਖੇਪ। ਕੋਈ `initialize` ਬਾਹਰ ਨਹੀਂ ਜਾਂਦਾ, ਅਤੇ ਹਰ ਬੇਨਤੀ
ਵਰਜ਼ਨ ਨਾਲ ਹੁੰਦੀ ਹੈ:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

ਇਸ ਦੇ ਵਿਰੁੱਧ ਫਾਲਬੈਕ ਟਰੇਸ `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## ਹਰ ਜਾਂਚ ਕੀ ਸਾਬਤ ਕਰਦੀ ਹੈ

ਵਿੱਚ ਦਿੱਤੇ ਨਿਯਮ **ਗੂੜ੍ਹੇ ਅੱਖਰਾਂ ਵਿੱਚ** ਨਿਰਧਾਰਨ ਦੇ ਹਵਾਲੇ ਹਨ। *ਅਮਲ* ਵਜੋਂ ਨਿਸ਼ਾਨਬੱਧ ਕਤਾਰਾਂ ਇਸ
ਲੈਬ ਦੇ ਇੰਜੀਨੀਅਰਿੰਗ ਫ਼ੈਸਲੇ ਹਨ, ਨਿਰਧਾਰਨ ਦੀਆਂ ਲੋੜਾਂ ਨਹੀਂ।

| ਜਾਂਚ | ਇਹ ਕੀ ਸਾਬਤ ਕਰਦੀ ਹੈ | ਨਿਯਮ |
| --- | --- | --- |
| 1. ਆਧੁਨਿਕ ਪੀਅਰ, ਬਿਨਾਂ `initialize` | ਦੇ ਨਾਲ `ProtocolVersion` ਹਟਾਇਆ ਹੋਇਆ `null`, ਕਲਾਇੰਟ 2026-07-28 ਨਾਲ ਗੱਲਬਾਤ ਕਰਦਾ ਹੈ `auth_error_peer.py`। ਵਾਇਰ ਬਿਲਕੁਲ `server/discover`, `tools/list`, `tools/call`ਹੈ। ਹਰ ਬੇਨਤੀ ਵਿੱਚ ਵਰਜ਼ਨ ਇਹਨਾਂ ਵਿੱਚ ਹੁੰਦਾ ਹੈ `_meta`. `structuredContent` ਨਾਲ ਮੇਲ ਖਾਂਦਾ ਹੈ `outputSchema`, ਅਤੇ `RequireModern` ਸਫਲ ਹੁੰਦਾ ਹੈ। | ਇੱਕ ਕਲਾਇੰਟ ਜੋ ਦੋਵੇਂ ਯੁੱਗਾਂ ਦਾ ਸਮਰਥਨ ਕਰਦਾ ਹੈ **ਚਾਹੀਦਾ ਹੈ ਕਿ** ਨਾਲ ਜਾਂਚ ਕਰੇ `server/discover` ਕਿਸੇ ਵੀ ਹੋਰ ਬੇਨਤੀ ਤੋਂ ਪਹਿਲਾਂ ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 2. ਪੁਰਾਣਾ ਪੀਅਰ ਫਾਲਬੈਕ ਕਰਦਾ ਹੈ | `-32601`, `-32602`, ਅਤੇ `-32000` ਜਾਂਚ 'ਤੇ ਇਹ ਦੋਵੇਂ ਅੱਗੇ ਲੈ ਜਾਂਦੇ ਹਨ `initialize`. `NegotiatedProtocolVersion` ਹਾਲੇ ਵੀ ਕੰਮ ਕਰਦਾ ਹੈ, `2025-11-25`, `get_forecast` ਪੁਰਾਣਾ ਪ੍ਰੋਟੋਕੋਲ ਦੱਸਦਾ ਹੈ, ਅਤੇ `ProveRevision` ਸੁੱਟਦਾ ਹੈ `RequireModern` । ਖਾਲੀ `SilentDowngradeException`ਖੋਜ ਨਤੀਜਾ `{}` ਸੁੱਟਦਾ ਹੈ `JsonException` ਅਤੇ ਕੋਈ `initialize`. | ਨਹੀਂ ਭੇਜਦਾ। ਫਾਲਬੈਕ **ਨਹੀਂ** ਕਿਸੇ ਇੱਕ ਖ਼ਾਸ ਗਲਤੀ ਕੋਡ 'ਤੇ ਨਿਰਭਰ ਹੋਣਾ ਚਾਹੀਦਾ ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 3. ਪਿੰਨ ਕੀਤਾ ਕਲਾਇੰਟ ਡਾਊਨਗ੍ਰੇਡ ਨੂੰ ਰੱਦ ਕਰਦਾ ਹੈ | ਦੇ ਨਾਲ `ProtocolVersion = "2026-07-28"`, ਕਲਾਇੰਟ ਸੁੱਟਦਾ ਹੈ `McpException` ("requested protocol version '2026-07-28' ਸਮਰਥਿਤ ਨਹੀਂ ਹੈ") ਜਾਂਚ ਤੋਂ ਬਾਅਦ ਅਤੇ `initialize`ਤੋਂ ਪਹਿਲਾਂ। ਵਾਇਰ ਵਿੱਚ ਸਿਰਫ਼ `server/discover`ਹੈ, ਅਤੇ ਸਬੂਤ ਅਪ੍ਰਮਾਣਿਤ ਹੈ। | ਸਿਰਫ਼ ਆਧੁਨਿਕ ਕਲਾਇੰਟ **ਨੂੰ** ਪਹਿਲਾਂ ਜਾਂਚ ਕਰਨੀ ਚਾਹੀਦੀ ਹੈ ਤਾਂ ਜੋ ਇਹ ਨਿਰਧਾਰਤ ਢੰਗ ਨਾਲ ਅਸਫਲ ਹੋਵੇ ਅਤੇ "ਉਪਭੋਗਤਾ ਨੂੰ ਕਾਰਵਾਈਯੋਗ ਗਲਤੀ ਦਿਖਾਏ" ([ਵਰਜ਼ਨਿੰਗ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| 4. ਚੁੱਪ ਅਤੇ ਬੰਦ ਪੀਅਰਾਂ ਲਈ ਸਮਾਂ-ਸੀਮਾ ਹੈ | ਜੋ ਪੀਅਰ ਜਾਂਚ ਨੂੰ ਅਣਡਿੱਠਾ ਕਰਦਾ ਹੈ, ਉਸ ਨੂੰ `notifications/cancelled` 0.5 ਸਕਿੰਟ ਦੀ `DiscoverProbeTimeout`ਤੋਂ ਬਾਅਦ `initialize`ਮਿਲਦਾ ਹੈ, ਫਿਰ ਇਹ 2025-11-25 'ਤੇ ਖਤਮ ਹੁੰਦਾ ਹੈ। ਪਿੰਨ ਕਰਨ 'ਤੇ, ਉਹੀ ਪੀਅਰ ਅਸਫਲ ਹੁੰਦਾ ਹੈ `McpException`ਨਾਲ। ਬੰਦ ਪੀਅਰ, ਚੁੱਪ ਹੋਵੇ ਜਾਂ ਕੂੜਾ ਲਿਖਦਾ ਹੋਵੇ, ਅਸਫਲ ਹੁੰਦਾ ਹੈ `TimeoutException` 6 ਸਕਿੰਟਾਂ ਦੇ ਅੰਦਰ, ਅਤੇ ਇਸ ਦਾ ਟਰੇਸ ਅਪ੍ਰਮਾਣਿਤ ਰਹਿੰਦਾ ਹੈ। | ਪੁਰਾਣੇ ਸਰਵਰਾਂ ਵੱਲੋਂ ਜਵਾਬਾਂ ਵਿੱਚ "ਲਾਗੂਕਰਨ-ਨਿਰਧਾਰਤ ਗਲਤੀਆਂ ਹੁੰਦੀਆਂ ਹਨ (ਆਮ ਤੌਰ 'ਤੇ `-32601` ਜਾਂ `-32602`) ਬਿਲਕੁਲ ਜਵਾਬ ਨਾ ਦੇਣਾ" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). 6 ਸਕਿੰਟ ਦੀ ਸੀਮਾ *ਅਮਲ*. |
| 5. ਪ੍ਰਮਾਣੀਕਰਨ ਯੁੱਗ ਨਹੀਂ ਚੁਣਦਾ | HTTP ਉੱਤੇ, ਜਾਂਚ ਲਈ 401 ਅਤੇ 403 ਸੁੱਟਦੇ ਹਨ `HttpRequestException`, ਅਤੇ ਸਿਰਫ਼ `server/discover` ਬਾਹਰ ਜਾਂਦਾ ਹੈ। ਖਾਲੀ 400 ਨਾਲ 2025-11-25 'ਤੇ ਫਾਲਬੈਕ ਹੁੰਦਾ ਹੈ, ਅਤੇ ਪਿੰਨ ਕੀਤਾ ਕਲਾਇੰਟ ਇਸ ਨੂੰ ਰੱਦ ਕਰਦਾ ਹੈ। stdio ਉੱਤੇ, SDK ਇੱਕ `-32010` ਜਾਂਚ ਦਾ ਜਵਾਬ ਭੇਜ ਕੇ ਦਿੰਦਾ ਹੈ `initialize`. `LabPolicy.ConnectAsync` ਜੋ `initialize` ਨੂੰ ਵਾਇਰ ਤੱਕ ਪਹੁੰਚਣ ਤੋਂ ਰੋਕਦਾ ਹੈ, ਅਤੇ ਫਿਰ ਵੀ ਇੱਕ `-32601` ਪੀਅਰ ਨੂੰ ਫਾਲਬੈਕ ਕਰਨ ਦਿੰਦਾ ਹੈ। | ਦੋਵੇਂ ਯੁੱਗਾਂ ਦਾ ਸਮਰਥਨ ਕਰਨ ਵਾਲਾ ਕਲਾਇੰਟ **ਕਰ ਸਕਦਾ ਹੈ ਕਿ** ਪਹਿਲਾਂ ਆਧੁਨਿਕ ਬੇਨਤੀ ਦੀ ਕੋਸ਼ਿਸ਼ ਕਰੇ, ਅਤੇ `400 Bad Request` 'ਤੇ **ਨੂੰ** ਬਾਡੀ ਦੀ ਜਾਂਚ ਕਰਨੀ ਚਾਹੀਦੀ ਹੈ ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). 401 ਅਤੇ 403 ਇਹਨਾਂ ਤੋਂ ਆਉਂਦੇ ਹਨ [ਪ੍ਰਮਾਣੀਕਰਨ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)ਤੋਂ ਬਾਅਦ ਫਾਲਬੈਕ ਕਰਨ ਤੋਂ ਇਨਕਾਰ ਕਰਨਾ `-32010` ਹੈ *ਅਮਲ*: ਨਿਰਧਾਰਨ ਦੇ ਸ਼ਬਦੀ ਅਰਥ ਤੋਂ ਲੈਬ ਦਾ ਜਾਣਬੁੱਝ ਕੇ ਵੱਖਰਾ ਫ਼ੈਸਲਾ। |
| 6. ਅਸਮਰਥਿਤ ਦਾ ਮਤਲਬ ਅਸਫਲ ਨਹੀਂ | ਪੁਰਾਣੇ ਪੀਅਰ ਦੇ ਵਿਰੁੱਧ, `resources` ਅਸਮਰਥਿਤ ਹੈ ਕਿਉਂਕਿ `ServerCapabilities.Resources` ਹੈ `null`, ਅਤੇ ਕੋਈ `resources/list` ਬਾਹਰ ਨਹੀਂ ਜਾਂਦਾ। `get_alerts` ਅਸਮਰਥਿਤ ਹੈ ਕਿਉਂਕਿ `tools/list` ਇਸ ਵਿੱਚ ਸ਼ਾਮਲ ਨਹੀਂ ਹੈ, ਅਤੇ ਕੋਈ `tools/call` ਬਾਹਰ ਨਹੀਂ ਜਾਂਦਾ। ਇੱਕ `get_forecast` ਟੋਕਨ ਤੋਂ ਬਿਨਾਂ ਕਾਲ ਅਸਫਲ ਹੁੰਦੀ ਹੈ `-32010`ਨਾਲ, ਅਤੇ ਕਲਾਇੰਟ ਬਿਨਾਂ ਕਿਸੇ `initialize`. | *ਦੇ 2026-07-28 'ਤੇ ਰਹਿੰਦਾ ਹੈ.* ਅਮਲ ਵਿੱਚ, ਅਸਮਰਥਿਤ ਦਾ ਮਤਲਬ ਹੈ ਕੋਈ ਹੋਰ ਰਾਹ ਚੁਣੋ। ਅਸਫਲ ਦਾ ਮਤਲਬ ਹੈ ਜਾਂਚ ਕਰੋ। |
| 7. ਆਉਟਪੁੱਟ ਸਕੀਮਾ ਦਾ ਨਕਾਰਾਤਮਕ ਕੇਸ | ਦੇ ਨਾਲ `--bad-output`, ਦੋਵੇਂ ਪੀਅਰ ਵਾਪਸ ਕਰਦੇ ਹਨ `"temperature_c": "warm"` ਅਤੇ ਕੋਈ `conditions`. `CallToolAsync` ਦੋਵੇਂ ਯੁੱਗਾਂ ਵਿੱਚ ਗਲਤੀ ਤੋਂ ਬਿਨਾਂ ਉਹ ਨਤੀਜਾ ਵਾਪਸ ਕਰਦਾ ਹੈ। `TryToolAsync` ਇਸ ਨੂੰ `outputSchema` ਦੇ ਵਿਰੁੱਧ ਜਾਂਚਦਾ ਹੈ ਅਤੇ `failed`. | ਰਿਪੋਰਟ ਕਰਦਾ ਹੈ। ਸਰਵਰਾਂ ਨੂੰ **ਲਾਜ਼ਮੀ ਤੌਰ 'ਤੇ** ਆਉਟਪੁੱਟ ਸਕੀਮਾ ਨਾਲ ਮੇਲ ਖਾਂਦੇ ਸੰਰਚਿਤ ਨਤੀਜੇ ਵਾਪਸ ਕਰਨੇ ਚਾਹੀਦੇ ਹਨ, ਅਤੇ ਕਲਾਇੰਟਾਂ ਨੂੰ **ਚਾਹੀਦਾ ਹੈ ਕਿ** ਉਨ੍ਹਾਂ ਦੀ ਜਾਂਚ ਕਰਨ ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

ਹਰ ਜਾਂਚ ਸਹੀ ਕਾਰਨ ਕਰਕੇ ਅਸਫਲ ਹੁੰਦੀ ਹੈ। ਜਦੋਂ
`RefusePermissionDowngrade` ਵਿੱਚ ਅਨੁਮਤੀ ਜਾਂਚ ਅਤੇ ਸਕੀਮਾ ਜਾਂਚ ਬੰਦ ਕੀਤੀਆਂ ਗਈਆਂ, ਤਾਂ ਜਾਂਚਾਂ 5 ਅਤੇ 7
ਅਸਫਲ ਹੋਈਆਂ ਅਤੇ ਰਨ ਕੋਡ 1 ਨਾਲ ਬਾਹਰ ਨਿਕਲਿਆ:

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## SDK 2.4.1 ਕੀ ਕਰਦਾ ਹੈ

ਇਹ ਵਿਹਾਰ ਉਪਰੋਕਤ ਰਨਾਂ ਤੋਂ ਅਤੇ
[`McpClientImpl.cs` v2.4.1 'ਤੇ](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
ਤੋਂ ਆਉਂਦੇ ਹਨ। ਸਵੈ-ਜਾਂਚ ਹਰ ਇੱਕ ਦੀ ਪੁਸ਼ਟੀ ਕਰਦੀ ਹੈ, ਇਸ ਲਈ SDK ਵਿੱਚ ਕੋਈ ਤਬਦੀਲੀ ਜੋ ਇਨ੍ਹਾਂ ਨੂੰ ਬਦਲਦੀ ਹੈ,
ਰਨ ਨੂੰ ਅਸਫਲ ਕਰ ਦੇਵੇਗੀ।

- **ਜਾਂਚ 'ਤੇ ਕੋਈ ਵੀ JSON-RPC ਗਲਤੀ ਫਾਲਬੈਕ ਕਰਦੀ ਹੈ,** ਸਿਵਾਏ `-32020`, `-32021`,
  ਅਤੇ `-32022`
  ([L380-L392](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  ਇਸ ਵਿੱਚ ਇਹ ਵੀ ਸ਼ਾਮਲ ਹੈ `-32010`. ਇਸੇ ਲਈ SDK ਅਨੁਮਤੀ ਦੀ ਗਲਤੀ ਨੂੰ ਖ਼ਾਸ ਨਹੀਂ ਮੰਨਦਾ,
  ਅਤੇ ਇਸੇ ਕਾਰਨ ਲੈਬ ਰੈਪ ਕਰਦੀ ਹੈ `ConnectAsync`.
- **HTTP 400 ਅਤੇ 404 ਫਾਲਬੈਕ ਕਰਦੇ ਹਨ। ਹੋਰ ਸਥਿਤੀ ਕੋਡ ਨਹੀਂ**
  ([L393-L408](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  401 ਜਾਂ 403 ਨੂੰ ਇਸ ਤਰ੍ਹਾਂ ਦਿਖਾਇਆ ਜਾਂਦਾ ਹੈ `HttpRequestException`, ਇਸ ਲਈ HTTP ਉੱਤੇ SDK
  ਪਹਿਲਾਂ ਹੀ ਅਨੁਮਤੀ ਦੀ ਗਲਤੀ ਨੂੰ ਯੁੱਗ ਵਜੋਂ ਪੜ੍ਹਨ ਤੋਂ ਇਨਕਾਰ ਕਰਦਾ ਹੈ।
- **ਜਾਂਚ ਦਾ ਸਮਾਂ ਮੁੱਕਣ 'ਤੇ ਫਾਲਬੈਕ ਹੁੰਦਾ ਹੈ**
  ([L409-L414](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  ਕਲਾਇੰਟ ਇਹ ਵੀ ਭੇਜਦਾ ਹੈ `notifications/cancelled` ਜਾਂਚ ਲਈ।
- **ਪਿੰਨ ਕੀਤਾ ਕਲਾਇੰਟ ਫਿਰ ਵੀ ਜਾਂਚ ਕਰਦਾ ਹੈ,** ਫਿਰ ਸੁੱਟਦਾ ਹੈ `McpException` ਤੋਂ ਪਹਿਲਾਂ
  `initialize`
  ([L437-L449](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  ਸੁਨੇਹਾ ਕਹਿੰਦਾ ਹੈ ਕਿ ਸਰਵਰ ਨੂੰ "initialize ਹੈਂਡਸ਼ੇਕ ਦੀ ਲੋੜ ਜਾਪਦੀ ਹੈ",
  ਭਾਵੇਂ ਜਾਂਚ ਨੂੰ ਇਸ ਨਾਲ ਰੱਦ ਕੀਤਾ ਗਿਆ ਹੋਵੇ `-32010`. ਇਹ ਪਤਾ ਕਰਨ ਲਈ ਟਰੇਸ ਪੜ੍ਹੋ ਕਿ
  ਅਸਲ ਕਾਰਨ ਕੀ ਹੈ।
- **ਖਾਲੀ ਖੋਜ ਨਤੀਜਾ ਫਾਲਬੈਕ ਦਾ ਸੰਕੇਤ ਨਹੀਂ.** `{}` ਸੁੱਟਦਾ ਹੈ
  `JsonException` ਕਿਉਂਕਿ ਲੋੜੀਂਦੇ `DiscoverResult` ਮੈਂਬਰ ਗੈਰਹਾਜ਼ਰ ਹਨ।
  ਪਾਠ ਦੀ stdio ਸਾਰਣੀ “ਉਹ ਨਤੀਜਾ ਜੋ `DiscoverResult`ਨਹੀਂ ਹੈ” ਨੂੰ
  ਪੁਰਾਣਾ ਮੰਨਦੀ ਹੈ, ਅਤੇ Python ਲੈਬ ਫਾਲਬੈਕ ਕਰਦੀ ਹੈ। C# ਕਲਾਇੰਟ ਇਸ ਦੀ ਬਜਾਏ ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ ਅਸਫਲ ਹੁੰਦਾ ਹੈ।
- **ਕਲਾਇੰਟ ਜਾਂਚ ਨਹੀਂ ਕਰਦਾ `structuredContent`.** `CallToolAsync`
  ਅਜਿਹੀ ਸਮੱਗਰੀ ਵਾਪਸ ਕਰਦਾ ਹੈ ਜੋ `outputSchema` ਨੂੰ ਤੋੜਦੀ ਹੈ, ਬਿਨਾਂ ਕੋਈ ਗਲਤੀ ਦਿੱਤੇ। ਇਸਦੀ ਜਾਂਚ ਕਰੋ
  ਖੁਦ, ਜਿਵੇਂ `TryToolAsync` ਕਰਦਾ ਹੈ।
- **stdio ਰੀਡਰ ਉਹ ਲਾਈਨਾਂ ਛੱਡ ਦਿੰਦਾ ਹੈ ਜੋ JSON ਨਹੀਂ ਹਨ**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  ਗ਼ਲਤ ਸਮੱਗਰੀ ਲਿਖਣ ਵਾਲਾ ਪੀਅਰ ਚੁੱਪ ਰਹਿਣ ਵਾਲੇ ਪੀਅਰ ਵਰਗਾ ਹੀ ਲੱਗਦਾ ਹੈ, ਅਤੇ ਰਿਕਾਰਡਰ
  ਉਹ ਲਾਈਨਾਂ ਨਹੀਂ ਦੇਖ ਸਕਦਾ, ਕਿਉਂਕਿ ਇਹ ਪਾਰਸਰ ਤੋਂ ਉੱਪਰ ਬੈਠਦਾ ਹੈ।

`SchemaCheck` ਵਿੱਚ `LabPolicy.cs` ਸਿਰਫ਼ ਉਹੀ ਕੀਵਰਡ ਸ਼ਾਮਲ ਹਨ ਜੋ ਲੈਬ ਦੇ ਸਕੀਮਾ ਵਰਤਦੇ ਹਨ:
`type`, `enum`, `required`, `properties`, `items`, ਅਤੇ `false` ਸਕੀਮਾ।
ਉਤਪਾਦਨ ਵਿੱਚ, ਪੂਰਾ JSON Schema 2020-12 ਵੈਲੀਡੇਟਰ ਵਰਤੋ।

## ਅਪ੍ਰਮਾਣਿਤ

ਇਹਨਾਂ ਮਾਮਲਿਆਂ ਦੀ ਜਾਂਚ ਨਹੀਂ ਕੀਤੀ ਗਈ, ਇਸ ਲਈ ਇਹ README ਉਹਨਾਂ ਬਾਰੇ ਇਸ ਤੋਂ ਅੱਗੇ ਕੋਈ ਦਾਅਵਾ ਨਹੀਂ ਕਰਦਾ
ਕਿ SDK ਦਾ ਸਰੋਤ ਕੋਡ ਕੀ ਕਹਿੰਦਾ ਹੈ:

- **`-32022` ਆਪਸੀ ਤੌਰ 'ਤੇ ਸਾਂਝੇ ਵਰਜ਼ਨ ਨਾਲ, ਜਾਂ ਕੋਈ ਸਾਂਝਾ ਵਰਜ਼ਨ ਨਾ ਹੋਣ 'ਤੇ.** ਜਮੇ ਹੋਏ
  ਪੀਅਰ ਸਿਰਫ਼ ਇੱਕ ਆਧੁਨਿਕ ਵਰਜ਼ਨ ਦਾ ਸਮਰਥਨ ਕਰਦੇ ਹਨ, ਇਸ ਲਈ ਉਹ SDK ਦਾ
  ਮੁੜ ਕੋਸ਼ਿਸ਼ ਵਾਲਾ ਰਸਤਾ ਸ਼ੁਰੂ ਨਹੀਂ ਕਰ ਸਕਦੇ
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` ਅਤੇ `-32021` ਪ੍ਰੋਬ ਉੱਤੇ.** ਕੋਈ ਵੀ ਜਮਿਆ ਹੋਇਆ ਪੀਅਰ ਉਹਨਾਂ ਨੂੰ ਨਹੀਂ ਭੇਜਦਾ।
  ਸਰੋਤ ਕੋਡ ਬਿਨਾਂ ਕਿਸੇ ਵਿਕਲਪਕ ਰਸਤੇ ਦੇ ਦੋਵਾਂ ਗਲਤੀਆਂ ਨੂੰ ਮੁੜ ਉਛਾਲਦਾ ਹੈ
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404, 405, 5xx, ਰੀਡਾਇਰੈਕਟ ਅਤੇ HTTP ਟਾਈਮਆਉਟ.** `http_peer.py` ਸਿਰਫ਼
  400, 401 ਅਤੇ 403 ਨਾਲ ਜਵਾਬ ਦਿੰਦਾ ਹੈ।
- **Linux ਅਤੇ macOS.** ਸਵੈ-ਜਾਂਚ ਸਿਰਫ਼ Windows ਉੱਤੇ ਪਾਸ ਹੋਈ। CI ਇਸਨੂੰ
  `ubuntu-24.04`ਉੱਤੇ ਚਲਾਉਂਦਾ ਹੈ, ਜਿਸਨੂੰ ਇਸ ਪ੍ਰੋਜੈਕਟ ਲਈ ਅਜੇ ਤੱਕ ਦੇਖਿਆ ਨਹੀਂ ਗਿਆ ਹੈ।
- **ਠੰਢੀਆਂ ਸ਼ੁਰੂਆਤਾਂ.** ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਪੀਅਰਾਂ ਨੂੰ 10-ਸਕਿੰਟ ਦਾ
  `DiscoverProbeTimeout`ਮਿਲਦਾ ਹੈ, ਜਿਵੇਂ [C# ਕਾਰਡ](../../cards/csharp.md) ਸੁਝਾਉਂਦਾ ਹੈ।
  ਸਵੈ-ਜਾਂਚ ਨੂੰ ਭਾਰ ਹੇਠ ਚੱਲ ਰਹੇ ਬਿਲਡ ਏਜੰਟ ਉੱਤੇ ਨਹੀਂ ਮਾਪਿਆ ਗਿਆ ਹੈ।
- **OAuth ਅਤੇ `subscriptions/listen`.** ਲੈਬ ਇਹਨਾਂ ਵਿੱਚੋਂ ਕਿਸੇ ਨੂੰ ਵੀ ਕਵਰ ਨਹੀਂ ਕਰਦੀ।

ਵਾਪਸ ਜਾਓ [ਪਾਠ ਦੇ ਝਲਕ-ਪੰਨੇ ਉੱਤੇ](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->