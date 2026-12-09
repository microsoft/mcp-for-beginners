# Migrate a November peer and prove which protocol ran

> This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Upgrading an SDK doesn't tell you which protocol your connection uses. A
client built for 2026-07-28 can still end up talking 2025-11-25 to an old
server, and nothing fails. In this lab, you probe old and new peers, fall back
to the November revision only when you've allowed it, and record a wire trace
that proves which revision ran.

Think of it as a phone call where you open by asking, "Do you speak the new
dialect?" If they answer in it, you carry on. If they say, "Yes, but only
these versions," you pick one of those and keep the new dialect. If they're
confused or don't answer, you switch to the old dialect, but only if you're
allowed to. And if they say, "You're not allowed to call this number," you
don't switch dialects. You go and get permission.

## Learning objectives

- Compare a 2025-11-25 connection with a 2026-07-28 connection on the wire.
- Probe with `server/discover` and handle every outcome the spec defines.
- Make a client that requires 2026-07-28 fail loudly instead of downgrading.
- Keep permission errors out of your fallback logic.
- Report an unsupported feature differently from a failed one.
- Find the migration delta for Python, TypeScript, C#, Java, and Rust, and
  check each against one shared wire transcript.

## Prerequisites

Complete [stateless requests and explicit handles](../17-stateless-core/README.md)
first. It introduces `server/discover`, per-request `_meta`, and the shared
wire transcript this lab reuses.

