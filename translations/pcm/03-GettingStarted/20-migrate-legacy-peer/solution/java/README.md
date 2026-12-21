# Exercise for old-peer for Java

> Dis lesson target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Na Java version of di lesson old-peer/modern-peer exercise. You
connect di official
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
to di same frozen peers wey di [Python solution](../python/README.md) dey use,
then prove from di wire which protocol revision run. E cover core features
only. No extension exercises dey for Java.

Java SDK 2.2.0 no get automatic fallback. E modern client
(`io.modelcontextprotocol.modern.client`) dey speak only 2026-07-28 and e no ever
send `initialize`. E legacy client (`io.modelcontextprotocol.client`)
dey speak di 2025 revisions and e always start wit `initialize`. Dem no
switch go di other one. So dis solution make di downgrade clear,
na choice wey you opt into, and di tests show say client wey need 2026-07-28
go fail clear-clear wit old peer, instead make e dey run 2025-11-25 quietly.

Read di [lesson](../../README.md) and di
[Java migration card](../../cards/java.md) first. Dem explain di rules wey dis
suite dey check.

## Wetin You Need Before You Start

- Temurin JDK 25 (wey we check wit 25.0.5.1+2) and Maven 3.9.x (wey we check wit
  3.9.11).
- Python 3.10 or later for your `PATH` as `python`. Di peers dey use only di
  Python standard library, so you no need install anything for dem. If your
  interpreter get another name, set di `PYTHON` environment variable, for
  example `$env:PYTHON = "python3"`.

Di project pin `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
2.0.20 for logs, and JUnit 6.1.3.

## Run di tests

From dis folder:

```powershell
mvn -B -ntp verify
```

Expect `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` and
`BUILD SUCCESS` for about 20 seconds. Each test start im own peer process
and stop am wen di test finish. To run one class, add
`-Dtest=SilentDowngradeTest`.

Di run dey print some SDK log lines on purpose too. Na wetin dem expect:

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`: legacy peer answer di probe wit `{}`.
- `Ignoring a malformed message from the server` and
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  di garbage peer, as modern and then legacy transport see am.
- `Tool call result validation failed`: di legacy client dey reject
  `--bad-output`.
- `MCP server process failed with code 1`: Windows dey report dis exit code
  wen di legacy client stop peer.

## How di suite dey work

Di suite no include MCP server. Di tests start di Python peers
from `../python` wit `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| Peer | Wetin e be |
| --- | --- |
| `auth_error_peer.py` | Strict 2026-07-28 stdio server. `get_forecast` need `WEATHER_TOKEN=let-me-in`, or e go return `-32010`. E dey answer `initialize` wit `-32022`. Wit di token, na di modern peer. |
| `legacy_peer.py` | Frozen 2025-11-25 stdio server. `--discover-error` dey choose how e go answer `server/discover`: `-32601`, `-32602`, `-32000`, `{}`, or stay quiet. |
| `broken_peer.py` | Dead peer wey dey quiet or write garbage. |
| `http_peer.py` | Frozen 2025-11-25 Streamable HTTP server wey dey answer `server/discover` wit 400, 401, or 403. |
<!-- markdownlint-enable MD013 -->

Di classes for `src/main/java/com/microsoft/mcp/sample/migration` dey do di
lab work:

- `Negotiator` na di connection policy. E dey probe wit `server/discover`
  through di modern client and decide di era from di reply. E go fall
  back to di legacy client only wen `Options.allowLegacy()` na true.
  `Options.strict()` no dey fall back.
- `RecordingTransport` and `RecordingLegacyTransport` dey wrap di SDK own
  transports and record every JSON-RPC message inside one `WireTrace`.
- `RevisionProof.prove()` dey decide from di trace alone which revision run.
  `requireModern()` dey throw `SilentDowngrade` unless di trace show say
  successful `server/discover` and every request wey follow carry `2026-07-28`
  inside `_meta`. Use am as CI guard.
- `Exercise.tryTool()` and `tryResources()` dey return `Outcome`:
  `unsupported` wen di peer no advertise capability or list any tool
  (dem no send anything), `failed` wen request go out and e break, or `ok`.
- `NegotiationException` get one subclass for each policy outcome:
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`, and `SilentDowngrade`. Tests dey check di type, no be only
  say something fail.

### How dem dey record di wire

Both SDK clients dey take transport wey you build and pass give dem. Di modern
`McpClientTransport` get one method, `exchange()`, so `RecordingTransport`
dey record each request before e hand di request give real transport, and
dey record each message wey come back. `RecordingLegacyTransport` dey do di
same thing for di legacy `sendMessage()` and `connect()` methods.

Every message wey client send dey pass through di wrapper, so di list of sent
methods complete. Wen test dey check say client send exactly
`server/discover`, `tools/list`, and `tools/call`, e prove say no
`initialize` go out. Di peer no need cooperate.

## Wetin each test dey prove

