# Migrate November peer wit di C# SDK

> Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Run di same frozen old and new MCP peers wey
[Python solution](../python/README.md) dey use wit di official C# SDK,
`ModelContextProtocol` 2.4.1, and prove from di wire which revision run. Read
di [lesson overview](../../README.md) and di [C# card](../../cards/csharp.md)
first.

Di self-test dey answer di same questions for C# wey di Python tests dey answer
for Python:

- Client fit reach 2026-07-28 without `initialize` handshake?
- E fit fall back to 2025-11-25 only wen you allow am?
- Silent downgrade dey fail loudly?
- E dey separate "unsupported" from "failed"?

## Wetin you need first

- **.NET SDK 10.0.404.** Di project dey target `net10.0`.
- **Python 3.10 or newer** for your `PATH` as `python`. CI dey use 3.13.17. Di
  peers dey use Python standard library only, so you no get anything to install
  wit pip. To use another interpreter, set di `PYTHON` environment variable,
  for example `$env:PYTHON = "py"`.

Di only NuGet package na `ModelContextProtocol` 2.4.1. After `dotnet restore`,
di self-test no need network: every peer dey run for your machine, and di HTTP
peer dey listen for `127.0.0.1`.

## Wetin dey inside dis folder

| File | Wetin e do |
| --- | --- |
| `MigrationLab.csproj` | Console app. E dey treat warnings as errors. |
| `Program.cs` | Entry point. E dey run di self-test. `--trace-dir <folder>` e dey also write one JSON Lines trace for each scenario. |
| `SelfTest.cs` | Di seven checks. E dey print `PASS` or `FAIL` for each one, and e dey exit wit code 1 if any check fail. |
| `LabPolicy.cs` | Di lab rules wey dey on top di SDK: `ProveRevision`, di `RequireModern` trace guard, `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`, and one small `outputSchema` checker. |
| `Wire.cs` | Di recorders and di peer launchers. |

Dem no copy di peers. Di self-test dey start di frozen peers inside
[`../python`](../python/README.md) wit `python`, so every language dey talk
di same bytes:

| Peer | Wetin dem use am for |
| --- | --- |
| `auth_error_peer.py` | Di modern peer: strict 2026-07-28 server. Wit `WEATHER_TOKEN=let-me-in`, `get_forecast` e dey work. Without am, di call dey fail wit `-32010`. `--guard-discover` e dey refuse di probe too. |
| `legacy_peer.py` | One frozen 2025-11-25 server. `--discover-error` dey choose how e go answer `server/discover`. |
| `broken_peer.py` | One dead peer wey no dey answer (`--mode silent`) or write non-JSON (`--mode garbage`). |
| `http_peer.py` | One frozen 2025-11-25 Streamable HTTP server wey dey answer `server/discover` wit 400, 401, or 403. |

## Run am

From di repository root:

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Wetin you suppose see. Di first line dey show di full path for your machine, and di
times dey change:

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

Di run dey take about 10 seconds, mostly to start Python processes. Every wait
get limit: silent peers get 0.5-second probe timeout, dead peers dey fail
within 6 seconds, and each scenario get 30-second deadline.

To keep di wire traces, pass one folder:

```powershell
dotnet run --no-build -- --trace-dir traces
```

Each file get one JSON object for each message, wit `seq`, `dir`
(`client->server` or `server->client`), di HTTP status for HTTP scenarios,
and di JSON-RPC `message`. Di C# traces no dey committed, because every run
dey check di same facts. Delete di folder wen you don finish.

## How dem dey record di wire

Di SDK no dey log di wire for you, so di lab dey record am below di client:

- **stdio.** `RecordingClientTransport` dey wrap `StdioClientTransport`. E
  dey record every `JsonRpcMessage` wey di client send and every message wey di SDK
  read back.
- **HTTP.** `RecordingHandler`, one `DelegatingHandler` for di `HttpClient` wey e
  `HttpClientTransport` dey use, dey record each request body and di response
  status and body.

`ProveRevision` then e dey decide di era from those messages alone. One successful
`initialize` dey prove legacy. One successful `server/discover`, followed only by
requests wey carry `io.modelcontextprotocol/protocolVersion` inside `_meta`,
dey prove say na modern. Anything else no get proof.

Di modern trace, shortened. No `initialize` dey go out, and every request
dey carry di version:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

Di fallback trace against `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## Wetin each check dey prove

Rules for **bold** dey quote di specification. Rows wey get label *practice* na dis
lab engineering choices, dem no be spec requirements.

| Check | Wetin e dey prove | Rule |
| --- | --- | --- |
| 1. Modern peer, no `initialize` | Wit `ProtocolVersion` still `null`, di client dey negotiate 2026-07-28 wit `auth_error_peer.py`. Di wire na exactly `server/discover`, `tools/list`, `tools/call`. Every request dey carry di version inside `_meta`. `structuredContent` dey match di `outputSchema`, and `RequireModern` dey pass. | Client wey dey support both eras **SHOULD** probe wit `server/discover` before any other request ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 2. Old peer dey fall back | `-32601`, `-32602`, and `-32000` for di probe, each one dey make `initialize`. `NegotiatedProtocolVersion` dey `2025-11-25`, `get_forecast` still dey work, `ProveRevision` dey show legacy, and `RequireModern` dey throw `SilentDowngradeException`. Empty `{}` discover result dey throw `JsonException` and e no send `initialize`. | Di fallback **MUST NOT** depend on one specific error code ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 3. Pinned client dey refuse di downgrade | Wit `ProtocolVersion = "2026-07-28"`, di client dey throw `McpException` ("no support di requested protocol version '2026-07-28'") after di probe and before `initialize`. Di wire get only `server/discover`, and no get proof. | Modern-only client **SHOULD** probe first so e go fail predictably and "show di user an actionable error" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| 4. Silent and dead peers dey get time limit | Peer wey ignore di probe dey get `notifications/cancelled` after di 0.5-second `DiscoverProbeTimeout`, then `initialize`, and e dey end for 2025-11-25. If pinned, di same peer dey fail wit `McpException`. Dead peer, whether e silent or dey write rubbish, dey fail wit `TimeoutException` within 6 seconds, and e trace no get proof. | Legacy servers dey answer wit "implementation-defined errors, (wey common dey `-32601` or `-32602`) or dem no answer at all" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). Di 6-second limit na *practice*. |
| 5. Auth no dey choose era | Over HTTP, 401 and 403 for di probe dey throw `HttpRequestException`, and na only `server/discover` dey go out. Empty 400 dey fall back to 2025-11-25, and pinned client dey refuse am. Over stdio, di SDK dey answer one `-32010` probe by sending `initialize`. `LabPolicy.ConnectAsync` blocks wey `initialize` before e reach di wire, and still allow `-32601` peer to fall back. | Client wey dey support both eras **MAY** try modern request first, and wen e get `400 Bad Request` e **SHOULD** check di body ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). 401 and 403 dey come from [authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), no be versioning. Refusing to fall back after `-32010` na *practice*: di deliberate way wey dis lab dey move away from di exact wording of di spec. |
| 6. Unsupported no be failed | Against di old peer, `resources` no dey supported because `ServerCapabilities.Resources` na `null`, and no `resources/list` dey go out. `get_alerts` no dey supported because `tools/list` no include am, and no `tools/call` dey go out. One `get_forecast` call without di token dey fail wit `-32010`, and di client dey stay for 2026-07-28 wit no `initialize`. | *Practice.* Unsupported mean say choose another path. Failed mean say investigate. |
| 7. Negative case for output schema | Wit `--bad-output`, both peers dey return `"temperature_c": "warm"` and no `conditions`. `CallToolAsync` dey return dat result without error for both eras. `TryToolAsync` dey check am against di `outputSchema` and dey report `failed`. | Servers **MUST** return structured results wey follow di output schema, and clients **SHOULD** validate dem ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

Each check dey fail for di correct reason. Wen dem disable permission check for
`RefusePermissionDowngrade` and di schema check, checks 5 and 7
fail and di run dey exit wit code 1:

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## Wetin SDK 2.4.1 dey do

Dis behaviors dey come from di runs above and from
[`McpClientImpl.cs` for v2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
Di self-test dey assert each one, so if SDK change alters dem, di
run go fail.

- **Any JSON-RPC error for di probe dey trigger fallback,** except `-32020`, `-32021`,
  and `-32022`
  ([L380-L392](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  Dis one include `-32010`. Di SDK no dey treat permission error as special,
  na why di lab dey wrap `ConnectAsync`.
- **HTTP 400 and 404 dey trigger fallback. Other statuses no dey**
  ([L393-L408](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  401 or 403 dey show as `HttpRequestException`, so for HTTP di SDK
  already dey refuse to read permission error as era.
- **Probe timeout dey trigger fallback**
  ([L409-L414](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  Di client dey also send `notifications/cancelled` for di probe.
- **Pinned client still dey probe,** then e dey throw `McpException` before
  `initialize`
  ([L437-L449](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  Di message dey say server "seem to need di initialize handshake",
  even wen dem refuse di probe wit `-32010`. Read di trace to find di
  real cause.
- **Empty discover result no be fallback signal.** `{}` dey throw
  `JsonException` because required `DiscoverResult` members no dey there. Di
  lesson stdio table dey treat "result wey no be a `DiscoverResult`" as
  legacy, and di Python lab dey fall back. Di C# client dey fail loudly instead.
- **Di client no dey validate `structuredContent`.** `CallToolAsync`
  dey return content wey dey break di `outputSchema` witout any error. Validate am
  by yourself, just as `TryToolAsync` dey do.
- **Di stdio reader dey drop lines wey no be JSON**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  Peer wey dey write nonsense dey look like one wey no talk at all, and di recorder
  no fit see those lines because e dey above di parser.

`SchemaCheck` for `LabPolicy.cs` dey cover only di keywords wey di lab schemas dey use:
`type`, `enum`, `required`, `properties`, `items`, and di `false` schema. For
production, use one complete JSON Schema 2020-12 validator.

## NO BE VERIFIED

Dem no test dese cases, so dis README no make any claim about dem pass
wetin di SDK source talk:

- **`-32022` wey get one version wey both sides support, or wey no get any version wey both sides support.** Di frozen
  peers support only one modern version, so dem no fit trigger di SDK
  retry path
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` and `-32021` for di probe.** No frozen peer dey send dem. Di
  source dey throw both again witout any fallback
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404, 405, 5xx, redirects, and HTTP timeouts.** `http_peer.py` only
  dey answer 400, 401, and 403.
- **Linux and macOS.** Di self-test pass only for Windows. CI dey run am for
  `ubuntu-24.04`, wey dem never observe for dis project before now.
- **Cold starts.** Di peers wey dey answer get one 10-second
  `DiscoverProbeTimeout`, just as di [C# card](../../cards/csharp.md) dey suggest.
  Dem never measure di self-test for one loaded build agent.
- **OAuth and `subscriptions/listen`.** Di lab no cover any of dem.

Go back to di [lesson overview](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->