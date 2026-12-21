# C ಜೊತೆಗೆ ನವೆಂಬರ್ ಪೀರ್ ಅನ್ನು ಮೈಗ್ರೇಟ್ ಮಾಡಿ# SDK

> ಈ ಪಾಠವು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ಅದೇ ಸ್ಥಿರಗೊಳಿಸಿದ ಹಳೆಯ ಮತ್ತು ಹೊಸ MCP ಪೀರ್‌ಗಳನ್ನು ಚಾಲನೆ ಮಾಡಿ;
[Python ಪರಿಹಾರ](../python/README.md) ಅಧಿಕೃತ C# SDK,
`ModelContextProtocol` 2.4.1 ಬಳಸಿ, ಮತ್ತು ಯಾವ ಆವೃತ್ತಿ ಚಾಲನೆಯಾಯಿತು ಎಂಬುದನ್ನು ವೈರ್‌ನಿಂದ ಸಾಬೀತುಪಡಿಸಿ. ಮೊದಲು ಓದಿ
ಈ [ಪಾಠದ ಅವಲೋಕನ](../../README.md) ಮತ್ತು [C# ಕಾರ್ಡ್](../../cards/csharp.md)
ಓದಿ.

ಸ್ವಯಂ-ಪರೀಕ್ಷೆಯು C ಗಾಗಿ ಅದೇ ಪ್ರಶ್ನೆಗಳಿಗೆ ಉತ್ತರಿಸುತ್ತದೆ# Python ಪರೀಕ್ಷೆಗಳು ಉತ್ತರಿಸುವ
ಪ್ರಶ್ನೆಗಳಿಗೆ:

- ಕ್ಲೈಂಟ್ ಹ್ಯಾಂಡ್‌ಶೇಕ್ ಇಲ್ಲದೆ 2026-07-28 ಆವೃತ್ತಿಯನ್ನು ತಲುಪುತ್ತದೆಯೇ `initialize` ?
- ಅನುಮತಿಸಿದಾಗ ಮಾತ್ರ ಅದು 2025-11-25 ಆವೃತ್ತಿಗೆ ಹಿಂತಿರುಗುತ್ತದೆಯೇ?
- ಮೌನವಾಗಿ ಹಳೆಯ ಆವೃತ್ತಿಗೆ ಇಳಿಯುವುದನ್ನು ಸ್ಪಷ್ಟವಾಗಿ ವಿಫಲಗೊಳಿಸುತ್ತದೆಯೇ?
- "ಬೆಂಬಲಿತವಲ್ಲ" ಮತ್ತು "ವಿಫಲವಾಗಿದೆ" ಎಂಬುದನ್ನು ಪ್ರತ್ಯೇಕವಾಗಿರಿಸಲಾಗಿದೆಯೇ?

## ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು

- **.NET SDK 10.0.404.** ಪ್ರಾಜೆಕ್ಟ್ ಗುರಿಯಾಗಿರಿಸುವುದು `net10.0`.
- **Python 3.10 ಅಥವಾ ನಂತರದ ಆವೃತ್ತಿಯನ್ನು** ನಿಮ್ಮ `PATH` ಆಗಿ `python`ನಲ್ಲಿ. CI 3.13.17 ಅನ್ನು ಬಳಸುತ್ತದೆ.
  ಪೀರ್‌ಗಳು Python‌ನ ಪ್ರಮಾಣಿತ ಲೈಬ್ರರಿಯನ್ನು ಮಾತ್ರ ಬಳಸುತ್ತವೆ, ಆದ್ದರಿಂದ ಇನ್‌ಸ್ಟಾಲ್ ಮಾಡಲು ಏನೂ ಇಲ್ಲ
  ಬೇರೆ ಇಂಟರ್ಪ್ರಿಟರ್ ಬಳಸಲು, ಹೊಂದಿಸಿ `PYTHON` ಪರಿಸರ ಚರವನ್ನು,
  ಉದಾಹರಣೆಗೆ `$env:PYTHON = "py"`.

ಏಕೈಕ NuGet ಪ್ಯಾಕೇಜ್ `ModelContextProtocol` 2.4.1. ಇದರ ನಂತರ `dotnet restore`,
ಸ್ವಯಂ-ಪರೀಕ್ಷೆಗೆ ನೆಟ್‌ವರ್ಕ್ ಅಗತ್ಯವಿಲ್ಲ: ಪ್ರತಿಯೊಂದು ಪೀರ್ ನಿಮ್ಮ ಯಂತ್ರದಲ್ಲೇ ಚಾಲನೆಯಾಗುತ್ತದೆ, ಮತ್ತು HTTP
ಪೀರ್ ಇಲ್ಲಿ ಆಲಿಸುತ್ತದೆ `127.0.0.1`.

## ಈ ಫೋಲ್ಡರ್‌ನಲ್ಲಿ ಏನಿದೆ

| ಫೈಲ್ | ಪಾತ್ರ |
| --- | --- |
| `MigrationLab.csproj` | ಕನ್ಸೋಲ್ ಆ್ಯಪ್. ಎಚ್ಚರಿಕೆಗಳನ್ನು ದೋಷಗಳೆಂದು ಪರಿಗಣಿಸುತ್ತದೆ. |
| `Program.cs` | ಪ್ರವೇಶ ಬಿಂದು. ಸ್ವಯಂ-ಪರೀಕ್ಷೆಯನ್ನು ನಡೆಸುತ್ತದೆ. `--trace-dir <folder>` ಪ್ರತಿ ಸನ್ನಿವೇಶಕ್ಕೂ ಒಂದು JSON Lines ಟ್ರೇಸ್ ಕೂಡ ಬರೆಯುತ್ತದೆ. |
| `SelfTest.cs` | ಏಳು ಪರಿಶೀಲನೆಗಳು. ಪ್ರತಿಯೊಂದಕ್ಕೂ `PASS` ಅಥವಾ `FAIL` ಎಂದು ಮುದ್ರಿಸುತ್ತದೆ ಮತ್ತು ಯಾವುದೇ ಪರಿಶೀಲನೆ ವಿಫಲವಾದರೆ ಕೋಡ್ 1 ಜೊತೆ ನಿರ್ಗಮಿಸುತ್ತದೆ. |
| `LabPolicy.cs` | SDK ಮೇಲಿನ ಪ್ರಯೋಗಾಲಯದ ನಿಯಮಗಳು: `ProveRevision`, `RequireModern` ಟ್ರೇಸ್ ಗಾರ್ಡ್, `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`, ಮತ್ತು ಒಂದು ಚಿಕ್ಕ `outputSchema` ಚೆಕ್ಕರ್. |
| `Wire.cs` | ರೆಕಾರ್ಡರ್‌ಗಳು ಮತ್ತು ಪೀರ್ ಲಾಂಚರ್‌ಗಳು. |

ಪೀರ್‌ಗಳ ಪ್ರತಿಗಳನ್ನು ಇಲ್ಲಿ ಇರಿಸಲಾಗಿಲ್ಲ. ಸ್ವಯಂ-ಪರೀಕ್ಷೆಯು ಸ್ಥಿರಗೊಳಿಸಿದ ಪೀರ್‌ಗಳನ್ನು ಇಲ್ಲಿ ಪ್ರಾರಂಭಿಸುತ್ತದೆ
[`../python`](../python/README.md) ಜೊತೆಗೆ `python`ಆದ್ದರಿಂದ ಪ್ರತಿಯೊಂದು ಭಾಷೆಯೂ
ಅದೇ ಬೈಟ್‌ಗಳೊಂದಿಗೆ ಮಾತನಾಡುತ್ತದೆ:

| ಪೀರ್ | ಬಳಕೆ |
| --- | --- |
| `auth_error_peer.py` | ಆಧುನಿಕ ಪೀರ್: ಕಟ್ಟುನಿಟ್ಟಿನ 2026-07-28 ಸರ್ವರ್. ಇದರೊಂದಿಗೆ `WEATHER_TOKEN=let-me-in`, `get_forecast` ಕೆಲಸ ಮಾಡುತ್ತದೆ. ಇದು ಇಲ್ಲದೆ, ಕರೆ ವಿಫಲವಾಗಿ `-32010`. `--guard-discover` ಪರೀಕ್ಷಾ ವಿನಂತಿಯನ್ನೂ ನಿರಾಕರಿಸುತ್ತದೆ. |
| `legacy_peer.py` | ಸ್ಥಿರಗೊಳಿಸಿದ 2025-11-25 ಸರ್ವರ್. `--discover-error` ಅದು ಹೇಗೆ ಉತ್ತರಿಸಬೇಕೆಂದು ನಿರ್ಧರಿಸುತ್ತದೆ `server/discover`. |
| `broken_peer.py` | ಎಂದಿಗೂ ಉತ್ತರಿಸದ ನಿಷ್ಕ್ರಿಯ ಪೀರ್ (`--mode silent`) ಅಥವಾ JSON ಅಲ್ಲದದ್ದನ್ನು ಬರೆಯುತ್ತದೆ (`--mode garbage`). |
| `http_peer.py` | ಸ್ಥಿರಗೊಳಿಸಿದ 2025-11-25 Streamable HTTP ಸರ್ವರ್; ಇದು `server/discover` ಅನ್ನು 400, 401, ಅಥವಾ 403 ಸ್ಥಿತಿಯೊಂದಿಗೆ ಉತ್ತರಿಸುತ್ತದೆ. |

## ಚಾಲನೆ

ರೆಪೊಸಿಟರಿಯ ಮೂಲ ಫೋಲ್ಡರ್‌ನಿಂದ:

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

ನಿರೀಕ್ಷಿತ ಔಟ್‌ಪುಟ್. ಮೊದಲ ಸಾಲು ನಿಮ್ಮ ಯಂತ್ರದಲ್ಲಿನ ಸಂಪೂರ್ಣ ಮಾರ್ಗವನ್ನು ತೋರಿಸುತ್ತದೆ, ಮತ್ತು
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

ಚಾಲನೆಗೆ ಸುಮಾರು 10 ಸೆಕೆಂಡುಗಳು ಬೇಕಾಗುತ್ತವೆ; ಮುಖ್ಯವಾಗಿ Python ಪ್ರಕ್ರಿಯೆಗಳನ್ನು ಪ್ರಾರಂಭಿಸುವುದರಿಂದ. ಪ್ರತಿಯೊಂದು ಕಾಯುವಿಕೆಗೂ
ಮಿತಿ ಇದೆ: ಮೌನ ಪೀರ್‌ಗಳ ಪರೀಕ್ಷಾ ಸಮಯ 0.5 ಸೆಕೆಂಡುಗಳು, ನಿಷ್ಕ್ರಿಯ ಪೀರ್‌ಗಳು
6 ಸೆಕೆಂಡುಗಳೊಳಗೆ ವಿಫಲವಾಗುತ್ತವೆ, ಮತ್ತು ಪ್ರತಿ ಸನ್ನಿವೇಶಕ್ಕೂ 30 ಸೆಕೆಂಡುಗಳ ಗಡುವಿದೆ.

ವೈರ್ ಟ್ರೇಸ್‌ಗಳನ್ನು ಉಳಿಸಿಕೊಳ್ಳಲು, ಫೋಲ್ಡರ್ ಅನ್ನು ಪಾಸ್ ಮಾಡಿ:

```powershell
dotnet run --no-build -- --trace-dir traces
```

ಪ್ರತಿ ಫೈಲ್‌ನಲ್ಲಿ ಪ್ರತಿ ಸಂದೇಶಕ್ಕೆ ಒಂದು JSON ಆಬ್ಜೆಕ್ಟ್ ಇರುತ್ತದೆ; ಅದರಲ್ಲಿ `seq`, `dir`
(`client->server` ಅಥವಾ `server->client`), HTTP ಸನ್ನಿವೇಶಗಳ HTTP ಸ್ಥಿತಿ,
ಮತ್ತು JSON-RPC `message`. C# ಟ್ರೇಸ್‌ಗಳನ್ನು ಕಮಿಟ್ ಮಾಡುವುದಿಲ್ಲ, ಏಕೆಂದರೆ ಪ್ರತಿಯೊಂದು ಚಾಲನೆಯೂ
ಅದೇ ಸಂಗತಿಗಳನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ. ಮುಗಿದ ನಂತರ ಫೋಲ್ಡರ್ ಅಳಿಸಿ.

## ವೈರ್ ಅನ್ನು ಹೇಗೆ ದಾಖಲಿಸಲಾಗುತ್ತದೆ

SDK ನಿಮಗಾಗಿ ವೈರ್ ಲಾಗ್ ಮಾಡುವುದಿಲ್ಲ, ಆದ್ದರಿಂದ ಪ್ರಯೋಗಾಲಯವು ಕ್ಲೈಂಟ್‌ನ ಕೆಳಭಾಗದಲ್ಲಿ ಅದನ್ನು ದಾಖಲಿಸುತ್ತದೆ:

- **stdio.** `RecordingClientTransport` ಅನ್ನು ಸುತ್ತುತ್ತದೆ `StdioClientTransport`. ಇದು
  ಪ್ರತಿಯೊಂದನ್ನೂ ದಾಖಲಿಸುತ್ತದೆ `JsonRpcMessage` ಕ್ಲೈಂಟ್ ಕಳುಹಿಸುವ ಮತ್ತು SDK
  ಮತ್ತೆ ಓದುವ ಪ್ರತಿಯೊಂದು ಸಂದೇಶವನ್ನೂ.
- **HTTP.** `RecordingHandler`, ಒಂದು `DelegatingHandler` ಮೇಲೆ `HttpClient` ಬಳಸುವ
  `HttpClientTransport` ಪ್ರತಿ ವಿನಂತಿಯ ಬಾಡಿ ಮತ್ತು ಪ್ರತಿಕ್ರಿಯೆಯ
  ಸ್ಥಿತಿ ಹಾಗೂ ಬಾಡಿಯನ್ನು ದಾಖಲಿಸುತ್ತದೆ.

`ProveRevision` ನಂತರ ಆ ಸಂದೇಶಗಳನ್ನು ಮಾತ್ರ ಆಧರಿಸಿ ಯುಗವನ್ನು ನಿರ್ಧರಿಸುತ್ತದೆ. ಯಶಸ್ವಿಯಾದ
`initialize` ಪರಂಪರೆಯ ಆವೃತ್ತಿಯನ್ನು ಸಾಬೀತುಪಡಿಸುತ್ತದೆ. ಯಶಸ್ವಿಯಾದ `server/discover`, ಅದರ ನಂತರ ಮಾತ್ರ
ಅನ್ನು ಹೊಂದಿರುವ ವಿನಂತಿಗಳು `io.modelcontextprotocol/protocolVersion` ನಲ್ಲಿ `_meta`,
ಆಧುನಿಕ ಆವೃತ್ತಿಯನ್ನು ಸಾಬೀತುಪಡಿಸುತ್ತವೆ. ಉಳಿದ ಯಾವುದೂ ಸಾಬೀತಾಗಿಲ್ಲ.

ಆಧುನಿಕ ಟ್ರೇಸ್‌ನ ಸಂಕ್ಷಿಪ್ತ ರೂಪ. ಯಾವುದೇ `initialize` ಹೊರಗೆ ಹೋಗುವುದಿಲ್ಲ, ಮತ್ತು ಪ್ರತಿ ವಿನಂತಿಯೂ
ಆವೃತ್ತಿಯನ್ನು ಹೊಂದಿರುತ್ತದೆ:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

ಇದರ ವಿರುದ್ಧದ ಹಿಂತಿರುಗುವ ಟ್ರೇಸ್ `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## ಪ್ರತಿ ಪರಿಶೀಲನೆ ಏನನ್ನು ಸಾಬೀತುಪಡಿಸುತ್ತದೆ

ಇಲ್ಲಿನ ನಿಯಮಗಳು **ದಪ್ಪ ಅಕ್ಷರಗಳಲ್ಲಿ** ನಿರ್ದಿಷ್ಟತೆಯಿಂದ ಉಲ್ಲೇಖಿಸಲಾಗಿದೆ. ಎಂದು ಗುರುತಿಸಲಾದ ಸಾಲುಗಳು *ಪ್ರಯೋಗಾತ್ಮಕ* ಈ ಪ್ರಯೋಗಾಲಯದ
ಎಂಜಿನಿಯರಿಂಗ್ ಆಯ್ಕೆಗಳು; ಅವು ನಿರ್ದಿಷ್ಟತೆಯ ಅವಶ್ಯಕತೆಗಳಲ್ಲ.

| ಪರಿಶೀಲನೆ | ಇದು ಸಾಬೀತುಪಡಿಸುವುದು | ನಿಯಮ |
| --- | --- | --- |
| 1. ಆಧುನಿಕ ಪೀರ್, ಯಾವುದೇ `initialize` | ಇದನ್ನು `ProtocolVersion` ಉಳಿಸಿದಾಗ `null`, ಕ್ಲೈಂಟ್ 2026-07-28 ಆವೃತ್ತಿಯನ್ನು `auth_error_peer.py`ಯೊಂದಿಗೆ ಮಾತುಕತೆ ನಡೆಸುತ್ತದೆ. ವೈರ್ ನಿಖರವಾಗಿ `server/discover`, `tools/list`, `tools/call`ಆಗಿರುತ್ತದೆ. ಪ್ರತಿ ವಿನಂತಿಯೂ ಆವೃತ್ತಿಯನ್ನು ಇದರಲ್ಲಿ ಹೊಂದಿರುತ್ತದೆ `_meta`. `structuredContent` ಇದು `outputSchema`ಗೆ ಹೊಂದಿಕೆಯಾಗುತ್ತದೆ, ಮತ್ತು `RequireModern` ಯಶಸ್ವಿಯಾಗುತ್ತದೆ. | ಎರಡೂ ಯುಗಗಳನ್ನು ಬೆಂಬಲಿಸುವ ಕ್ಲೈಂಟ್ **ಮಾಡಬೇಕು** ಇದರೊಂದಿಗೆ ಪರೀಕ್ಷಾ ವಿನಂತಿ ಕಳುಹಿಸಬೇಕು `server/discover` ಬೇರೆ ಯಾವುದೇ ವಿನಂತಿಗೂ ಮೊದಲು ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 2. ಹಳೆಯ ಪೀರ್‌ಗೆ ಹಿಂತಿರುಗುತ್ತದೆ | `-32601`, `-32602`, ಮತ್ತು `-32000` ಪರೀಕ್ಷಾ ವಿನಂತಿಗೆ ಬಂದ ಪ್ರತಿಕ್ರಿಯೆಗಳು ಎರಡೂ `initialize`. `NegotiatedProtocolVersion` ಗೆ ದಾರಿ ಮಾಡಿಕೊಡುತ್ತವೆ `2025-11-25`, `get_forecast` ಇನ್ನೂ ಕೆಲಸ ಮಾಡುತ್ತದೆ, `ProveRevision` ಪರಂಪರೆಯ ಆವೃತ್ತಿ ಎಂದು ಸೂಚಿಸುತ್ತದೆ, ಮತ್ತು `RequireModern` ಎಸೆಯುತ್ತದೆ `SilentDowngradeException`ಖಾಲಿ `{}` ಹುಡುಕಾಟದ ಫಲಿತಾಂಶವು `JsonException` ಅನ್ನು ಕಳುಹಿಸದೆ ಎಸೆಯುತ್ತದೆ `initialize`. | ಹಿಂತಿರುಗುವಿಕೆ **ಬಾರದು** ಒಂದೇ ನಿರ್ದಿಷ್ಟ ದೋಷ ಕೋಡ್‌ಗೆ ಅವಲಂಬಿತವಾಗಿರಬಾರದು ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 3. ನಿಗದಿತ ಕ್ಲೈಂಟ್ ಹಳೆಯ ಆವೃತ್ತಿಗೆ ಇಳಿಯುವುದನ್ನು ನಿರಾಕರಿಸುತ್ತದೆ | ಇದನ್ನು `ProtocolVersion = "2026-07-28"`ಇಟ್ಟಾಗ, ಕ್ಲೈಂಟ್ `McpException` ("ಕೋರಿದ ಪ್ರೋಟೋಕಾಲ್ ಆವೃತ್ತಿ '2026-07-28' ಅನ್ನು ಬೆಂಬಲಿಸುವುದಿಲ್ಲ") ಪರೀಕ್ಷಾ ವಿನಂತಿಯ ನಂತರ ಮತ್ತು `initialize`ಗೆ ಮೊದಲು ಎಸೆಯುತ್ತದೆ. ವೈರ್‌ನಲ್ಲಿ ಕೇವಲ `server/discover`ಇರುತ್ತದೆ, ಮತ್ತು ಸಾಬೀತು ಅಪೂರ್ಣವಾಗಿರುತ್ತದೆ. | ಆಧುನಿಕ-ಮಾತ್ರ ಕ್ಲೈಂಟ್ **ಮಾಡಬೇಕು** ಮೊದಲು ಪರೀಕ್ಷಾ ವಿನಂತಿ ಕಳುಹಿಸಬೇಕು; ಇದರಿಂದ ಅದು ನಿರ್ದಿಷ್ಟವಾಗಿ ವಿಫಲವಾಗುತ್ತದೆ ಮತ್ತು "ಬಳಕೆದಾರರಿಗೆ ಕ್ರಮ ಕೈಗೊಳ್ಳಬಹುದಾದ ದೋಷವನ್ನು ತೋರಿಸುತ್ತದೆ" ([ಆವೃತ್ತಿ ನಿರ್ವಹಣೆ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| 4. ಮೌನ ಮತ್ತು ನಿಷ್ಕ್ರಿಯ ಪೀರ್‌ಗಳ ಕಾಯುವಿಕೆಗೆ ಮಿತಿ ಇದೆ | ಪರೀಕ್ಷಾ ವಿನಂತಿಯನ್ನು ನಿರ್ಲಕ್ಷಿಸುವ ಪೀರ್‌ಗೆ `notifications/cancelled` 0.5 ಸೆಕೆಂಡಿನ `DiscoverProbeTimeout`ನಂತರ ಬರುತ್ತದೆ, ನಂತರ `initialize`ಬರುತ್ತದೆ, ಮತ್ತು 2025-11-25 ಆವೃತ್ತಿಯಲ್ಲೇ ಕೊನೆಗೊಳ್ಳುತ್ತದೆ. ನಿಗದಿತವಾಗಿದ್ದರೆ, ಅದೇ ಪೀರ್ `McpException`ಎಂಬ ದೋಷದೊಂದಿಗೆ ವಿಫಲವಾಗುತ್ತದೆ. ನಿಷ್ಕ್ರಿಯ ಪೀರ್—ಮೌನವಾಗಿದ್ದರೂ ಅಥವಾ ಅರ್ಥಹೀನ ವಿಷಯ ಬರೆದರೂ— `TimeoutException` 6 ಸೆಕೆಂಡುಗಳೊಳಗೆ ವಿಫಲವಾಗುತ್ತದೆ, ಮತ್ತು ಅದರ ಟ್ರೇಸ್ ಸಾಬೀತಾಗದ ಸ್ಥಿತಿಯಲ್ಲೇ ಉಳಿಯುತ್ತದೆ. | ಪರಂಪರೆಯ ಸರ್ವರ್‌ಗಳು "ಅನುಷ್ಠಾನ-ನಿರ್ಧರಿತ ದೋಷಗಳನ್ನು ನೀಡುತ್ತವೆ (ಸಾಮಾನ್ಯವಾಗಿ `-32601` ಅಥವಾ `-32602`) ಅಥವಾ ಯಾವುದೇ ಉತ್ತರ ನೀಡುವುದಿಲ್ಲ" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). 6 ಸೆಕೆಂಡುಗಳ ಮಿತಿಯು *ಪ್ರಯೋಗಾತ್ಮಕ*. |
| 5. ದೃಢೀಕರಣವು ಯುಗವನ್ನು ಎಂದಿಗೂ ಆಯ್ಕೆಮಾಡುವುದಿಲ್ಲ | HTTP ಮೂಲಕ, ಪರೀಕ್ಷಾ ವಿನಂತಿಗೆ 401 ಮತ್ತು 403 ಬಂದರೆ `HttpRequestException`ಎಸೆಯುತ್ತದೆ, ಮತ್ತು `server/discover` ಮಾತ್ರ ಹೊರಗೆ ಹೋಗುತ್ತದೆ. ಖಾಲಿ 400 ಬಂದರೆ 2025-11-25 ಆವೃತ್ತಿಗೆ ಹಿಂತಿರುಗುತ್ತದೆ; ನಿಗದಿತ ಕ್ಲೈಂಟ್ ಅದನ್ನು ನಿರಾಕರಿಸುತ್ತದೆ. stdio ಮೂಲಕ, SDK ಒಂದು `-32010` ಪರೀಕ್ಷಾ ವಿನಂತಿಗೆ `initialize`. `LabPolicy.ConnectAsync` ಅನ್ನು ಕಳುಹಿಸಿ ತಡೆಯುತ್ತದೆ; ಅದು `initialize` ವೈರ್ ತಲುಪುವ ಮೊದಲು, ಮತ್ತು ಇನ್ನೂ ಒಂದು `-32601` ಪೀರ್‌ಗೆ ಹಿಂತಿರುಗಲು ಅವಕಾಶ ನೀಡುತ್ತದೆ. | ಎರಡು ಯುಗಗಳನ್ನು ಬೆಂಬಲಿಸುವ ಕ್ಲೈಂಟ್ **ಮಾಡಬಹುದು** ಮೊದಲು ಆಧುನಿಕ ವಿನಂತಿಯನ್ನು ಪ್ರಯತ್ನಿಸಬಹುದು; ಮತ್ತು `400 Bad Request` ಅದು **ಮಾಡಬೇಕು** ಬಾಡಿಯನ್ನು ಪರಿಶೀಲಿಸಬೇಕು ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). 401 ಮತ್ತು 403 ಪ್ರತಿಕ್ರಿಯೆಗಳು ಇದರಿಂದ ಬರುತ್ತವೆ [ಅಧಿಕಾರೀಕರಣದಿಂದ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), ಆವೃತ್ತಿ ನಿರ್ವಹಣೆಯಿಂದಲ್ಲ. ನಂತರ ಹಿಂತಿರುಗುವುದನ್ನು ನಿರಾಕರಿಸುವುದು `-32010` ಆಗಿದೆ *ಪ್ರಯೋಗಾತ್ಮಕ*: ಇದು ನಿರ್ದಿಷ್ಟತೆಯ ಅಕ್ಷರಶಃ ಅರ್ಥದಿಂದ ಈ ಪ್ರಯೋಗಾಲಯವು ಉದ್ದೇಶಪೂರ್ವಕವಾಗಿ ಭಿನ್ನವಾಗಿರುವ ವಿಧಾನ. |
| 6. ಬೆಂಬಲಿತವಲ್ಲ ಎಂಬುದು ವಿಫಲವಾಗಿದೆ ಎಂದಲ್ಲ | ಹಳೆಯ ಪೀರ್ ವಿರುದ್ಧ, `resources` ಬೆಂಬಲಿತವಲ್ಲ; ಏಕೆಂದರೆ `ServerCapabilities.Resources` ಆಗಿದೆ `null`, ಮತ್ತು ಯಾವುದೇ `resources/list` ಹೊರಗೆ ಹೋಗುವುದಿಲ್ಲ. `get_alerts` ಬೆಂಬಲಿತವಲ್ಲ; ಏಕೆಂದರೆ `tools/list` ಅದನ್ನು ಒಳಗೊಂಡಿಲ್ಲ, ಮತ್ತು ಯಾವುದೇ `tools/call` ಹೊರಗೆ ಹೋಗುವುದಿಲ್ಲ. ಒಂದು `get_forecast` ಟೋಕನ್ ಇಲ್ಲದ ಕರೆ `-32010`ಯೊಂದಿಗೆ ವಿಫಲವಾಗುತ್ತದೆ, ಮತ್ತು ಕ್ಲೈಂಟ್ ಯಾವುದೇ `initialize`. | *ಇಲ್ಲದೆ 2026-07-28 ಆವೃತ್ತಿಯಲ್ಲೇ ಉಳಿಯುತ್ತದೆ.* ಪ್ರಯೋಗಾತ್ಮಕವಾಗಿ |
| 7. ಔಟ್‌ಪುಟ್ ಸ್ಕೀಮಾದ ನಕಾರಾತ್ಮಕ ಪರೀಕ್ಷೆ | ಇದನ್ನು `--bad-output`ಇಟ್ಟಾಗ, ಎರಡೂ ಪೀರ್‌ಗಳು `"temperature_c": "warm"` ಅನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತವೆ ಮತ್ತು ಯಾವುದೇ `conditions`. `CallToolAsync` ದೋಷವಿಲ್ಲದೆ ಎರಡೂ ಯುಗಗಳಲ್ಲೂ ಆ ಫಲಿತಾಂಶವನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ. `TryToolAsync` ಅದನ್ನು `outputSchema` ವಿರುದ್ಧ ಪರಿಶೀಲಿಸಿ `failed`. | ಎಂದು ವರದಿ ಮಾಡುತ್ತದೆ. ಸರ್ವರ್‌ಗಳು **ಕಡ್ಡಾಯವಾಗಿ** ಔಟ್‌ಪುಟ್ ಸ್ಕೀಮಾಗೆ ಹೊಂದುವ ರಚನಾತ್ಮಕ ಫಲಿತಾಂಶಗಳನ್ನು ಹಿಂತಿರುಗಿಸಬೇಕು, ಮತ್ತು ಕ್ಲೈಂಟ್‌ಗಳು **ಮಾಡಬೇಕು** ಅವುಗಳನ್ನು ಪರಿಶೀಲಿಸಬೇಕು ([ಟೂಲ್‌ಗಳು](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

ಪ್ರತಿ ಪರಿಶೀಲನೆಯೂ ಸರಿಯಾದ ಕಾರಣಕ್ಕೆ ವಿಫಲವಾಗುತ್ತದೆ. ಇದರಲ್ಲಿನ ಅನುಮತಿ ಪರಿಶೀಲನೆ
`RefusePermissionDowngrade` ಮತ್ತು ಸ್ಕೀಮಾ ಪರಿಶೀಲನೆಯನ್ನು ನಿಷ್ಕ್ರಿಯಗೊಳಿಸಿದಾಗ, 5 ಮತ್ತು 7ನೇ ಪರಿಶೀಲನೆಗಳು
ವಿಫಲವಾದವು ಮತ್ತು ಚಾಲನೆ ಕೋಡ್ 1 ಜೊತೆ ನಿರ್ಗಮಿಸಿತು:

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## SDK 2.4.1 ಏನು ಮಾಡುತ್ತದೆ

ಈ ವರ್ತನೆಗಳು ಮೇಲಿನ ಚಾಲನೆಗಳಿಂದಲೂ,
[`McpClientImpl.cs` v2.4.1 ನಲ್ಲಿನ](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
ನಿಂದಲೂ ಬರುತ್ತವೆ. ಸ್ವಯಂ-ಪರೀಕ್ಷೆಯು ಪ್ರತಿಯೊಂದನ್ನೂ ಪರಿಶೀಲಿಸುತ್ತದೆ; ಆದ್ದರಿಂದ ಇವುಗಳನ್ನು ಬದಲಾಯಿಸುವ SDK ಬದಲಾವಣೆಯು
ಚಾಲನೆಯನ್ನು ವಿಫಲಗೊಳಿಸುತ್ತದೆ.

- **ಪರೀಕ್ಷಾ ವಿನಂತಿಗೆ ಬಂದ ಯಾವುದೇ JSON-RPC ದೋಷವು ಹಿಂತಿರುಗುವಂತೆ ಮಾಡುತ್ತದೆ,** ಇವುಗಳನ್ನು ಹೊರತುಪಡಿಸಿ `-32020`, `-32021`,
  ಮತ್ತು `-32022`
  ([L380-L392](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  ಅದರಲ್ಲಿ ಇದು ಕೂಡ ಸೇರಿದೆ `-32010`. SDK ಅನುಮತಿ ದೋಷವನ್ನು ವಿಶೇಷವೆಂದು ಪರಿಗಣಿಸುವುದಿಲ್ಲ,
  ಅದಕ್ಕಾಗಿಯೇ ಪ್ರಯೋಗಾಲಯವು ಸುತ್ತುತ್ತದೆ `ConnectAsync`.
- **HTTP 400 ಮತ್ತು 404 ಸ್ಥಿತಿಗಳು ಹಿಂತಿರುಗುವಂತೆ ಮಾಡುತ್ತವೆ. ಇತರ ಸ್ಥಿತಿಗಳು ಹಾಗೆ ಮಾಡುವುದಿಲ್ಲ**
  ([L393-L408](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  401 ಅಥವಾ 403 ಬಂದರೆ `HttpRequestException`ಎಂದು ತೋರಿಸುತ್ತದೆ; ಆದ್ದರಿಂದ HTTP ಮೂಲಕ SDK
  ಅನುಮತಿ ದೋಷವನ್ನು ಯುಗವೆಂದು ತಪ್ಪಾಗಿ ಓದುವುದನ್ನು ಈಗಾಗಲೇ ನಿರಾಕರಿಸುತ್ತದೆ.
- **ಪರೀಕ್ಷಾ ವಿನಂತಿಯ ಸಮಯ ಮೀರಿದರೆ ಹಿಂತಿರುಗುತ್ತದೆ**
  ([L409-L414](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  ಕ್ಲೈಂಟ್ ಕೂಡ ಕಳುಹಿಸುತ್ತದೆ `notifications/cancelled` ಪರೀಕ್ಷಾ ವಿನಂತಿಗೆ.
- **ನಿಗದಿತ ಕ್ಲೈಂಟ್ ಇನ್ನೂ ಪರೀಕ್ಷಾ ವಿನಂತಿ ಕಳುಹಿಸುತ್ತದೆ,** ನಂತರ ಎಸೆಯುತ್ತದೆ `McpException` ಮೊದಲು
  `initialize`
  ([L437-L449](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  ಸಂದೇಶದಲ್ಲಿ ಸರ್ವರ್ "initialize ಹ್ಯಾಂಡ್‌ಶೇಕ್ ಅಗತ್ಯವಿರುವಂತೆ ಕಾಣುತ್ತದೆ" ಎಂದು ಹೇಳುತ್ತದೆ,
  ಪರೀಕ್ಷಾ ವಿನಂತಿಯನ್ನು `-32010`ನೊಂದಿಗೆ ನಿರಾಕರಿಸಿದ್ದರೂ ಸಹ. ಕಂಡುಹಿಡಿಯಲು ಟ್ರೇಸ್ ಓದಿ
  ನಿಜವಾದ ಕಾರಣ.
- **ಖಾಲಿ ಹುಡುಕಾಟದ ಫಲಿತಾಂಶವು ಹಿಂತಿರುಗುವ ಸೂಚನೆಯಲ್ಲ.** `{}` ಎಸೆಯುತ್ತದೆ
  `JsonException` ಅಗತ್ಯವಿರುವ `DiscoverResult` ಸದಸ್ಯಗಳು ಇಲ್ಲದಿರುವುದರಿಂದ. ಪಾಠದ
  stdio ಪಟ್ಟಿಯು "ಇಲ್ಲದ ಫಲಿತಾಂಶವನ್ನು `DiscoverResult`" ಎಂದು ಪರಿಗಣಿಸುತ್ತದೆ
  ಪರಂಪರೆಯದ್ದು; Python ಪ್ರಯೋಗಾಲಯವು ಹಿಂತಿರುಗುತ್ತದೆ. C# ಕ್ಲೈಂಟ್ ಬದಲಿಗೆ ಸ್ಪಷ್ಟವಾಗಿ ವಿಫಲಗೊಳ್ಳುತ್ತದೆ.
- **ಕ್ಲೈಂಟ್ ಮಾನ್ಯಗೊಳಿಸುವುದಿಲ್ಲ `structuredContent`.** `CallToolAsync`
  ಅನ್ನು ಉಲ್ಲಂಘಿಸುವ ವಿಷಯವನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ `outputSchema` ದೋಷವಿಲ್ಲದೆ. ಅದನ್ನು
  ನೀವೇ ಮಾನ್ಯಗೊಳಿಸಿ, ಏಕೆಂದರೆ `TryToolAsync` ಮಾಡುತ್ತದೆ.
- **JSON ಅಲ್ಲದ ಸಾಲುಗಳನ್ನು stdio ರೀಡರ್ ಕೈಬಿಡುತ್ತದೆ**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  ಅಸಂಬದ್ಧ ವಿಷಯವನ್ನು ಬರೆಯುವ ಪೀರ್ ಮತ್ತು ಮೌನವಾಗಿರುವ ಪೀರ್ ಒಂದೇ ರೀತಿ ಕಾಣುತ್ತವೆ, ಮತ್ತು ರೆಕಾರ್ಡರ್
  ಪಾರ್ಸರ್‌ನ ಮೇಲಿನ ಪದರದಲ್ಲಿ ಇರುವುದರಿಂದ ಆ ಸಾಲುಗಳನ್ನು ನೋಡಲಾಗುವುದಿಲ್ಲ.

`SchemaCheck` ನಲ್ಲಿ `LabPolicy.cs` ಪ್ರಯೋಗಾಲಯದ ಸ್ಕೀಮಾಗಳು ಬಳಸುವ ಕೀವರ್ಡ್‌ಗಳನ್ನು ಮಾತ್ರ ಒಳಗೊಂಡಿದೆ:
`type`, `enum`, `required`, `properties`, `items`, ಮತ್ತು `false` ಸ್ಕೀಮಾವನ್ನು. ಇದರಲ್ಲಿ
ಉತ್ಪಾದನಾ ಪರಿಸರದಲ್ಲಿ, ಪೂರ್ಣ JSON Schema 2020-12 ಮಾನ್ಯಕವನ್ನು ಬಳಸಿ.

## ಪರಿಶೀಲಿಸದವು

ಈ ಸಂದರ್ಭಗಳನ್ನು ಪರೀಕ್ಷಿಸಲಾಗಿಲ್ಲ; ಆದ್ದರಿಂದ ಈ README ಅವುಗಳ ಬಗ್ಗೆ ಯಾವುದೇ ಹೇಳಿಕೆ ನೀಡುವುದಿಲ್ಲ, ಅದನ್ನು ಹೊರತುಪಡಿಸಿ
SDK ಮೂಲ ಕೋಡ್ ಹೇಳುವುದನ್ನು:

- **`-32022` ಪರಸ್ಪರ ಹೊಂದುವ ಆವೃತ್ತಿಯೊಂದಿಗೆ, ಅಥವಾ ಪರಸ್ಪರ ಹೊಂದುವ ಆವೃತ್ತಿಯೇ ಇಲ್ಲದಿರುವಾಗ.** ಸ್ಥಿರಗೊಳಿಸಿದ
  ಪೀರ್‌ಗಳು ಒಂದೇ ಆಧುನಿಕ ಆವೃತ್ತಿಯನ್ನು ಮಾತ್ರ ಬೆಂಬಲಿಸುತ್ತವೆ, ಆದ್ದರಿಂದ ಅವು SDKಯ
  ಮರುಪ್ರಯತ್ನ ಮಾರ್ಗವನ್ನು ಪ್ರಚೋದಿಸಲಾರವು
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` ಮತ್ತು `-32021` ಪ್ರೋಬ್‌ನಲ್ಲಿ.** ಯಾವುದೇ ಸ್ಥಿರಗೊಳಿಸಿದ ಪೀರ್ ಅವುಗಳನ್ನು ಕಳುಹಿಸುವುದಿಲ್ಲ. ಮೂಲ ಕೋಡ್
  ಯಾವುದೇ ಪರ್ಯಾಯವಿಲ್ಲದೆ ಎರಡನ್ನೂ ಮರುಎಸೆಯುತ್ತದೆ
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404, 405, 5xx, ಮರುನಿರ್ದೇಶನಗಳು ಮತ್ತು HTTP ಕಾಲಮಿತಿಗಳು.** `http_peer.py` ಮಾತ್ರ
  400, 401 ಮತ್ತು 403ಗಳಿಗೆ ಪ್ರತಿಕ್ರಿಯಿಸುತ್ತದೆ.
- **Linux ಮತ್ತು macOS.** ಸ್ವಯಂ-ಪರೀಕ್ಷೆ Windows ನಲ್ಲಿ ಮಾತ್ರ ಉತ್ತೀರ್ಣವಾಯಿತು. CI ಇದನ್ನು ನಡೆಸುವುದು
  `ubuntu-24.04`, ಈ ಯೋಜನೆಗೆ ಸಂಬಂಧಿಸಿದಂತೆ ಇದನ್ನು ಇನ್ನೂ ಗಮನಿಸಿಲ್ಲ.
- **ಕೋಲ್ಡ್ ಸ್ಟಾರ್ಟ್‌ಗಳು.** ಪ್ರತಿಕ್ರಿಯಿಸುವ ಪೀರ್‌ಗಳಿಗೆ 10-ಸೆಕೆಂಡಿನ
  `DiscoverProbeTimeout`ಕಾಲಮಿತಿಯನ್ನು ನೀಡಲಾಗಿದೆ, ಇದನ್ನು [C# ಕಾರ್ಡ್](../../cards/csharp.md) ಸೂಚಿಸುವಂತೆ.
  ಲೋಡ್‌ನಲ್ಲಿರುವ ಬಿಲ್ಡ್ ಏಜೆಂಟ್‌ನಲ್ಲಿ ಸ್ವಯಂ-ಪರೀಕ್ಷೆಯನ್ನು ಇನ್ನೂ ಅಳೆಯಲಾಗಿಲ್ಲ.
- **OAuth ಮತ್ತು `subscriptions/listen`.** ಪ್ರಯೋಗಾಲಯವು ಈ ಎರಡರಲ್ಲಿ ಯಾವುದನ್ನೂ ಒಳಗೊಂಡಿಲ್ಲ.

ಹಿಂತಿರುಗಿ [ಪಾಠದ ಅವಲೋಕನಕ್ಕೆ](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->