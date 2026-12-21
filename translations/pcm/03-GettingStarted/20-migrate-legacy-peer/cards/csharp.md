# C# migration card

> Dis lesson target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use dis card move one C# MCP peer from the 2025-11-25 revision go
2026-07-28 with the official C# SDK 2.4.1. E cover the 2.4.0 to 2.4.1
patch, stateless HTTP, clients wey discover first, deprecated APIs, and where the
Tasks extension dey.

## Choose the library

- **Official SDK.** Use C# SDK 2.4.1 for .NET SDK 10.0.404 (runtime 10.0.15),
  wey dey target `net10.0`. C# dey Tier 1 for the
  [SDK list](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1: hosting, dependency injection, and stdio.
  - `ModelContextProtocol.AspNetCore` 2.4.1: Streamable HTTP servers
    (`WithHttpTransport` and `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1 dey come with both packages.
- **One package, both revisions.** Different from Java, no separate "modern"
  package dey. You choose the revision with `ProtocolVersion` for the server and
  client options.

## From 2.4.0 to 2.4.1

[Version 2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
come out on 2026-12-04. Na serialization patch, no be protocol change. The
[compare view](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
no touch the client discovery or negotiation code. The three changes na:

- **Annotated content
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  For 2.4.0, content wey get `annotations` and resource links wey get `icons`
  no serialize well. The client receive `-32603` "An error occurred." 2.4.1
  fix am.
- **Null properties
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  The default serializer options now dey write `null` properties wey user define,
  inside `structuredContent` and inside tool arguments wey clients send. Protocol
  types still dey leave out null members. A Tasks server now dey always write `ttlMs`
  (`null` means say e no get limit), and one 2.4.0 Tasks client no fit read
  `"ttlMs": null`. Upgrade Tasks clients first, or give the store one finite
  `DefaultTimeToLive`.
- **Sampling media
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  Sampling image and audio data no dey base64-encode am two times again.

None of dis changes affect the calls wey the lesson samples dey make. Every C# sample
wey dem build with `0 Warning(s)` and `0 Error(s)` and e pass the test suite for both
versions. The contract checks inside
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) prove the two
fixes. For 2.4.0, dem fail for the correct reason:

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## Server: stateless HTTP na the default

`HttpServerTransportOptions.SessionMode` dey default to
`HttpServerSessionMode.Stateless` as of 2026-07-28 (SEP-2567). `Stateless` na
one convenience property wey dey wrap `SessionMode`: `Stateless = true` dey select
`HttpServerSessionMode.Stateless`. The lesson samples set am clearly so the
intention go show:

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | requests for 2026-07-28 | `initialize` clients |
| --- | --- | --- |
| `Stateless` (default) | Dem dey serve per request. No `Mcp-Session-Id`; GET, DELETE, and `/sse` no dey on. | No session; each request stand by itself. |
| `Stateful` | Dem reject am with `-32022`, so client wey fit use both paths go downgrade. | Get one session. |
| `StatefulForInitializeClients` | Dem dey serve per request for the same endpoint. | Get one session. Use dis to move clients small-small. |

Stateless mode no fit send requests from server to client. Use multi round-trip
requests (`input_required`) instead; check
[lesson 18](../../18-multi-round-trip/README.md). The options wey only make
sense with sessions, like `IdleTimeout`, `MaxIdleSessionCount`, and
`EventStreamStore`, don obsolete under `MCP9006`.

`McpServerOptions.ProtocolVersion` dey decide wetin the server go accept:

- `null`: all five revisions. `initialize` clients go get the version wey dem request
  or `2025-11-25`. Discovery clients go get `2026-07-28`.
- `"2026-07-28"`: the server go reject `initialize`.
- One earlier value: the server go reject per-request metadata for 2026-07-28.

## Client: discover first, then fallback

`McpClientOptions.ProtocolVersion` dey control negotiation:

- **`null` (default).** The client prefer 2026-07-28 and dey probe with
  `server/discover`. If the probe get error or time out, e go fall back to the
  `initialize` handshake and downgrade to one version wey the server offer.
- **`"2026-07-28"`.** Na both the version wey dem request and the minimum version.
  The client no dey fall back; e go throw `McpException` instead. Every
  request carry `io.modelcontextprotocol/protocolVersion` inside `_meta`.
- **One earlier version, like `"2025-11-25"`.** The client skip the probe
  and use `initialize`.

The probe dey wait `DiscoverProbeTimeout`, na 5 seconds by default. One cold-start
stdio child, like `dotnet` wey dey load DLL for one busy build agent, fit miss
am. Then pinned client go throw "The server does not support the requested
protocol version '2026-07-28'", and unpinned client go quietly fall back to
`initialize`. Increase the timeout for peers wey cold-start:

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

Dis one happen as dem dey validate 2.4.1. As several suites dey run together,
the stdio SDK client tests for lessons 17 and 18 fail with that error. Run
each by itself, both suites pass two times.

## Deprecated APIs dey warn for compile time

Roots, sampling, and logging dey share diagnostic `MCP9005`. Each message talk say
"The *feature* feature don deprecated since specification version 2026-07-28
and dem fit remove am for future version. See SEP-2577 for more information."
The members wey e affect:

- Roots: `McpClientHandlers.RootsHandler` and `McpServer.RequestRootsAsync`.
- Sampling: `McpClientHandlers.SamplingHandler`, both `McpServer.SampleAsync`
  overloads, `McpServer.AsSamplingChatClient`, and
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging: `McpServer.AsClientLoggerProvider`.

Treat each warning as migration work. Move requests from server to client go
multi round-trip requests instead of suppressing the warning. If you must
keep one call for older peers, suppress `MCP9005` only around that call. Other
obsolete APIs wey you fit look for: `MCP9004` (legacy SSE), `MCP9006` (session-only
HTTP options), and `MCP9007` (`AuthorizationRedirectDelegate`; use
`AuthorizationCallbackHandler`). See the
[list of diagnostics](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
The C# samples for dis repository dey build without warnings, so none of dem
call these APIs.

## Tasks na separate package

The Tasks extension dey come as
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
Its package depend exactly on `ModelContextProtocol [2.4.1]`, so upgrade both
together. Dem no mark am experimental.

- Server: `WithTasks(store)` dey advertise `io.modelcontextprotocol/tasks` and
  dey serve `tasks/get`, `tasks/update`, and `tasks/cancel`.
- Client: `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`, and
  `CallToolWithPollingAsync`.

Two gaps wey you need close yourself:

- `InMemoryMcpTaskStore` no dey connect task to the person wey call am.
- The `tasks/cancel` handler dey acknowledge the request even when the store
  reject am. To deny cancel, the store must throw.

The [C# Tasks sample](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
show how to opt in, poll, cancel, and use one store wey connect each task to the person wey call am.

## Run am

Use .NET SDK 10.0.404 and Python 3.13.17. The Python tests use only the
standard library. Start each block from the repository root.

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

Module 03 smoke tests and SDK contract checks: build the seven projects wey dey listed
inside the [.NET test guide](../../tests/dotnet/README.md), then run:

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks:

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

Expect these results for 2.4.1:

- **Builds:** `0 Warning(s)` and `0 Error(s)` for each project.
- **Lesson 17 protocol test:** `Ran 5 tests` and `OK`.
- **Lesson 17 transcript test:** `Ran 1 test` and `OK`. The test replay all
  nine steps of the shared wire transcript, from
  `first-request-without-discovery` go `missing-envelope`.
- **Lesson 18 protocol test:** `Ran 5 tests` and `OK`.
- **Smoke tests:** three `PASS contract` lines (protocol pin, nullable
  structured output, and annotated content), then
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** five `PASS` checks, then
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

These checks cover discovery, per-request envelope and version errors,
cache hints, caller-bound handles, multi round-trip requests, and the Tasks
extension. Dem no cover `subscriptions/listen` or authorization.

## Run the old-peer exercise

The [C# migration self-test](../solution/csharp/README.md) dey run the frozen
Python peers inside [`solution/python`](../solution/python/README.md) with SDK
2.4.1. E dey record the wire and prove which revision run. You need Python
3.10 or later for your `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Expect seven `PASS` checks, then
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

The run confirm the client behavior wey dem describe above, and show details wey dis
card no cover anywhere else:

- **Every JSON-RPC error for the probe go fall back,** including `-32601`,
  `-32602`, `-32000`, and the permission error `-32010`. Over stdio, the
  unpinned client send `initialize` after one `-32010`. The lab
  `ConnectAsync` wrapper stop that `initialize` before e reach the wire.
- **HTTP 401 and 403 no dey fall back.** Dem show as
  `HttpRequestException`, and na only `server/discover` go out. If
  HTTP 400 empty, e go fall back.
- **If probe time out, e send `notifications/cancelled`,** then `initialize`.
- **Pinned client still dey probe,** then e throw `McpException` before
  `initialize`. After one `-32010`, the message still talk say the server "appears
  to require the initialize handshake", so check the trace to know the real cause.
- **If `{}` discover result empty, e go throw `JsonException`** instead of falling
  back.
- **The client no dey validate `structuredContent` against `outputSchema`.**
  Validate am yourself.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->