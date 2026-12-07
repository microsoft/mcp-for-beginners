# Migrate a November peer with the C# SDK

> This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Drive the same frozen old and new MCP peers as the
[Python solution](../python/README.md) with the official C# SDK,
`ModelContextProtocol` 2.4.1, and prove from the wire which revision ran. Read
the [lesson overview](../../README.md) and the [C# card](../../cards/csharp.md)
first.

The self-test answers the same questions for C# that the Python tests answer
for Python:

- Does the client reach 2026-07-28 without an `initialize` handshake?
- Does it fall back to 2025-11-25 only when you allow it?
- Does a silent downgrade fail loudly?
- Are "unsupported" and "failed" kept apart?

## Prerequisites

- **.NET SDK 10.0.404.** The project targets `net10.0`.
- **Python 3.10 or later** on your `PATH` as `python`. CI uses 3.13.17. The
  peers use only the Python standard library, so there's nothing to install
  with pip. To use another interpreter, set the `PYTHON` environment variable,
  for example `$env:PYTHON = "py"`.

The only NuGet package is `ModelContextProtocol` 2.4.1. After `dotnet restore`,
the self-test needs no network: every peer runs on your machine, and the HTTP
peer listens on `127.0.0.1`.

## What's in this folder

| File | Role |
| --- | --- |
| `MigrationLab.csproj` | Console app. Treats warnings as errors. |
| `Program.cs` | Entry point. Runs the self-test. `--trace-dir <folder>` also writes one JSON Lines trace per scenario. |
| `SelfTest.cs` | The seven checks. Prints `PASS` or `FAIL` for each one and exits with code 1 if any check fails. |
| `LabPolicy.cs` | The lab's rules on top of the SDK: `ProveRevision`, the `RequireModern` trace guard, `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`, and a small `outputSchema` checker. |
| `Wire.cs` | The recorders and the peer launchers. |

The peers aren't copied. The self-test starts the frozen peers in
[`../python`](../python/README.md) with `python`, so every language talks to
the same bytes:

| Peer | Used as |
| --- | --- |
| `auth_error_peer.py` | The modern peer: a strict 2026-07-28 server. With `WEATHER_TOKEN=let-me-in`, `get_forecast` works. Without it, the call fails with `-32010`. `--guard-discover` refuses the probe too. |
| `legacy_peer.py` | A frozen 2025-11-25 server. `--discover-error` picks how it answers `server/discover`. |
| `broken_peer.py` | A dead peer that never answers (`--mode silent`) or writes non-JSON (`--mode garbage`). |
| `http_peer.py` | A frozen 2025-11-25 Streamable HTTP server that answers `server/discover` with 400, 401, or 403. |

## Run

From the repository root:

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Expected output. The first line shows the full path on your machine, and the
times vary:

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

The run takes about 10 seconds, mostly starting Python processes. Every wait
is bounded: silent peers get a 0.5-second probe timeout, dead peers fail
within 6 seconds, and each scenario has a 30-second deadline.

To keep the wire traces, pass a folder:

```powershell
dotnet run --no-build -- --trace-dir traces
```

Each file holds one JSON object per message, with `seq`, `dir`
(`client->server` or `server->client`), the HTTP status for HTTP scenarios,
and the JSON-RPC `message`. The C# traces aren't committed, because each run
checks the same facts. Delete the folder when you're done.

## How the wire is recorded

The SDK doesn't log the wire for you, so the lab records it below the client:

- **stdio.** `RecordingClientTransport` wraps `StdioClientTransport`. It
  records every `JsonRpcMessage` the client sends and every message the SDK
  reads back.
- **HTTP.** `RecordingHandler`, a `DelegatingHandler` on the `HttpClient` that
  `HttpClientTransport` uses, records each request body and the response
  status and body.

`ProveRevision` then decides the era from those messages alone. A successful
`initialize` proves legacy. A successful `server/discover`, followed only by
requests that carry `io.modelcontextprotocol/protocolVersion` in `_meta`,
proves modern. Anything else is unproven.

The modern trace, shortened. No `initialize` goes out, and each request
carries the version:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

The fallback trace against `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## What each check proves

Rules in **bold** quote the specification. Rows marked *practice* are this
lab's engineering choices, not spec requirements.

| Check | What it proves | Rule |
| --- | --- | --- |
| 1. Modern peer, no `initialize` | With `ProtocolVersion` left `null`, the client negotiates 2026-07-28 with `auth_error_peer.py`. The wire is exactly `server/discover`, `tools/list`, `tools/call`. Every request carries the version in `_meta`. `structuredContent` matches the `outputSchema`, and `RequireModern` passes. | A client that supports both eras **SHOULD** probe with `server/discover` before any other request ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 2. Old peer falls back | `-32601`, `-32602`, and `-32000` on the probe each lead to `initialize`. `NegotiatedProtocolVersion` is `2025-11-25`, `get_forecast` still works, `ProveRevision` says legacy, and `RequireModern` throws `SilentDowngradeException`. An empty `{}` discover result throws `JsonException` and sends no `initialize`. | The fallback **MUST NOT** be keyed to one specific error code ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 3. Pinned client refuses the downgrade | With `ProtocolVersion = "2026-07-28"`, the client throws `McpException` ("does not support the requested protocol version '2026-07-28'") after the probe and before `initialize`. The wire holds only `server/discover`, and the proof is unproven. | A modern-only client **SHOULD** probe first so it fails deterministically and "surfaces an actionable error to the user" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| 4. Silent and dead peers are bounded | A peer that ignores the probe gets `notifications/cancelled` after the 0.5-second `DiscoverProbeTimeout`, then `initialize`, and ends on 2025-11-25. Pinned, the same peer fails with `McpException`. A dead peer, silent or writing garbage, fails with `TimeoutException` within 6 seconds, and its trace stays unproven. | Legacy servers answer with "implementation-defined errors (commonly `-32601` or `-32602`) or not at all" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). The 6-second bound is *practice*. |
| 5. Auth never selects an era | Over HTTP, 401 and 403 on the probe throw `HttpRequestException`, and only `server/discover` goes out. An empty 400 falls back to 2025-11-25, and a pinned client refuses it. Over stdio, the SDK answers a `-32010` probe by sending `initialize`. `LabPolicy.ConnectAsync` blocks that `initialize` before it reaches the wire, and still lets a `-32601` peer fall back. | A dual-era client **MAY** try a modern request first, and on `400 Bad Request` it **SHOULD** inspect the body ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). 401 and 403 come from [authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), not versioning. Refusing to fall back after `-32010` is *practice*: the lab's deliberate departure from the letter of the spec. |
| 6. Unsupported isn't failed | Against the old peer, `resources` is unsupported because `ServerCapabilities.Resources` is `null`, and no `resources/list` goes out. `get_alerts` is unsupported because `tools/list` doesn't include it, and no `tools/call` goes out. A `get_forecast` call without the token fails with `-32010`, and the client stays on 2026-07-28 with no `initialize`. | *Practice.* Unsupported means choose another path. Failed means investigate. |
| 7. Output schema negative case | With `--bad-output`, both peers return `"temperature_c": "warm"` and no `conditions`. `CallToolAsync` returns that result without an error in both eras. `TryToolAsync` checks it against the `outputSchema` and reports `failed`. | Servers **MUST** return structured results that conform to the output schema, and clients **SHOULD** validate them ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

Each check fails for the right reason. When the permission check in
`RefusePermissionDowngrade` and the schema check were disabled, checks 5 and 7
failed and the run exited with code 1:

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## What SDK 2.4.1 does

These behaviors come from the runs above and from
[`McpClientImpl.cs` at v2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
The self-test asserts each one, so an SDK change that alters them fails the
run.

- **Any JSON-RPC error on the probe falls back,** except `-32020`, `-32021`,
  and `-32022`
  ([L380-L392](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  That includes `-32010`. The SDK doesn't treat a permission error as special,
  which is why the lab wraps `ConnectAsync`.
- **HTTP 400 and 404 fall back. Other statuses don't**
  ([L393-L408](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  A 401 or 403 surfaces as `HttpRequestException`, so over HTTP the SDK
  already refuses to read a permission error as an era.
- **A probe timeout falls back**
  ([L409-L414](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  The client also sends `notifications/cancelled` for the probe.
- **A pinned client still probes,** then throws `McpException` before
  `initialize`
  ([L437-L449](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  The message says the server "appears to require the initialize handshake",
  even when the probe was refused with `-32010`. Read the trace to find the
  real cause.
- **An empty discover result isn't a fallback signal.** `{}` throws
  `JsonException` because required `DiscoverResult` members are missing. The
  lesson's stdio table treats "a result that isn't a `DiscoverResult`" as
  legacy, and the Python lab falls back. The C# client fails loudly instead.
- **The client doesn't validate `structuredContent`.** `CallToolAsync`
  returns content that breaks the `outputSchema` without an error. Validate it
  yourself, as `TryToolAsync` does.
- **The stdio reader drops lines that aren't JSON**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  A peer that writes garbage looks the same as a silent one, and the recorder
  can't see those lines because it sits above the parser.

`SchemaCheck` in `LabPolicy.cs` covers only the keywords the lab's schemas use:
`type`, `enum`, `required`, `properties`, `items`, and the `false` schema. In
production, use a full JSON Schema 2020-12 validator.

## UNVERIFIED

These cases aren't exercised, so this README makes no claim about them beyond
what the SDK source says:

- **`-32022` with a mutual version, or with no mutual version.** The frozen
  peers support only one modern version, so they can't trigger the SDK's
  retry path
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` and `-32021` on the probe.** No frozen peer sends them. The
  source rethrows both without a fallback
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404, 405, 5xx, redirects, and HTTP timeouts.** `http_peer.py` only
  answers 400, 401, and 403.
- **Linux and macOS.** The self-test passed on Windows only. CI runs it on
  `ubuntu-24.04`, which hasn't been observed for this project yet.
- **Cold starts.** The answering peers get a 10-second
  `DiscoverProbeTimeout`, as the [C# card](../../cards/csharp.md) suggests.
  The self-test hasn't been measured on a loaded build agent.
- **OAuth and `subscriptions/listen`.** The lab doesn't cover either one.

Return to the [lesson overview](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->