| Language | Runtime | Pinned SDK | Instructions |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python solution](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [TypeScript solution](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [C# solution](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [Rust solution](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [Java solution](solution/java/README.md) |

The lab is offline. Every peer is a local process, and no cloud resources or
credentials are needed. Python is the main track, and the frozen Python peers
in [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) serve every language. The TypeScript,
C#, Rust, and Java solutions drive those same peers with their own SDK and
record their own trace. Java SDK 2.2.0 has no automatic fallback, so the Java
solution makes the downgrade an explicit choice. Each language also gets a
[migration card](#language-deltas). Go is a reference note only.

## What changed between the revisions

The [2026-07-28 changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
removes the `initialize` handshake and sessions (SEP-2575, SEP-2567). These
rows are the changes you can see on the wire:

| | 2025-11-25 (before) | 2026-07-28 (after) |
| --- | --- | --- |
| Opening | `initialize`, then `notifications/initialized` | Optional `server/discover` probe |
| Where the version lives | In the handshake, once per connection | In `_meta` on every request |
| Server identity | `serverInfo` in the `initialize` result | `io.modelcontextprotocol/serverInfo` in result `_meta` |
| State | A session per connection (`Mcp-Session-Id` on HTTP) | None; each request stands alone ([lifecycle](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| Results | Plain result objects | Carry `resultType`, such as `"complete"` (SEP-2322); list results also carry `ttlMs` and `cacheScope` (SEP-2549) |
| Version mismatch | The server picks a version in its reply | `-32022` `UnsupportedProtocolVersionError` with `data.supported` ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

In Python, the server change is small. `MCPServer` replaces `FastMCP`, and the
same process still accepts an old client's handshake. That's why one server,
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py), produced both the before
and the after traces below:

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

The client change is where downgrades hide. Hand-built layers still speak
2025-11-25 on SDK 2.3.0. `Client` probes by default:

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

The [Python card](cards/python.md) has the full before and after, with the
mode table and the captured traces.

## Read the wire: before, after, and fallback

This is the lab's annotated transcript. It's built from the three committed
traces in [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces). Each `→` or `←`
line is one JSON-RPC message, compacted, with `…` where fields were trimmed.
`→` is client to server and `←` is server to client.

```text
# BEFORE: 2025-11-25 (before-2025-11-25.jsonl)
# [1] A handshake opens the connection. The version appears once, in params.
→ {"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{"name":"migration-lab","version":"1.0.0"}}}
# [2] The server fixes the version for the whole connection.
← {"jsonrpc":"2.0","id":1,"result":{"capabilities":{…},"protocolVersion":"2025-11-25","serverInfo":{"name":"modern-weather","version":"2.0.0"}}}
# [3] The client confirms. The connection is now the session.
→ {"jsonrpc":"2.0","method":"notifications/initialized"}
# [4] Later requests carry no version, so this line alone can't prove the era.
→ {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_forecast","arguments":{"city":"Seattle"}}}
# [5] No resultType.
← {"jsonrpc":"2.0","id":3,"result":{"content":[…],"isError":false,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"}}}

# AFTER: 2026-07-28 (after-2026-07-28.jsonl), same server, Client(mode="auto")
# [6] No handshake. The probe carries its own _meta.
→ {"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientInfo":{…},"io.modelcontextprotocol/clientCapabilities":{}}}}
# [7] A DiscoverResult: supportedVersions, cache hints, and serverInfo in _meta.
← {"jsonrpc":"2.0","id":1,"result":{"cacheScope":"private","capabilities":{…},"resultType":"complete","supportedVersions":["2026-07-28"],"ttlMs":0,"_meta":{"io.modelcontextprotocol/serverInfo":{…}}}}
# [8] Every request repeats the version, so every line is evidence.
→ {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_forecast","arguments":{"city":"Seattle"},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",…}}}
# [9] The same structuredContent, now with resultType.
← {"jsonrpc":"2.0","id":3,"result":{"content":[…],"isError":false,"resultType":"complete","structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"_meta":{…}}}

# FALLBACK: a frozen 2025-11-25 peer, legacy allowed (fallback-legacy-peer.jsonl)
# [10] The same probe goes out.
→ {"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",…}}}
# [11] The old server doesn't know the method.
← {"jsonrpc":"2.0","id":1,"error":{"code":-32601,"message":"Method not found"}}
# [12] The recorder writes why it fell back, then the handshake runs.
{"event":"fallback","reason":"server/discover failed with -32601 (Method not found)"}
→ {"jsonrpc":"2.0","id":2,"method":"initialize","params":{"protocolVersion":"2025-11-25",…}}
```

The trace files also hold `event` records such as `probe` and `negotiated`.
Those are the client's notes, not wire messages. `prove_revision()` ignores
them and decides the era from the messages alone.

> [!TIP]
> This transcript is for reading. The machine-checked one is
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) in the
> stateless core lesson. [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> replays it against any language's server, as shown in
> [Check every language against one transcript](#check-every-language-against-one-transcript).

## Decide when to fall back

The [stdio backward-compatibility rules](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
say a client that supports both eras **SHOULD** probe with `server/discover`
before any other request. The outcome decides the era:

```mermaid
flowchart TD
    P["Send server/discover with _meta version 2026-07-28"] --> Q{"What came back?"}
    Q -->|DiscoverResult with a mutual version| M["Modern: use 2026-07-28"]
    Q -->|"-32022 with a supported list"| R{"Mutual modern version?"}
    R -->|Yes, first attempt| P
    R -->|No| N["Fail: no mutual version"]
    Q -->|"-32020 or -32021"| E["Fail: the modern peer refused"]
    Q -->|Permission error, HTTP 401 or 403| A["Fail: fix credentials, never downgrade"]
    Q -->|Any other error, a non-discover result, or stdio silence| L{"Legacy allowed?"}
    L -->|Yes| I["initialize at 2025-11-25"]
    L -->|No| D["Fail loudly: DowngradeRefusedError"]
    M --> T["Trace proves the revision"]
    I --> T
```

The fallback **MUST NOT** be keyed to one specific error code, because legacy
servers answer an unknown pre-`initialize` request with "implementation-defined
errors (commonly `-32601` or `-32602`) or not at all"
([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### stdio outcomes

| Probe outcome | Spec ruling | This lab's `negotiate()` | SDK 2.3.0 `mode="auto"` | Test |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | Modern. Select a version from `supportedVersions`. | Modern | Modern | `test_discover_success_runs_modern` |
| (b) `-32022` with a mutual version | Modern. Use a listed version; don't fall back. | Retries once at that version | Retries once | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`, no mutual version | Modern. Don't fall back. | `NoMutualVersionError` | Raises if `supported` lists only modern versions; otherwise falls back | `test_no_mutual_version_never_falls_back` |
| `-32020` or `-32021` | Recognized modern errors identify a modern server | `ModernPeerError` | Falls back | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`, another error, or a result that isn't a `DiscoverResult` | Legacy. Fall back. | Falls back only if allowed | Falls back | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) No reply within a timeout | Legacy. Fall back. | Falls back only if allowed; the timeout is injectable | Falls back after 10 seconds | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| Permission error (`-32010`, an implementation-defined code this lab uses) | By the letter, "any other error", so legacy | `PermissionDeniedError`; never falls back | Falls back | `test_permission_error_on_the_probe_never_falls_back` |

The SDK column comes from `negotiate_auto` in
`mcp/client/_probe.py` (L52-114). The SDK retries on a mutual `-32022` (L72-77)
and sends `initialize` for every other JSON-RPC error (L80-81). Its probe
timeout is `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

The permission row is the lab's one deliberate departure from the letter of
the spec. The
[versioning page](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
says anything other than a recognized modern error "identifies a legacy
server." The lab treats a permission error as no evidence either way and
stops. That's always open to a client: a modern-only client fails here
anyway, and an `initialize` sent without permission doesn't fix the
permission problem.

### Streamable HTTP outcomes

On HTTP, a dual-era client **MAY** try a modern request first. On
`400 Bad Request`, it **SHOULD** inspect the body: a recognized modern error
means retry or correct the request, and an empty or unrecognized body means
fall back
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| Response | This lab | Test |
| --- | --- | --- |
| 400 with an empty body | Legacy candidate. Falls back only if allowed. | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 or 403 | `PermissionDeniedError`, even when legacy is allowed | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx, 405, 3xx, or a timeout | `PeerUnavailableError`. An outage isn't era evidence. | Covered by the policy code; no frozen peer |

The HTTP rule is about `400` bodies. A `401` or `403` comes from
[authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
not versioning, so the lab never reads it as an era. The TypeScript SDK's
probe policy makes the same call. SDK 2.3.0's `mode="auto"` doesn't: over HTTP,
a bare 401 becomes a JSON-RPC error and the client downgrades.
`test_sdk_auto_mode_downgrades_on_a_bare_401` records that behavior so you
can see why the lab wraps it.

> [!IMPORTANT]
> A downgrade caused by a missing token hides the real problem. The client
> connects at 2025-11-25, then fails later, or works with fewer features, and
> nobody looks at the credentials. Raise permission errors before you consider
> the era.

## Make a silent downgrade fail

The spec's compatibility matrix says a modern-only client against a legacy
server fails, and the client **SHOULD** probe first so it fails
deterministically and "surfaces an actionable error to the user"
([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
The lab enforces that twice:

1. **At connect time.** `negotiate(allow_legacy=False)` raises
   `DowngradeRefusedError` when the probe says legacy.
2. **From the trace.** `require_modern(records)` raises `SilentDowngradeError`
   unless the wire shows a successful `server/discover` and every later
   request carried `2026-07-28` in `_meta`. Use it as a CI guard.

`test_client_requiring_modern_fails_loudly_on_old_peer` covers both.
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` shows
why the second guard matters: `Client(mode="2026-07-28")` sends no probe, so
the old peer runs the `tools/call` before the SDK rejects the reply. The trace
shows the call ran, and `require_modern` flags it.

## Unsupported isn't failed

When a peer doesn't advertise a capability, or doesn't list a tool, the lab
reports `unsupported` and sends nothing. A `failed` outcome means the request
went out and something broke: a JSON-RPC error, `isError`, or a result that
breaks the tool's `outputSchema`. The two need different fixes. Unsupported
means you choose another path. Failed means you investigate.

The [tools specification](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
says servers **MUST** return structured results that conform to the output
schema, and clients **SHOULD** validate them. SDK 2.3.0 validates on
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) and raises "Invalid structured content returned by tool" (L1154). The
lab reports that as `failed`, in both eras.

| Case | Outcome | Test |
| --- | --- | --- |
| `structuredContent` matches `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` breaks `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| Legacy peer without the resources capability | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## Language deltas

Each SDK keeps 2025-11-25 as the default somewhere, so an upgrade alone can
leave you on the old revision. This table shows what to change. Each card has
the details and source lines.

| Language | Before (2025-11-25 style) | After (2026-07-28) | Downgrade trap | Source | Card |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` with `mode="auto"` or `mode="2026-07-28"` | Over HTTP, `mode="auto"` downgrades on a bare 401; a pin sends no probe | [Migrating to v2](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x; `server.connect(new StdioServerTransport())`; `client.connect(transport)` | Client, server, and core 2.4.0 plus `@modelcontextprotocol/node` 2.1.2; `serveStdio()` or `createMcpHandler()` with `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | A default `connect()` is still the 2025 handshake | [Support 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | Stateful HTTP; `ProtocolVersion` left at an earlier revision | `ProtocolVersion = "2026-07-28"` on server and client options; `WithHttpTransport(o => o.Stateless = true)` | An unpinned client falls back after a 5-second `DiscoverProbeTimeout`, which a cold start can miss | [v2.0.0 release](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` and `.client`, including the legacy stateless server | `io.modelcontextprotocol.modern.server.McpServer` and `.modern.client.McpClient`; Spring AI `protocol=MODERN` | Legacy stateless isn't 2026-07-28; Spring AI stays legacy without the setting | [v2.2.0 release](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` with `ClientLifecycleMode::Discover` or `Auto`; `with_legacy_session_mode(false)` | `serve()` still runs `initialize` | [rmcp-v3.0.0 release](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

Go and Ruby aren't tracks in this course. The
[Go and Ruby reference notes](cards/reference-go-ruby.md) cover Go 1.9.0's
`StreamableHTTPOptions.Stateless` and Ruby 1.13.0's subscription bus.

> [!NOTE]
> The delta rows come from each SDK's tagged release notes and source. The
> shared transcript below was run in every language on 2026-12-04. Each card
> says which of its other snippets its author ran.

### Check every language against one transcript

Every language's stateless core server replays the same nine-step
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) with
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py). Run each from
`03-GettingStarted/17-stateless-core/solution/<language>`:

| Language | Folder | Build | Transcript test | Run here |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | Yes: `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` then `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | Yes, with a stdio workaround (see below) |
| C# | `dotnet` | `dotnet restore` then `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | Yes: `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | Yes: `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | Yes: `Ran 1 test`, `OK` |

The commands use Windows paths. On macOS or Linux, use forward slashes.
Sample CI runs the same transcript for all five languages.

The transcript found one SDK deviation. TypeScript SDK 2.4.0's `serveStdio`
stops checking the protocol version after the first modern request, so an
unsupported version reached the server instead of returning `-32022`. The
TypeScript solution adds a labelled per-request check. The
[TypeScript card](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
explains it.

The [capability matrix](capability-matrix.md) lists, for each feature and
language, the test that proves it, the cases that are expected to be
unsupported, and the reason a cell is UNVERIFIED.

The optional [dated remote observation](remote-observations/README.md) shows
why this distinction matters: on December 5, Microsoft Learn refused modern
discovery, while a separately selected legacy connection negotiated 2025-06-18.
The captures don't change the course's July target. The normal lab stays offline.

## Tiers and tools answer different questions

- **SDK tiers.** On the [SDK list](https://modelcontextprotocol.io/docs/sdk),
  Rust and Ruby are Tier 1 and Java is Tier 2. A tier doesn't promise
  extension support: the [SDK tiers page](https://modelcontextprotocol.io/community/sdk-tiers)
  says extensions such as Tasks "are not required for any tier."
- **Three checks, three questions.** A package restore answers "Do the pinned
  versions resolve?" An [Inspector 2.17.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0)
  success answers "Did this server answer this one client?" A passing
  [upstream conformance](https://github.com/modelcontextprotocol/conformance)
  scenario answers "Does the server behave as that scenario expects?"
  Conformance v0.1.16 was published on 2026-03-27, before the 2026-07-28
  revision, so check that a scenario covers the revision you target. None of
  the three tells you which revision a particular connection ran. The trace
  does.

## Run the lab

From [`solution/python`](solution/python/README.md), install the pinned SDK
and try a modern peer, then a legacy one:

```powershell
python -m pip install -r requirements.txt
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
```

Expected output:

```text
Negotiated: modern 2026-07-28 (server/discover returned a DiscoverResult)
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: ok - 0 resources
Trace proves: modern 2026-07-28 (server/discover succeeded and every later request carried 2026-07-28)

DowngradeRefusedError: server/discover failed with -32601 (Method not found). The peer may be a 2025-11-25 server, but this client requires 2026-07-28 and won't fall back to initialize.
Trace proves: unproven (requests were answered, but no handshake or discovery succeeded)

Negotiated: legacy 2025-11-25 (server/discover failed with -32601 (Method not found))
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: unsupported - the peer doesn't advertise the resources capability
Trace proves: legacy 2025-11-25 (initialize negotiated 2025-11-25)
```

The second command exits with code 1, on purpose. The
[Python solution](solution/python/README.md) lists the other peers: a silent
one, a garbage one, and one that refuses with a permission error.

## Verify

From `solution/python`, run:

```powershell
python -W error -m unittest -v test_migration
```

Expect `Ran 25 tests` and `OK`. The suite needs no network, and tests
that wait on a silent peer pass a 0.5-second timeout instead of sleeping. It
also checks that:

- The committed before, after, and fallback traces prove 2025-11-25,
  2026-07-28, and an intentional fallback, and a fresh capture matches them
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- SDK 2.3.0 rejects an `x-mcp-header` annotation on a `float` parameter when
  you register the tool (`test_x_mcp_header_is_validated_at_registration`).
  The [tools specification](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  allows the annotation only on integer, string, and boolean parameters.

The [Python solution README](solution/python/README.md#verify) maps all 25
tests to what they prove.

## Source provenance

- Specification 2026-07-28:
  [stdio backward compatibility](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [Streamable HTTP backward compatibility](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [lifecycle](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  and the [changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`, and
  `src/mcp/server/mcpserver/tools/base.py`. The
  [v2.3.0 release notes](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  describe registration-time `x-mcp-header` validation (#3620).
- The TypeScript, C#, Java, Rust, Go, and Ruby sources are listed in each
  [card](#language-deltas).
- The frozen peers in `solution/python` use only the standard library for
  their wire bytes, so an SDK upgrade can't change what they send.

Return to the [module learning path](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->