# C ಜೊತೆಗೆ ನವೆಂಬರ್‌ನ ಪೀರ್ ಅನ್ನು ಮೈಗ್ರೇಟ್ ಮಾಡಿ# SDK

> ಈ ಪಾಠವು ಗುರಿಯಾಗಿರಿಸುವುದು [MCP ನಿರ್ದಿಷ್ಟತೆ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ಅದೇ ಸ್ಥಿರ ಹಳೆಯ ಮತ್ತು ಹೊಸ MCP ಪೀರ್‌ಗಳನ್ನು ಚಲಾಯಿಸಿ
[Python ಪರಿಹಾರ](../python/README.md) ಅಧಿಕೃತ C# SDK,
`ModelContextProtocol` 2.4.1, ಮತ್ತು ಯಾವ ಪರಿಷ್ಕರಣೆ ಚಲಾಯಿತೆಂದು ವೈರ್‌ನಿಂದ ಸಾಬೀತುಪಡಿಸಿ. ಓದಿ
ಮೊದಲು [ಪಾಠದ ಅವಲೋಕನ](../../README.md) ಮತ್ತು [C# ಕಾರ್ಡ್](../../cards/csharp.md)
ಮೊದಲು.

ಸ್ವಯಂ-ಪರೀಕ್ಷೆಯು C ಗಾಗಿ ಅದೇ ಪ್ರಶ್ನೆಗಳಿಗೆ ಉತ್ತರಿಸುತ್ತದೆ# Python ಪರೀಕ್ಷೆಗಳು ಉತ್ತರಿಸುವ
ಪ್ರಶ್ನೆಗಳಿಗೆ:

- ಕ್ಲೈಂಟ್ 2026-07-28 ಅನ್ನು ತಲುಪುತ್ತದೆಯೇ, ಯಾವುದೇ `initialize` ಹ್ಯಾಂಡ್‌ಶೇಕ್ ಇಲ್ಲದೆ?
- ನೀವು ಅನುಮತಿಸಿದಾಗ ಮಾತ್ರ ಅದು 2025-11-25ಕ್ಕೆ ಹಿಂತಿರುಗುತ್ತದೆಯೇ?
- ಮೌನ ಡೌನ್‌ಗ್ರೇಡ್ ಸ್ಪಷ್ಟವಾಗಿ ವಿಫಲವಾಗುತ್ತದೆಯೇ?
- "ಬೆಂಬಲಿತವಲ್ಲ" ಮತ್ತು "ವಿಫಲವಾಗಿದೆ" ಎಂಬುದನ್ನು ಪ್ರತ್ಯೇಕವಾಗಿಡಲಾಗಿದೆಯೇ?

## ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು

- **..NET SDK 10.0.404.** ಪ್ರಾಜೆಕ್ಟ್ ಗುರಿಯಾಗಿರಿಸುವುದು `net10.0`.
- **Python 3.10 ಅಥವಾ ನಂತರದ ಆವೃತ್ತಿ** ನಿಮ್ಮ `PATH` ಆಗಿ `python`. CI 3.13.17 ಅನ್ನು ಬಳಸುತ್ತದೆ. ಪೀರ್‌ಗಳು Python‌ನ ಪ್ರಮಾಣಿತ ಲೈಬ್ರರಿಯನ್ನು ಮಾತ್ರ ಬಳಸುತ್ತವೆ, ಆದ್ದರಿಂದ ಇನ್‌ಸ್ಟಾಲ್ ಮಾಡಲು ಏನೂ ಇಲ್ಲ
  pip ಮೂಲಕ. ಬೇರೆ ಇಂಟರ್‌ಪ್ರಿಟರ್ ಬಳಸಲು, ಈ
  ಪರಿಸರ ವೇರಿಯೇಬಲ್ ಅನ್ನು ಹೊಂದಿಸಿ, `PYTHON` ಉದಾಹರಣೆಗೆ
  ಒಂದೇ NuGet ಪ್ಯಾಕೇಜ್ `$env:PYTHON = "py"`.

ಆಗಿದೆ `ModelContextProtocol` 2.4.1. ನಂತರ `dotnet restore`,
ಸ್ವಯಂ-ಪರೀಕ್ಷೆಗೆ ನೆಟ್‌ವರ್ಕ್ ಅಗತ್ಯವಿಲ್ಲ: ಪ್ರತಿಯೊಂದು ಪೀರ್ ನಿಮ್ಮ ಯಂತ್ರದಲ್ಲೇ ಚಲಿಸುತ್ತದೆ, ಮತ್ತು HTTP
ಪೀರ್ ಕೇಳುವ ಪೋರ್ಟ್ `127.0.0.1`.

## ಈ ಫೋಲ್ಡರ್‌ನಲ್ಲಿ ಏನಿದೆ

| ಫೈಲ್ | ಪಾತ್ರ |
| --- | --- |
| `MigrationLab.csproj` | ಕನ್ಸೋಲ್ ಆಪ್. ಎಚ್ಚರಿಕೆಗಳನ್ನು ದೋಷಗಳೆಂದು ಪರಿಗಣಿಸುತ್ತದೆ. |
| `Program.cs` | ಪ್ರವೇಶ ಬಿಂದು. ಸ್ವಯಂ-ಪರೀಕ್ಷೆಯನ್ನು ಚಲಾಯಿಸುತ್ತದೆ. `--trace-dir <folder>` ಪ್ರತಿ ಸನ್ನಿವೇಶಕ್ಕೆ ಒಂದು JSON Lines ಟ್ರೇಸ್ ಕೂಡ ಬರೆಯುತ್ತದೆ. |
| `SelfTest.cs` | ಏಳು ಪರಿಶೀಲನೆಗಳು. ಪ್ರತಿಯೊಂದಕ್ಕೂ `PASS` ಅಥವಾ `FAIL` ಎಂದು ಮುದ್ರಿಸಿ, ಯಾವುದಾದರೂ ಪರಿಶೀಲನೆ ವಿಫಲವಾದರೆ ಕೋಡ್ 1 ನೊಂದಿಗೆ ನಿರ್ಗಮಿಸುತ್ತದೆ. |
| `LabPolicy.cs` | SDK ಮೇಲೆ ಪ್ರಯೋಗಾಲಯದ ನಿಯಮಗಳು: `ProveRevision`, `RequireModern` ಟ್ರೇಸ್ ಗಾರ್ಡ್, `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`, ಮತ್ತು ಒಂದು ಚಿಕ್ಕ `outputSchema` ಪರಿಶೀಲಕ. |
| `Wire.cs` | ರೆಕಾರ್ಡರ್‌ಗಳು ಮತ್ತು ಪೀರ್ ಲಾಂಚರ್‌ಗಳು. |

ಪೀರ್‌ಗಳನ್ನು ನಕಲಿಸಲಾಗುವುದಿಲ್ಲ. ಸ್ವಯಂ-ಪರೀಕ್ಷೆಯು ಸ್ಥಿರ ಪೀರ್‌ಗಳನ್ನು ಇಲ್ಲಿ ಪ್ರಾರಂಭಿಸುತ್ತದೆ
[`../python`](../python/README.md) ನಲ್ಲಿ `python`ಜೊತೆಗೆ, ಆದ್ದರಿಂದ ಪ್ರತಿಯೊಂದು ಭಾಷೆಯೂ
ಅದೇ ಬೈಟ್‌ಗಳೊಂದಿಗೆ ಸಂವಹನ ನಡೆಸುತ್ತದೆ:

| ಪೀರ್ | ಬಳಕೆ |
| --- | --- |
| `auth_error_peer.py` | ಆಧುನಿಕ ಪೀರ್: ಕಟ್ಟುನಿಟ್ಟಾದ 2026-07-28 ಸರ್ವರ್. ಇದರೊಂದಿಗೆ `WEATHER_TOKEN=let-me-in`, `get_forecast` ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ. ಇದು ಇಲ್ಲದಿದ್ದರೆ, ಕರೆ `-32010`. `--guard-discover` ಪ್ರೋಬ್ ಅನ್ನು ಕೂಡ ನಿರಾಕರಿಸುತ್ತದೆ. |
| `legacy_peer.py` | ಸ್ಥಿರ 2025-11-25 ಸರ್ವರ್. `--discover-error` ಅದು ಹೇಗೆ ಪ್ರತಿಕ್ರಿಯಿಸುತ್ತದೆ ಎಂಬುದನ್ನು ಆಯ್ಕೆ ಮಾಡುತ್ತದೆ `server/discover`. |
| `broken_peer.py` | ಎಂದಿಗೂ ಉತ್ತರಿಸದ ನಿಷ್ಕ್ರಿಯ ಪೀರ್ (`--mode silent`) ಅಥವಾ JSON ಅಲ್ಲದ ವಿಷಯವನ್ನು ಬರೆಯುತ್ತದೆ (`--mode garbage`). |
| `http_peer.py` | ಸ್ಥಿರ 2025-11-25 Streamable HTTP ಸರ್ವರ್, ಇದು `server/discover` 400, 401, ಅಥವಾ 403 ಸ್ಥಿತಿಕೋಡ್‌ನೊಂದಿಗೆ ಉತ್ತರಿಸುತ್ತದೆ. |

## ಚಲಾಯಿಸಿ

ರೆಪೊಸಿಟರಿಯ ಮೂಲದಿಂದ:

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

ನಿರೀಕ್ಷಿತ ಔಟ್‌ಪುಟ್. ಮೊದಲ ಸಾಲು ನಿಮ್ಮ ಯಂತ್ರದಲ್ಲಿನ ಪೂರ್ಣ ಮಾರ್ಗವನ್ನು ತೋರಿಸುತ್ತದೆ, ಮತ್ತು
ಸಮಯಗಳು ಬದಲಾಗಬಹುದು:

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

ಚಲಾವಣೆ ಸುಮಾರು 10 ಸೆಕೆಂಡುಗಳನ್ನು ತೆಗೆದುಕೊಳ್ಳುತ್ತದೆ; ಬಹುಪಾಲು ಸಮಯ Python ಪ್ರಕ್ರಿಯೆಗಳನ್ನು ಪ್ರಾರಂಭಿಸಲು ಬೇಕಾಗುತ್ತದೆ. ಪ್ರತಿಯೊಂದು ಕಾಯುವಿಕೆಗೂ
ಮಿತಿ ಇದೆ: ಮೌನ ಪೀರ್‌ಗಳಿಗೆ 0.5-ಸೆಕೆಂಡ್ ಪ್ರೋಬ್ ಸಮಯಮಿತಿ, ನಿಷ್ಕ್ರಿಯ ಪೀರ್‌ಗಳು
6 ಸೆಕೆಂಡುಗಳೊಳಗೆ ವಿಫಲವಾಗುತ್ತವೆ, ಮತ್ತು ಪ್ರತಿಯೊಂದು ಸನ್ನಿವೇಶಕ್ಕೂ 30-ಸೆಕೆಂಡ್ ಗಡುವು ಇದೆ.

ವೈರ್ ಟ್ರೇಸ್‌ಗಳನ್ನು ಉಳಿಸಿಕೊಳ್ಳಲು, ಫೋಲ್ಡರ್ ಅನ್ನು ನೀಡಿ:

```powershell
dotnet run --no-build -- --trace-dir traces
```

ಪ್ರತಿಯೊಂದು ಫೈಲ್‌ನಲ್ಲಿ ಪ್ರತಿ ಸಂದೇಶಕ್ಕೆ ಒಂದು JSON ವಸ್ತು ಇರುತ್ತದೆ, ಜೊತೆಗೆ `seq`, `dir`
(`client->server` ಅಥವಾ `server->client`), HTTP ಸನ್ನಿವೇಶಗಳಿಗೆ HTTP ಸ್ಥಿತಿಕೋಡ್,
ಮತ್ತು JSON-RPC `message`. C# ಟ್ರೇಸ್‌ಗಳನ್ನು ಕಮಿಟ್ ಮಾಡಲಾಗುವುದಿಲ್ಲ, ಏಕೆಂದರೆ ಪ್ರತಿಯೊಂದು ಚಲಾವಣೆಯೂ
ಅದೇ ಸಂಗತಿಗಳನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ. ಮುಗಿದ ಬಳಿಕ ಫೋಲ್ಡರ್ ಅನ್ನು ಅಳಿಸಿ.

## ವೈರ್ ಅನ್ನು ಹೇಗೆ ದಾಖಲಿಸಲಾಗುತ್ತದೆ

SDK ನಿಮಗಾಗಿ ವೈರ್ ಲಾಗ್ ಮಾಡುವುದಿಲ್ಲ, ಆದ್ದರಿಂದ ಪ್ರಯೋಗಾಲಯವು ಕ್ಲೈಂಟ್‌ನ ಕೆಳಭಾಗದಲ್ಲಿ ಅದನ್ನು ದಾಖಲಿಸುತ್ತದೆ:

- **stdio.** `RecordingClientTransport` ಅನ್ನು ಸುತ್ತುತ್ತದೆ `StdioClientTransport`. ಅದು
  ಪ್ರತಿಯೊಂದು `JsonRpcMessage` ಕ್ಲೈಂಟ್ ಕಳುಹಿಸುವ ಸಂದೇಶವನ್ನೂ, SDK
  ಮತ್ತೆ ಓದುವ ಪ್ರತಿಯೊಂದು ಸಂದೇಶವನ್ನೂ ದಾಖಲಿಸುತ್ತದೆ.
- **HTTP.** `RecordingHandler`, ಒಂದು `DelegatingHandler` ನಲ್ಲಿ `HttpClient` ಬಳಸುವ, ಪ್ರತಿಯೊಂದು ವಿನಂತಿಯ ಮುಖ್ಯವಿಷಯ ಮತ್ತು ಪ್ರತಿಕ್ರಿಯೆಯ
  `HttpClientTransport` ಸ್ಥಿತಿಕೋಡ್ ಹಾಗೂ ಮುಖ್ಯವಿಷಯವನ್ನು ದಾಖಲಿಸುತ್ತದೆ.
  ನಂತರ ಆ ಸಂದೇಶಗಳಿಂದ ಮಾತ್ರ ಯುಗವನ್ನು ನಿರ್ಧರಿಸುತ್ತದೆ. ಯಶಸ್ವಿಯಾದ

`ProveRevision` ಲೆಗಸಿಯನ್ನು ಸಾಬೀತುಪಡಿಸುತ್ತದೆ. ಯಶಸ್ವಿಯಾದ
`initialize` , ಅದರ ನಂತರ ಕೇವಲ `server/discover`ಒಳಗೊಂಡಿರುವ ವಿನಂತಿಗಳು
ಆಧುನಿಕತೆಯನ್ನು ಸಾಬೀತುಪಡಿಸುತ್ತವೆ. ಉಳಿದೆಲ್ಲವೂ ಸಾಬೀತಾಗಿಲ್ಲ. `io.modelcontextprotocol/protocolVersion` ಆಧುನಿಕ ಟ್ರೇಸ್‌ನ ಸಂಕ್ಷಿಪ್ತ ರೂಪ. ಯಾವುದೇ `_meta`,
ಹೊರಗೆ ಹೋಗುವುದಿಲ್ಲ, ಮತ್ತು ಪ್ರತಿಯೊಂದು ವಿನಂತಿಯೂ ಆ ಆವೃತ್ತಿಯನ್ನು

ಒಳಗೊಂಡಿರುತ್ತದೆ: `initialize` ಇದರ ವಿರುದ್ಧದ ಫಾಲ್‌ಬ್ಯಾಕ್ ಟ್ರೇಸ್
ಫಾಲ್‌ಬ್ಯಾಕ್

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

ಪ್ರತಿ ಪರಿಶೀಲನೆಯು ಏನನ್ನು ಸಾಬೀತುಪಡಿಸುತ್ತದೆ `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## ಒಂದು ವೇಳೆ

ನಿಯಮಗಳು **ದಪ್ಪಕ್ಷರದಲ್ಲಿ** ಇವೆ. ಹೀಗೆ ಗುರುತಿಸಲಾದ ಸಾಲುಗಳು *ಆಚರಣೆ* ಈ
ಪ್ರಯೋಗಾಲಯದ ಎಂಜಿನಿಯರಿಂಗ್ ಆಯ್ಕೆಗಳು; ನಿರ್ದಿಷ್ಟತೆಯ ಅವಶ್ಯಕತೆಗಳಲ್ಲ.

| ಪರಿಶೀಲನೆ | ಅದು ಸಾಬೀತುಪಡಿಸುವುದು | ನಿಯಮ |
| --- | --- | --- |
| 1. ಆಧುನಿಕ ಪೀರ್, `initialize` | ಇಲ್ಲದೆ `ProtocolVersion` ಉಳಿಸಿದಾಗ `null`, ಕ್ಲೈಂಟ್ 2026-07-28 ಅನ್ನು ಇದರೊಂದಿಗೆ ಮಾತುಕತೆ ಮೂಲಕ ಒಪ್ಪಂದಗೊಳಿಸುತ್ತದೆ `auth_error_peer.py`. ವೈರ್ ನಿಖರವಾಗಿ `server/discover`, `tools/list`, `tools/call`ಆಗಿರುತ್ತದೆ. ಪ್ರತಿಯೊಂದು ವಿನಂತಿಯಲ್ಲೂ ಆವೃತ್ತಿಯು `_meta`. `structuredContent` ಗೆ ಹೊಂದುತ್ತದೆ, ಮತ್ತು `outputSchema`ಯಶಸ್ವಿಯಾಗುತ್ತದೆ. `RequireModern` ಎರಡೂ ಯುಗಗಳನ್ನು ಬೆಂಬಲಿಸುವ ಕ್ಲೈಂಟ್ | ಮಾಡಬೇಕು **ಇತರ ಯಾವುದೇ ವಿನಂತಿಗೂ ಮೊದಲು** ನೊಂದಿಗೆ ಪ್ರೋಬ್ ಮಾಡಬೇಕು `server/discover` stdio ([2. ಹಳೆಯ ಪೀರ್‌ಗೆ ಹಿಂತಿರುಗುತ್ತದೆ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| , ಮತ್ತು ಪ್ರೋಬ್‌ನಲ್ಲಿನ | `-32601`, `-32602`ಯಾವುದೂ `-32000` ಗೆ ಕಾರಣವಾಗುತ್ತವೆ `initialize`. `NegotiatedProtocolVersion` ಇನ್ನೂ `2025-11-25`, `get_forecast` ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ, `ProveRevision` ಲೆಗಸಿ ಎಂದು ಹೇಳುತ್ತದೆ, ಮತ್ತು `RequireModern` ಎಸೆಯುತ್ತದೆ `SilentDowngradeException`. ಖಾಲಿ `{}` ಡಿಸ್ಕವರ್ ಫಲಿತಾಂಶವು `JsonException` ಎಸೆಯುತ್ತದೆ ಮತ್ತು ಯಾವುದೇ `initialize`. | ಅನ್ನು ಕಳುಹಿಸುವುದಿಲ್ಲ. **ಫಾಲ್‌ಬ್ಯಾಕ್** ಒಂದು ನಿರ್ದಿಷ್ಟ ದೋಷ ಕೋಡ್‌ಗೆ ಮಾತ್ರ ಸೀಮಿತವಾಗಿರಬಾರದು ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 3. ಪಿನ್ ಮಾಡಿದ ಕ್ಲೈಂಟ್ ಡೌನ್‌ಗ್ರೇಡ್ ಅನ್ನು ನಿರಾಕರಿಸುತ್ತದೆ | ಇದ್ದಾಗ `ProtocolVersion = "2026-07-28"`, ಕ್ಲೈಂಟ್ `McpException` ("ವಿನಂತಿಸಿದ ಪ್ರೋಟೋಕಾಲ್ ಆವೃತ್ತಿ '2026-07-28' ಅನ್ನು ಬೆಂಬಲಿಸುವುದಿಲ್ಲ") ಎಂದು ಪ್ರೋಬ್‌ನ ನಂತರ ಮತ್ತು `initialize`ಗೆ ಮೊದಲು ಎಸೆಯುತ್ತದೆ. ವೈರ್‌ನಲ್ಲಿ ಕೇವಲ `server/discover`ಇರುತ್ತದೆ, ಮತ್ತು ಸಾಬೀತು ಸಾಬೀತಾಗಿಲ್ಲ. | ಆಧುನಿಕ-ಮಾತ್ರ ಕ್ಲೈಂಟ್ **ಮಾಡಬೇಕು** ಮೊದಲು ಪ್ರೋಬ್ ಮಾಡಬೇಕು; ಇದರಿಂದ ಅದು ನಿರ್ಧಾರಾತ್ಮಕವಾಗಿ ವಿಫಲವಾಗುತ್ತದೆ ಮತ್ತು "ಬಳಕೆದಾರರಿಗೆ ಕ್ರಮ ಕೈಗೊಳ್ಳಬಹುದಾದ ದೋಷವನ್ನು ತೋರಿಸುತ್ತದೆ" ([ಆವೃತ್ತಿ ನಿರ್ವಹಣೆ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| 4. ಮೌನ ಮತ್ತು ನಿಷ್ಕ್ರಿಯ ಪೀರ್‌ಗಳಿಗೆ ಸಮಯಮಿತಿ ಇದೆ | ಪ್ರೋಬ್ ಅನ್ನು ನಿರ್ಲಕ್ಷಿಸುವ ಪೀರ್‌ಗೆ `notifications/cancelled` 0.5-ಸೆಕೆಂಡ್ `DiscoverProbeTimeout`ನಂತರ `initialize`ಸಿಗುತ್ತದೆ, ನಂತರ 2025-11-25ಕ್ಕೆ ಇಳಿಯುತ್ತದೆ. ಪಿನ್ ಮಾಡಿದಾಗ, ಅದೇ ಪೀರ್ `McpException`ನೊಂದಿಗೆ ವಿಫಲವಾಗುತ್ತದೆ. ನಿಷ್ಕ್ರಿಯ ಪೀರ್ ಮೌನವಾಗಿದ್ದರೂ ಅಥವಾ ಅಸಂಬದ್ಧ ವಿಷಯ ಬರೆದರೂ, `TimeoutException` 6 ಸೆಕೆಂಡುಗಳೊಳಗೆ ವಿಫಲವಾಗುತ್ತದೆ ಮತ್ತು ಅದರ ಟ್ರೇಸ್ ಸಾಬೀತಾಗದ ಸ್ಥಿತಿಯಲ್ಲೇ ಇರುತ್ತದೆ. | ಲೆಗಸಿ ಸರ್ವರ್‌ಗಳು "ಅನುಷ್ಠಾನ-ನಿರ್ಧರಿತ ದೋಷಗಳನ್ನು (ಸಾಮಾನ್ಯವಾಗಿ `-32601` ಅಥವಾ `-32602`) ಅಥವಾ ಯಾವುದೇ ಉತ್ತರವೇ ಇಲ್ಲದೆ" ಕಳುಹಿಸುತ್ತವೆ ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). 6-ಸೆಕೆಂಡ್ ಮಿತಿಯು *ಆಚರಣೆಯಾಗಿದೆ*. |
| 5. ದೃಢೀಕರಣವು ಎಂದಿಗೂ ಯುಗವನ್ನು ಆಯ್ಕೆ ಮಾಡುವುದಿಲ್ಲ | HTTP ಮೂಲಕ, ಪ್ರೋಬ್‌ನಲ್ಲಿನ 401 ಮತ್ತು 403 ಗಳು `HttpRequestException`ಎಸೆಯುತ್ತವೆ, ಮತ್ತು ಕೇವಲ `server/discover` ಮಾತ್ರ ಹೊರಗೆ ಹೋಗುತ್ತದೆ. ಖಾಲಿ 400, 2025-11-25ಕ್ಕೆ ಹಿಂತಿರುಗುತ್ತದೆ; ಪಿನ್ ಮಾಡಿದ ಕ್ಲೈಂಟ್ ಅದನ್ನು ನಿರಾಕರಿಸುತ್ತದೆ. stdio ಮೂಲಕ, SDK ಒಂದು `-32010` ಪ್ರೋಬ್‌ಗೆ ಪ್ರತಿಕ್ರಿಯೆಯಾಗಿ ಕಳುಹಿಸುತ್ತದೆ `initialize`. `LabPolicy.ConnectAsync` ವೈರ್‌ಗೆ ತಲುಪುವ ಮೊದಲು ಅದನ್ನು ತಡೆಯುತ್ತದೆ, ಮತ್ತು ಇನ್ನೂ ಒಂದು `initialize` ಪೀರ್‌ಗೆ ಹಿಂತಿರುಗಲು ಅವಕಾಶ ನೀಡುತ್ತದೆ. `-32601` ಎರಡು ಯುಗಗಳನ್ನು ಬೆಂಬಲಿಸುವ ಕ್ಲೈಂಟ್ | ಮಾಡಬಹುದು **ಮೊದಲು ಆಧುನಿಕ ವಿನಂತಿಯನ್ನು ಪ್ರಯತ್ನಿಸಬಹುದು, ಮತ್ತು** ಆಗ `400 Bad Request` ಅದು **ಮಾಡಬೇಕು** ಮುಖ್ಯವಿಷಯವನ್ನು ಪರಿಶೀಲಿಸಬೇಕು ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). 401 ಮತ್ತು 403 ಸ್ಥಿತಿಗಳು [ಅನುಮತಿನೀಕರಣದಿಂದ ಬರುತ್ತವೆ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), ಆವೃತ್ತಿ ನಿರ್ವಹಣೆಯಿಂದಲ್ಲ. ನಂತರ ಹಿಂತಿರುಗಲು ನಿರಾಕರಿಸುವುದು `-32010` ಆಗಿದೆ *ಆಚರಣೆ*: ನಿರ್ದಿಷ್ಟತೆಯ ಅಕ್ಷರಶಃ ನಿಯಮದಿಂದ ಪ್ರಯೋಗಾಲಯವು ಉದ್ದೇಶಪೂರ್ವಕವಾಗಿ ಭಿನ್ನವಾಗಿರುವುದು. |
| 6. ಬೆಂಬಲಿತವಲ್ಲ ಎಂಬುದು ವಿಫಲವಾಗಿದೆ ಎಂದಲ್ಲ | ಹಳೆಯ ಪೀರ್ ಎದುರು, `resources` ಬೆಂಬಲಿತವಲ್ಲ; ಏಕೆಂದರೆ `ServerCapabilities.Resources` ಆಗಿದೆ `null`, ಮತ್ತು ಯಾವುದೇ `resources/list` ಹೊರಗೆ ಹೋಗುವುದಿಲ್ಲ. `get_alerts` ಬೆಂಬಲಿತವಲ್ಲ; ಏಕೆಂದರೆ `tools/list` ಅದನ್ನು ಒಳಗೊಂಡಿಲ್ಲ, ಮತ್ತು ಯಾವುದೇ `tools/call` ಹೊರಗೆ ಹೋಗುವುದಿಲ್ಲ. ಒಂದು `get_forecast` ಟೋಕನ್ ಇಲ್ಲದ ಕರೆ `-32010`ನೊಂದಿಗೆ ವಿಫಲವಾಗುತ್ತದೆ, ಮತ್ತು ಕ್ಲೈಂಟ್ 2026-07-28 ಆವೃತ್ತಿಯಲ್ಲೇ ಉಳಿದು ಯಾವುದೇ `initialize`. | *ಆಚರಣೆ.* ಬೆಂಬಲಿತವಲ್ಲ ಎಂದರೆ ಬೇರೆ ಮಾರ್ಗವನ್ನು ಆಯ್ಕೆಮಾಡಿ. ವಿಫಲವಾಗಿದೆ ಎಂದರೆ ತನಿಖೆ ಮಾಡಿ. |
| 7. ಔಟ್‌ಪುಟ್ ಸ್ಕೀಮಾದ ನಕಾರಾತ್ಮಕ ಪ್ರಕರಣ | ಇದ್ದಾಗ `--bad-output`, ಎರಡೂ ಪೀರ್‌ಗಳು `"temperature_c": "warm"` ಮತ್ತು ಯಾವುದೇ `conditions`. `CallToolAsync` ಅನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತವೆ; ಎರಡೂ ಯುಗಗಳಲ್ಲಿಯೂ ಅದು ದೋಷವಿಲ್ಲದೆ ಆ ಫಲಿತಾಂಶವನ್ನು ನೀಡುತ್ತದೆ. `TryToolAsync` ಅದನ್ನು `outputSchema` ವಿರುದ್ಧ ಪರಿಶೀಲಿಸಿ, `failed`. | ಎಂದು ವರದಿ ಮಾಡುತ್ತದೆ. ಸರ್ವರ್‌ಗಳು **ಮಾಡಲೇಬೇಕು** ಔಟ್‌ಪುಟ್ ಸ್ಕೀಮಾಕ್ಕೆ ಹೊಂದುವ ರಚನಾತ್ಮಕ ಫಲಿತಾಂಶಗಳನ್ನು ಹಿಂತಿರುಗಿಸಬೇಕು, ಮತ್ತು ಕ್ಲೈಂಟ್‌ಗಳು **ಮಾಡಬೇಕು** ಅವುಗಳನ್ನು ಮಾನ್ಯಗೊಳಿಸಬೇಕು ([ಉಪಕರಣಗಳು](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

ಪ್ರತಿಯೊಂದು ಪರಿಶೀಲನೆಯೂ ಸರಿಯಾದ ಕಾರಣಕ್ಕಾಗಿ ವಿಫಲವಾಗುತ್ತದೆ. ಅನುಮತಿ ಪರಿಶೀಲನೆಯನ್ನು
`RefusePermissionDowngrade` ಮತ್ತು ಸ್ಕೀಮಾ ಪರಿಶೀಲನೆಯನ್ನು ನಿಷ್ಕ್ರಿಯಗೊಳಿಸಿದಾಗ, ಪರಿಶೀಲನೆಗಳು 5 ಮತ್ತು 7
ವಿಫಲವಾದವು ಮತ್ತು ಚಲಾವಣೆ ಕೋಡ್ 1 ನೊಂದಿಗೆ ನಿರ್ಗಮಿಸಿತು:

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## SDK 2.4.1 ಏನು ಮಾಡುತ್ತದೆ

ಈ ವರ್ತನೆಗಳು ಮೇಲಿನ ಚಲಾವಣೆಗಳಿಂದ ಮತ್ತು
[`McpClientImpl.cs` v2.4.1 ರಲ್ಲಿ](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
ಬಂದಿವೆ. ಸ್ವಯಂ-ಪರೀಕ್ಷೆಯು ಪ್ರತಿಯೊಂದನ್ನೂ ದೃಢಪಡಿಸುತ್ತದೆ, ಆದ್ದರಿಂದ ಈ ವರ್ತನೆಗಳನ್ನು ಬದಲಾಯಿಸುವ SDK ಬದಲಾವಣೆಯು
ಚಲಾವಣೆಯನ್ನು ವಿಫಲಗೊಳಿಸುತ್ತದೆ.

- **ಪ್ರೋಬ್‌ನಲ್ಲಿನ ಯಾವುದೇ JSON-RPC ದೋಷವು ಫಾಲ್‌ಬ್ಯಾಕ್‌ಗೆ ಕಾರಣವಾಗುತ್ತದೆ,** ಹೊರತು `-32020`, `-32021`,
  ಮತ್ತು `-32022`
  ([L380-L392](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  ಅದರಲ್ಲಿ `-32010`ಕೂಡ ಸೇರಿದೆ. SDK ಅನುಮತಿ ದೋಷವನ್ನು ವಿಶೇಷವೆಂದು ಪರಿಗಣಿಸುವುದಿಲ್ಲ,
  ಆದ್ದರಿಂದಲೇ ಪ್ರಯೋಗಾಲಯವು `ConnectAsync`.
- **HTTP 400 ಮತ್ತು 404 ಸ್ಥಿತಿಗಳು ಫಾಲ್‌ಬ್ಯಾಕ್ ಆಗುತ್ತವೆ. ಇತರ ಸ್ಥಿತಿಗಳು ಹಾಗೆ ಆಗುವುದಿಲ್ಲ**
  ([L393-L408](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  401 ಅಥವಾ 403 ಸ್ಥಿತಿಗಳು `HttpRequestException`ಎಂದು ತೋರಿಸುತ್ತವೆ; ಆದ್ದರಿಂದ HTTP ಮೂಲಕ SDK
  ಅನುಮತಿ ದೋಷವನ್ನು ಯುಗವೆಂದು ತಪ್ಪಾಗಿ ಓದುವುದನ್ನು ಈಗಾಗಲೇ ನಿರಾಕರಿಸುತ್ತದೆ.
- **ಪ್ರೋಬ್ ಸಮಯಮಿತಿ ಮೀರಿದರೆ ಫಾಲ್‌ಬ್ಯಾಕ್ ಆಗುತ್ತದೆ**
  ([L409-L414](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  ಕ್ಲೈಂಟ್ ಪ್ರೋಬ್‌ಗಾಗಿ `notifications/cancelled` ಅನ್ನೂ ಕಳುಹಿಸುತ್ತದೆ.
- **ಪಿನ್ ಮಾಡಿದ ಕ್ಲೈಂಟ್ ಇನ್ನೂ ಪ್ರೋಬ್ ಮಾಡುತ್ತದೆ,** ನಂತರ ಎಸೆಯುತ್ತದೆ `McpException` ಮೊದಲು
  `initialize`
  ([L437-L449](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  ಪ್ರೋಬ್ ಅನ್ನು
  ನೊಂದಿಗೆ ನಿರಾಕರಿಸಿದಾಗಲೂ, ಸಂದೇಶವು ಸರ್ವರ್ "initialize ಹ್ಯಾಂಡ್‌ಶೇಕ್ ಅಗತ್ಯವಿರುವಂತೆ ಕಾಣುತ್ತದೆ" ಎಂದು ಹೇಳುತ್ತದೆ. ಟ್ರೇಸ್ ಓದಿ `-32010`ನಿಜವಾದ ಕಾರಣವನ್ನು ಕಂಡುಹಿಡಿಯಿರಿ.
  ಖಾಲಿ ಡಿಸ್ಕವರ್ ಫಲಿತಾಂಶವು ಫಾಲ್‌ಬ್ಯಾಕ್ ಸೂಚನೆಯಲ್ಲ
- **ಎಸೆಯುತ್ತದೆ.** `{}` ಏಕೆಂದರೆ ಅಗತ್ಯವಿರುವ
  `JsonException` ಸದಸ್ಯಗಳು ಇಲ್ಲ. ಪಾಠದ `DiscoverResult` stdio ಟೇಬಲ್, "
  ಅಲ್ಲದ ಫಲಿತಾಂಶ" ಅನ್ನು `DiscoverResult`ಲೆಗಸಿ ಎಂದು ಪರಿಗಣಿಸುತ್ತದೆ, ಮತ್ತು Python ಪ್ರಯೋಗಾಲಯವು ಫಾಲ್‌ಬ್ಯಾಕ್ ಆಗುತ್ತದೆ. C
  ಕ್ಲೈಂಟ್ ಬದಲಿಗೆ ಸ್ಪಷ್ಟವಾಗಿ ವಿಫಲವಾಗುತ್ತದೆ.# .
- **ಕ್ಲೈಂಟ್ ಪರಿಶೀಲಿಸುವುದಿಲ್ಲ `structuredContent`.** `CallToolAsync`
  ವಿಷಯವನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ; ಅದು `outputSchema` ಅನ್ನು ದೋಷವಿಲ್ಲದೆ ಮುರಿಯುತ್ತದೆ. ಅದನ್ನು
  ನೀವೇ ಪರಿಶೀಲಿಸಿ, ಹಾಗೆಯೇ `TryToolAsync` ಮಾಡುತ್ತದೆ.
- **stdio ರೀಡರ್ JSON ಅಲ್ಲದ ಸಾಲುಗಳನ್ನು ಕೈಬಿಡುತ್ತದೆ**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  ಅಸಂಬದ್ಧ ವಿಷಯ ಬರೆಯುವ ಸಹಪಾಲುದಾರನೂ ಮೌನವಾಗಿರುವ ಸಹಪಾಲುದಾರನಂತೆಯೇ ಕಾಣುತ್ತಾನೆ, ಮತ್ತು ರೆಕಾರ್ಡರ್
  ಪಾರ್ಸರ್‌ನ ಮೇಲಿನ ಹಂತದಲ್ಲಿರುವುದರಿಂದ ಆ ಸಾಲುಗಳನ್ನು ನೋಡಲಾಗುವುದಿಲ್ಲ.

`SchemaCheck` ನಲ್ಲಿ `LabPolicy.cs` ಪ್ರಯೋಗಾಲಯದ ಸ್ಕೀಮಾಗಳು ಬಳಸುವ ಕೀವರ್ಡ್‌ಗಳನ್ನು ಮಾತ್ರ ಒಳಗೊಂಡಿದೆ:
`type`, `enum`, `required`, `properties`, `items`, ಮತ್ತು `false` ಸ್ಕೀಮಾ.
ಉತ್ಪಾದನಾ ಪರಿಸರದಲ್ಲಿ, ಪೂರ್ಣ JSON Schema 2020-12 ವ್ಯಾಲಿಡೇಟರ್ ಬಳಸಿ.

## ಪರಿಶೀಲಿಸದ

ಈ ಸಂದರ್ಭಗಳನ್ನು ಪರೀಕ್ಷಿಸಿಲ್ಲ, ಆದ್ದರಿಂದ ಈ README ಅವುಗಳ ಬಗ್ಗೆ ಯಾವುದೇ ಹೇಳಿಕೆ ನೀಡುವುದಿಲ್ಲ; ಇದನ್ನು ಹೊರತುಪಡಿಸಿ
SDK ಮೂಲ ಕೋಡ್‌ನಲ್ಲಿ ಹೇಳಿರುವುದನ್ನು:

- **`-32022` ಪರಸ್ಪರ ಹೊಂದುವ ಆವೃತ್ತಿಯೊಂದಿಗೆ, ಅಥವಾ ಪರಸ್ಪರ ಹೊಂದುವ ಆವೃತ್ತಿಯಿಲ್ಲದೆ.** ಸ್ಥಿರಗೊಳಿಸಿದ
  ಸಹಪಾಲುದಾರರು ಕೇವಲ ಒಂದು ಆಧುನಿಕ ಆವೃತ್ತಿಯನ್ನು ಮಾತ್ರ ಬೆಂಬಲಿಸುತ್ತಾರೆ, ಆದ್ದರಿಂದ ಅವರು SDKಯ
  ಮರುಪ್ರಯತ್ನದ ಮಾರ್ಗವನ್ನು ಪ್ರಚೋದಿಸಲಾರರು
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` ಮತ್ತು `-32021` ಪ್ರೋಬ್‌ನಲ್ಲಿ.** ಯಾವುದೇ ಸ್ಥಿರಗೊಳಿಸಿದ ಸಹಪಾಲುದಾರ ಅವುಗಳನ್ನು ಕಳುಹಿಸುವುದಿಲ್ಲ. ಮೂಲ ಕೋಡ್
  ಯಾವುದೇ ಪರ್ಯಾಯವಿಲ್ಲದೆ ಎರಡನ್ನೂ ಮರುಎಸೆಯುತ್ತದೆ
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404, 405, 5xx, ಮರುನಿರ್ದೇಶನಗಳು ಮತ್ತು HTTP ಸಮಯ ಮಿತಿಗಳು.** `http_peer.py` ಮಾತ್ರ
  400, 401 ಮತ್ತು 403 ಪ್ರತಿಕ್ರಿಯೆಗಳನ್ನು ನೀಡುತ್ತದೆ.
- **Linux ಮತ್ತು macOS.** ಸ್ವಯಂ-ಪರೀಕ್ಷೆ Windows ನಲ್ಲಿ ಮಾತ್ರ ಯಶಸ್ವಿಯಾಯಿತು. CI ಇದನ್ನು
  `ubuntu-24.04`ನಲ್ಲಿ ನಡೆಸುತ್ತದೆ; ಈ ಯೋಜನೆಯಲ್ಲಿ ಅದನ್ನು ಇನ್ನೂ ಗಮನಿಸಿಲ್ಲ.
- **ಶೀತ ಪ್ರಾರಂಭಗಳು.** ಪ್ರತಿಕ್ರಿಯಿಸುವ ಸಹಪಾಲುದಾರಗಳಿಗೆ 10 ಸೆಕೆಂಡುಗಳ
  `DiscoverProbeTimeout`ಅವಧಿಯನ್ನು ನೀಡಲಾಗಿದೆ, ಎಂದು [C# ಕಾರ್ಡ್](../../cards/csharp.md) ಸೂಚಿಸುತ್ತದೆ.
  ಭಾರವಿರುವ ಬಿಲ್ಡ್ ಏಜೆಂಟ್‌ನಲ್ಲಿ ಸ್ವಯಂ-ಪರೀಕ್ಷೆಯನ್ನು ಇನ್ನೂ ಅಳೆಯಲಾಗಿಲ್ಲ.
- **OAuth ಮತ್ತು `subscriptions/listen`.** ಇವೆರಡನ್ನೂ ಪ್ರಯೋಗಾಲಯವು ಒಳಗೊಂಡಿಲ್ಲ.

ಗೆ ಹಿಂತಿರುಗಿ [ಪಾಠದ ಅವಲೋಕನ](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->