Test names dey show as `Class.method`. Each class follow di Python class
inside [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) wey im name end with
`Tests` instead of `Test`. For example, `StdioCompatibilityTest` follow
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| Test | Wetin e dey prove | Rule |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | Against di modern peer, strict client negotiate `2026-07-28`. Di client send exactly `server/discover`, `tools/list`, `tools/call`, so no `initialize`. `structuredContent` match di `outputSchema`, and `requireModern()` pass. | Dual-era client "**SHOULD** probe wit `server/discover` before e send any other request" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | One `-32022` wey list `2026-07-28` make di SDK try again `server/discover` one time. Di result na modern, no fallback, even wen legacy dey allowed. E use stub transport. | "Di client **SHOULD** choose one version wey both sides support from di `supported` list and try di request again" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | One `-32022` wey list only `2099-01-01` dey throw `NoMutualVersion`, even wen legacy dey allowed. E use stub. | Versioning: "or show user one error if no compatible version dey"; stdio: "No **fall** back to `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` and `-32021` dey throw `ModernPeer`. E use stub. | "one recognized modern JSON-RPC error ... dey identify modern server" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`, and `{}` all dey fall back to `initialize` for `2025-11-25` wen legacy dey allowed. Di trace na `server/discover`, `initialize`, `notifications/initialized`, `tools/list`, and `requireModern()` dey reject am as `legacy`. | "Di fallback **MUST NOT** depend on one particular error code" (stdio) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | No reply within di 1-second probe timeout go make am fall back wen dem allow am. Strict client dey throw `DowngradeRefused` ("no reply to server/discover within 1s") instead. | "e no respond within reasonable timeout: di server na legacy" (stdio) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | Silent or garbage peer dey throw `PeerUnavailable` within 7 seconds, even after fallback. Di trace remain `unproven`. | Practice: set limit for every wait |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | Strict client against `legacy_peer` (`-32601` and `-32000`) dey throw `DowngradeRefused` wit di message "server/discover failed with -32601 (Method not found). Di peer fit be 2025-11-25 server, but dis client need 2026-07-28 and e no go fall back to initialize." Na only `server/discover` go out. | Modern client against legacy server: "For stdio, clients **SHOULD** send `server/discover` first so e go fail in predictable way; di client go then show user useful error" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | Bare modern client, wey no do probe, send `tools/call` to `legacy_peer`. Di peer run am under 2025 rules, and di SDK return di forecast wit no error. Na only `requireModern()` dey notice: "di trace show unproven: dem answer di requests, but handshake or discovery no succeed". | "probing still dey **RECOMMENDED**: some legacy servers ... go process method wey fit belong to any era (like `tools/call`) under legacy rules" (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | Di SDK legacy client send `initialize` and `notifications/initialized` and e get `2025-11-25`. You go get 2025 only if you choose dat package. `requireModern()` still dey reject di trace as `legacy`. | Practice: make di downgrade choice dey clear |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | Trace wey both `server/discover` and `initialize` succeed dey prove `conflict`, and `requireModern()` dey reject am. | Practice: di lab trace guard |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` for di probe (`--guard-discover`) dey throw `PermissionDenied`, even wen dem allow legacy. | Di lab deliberately no follow di exact wording for di spec; see [Decide wen to fall back](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | Without di token, di era go remain modern and `get_forecast` na `failed` wit "JSON-RPC error -32010: Permission denied: set WEATHER_TOKEN". `requireModern()` still dey pass. | Practice: fix credentials, no downgrade |
| `PermissionTest.http401And403NeverTriggerDowngrade` | HTTP 401 and 403 for di probe dey throw `PermissionDenied`, and na only `server/discover` go out. Di SDK `McpHttpStatusException` dey keep di `WWW-Authenticate` challenge (`resource_metadata=` or `insufficient_scope`). | Practice: 401 and 403 come from [authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), no be versioning |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | Empty 400 dey make strict client throw `DowngradeRefused`. When dem allow legacy, legacy HTTP client dey fall back for the same URL, and `get_forecast` e dey work without any credentials at all. Na why fallback dey opt-in. | "For `400 Bad Request`, the client **SHOULD** check the response body before e fall back"; "If the body empty or no be recognized modern JSON-RPC error, fall back to `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | Valid `structuredContent` dey `ok` for both eras. | "Servers **MUST** provide structured results wey follow this schema" ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | With `--bad-output`, the modern client dey return the bad content without checking am, so `Exercise` dey validate am and report `failed` ("Invalid structured content: ..."). The legacy client dey reject am by itself ("Tool call result validation failed"). The bad content dey on the wire, so the tool really run. | "Clients **SHOULD** validate structured results against this schema" (tools) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | For both eras, `resources` and the `get_alerts` tool dey `unsupported`. After dem connect, the only request wey dem send na `tools/list`; dem no send `resources/list` or `tools/call` . | Practice: unsupported and failed need different fixes; see [Unsupported no mean failed](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | The Java trace guard agree with the Python one for the transcripts wey dey inside `../python/traces`: `before` dey `legacy` for `2025-11-25`, `after` pass `requireModern()` without `initialize`, and `fallback` dey `legacy` after one `-32601` probe reply. | Practice: check every language against one transcript |
<!-- markdownlint-enable MD013 -->

