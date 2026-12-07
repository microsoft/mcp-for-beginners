# C# migration card

> This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use this card to move a C# MCP peer from the 2025-11-25 revision to
2026-07-28 with the official C# SDK 2.4.1. It covers the 2.4.0 to 2.4.1
patch, stateless HTTP, discovery-first clients, deprecated APIs, and where the
Tasks extension lives.

## Choose the library

- **Official SDK.** Use C# SDK 2.4.1 on .NET SDK 10.0.404 (runtime 10.0.15),
  targeting `net10.0`. C# is Tier 1 on the
  [SDK list](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1: hosting, dependency injection, and stdio.
  - `ModelContextProtocol.AspNetCore` 2.4.1: Streamable HTTP servers
    (`WithHttpTransport` and `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1 comes in through both packages.
- **One package, both revisions.** Unlike Java, there's no separate "modern"
  package. You choose the revision with `ProtocolVersion` on the server and
  client options.

## From 2.4.0 to 2.4.1

[Version 2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
shipped on 2026-12-04. It's a serialization patch, not a protocol change. The
[compare view](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
doesn't touch the client's discovery or negotiation code. The three changes:

- **Annotated content
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  In 2.4.0, content with `annotations` and resource links with `icons`
  failed to serialize. The client got `-32603` "An error occurred." 2.4.1
  fixes it.
- **Null properties
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  The default serializer options now write `null` user-defined properties,
  in `structuredContent` and in tool arguments that clients send. Protocol
  types still omit null members. A Tasks server now always writes `ttlMs`
  (`null` means unlimited), and a 2.4.0 Tasks client can't read
  `"ttlMs": null`. Upgrade Tasks clients first, or give the store a finite
  `DefaultTimeToLive`.
- **Sampling media
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  Sampling image and audio data is no longer base64-encoded twice.

None of these changes affect the calls the lesson samples make. Every C# sample
built with `0 Warning(s)` and `0 Error(s)` and passed its suite on both
versions. The contract checks in
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) prove the two
fixes. On 2.4.0 they fail for the right reason:

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## Server: stateless HTTP is the default

`HttpServerTransportOptions.SessionMode` defaults to
`HttpServerSessionMode.Stateless` as of 2026-07-28 (SEP-2567). `Stateless` is
a convenience property over `SessionMode`: `Stateless = true` selects
`HttpServerSessionMode.Stateless`. The lesson samples set it explicitly so the
intent is visible:

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | 2026-07-28 requests | `initialize` clients |
| --- | --- | --- |
| `Stateless` (default) | Served per request. No `Mcp-Session-Id`; GET, DELETE, and `/sse` are off. | No session; each request stands alone. |
| `Stateful` | Refused with `-32022`, so a dual-path client downgrades. | Get a session. |
| `StatefulForInitializeClients` | Served per request on the same endpoint. | Get a session. Use this to migrate clients gradually. |

Stateless mode can't send server-to-client requests. Use multi round-trip
requests (`input_required`) instead; see
[lesson 18](../../18-multi-round-trip/README.md). The options that only make
sense with sessions, such as `IdleTimeout`, `MaxIdleSessionCount`, and
`EventStreamStore`, are obsolete under `MCP9006`.

`McpServerOptions.ProtocolVersion` decides what the server accepts:

- `null`: all five revisions. `initialize` clients get the version they ask
  for, or `2025-11-25`. Discovery clients get `2026-07-28`.
- `"2026-07-28"`: the server rejects `initialize`.
- An earlier value: the server rejects 2026-07-28 per-request metadata.

## Client: discovery first, then fallback

`McpClientOptions.ProtocolVersion` controls negotiation:

- **`null` (default).** The client prefers 2026-07-28 and probes with
  `server/discover`. If the probe errors or times out, it falls back to the
  `initialize` handshake and downgrades to a version the server offers.
- **`"2026-07-28"`.** This is both the requested and the minimum version.
  The client never falls back; it throws `McpException` instead. Every
  request carries `io.modelcontextprotocol/protocolVersion` in `_meta`.
- **An earlier version, such as `"2025-11-25"`.** The client skips the probe
  and uses `initialize`.

The probe waits `DiscoverProbeTimeout`, 5 seconds by default. A cold-start
stdio child, such as `dotnet` loading a DLL on a busy build agent, can miss
it. A pinned client then throws "The server does not support the requested
protocol version '2026-07-28'", and an unpinned client quietly falls back to
`initialize`. Raise the timeout for cold-start peers:

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

This happened while validating 2.4.1. With several suites running at once,
the stdio SDK client tests in lessons 17 and 18 failed with that error. Run
alone, both suites passed twice.

## Deprecated APIs warn at compile time

Roots, sampling, and logging share diagnostic `MCP9005`. Each message reads
"The *feature* feature is deprecated as of specification version 2026-07-28
and may be removed in a future version. See SEP-2577 for more information."
The affected members:

- Roots: `McpClientHandlers.RootsHandler` and `McpServer.RequestRootsAsync`.
- Sampling: `McpClientHandlers.SamplingHandler`, both `McpServer.SampleAsync`
  overloads, `McpServer.AsSamplingChatClient`, and
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging: `McpServer.AsClientLoggerProvider`.

Treat each warning as a migration task. Move server-to-client requests to
multi round-trip requests rather than suppressing the warning. If you must
keep a call for older peers, suppress `MCP9005` around that call only. Other
obsolete APIs to look for: `MCP9004` (legacy SSE), `MCP9006` (session-only
HTTP options), and `MCP9007` (`AuthorizationRedirectDelegate`; use
`AuthorizationCallbackHandler`). See the
[list of diagnostics](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
The C# samples in this repository build with no warnings, so none of them
call these APIs.

## Tasks is a separate package

The Tasks extension ships as
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
Its package depends on exactly `ModelContextProtocol [2.4.1]`, so upgrade both
together. It isn't marked experimental.

- Server: `WithTasks(store)` advertises `io.modelcontextprotocol/tasks` and
  serves `tasks/get`, `tasks/update`, and `tasks/cancel`.
- Client: `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`, and
  `CallToolWithPollingAsync`.

Two gaps to close yourself:

- `InMemoryMcpTaskStore` doesn't bind a task to its caller.
- The `tasks/cancel` handler acknowledges the request even when the store
  declines it. To deny a cancel, the store must throw.

The [C# Tasks sample](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
shows opt-in, polling, cancel, and a store that binds each task to its caller.

## Run it

Use .NET SDK 10.0.404 and Python 3.13.17. The Python tests use only the
standard library. Each block starts from the repository root.

Stateless core
([lesson 17](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

Multi round-trip
([lesson 18](../../18-multi-round-trip/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\18-multi-round-trip\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Module 03 smoke tests and SDK contract checks: build the seven projects listed
in the [.NET test guide](../../tests/dotnet/README.md), then run:

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks:

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

Expect these results on 2.4.1:

- **Builds:** `0 Warning(s)` and `0 Error(s)` for each project.
- **Lesson 17 protocol test:** `Ran 5 tests` and `OK`.
- **Lesson 17 transcript test:** `Ran 1 test` and `OK`. The test replays all
  nine steps of the shared wire transcript, from
  `first-request-without-discovery` to `missing-envelope`.
- **Lesson 18 protocol test:** `Ran 5 tests` and `OK`.
- **Smoke tests:** three `PASS contract` lines (protocol pin, nullable
  structured output, and annotated content), then
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** five `PASS` checks, then
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

These checks cover discovery, the per-request envelope and version errors,
cache hints, caller-bound handles, multi round-trip requests, and the Tasks
extension. They don't cover `subscriptions/listen` or authorization.

## Run the old-peer exercise

The [C# migration self-test](../solution/csharp/README.md) drives the frozen
Python peers in [`solution/python`](../solution/python/README.md) with SDK
2.4.1. It records the wire and proves which revision ran. You need Python
3.10 or later on your `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Expect seven `PASS` checks, then
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

The run confirms the client behavior described above, and shows details this
card doesn't otherwise cover:

- **Every JSON-RPC error on the probe falls back,** including `-32601`,
  `-32602`, `-32000`, and the permission error `-32010`. Over stdio, the
  unpinned client sends `initialize` after a `-32010`. The lab's
  `ConnectAsync` wrapper stops that `initialize` before it reaches the wire.
- **HTTP 401 and 403 don't fall back.** They surface as
  `HttpRequestException`, and only `server/discover` goes out. An empty
  HTTP 400 falls back.
- **A probe timeout sends `notifications/cancelled`,** then `initialize`.
- **A pinned client still probes,** then throws `McpException` before
  `initialize`. After a `-32010`, the message still says the server "appears
  to require the initialize handshake", so read the trace for the real cause.
- **An empty `{}` discover result throws `JsonException`** instead of falling
  back.
- **The client doesn't validate `structuredContent` against `outputSchema`.**
  Validate it yourself.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->