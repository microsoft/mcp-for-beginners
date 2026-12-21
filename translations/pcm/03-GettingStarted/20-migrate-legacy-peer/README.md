# Migrate one November peer and prove which protocol run

> Dis lesson target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

To upgrade SDK no mean say you don know which protocol your connection dey use. One
client wey dem build for 2026-07-28 fit still dey talk 2025-11-25 to old
server, and nothing go fail. For dis lab, you go test old and new peers, fall back
to November revision only when you don allow am, and record wire trace
wey go prove which revision run.

Think am like phone call wey you start by asking, "You sabi speak the new
dialect?" If dem answer with am, you continue. If dem talk say, "Yes, but na only
these versions," you pick one of dem and continue with the new dialect. If dem
confuse or no answer, you switch to the old dialect, but only if you get
permission. And if dem talk say, "You no get permission to call this number," you
no go switch dialect. You go get permission first.

## Wetin you go learn

- Compare 2025-11-25 connection with 2026-07-28 connection for wire level.
- Test with `server/discover` and handle every result wey spec define.
- Make client wey require 2026-07-28 fail clearly instead of downgrading.
- No put permission errors inside your fallback logic.
- Report unsupported feature differently from feature wey fail.
- Find migration difference for Python, TypeScript, C#, Java, and Rust, and
  check each one against one shared wire transcript.

## Wetin you need first

Complete [stateless requests and explicit handles](../17-stateless-core/README.md)
first. E introduce `server/discover`, for each request `_meta`, and the shared
wire transcript wey dis lab dey reuse.