## SDK behavior wey dem observe

These come from test runs on 2026-12-05 with Java SDK 2.2.0, JDK
25.0.5.1+2, Maven 3.9.11, and Python 3.13.14 for Windows.

- **No automatic fallback.** The modern client no dey send `initialize`, and
  you no fit change the version list: the `protocolVersions()` builder method
  dey package-private (`McpClient.java` L165), and the list dey default to
  `[2026-07-28]` (L91). The legacy client dey always send `initialize`. To
  support both eras, your code dey choose the client, as `Negotiator` dey do.
- **No automatic probe.** The modern client dey call `server/discover` only when
  you call `discover()`. Without am, a call to old peer fit succeed
  without anybody noticing, as `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` dey show.
- **When `resultType` no dey there, e count as `complete`.** The 2025 reply no get
  `resultType`, and the modern client accept am. The
  [lesson 18 Java README](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  describe the same gap.
- **A `{}` reply decode as a `DiscoverResult`.** The SDK dey add default values
  and log warning. `Negotiator` dey check the raw reply for
  `supportedVersions`, so `{}` dey count as legacy.
- **The modern client no dey check `outputSchema`.** `Exercise` dey validate
  `structuredContent` with the SDK own `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **The legacy client dey check `outputSchema`** when you turn on
  `enableCallToolSchemaCaching(true)`. E come throw
  `IllegalArgumentException` ("Tool call result validation failed"). With
  caching on, e still dey send `tools/list` inside `initialize()`, na why
  the fallback trace dey end with `tools/list`.
- **`-32022` dey retry am once** with the first version for the client's list wey
  the error `supported` get. If no be so, the client dey throw
  `McpException`. `-32021` dey arrive as `McpMissingClientCapabilityException`,
  one subclass of `McpException`.
- **HTTP errors keep their details.** `McpHttpStatusException` get
  `statusCode()`, `headers()`, and `body()`, so you fit read the
  `WWW-Authenticate` challenge and start the auth flow.
- **The modern stdio transport dey drop lines wey no be JSON-RPC**, so a
  peer wey dey send rubbish look like one wey no dey respond: the probe dey end with
  `McpTimeoutException`.
- **A stdio fallback dey restart the peer.** The two clients no share one
  transport, so the legacy client dey start a fresh process. Over HTTP, e
  dey reuse the URL.

## Unsupported wey dem expect

These na things wey Java SDK 2.2.0 no dey offer. The tests treat dem as
expected, no be as failures:

- **Automatic mode wey support both eras.** Python own `mode="auto"` and TypeScript own
  `versionNegotiation: { mode: 'auto' }` no get Java equivalent; the
  evidence dey inside [SDK behavior wey dem observe](#observed-sdk-behavior). So
  Python own `test_sdk_auto_mode_downgrades_on_a_bare_401` no get Java
  equivalent: no auto mode dey to downgrade.
- **Choosing a protocol version for the modern client.**
- **Output-schema validation for the modern client.** `Exercise` dey do am.
- **Rejecting when `resultType`.** The decoded result no dey show
  whether the field no dey there, so na only the trace guard fit check am.
- **Extensions, including Tasks.** See the
  [card](../../cards/java.md#tier-and-extensions).

## The official SDK, no be LangChain4j

This suite dey use `io.modelcontextprotocol.sdk:mcp`, the official Java SDK for
the [SDK list](https://modelcontextprotocol.io/docs/sdk). LangChain4j no be
the official MCP SDK, and one LangChain4j sample no show 2026-07-28 conformance.
Spring AI 2.1.0 dey build on the official SDK, but e still dey use the
legacy protocol unless you set `protocol: MODERN`; see the
[card](../../cards/java.md#choose-the-library).

## NO BE VERIFIED

- **Sample CI.** The folder dey registered inside `.github/samples.json`, and
  `python .github/scripts/samples_ci.py --run` pass locally (19 tests).
  E never run for GitHub Actions yet. The Maven job need Python for the
  runner to start the peers.
- **macOS and Linux.** Na Windows dem run. The peers and timeouts no
  depend on the OS, but the log lines fit differ.
- **Spring AI `protocol: MODERN`.** The suite dey use the SDK directly.
- **`-32022`, `-32020`, and `-32021` from one real peer.** No frozen peer dey send
  dem, so these tests dey use stub transport.
- **HTTP 5xx, 405, 3xx, and HTTP timeouts.** `Negotiator` dey treat dem as one
  outage (`PeerUnavailable`), but no frozen peer dey send dem, so no test
  cover dem.
- **The rubbish line for the trace.** The modern stdio transport dey drop am
  before `RecordingTransport` see am, so the trace no fit show am.
- **`modern_peer.py`.** E need the Python SDK. This suite dey use the
  standard-library `auth_error_peer.py` with the token as the modern peer, so
  you no need install anything for Python.
- **Python other checks.** `RegistrationTests` dey check one Python server
  `x-mcp-header` registration, and
  `test_fresh_captures_match_the_committed_traces` dey record the transcripts again
  with the Python SDK. This suite na client-only and e no get either of dem.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->