| Language | Runtime | SDK version wey dem pin | Instructions |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python solution](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [TypeScript solution](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [C# solution](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [Rust solution](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [Java solution](solution/java/README.md) |

Dis lab dey offline. Every peer na local process, and you no need cloud resource or
credentials. Python na the main track, and the frozen Python peers
inside [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) dey serve every language. The TypeScript,
C#, Rust, and Java solutions dey drive those same peers with their own SDK and
record their own trace. Java SDK 2.2.0 no get automatic fallback, so the Java
solution dey make downgrade an explicit choice. Each language get
[migration card](#language-deltas)too. Go na reference note only.

## Wetin change between the revisions

The [2026-07-28 changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
remove the `initialize` handshake and sessions (SEP-2575, SEP-2567). These
na the changes wey you fit see for wire:

| | 2025-11-25 (before) | 2026-07-28 (after) |
| --- | --- | --- |
| Opening | `initialize`, then `notifications/initialized` | Optional `server/discover` test |
| Where the version dey | For handshake, once per connection | For `_meta` for every request |
| Server identity | `serverInfo` inside the `initialize` result | `io.modelcontextprotocol/serverInfo` inside result `_meta` |
| State | One session for each connection (`Mcp-Session-Id` for HTTP) | None; each request dey stand by itself ([lifecycle](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| Results | Plain result objects | Carry `resultType`, like `"complete"` (SEP-2322); list results carry `ttlMs` and `cacheScope` (SEP-2549) |
| Version no match | The server dey choose version for im reply | `-32022` `UnsupportedProtocolVersionError` with `data.supported` ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

For Python, the server change small. `MCPServer` replace `FastMCP`, and the
same process still dey accept old client's handshake. Na why one server,
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py), produce both the before
and after traces wey dey below:

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

Na the client change be the place wey downgrade fit hide. Hand-built layers still dey speak
2025-11-25 for SDK 2.3.0. `Client` dey test by default:

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

The [Python card](cards/python.md) get the complete before and after, with the
mode table and the traces dem capture.

## Read the wire: before, after, and fallback

Na the annotated transcript for dis lab be this. Dem build am from the three committed
traces inside [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces). Each `→` or `←`
line na one JSON-RPC message, dem don make am compact, with `…` where dem trim fields.
`→` na client go server, and `←` na server go client.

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

The trace files get `event` records too, like `probe` and `negotiated`.
Those na notes from the client, no be wire messages. `prove_revision()` no dey use
dem and dey decide the era from the messages only.

> [!TIP]
> Na to read this transcript. The one wey machine dey check na
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) inside the
> stateless core lesson. [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> dey replay am against server for any language, as dem show for
> [Check every language against one transcript](#check-every-language-against-one-transcript).

## Decide when to fall back

The [stdio backward-compatibility rules](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
talk say client wey support both eras **SHOULD** test with `server/discover`
before e send any other request. The result go decide the era:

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

The fallback **MUST NOT** depend on one particular error code, because old
servers dey answer unknown pre-`initialize` request with "implementation-defined
errors (wey common `-32601` or `-32602`) or dem no answer at all"
([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### stdio results

| Test result | Wetin spec talk | Dis lab `negotiate()` | SDK 2.3.0 `mode="auto"` | Test |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | Modern. Choose version from `supportedVersions`. | Modern | Modern | `test_discover_success_runs_modern` |
| (b) `-32022` wey get mutual version | Modern. Use one version wey dem list; no fall back. | Try again once with that version | Try again once | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`, no mutual version | Modern. No fall back. | `NoMutualVersionError` | Raise error if `supported` list only modern versions; if no be so, e fall back | `test_no_mutual_version_never_falls_back` |
| `-32020` or `-32021` | Recognized modern errors show say server na modern | `ModernPeerError` | Fall back | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`, another error, or result wey no be `DiscoverResult` | Legacy. Fall back. | E fall back only if permission dey | Fall back | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) No reply before timeout | Legacy. Fall back. | E fall back only if permission dey; you fit inject the timeout | E fall back after 10 seconds | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| Permission error (`-32010`, na implementation-defined code wey dis lab dey use) | If we follow the exact wording, "any other error", so legacy | `PermissionDeniedError`; e no ever fall back | Fall back | `test_permission_error_on_the_probe_never_falls_back` |

The SDK column come from `negotiate_auto` inside
`mcp/client/_probe.py` (L52-114). The SDK dey try again if version dey mutual `-32022` (L72-77)
and e send `initialize` for every other JSON-RPC error (L80-81). The probe
timeout na `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

The permission row na the one place wey dis lab deliberately no follow the exact wording of
the spec. The
[versioning page](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
talk say anything wey no be recognized modern error "show say na legacy
server." The lab dey treat permission error as no proof for either side and
stop. Client fit always do this: modern-only client go fail here
anyway, and an `initialize` wey dem send without permission no go fix the
permission problem.

### Streamable HTTP results

For HTTP, client wey support both eras **MAY** try modern request first. For
`400 Bad Request`, e **SHOULD** check the body: recognized modern error
mean say e suppose try again or correct the request, while empty or unknown body mean say
e suppose fall back
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| Response | Dis lab | Test |
| --- | --- | --- |
| 400 with empty body | Possible legacy. E fall back only if permission dey. | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 or 403 | `PermissionDeniedError`, even when permission to use legacy dey | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx, 405, 3xx, or timeout | `PeerUnavailableError`. Service outage no be proof of era. | Policy code cover am; no frozen peer dey |

The HTTP rule concern `400` bodies. A `401` or `403` come from
[authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
no be versioning, so the lab no ever dey read am as era. TypeScript SDK probe
policy make the same choice. SDK 2.3.0 `mode="auto"` no dey do that: for HTTP,
plain 401 turn to JSON-RPC error and the client downgrade.
`test_sdk_auto_mode_downgrades_on_a_bare_401` record that behavior so you
fit see why the lab put wrapper around am.

> [!IMPORTANT]
> Downgrade wey missing token cause go hide the real problem. The client
> go connect with 2025-11-25, then e go fail later, or e go work with fewer features, and
> nobody go check the credentials. Raise permission errors before you consider
> the era.

## Make silent downgrade fail

The spec compatibility matrix talk say modern-only client go fail against legacy
server, and the client **SHOULD** test first so e go fail
in a predictable way and "show the user a useful error wey tell am wetin to do"
([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
The lab dey enforce am two times:

1. **When e connect.** `negotiate(allow_legacy=False)` raise
   `DowngradeRefusedError` when the probe show say na legacy.
2. **From the trace.** `require_modern(records)` raise `SilentDowngradeError`
   unless the wire show successful `server/discover` and every later
   request carry `2026-07-28` inside `_meta`. Use am as CI guard.

`test_client_requiring_modern_fails_loudly_on_old_peer` dey cover both.
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` dey show
why the second guard matter: `Client(mode="2026-07-28")` no send probe, so
the old peer run the `tools/call` before SDK reject the reply. The trace
show say the call run, and `require_modern` flag am.

## Unsupported no mean say e fail

When peer no advertise capability, or e no list one tool, the lab
dey report `unsupported` and no send anything. A `failed` outcome mean say the request
don go out and something don spoil: a JSON-RPC error, `isError`, or result wey
spoil the tool's `outputSchema`. The two need different fixes. Unsupported
mean say you go choose another way. Failed mean say you go investigate.

Di [tools specification](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
talk say servers **MUST** return structured results wey follow the output
schema, and clients **SHOULD** validate dem. SDK 2.3.0 dey validate on
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) and e raise "Invalid structured content returned by tool" (L1154). Di
lab dey report am as `failed`, for both eras.

| Case | Outcome | Test |
| --- | --- | --- |
| `structuredContent` follow `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` no follow `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| Legacy peer wey no get resources capability | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## Language differences

Each SDK still dey use 2025-11-25 as default somewhere, so upgrade by itself fit
leave you for the old revision. This table show wetin you need change. Each card get
the details and source lines.

| Language | Before (2025-11-25 style) | After (2026-07-28) | Downgrade trap | Source | Card |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` with `mode="auto"` or `mode="2026-07-28"` | Over HTTP, `mode="auto"` e downgrade for bare 401; pin no send probe | [Migrating to v2](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x; `server.connect(new StdioServerTransport())`; `client.connect(transport)` | Client, server, and core 2.4.0 plus `@modelcontextprotocol/node` 2.1.2; `serveStdio()` or `createMcpHandler()` with `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | A default `connect()` still be the 2025 handshake | [Support 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | Stateful HTTP; `ProtocolVersion` remain for earlier revision | `ProtocolVersion = "2026-07-28"` for server and client options; `WithHttpTransport(o => o.Stateless = true)` | Client wey no pin dey fall back after 5 seconds `DiscoverProbeTimeout`, wey cold start fit miss | [v2.0.0 release](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` and `.client`, including the legacy stateless server | `io.modelcontextprotocol.modern.server.McpServer` and `.modern.client.McpClient`; Spring AI `protocol=MODERN` | Legacy stateless no be 2026-07-28; Spring AI still dey use legacy if setting no dey | [v2.2.0 release](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` with `ClientLifecycleMode::Discover` or `Auto`; `with_legacy_session_mode(false)` | `serve()` still dey run `initialize` | [rmcp-v3.0.0 release](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

Go and Ruby no dey among the tracks for this course. The
[Go and Ruby reference notes](cards/reference-go-ruby.md) cover Go 1.9.0
`StreamableHTTPOptions.Stateless` and Ruby 1.13.0 subscription bus.

> [!NOTE]
> The difference rows come from each SDK tagged release notes and source. The
> shared transcript we run for every language on 2026-12-04. Each card
> talk which other snippets the author run.

### Check every language against one transcript

Every language stateless core server replay the same nine-step
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) with
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py). Run each one from
`03-GettingStarted/17-stateless-core/solution/<language>`:

| Language | Folder | Build | Transcript test | Run here |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | Yes: `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` then `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | Yes, with one stdio workaround (see below) |
| C# | `dotnet` | `dotnet restore` then `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | Yes: `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | Yes: `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | Yes: `Ran 1 test`, `OK` |

The commands dey use Windows paths. For macOS or Linux, use forward slashes.
Sample CI dey run the same transcript for all five languages.

The transcript find one SDK difference. TypeScript SDK 2.4.0 `serveStdio`
stop checking the protocol version after the first modern request, so one
unsupported version reach the server instead of e returning `-32022`. The
TypeScript solution add one labelled check for each request. The
[TypeScript card](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
explain am.

The [capability matrix](capability-matrix.md) list, for each feature and
language, the test wey prove am, the cases wey suppose be
unsupported, and why one cell be UNVERIFIED.

The optional [dated remote observation](remote-observations/README.md) show
why this difference matter: on December 5, Microsoft Learn reject modern
discovery, while one separately selected legacy connection negotiate 2025-06-18.
The captures no change the course July target. The normal lab still dey offline.

## Tiers and tools dey answer different questions

- **SDK tiers.** For the [SDK list](https://modelcontextprotocol.io/docs/sdk),
  Rust and Ruby dey Tier 1 and Java dey Tier 2. Tier no promise
  extension support: the [SDK tiers page](https://modelcontextprotocol.io/community/sdk-tiers)
  talk say extensions like Tasks "no be requirement for any tier."
- **Three checks, three questions.** Package restore dey answer "Do the pinned
  versions resolve?" One [Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  success dey answer "This server answer this one client?" One passing
  [upstream conformance](https://github.com/modelcontextprotocol/conformance)
  scenario dey answer "The server dey behave the way the scenario expect?"
  Conformance v0.1.16 come out on 2026-03-27, before the 2026-07-28
  revision, so check whether one scenario cover the revision wey you target. None of
  the three tell you which revision one particular connection use. The trace
  tell you.

## Run the lab

From [`solution/python`](solution/python/README.md), install the pinned SDK
and test one modern peer, then one legacy peer:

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

The second command go exit with code 1, na intentional. The
[Python solution](solution/python/README.md) list the other peers: one wey no talk, one wey send rubbish, and one wey refuse with permission error.
Verify

## Verify

From `solution/python`, run:

```powershell
python -W error -m unittest -v test_migration
```

Expect `Ran 25 tests` and `OK`. The suite no need network, and tests
wey dey wait for silent peer pass after 0.5-second timeout instead of sleeping. E
still check say:

- The before, after, and fallback traces we commit prove 2025-11-25,
  2026-07-28, and one intentional fallback, and fresh capture match dem
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- SDK 2.3.0 reject an `x-mcp-header` annotation for one `float` parameter when
  you register the tool (`test_x_mcp_header_is_validated_at_registration`).
  The [tools specification](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  allow the annotation only for integer, string, and boolean parameters.

The [Python solution README](solution/python/README.md#verify) connect all 25
tests to wetin dem prove.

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
- The TypeScript, C#, Java, Rust, Go, and Ruby source dey listed for each
  [card](#language-deltas).
- The frozen peers for `solution/python` use only standard library for
  their wire bytes, so SDK upgrade no fit change wetin dem send.

Return to the [module learning path](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->