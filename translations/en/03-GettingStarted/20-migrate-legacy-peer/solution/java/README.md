# Old-peer exercise in Java

> This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

This is the Java version of the lesson's old-peer/modern-peer exercise. You
connect the official
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
to the same frozen peers that the [Python solution](../python/README.md) uses,
then prove from the wire which protocol revision ran. It covers core features
only. There are no extension exercises for Java.

Java SDK 2.2.0 has no automatic fallback. Its modern client
(`io.modelcontextprotocol.modern.client`) speaks only 2026-07-28 and never
sends `initialize`. Its legacy client (`io.modelcontextprotocol.client`)
speaks the 2025 revisions and always starts with `initialize`. Neither one
switches to the other. So this solution makes the downgrade an explicit,
opt-in choice, and the tests show that a client that requires 2026-07-28
fails loudly on an old peer instead of quietly running 2025-11-25.

Read the [lesson](../../README.md) and the
[Java migration card](../../cards/java.md) first. They explain the rules this
suite checks.

## Prerequisites

- Temurin JDK 25 (checked with 25.0.5.1+2) and Maven 3.9.x (checked with
  3.9.11).
- Python 3.10 or later on your `PATH` as `python`. The peers use only the
  Python standard library, so you don't install anything for them. If your
  interpreter has another name, set the `PYTHON` environment variable, for
  example `$env:PYTHON = "python3"`.

The project pins `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
2.0.20 for logs, and JUnit 6.1.3.

## Run the tests

From this folder:

```powershell
mvn -B -ntp verify
```

Expect `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` and
`BUILD SUCCESS` in about 20 seconds. Each test starts its own peer process
and stops it when the test ends. To run one class, add
`-Dtest=SilentDowngradeTest`.

The run also prints some SDK log lines on purpose. These are expected:

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`: a legacy peer answered the probe with `{}`.
- `Ignoring a malformed message from the server` and
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  the garbage peer, as seen by the modern and then the legacy transport.
- `Tool call result validation failed`: the legacy client rejecting
  `--bad-output`.
- `MCP server process failed with code 1`: Windows reports this exit code
  when the legacy client stops a peer.

## How the suite works

The suite doesn't include an MCP server. The tests start the Python peers
from `../python` with `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| Peer | What it is |
| --- | --- |
| `auth_error_peer.py` | A strict 2026-07-28 stdio server. `get_forecast` needs `WEATHER_TOKEN=let-me-in`, or it returns `-32010`. It answers `initialize` with `-32022`. With the token, it's the modern peer. |
| `legacy_peer.py` | A frozen 2025-11-25 stdio server. `--discover-error` picks how it answers `server/discover`: `-32601`, `-32602`, `-32000`, `{}`, or silence. |
| `broken_peer.py` | A dead peer that's silent or writes garbage. |
| `http_peer.py` | A frozen 2025-11-25 Streamable HTTP server that answers `server/discover` with 400, 401, or 403. |
<!-- markdownlint-enable MD013 -->

The classes in `src/main/java/com/microsoft/mcp/sample/migration` do the
lab's work:

- `Negotiator` is the connection policy. It probes with `server/discover`
  through the modern client and decides the era from the reply. It falls
  back to the legacy client only when `Options.allowLegacy()` is true.
  `Options.strict()` never falls back.
- `RecordingTransport` and `RecordingLegacyTransport` wrap the SDK's own
  transports and record every JSON-RPC message in one `WireTrace`.
- `RevisionProof.prove()` decides from the trace alone which revision ran.
  `requireModern()` throws `SilentDowngrade` unless the trace shows a
  successful `server/discover` and every later request carried `2026-07-28`
  in `_meta`. Use it as a CI guard.
- `Exercise.tryTool()` and `tryResources()` return an `Outcome`:
  `unsupported` when the peer doesn't advertise a capability or list a tool
  (nothing is sent), `failed` when a request went out and broke, or `ok`.
- `NegotiationException` has one subclass per outcome of the policy:
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`, and `SilentDowngrade`. Tests assert the type, not just
  that something failed.

### How the wire is recorded

Both SDK clients take a transport that you build and pass in. The modern
`McpClientTransport` has one method, `exchange()`, so `RecordingTransport`
records each request before it hands the request to the real transport, and
records each message that comes back. `RecordingLegacyTransport` does the
same for the legacy `sendMessage()` and `connect()` methods.

Every message a client sends passes through the wrapper, so the list of sent
methods is complete. When a test asserts that the client sent exactly
`server/discover`, `tools/list`, and `tools/call`, that proves no
`initialize` went out. The peer doesn't have to cooperate.

## What each test proves

Test names are shown as `Class.method`. Each class mirrors the Python class
in [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) whose name ends in
`Tests` instead of `Test`. For example, `StdioCompatibilityTest` mirrors
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| Test | What it proves | Rule |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | Against the modern peer, a strict client negotiates `2026-07-28`. The client sends exactly `server/discover`, `tools/list`, `tools/call`, so no `initialize`. `structuredContent` matches the `outputSchema`, and `requireModern()` passes. | A dual-era client "**SHOULD** probe with `server/discover` before sending any other request" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | A `-32022` that lists `2026-07-28` makes the SDK retry `server/discover` once. The result is modern, with no fallback, even when legacy is allowed. Uses a stub transport. | "The client **SHOULD** select a mutually supported version from the `supported` list and retry the request" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | A `-32022` that lists only `2099-01-01` throws `NoMutualVersion`, even when legacy is allowed. Uses a stub. | Versioning: "or surface an error to the user if no compatible version exists"; stdio: "Do **not** fall back to `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` and `-32021` throw `ModernPeer`. Uses a stub. | "a recognized modern JSON-RPC error ... identifies a modern server" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`, and `{}` all fall back to `initialize` at `2025-11-25` when legacy is allowed. The trace is `server/discover`, `initialize`, `notifications/initialized`, `tools/list`, and `requireModern()` rejects it as `legacy`. | "The fallback **MUST NOT** be keyed to one specific error code" (stdio) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | No reply within the 1-second probe timeout falls back when allowed. A strict client throws `DowngradeRefused` ("no reply to server/discover within 1s") instead. | "does not respond within a reasonable timeout: the server is legacy" (stdio) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | A silent or garbage peer throws `PeerUnavailable` within 7 seconds, even after a fallback. The trace stays `unproven`. | Practice: bound every wait |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | A strict client against `legacy_peer` (`-32601` and `-32000`) throws `DowngradeRefused` with the message "server/discover failed with -32601 (Method not found). The peer may be a 2025-11-25 server, but this client requires 2026-07-28 and won't fall back to initialize." Only `server/discover` went out. | Modern client against legacy server: "On stdio, clients **SHOULD** send `server/discover` first to fail deterministically; the client then surfaces an actionable error to the user" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | A bare modern client, with no probe, sends `tools/call` to `legacy_peer`. The peer runs it under 2025 rules, and the SDK returns the forecast with no error. Only `requireModern()` notices: "the trace shows unproven: requests were answered, but no handshake or discovery succeeded". | "probing is still **RECOMMENDED**: some legacy servers ... would process an era-ambiguous method (such as `tools/call`) under legacy semantics" (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | The SDK's legacy client sends `initialize` and `notifications/initialized` and gets `2025-11-25`. You get 2025 only by choosing that package. `requireModern()` still rejects the trace as `legacy`. | Practice: make the downgrade a visible choice |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | A trace where both `server/discover` and `initialize` succeeded proves `conflict`, and `requireModern()` rejects it. | Practice: the lab's trace guard |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` on the probe (`--guard-discover`) throws `PermissionDenied`, even when legacy is allowed. | The lab's deliberate departure from the letter of the spec; see [Decide when to fall back](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | Without the token, the era stays modern and `get_forecast` is `failed` with "JSON-RPC error -32010: Permission denied: set WEATHER_TOKEN". `requireModern()` still passes. | Practice: fix credentials, never downgrade |
| `PermissionTest.http401And403NeverTriggerDowngrade` | HTTP 401 and 403 on the probe throw `PermissionDenied`, and only `server/discover` went out. The SDK's `McpHttpStatusException` keeps the `WWW-Authenticate` challenge (`resource_metadata=` or `insufficient_scope`). | Practice: 401 and 403 come from [authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), not versioning |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | An empty 400 makes a strict client throw `DowngradeRefused`. When legacy is allowed, the legacy HTTP client falls back at the same URL, and `get_forecast` works with no credentials at all. That's why the fallback is opt-in. | "On `400 Bad Request`, the client **SHOULD** inspect the response body before falling back"; "If the body is empty or is not a recognized modern JSON-RPC error, fall back to `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | Valid `structuredContent` is `ok` in both eras. | "Servers **MUST** provide structured results that conform to this schema" ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | With `--bad-output`, the modern client returns the bad content unchecked, so `Exercise` validates it and reports `failed` ("Invalid structured content: ..."). The legacy client rejects it itself ("Tool call result validation failed"). The bad content is on the wire, so the tool did run. | "Clients **SHOULD** validate structured results against this schema" (tools) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | In both eras, `resources` and the `get_alerts` tool are `unsupported`. After connecting, the only request sent is `tools/list`; neither `resources/list` nor `tools/call` goes out. | Practice: unsupported and failed need different fixes; see [Unsupported isn't failed](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | The Java trace guard agrees with the Python one on the transcripts in `../python/traces`: `before` is `legacy` at `2025-11-25`, `after` passes `requireModern()` with no `initialize`, and `fallback` is `legacy` after a `-32601` probe reply. | Practice: check every language against one transcript |
<!-- markdownlint-enable MD013 -->

## Observed SDK behavior

These come from test runs on 2026-12-05 with Java SDK 2.2.0, JDK
25.0.5.1+2, Maven 3.9.11, and Python 3.13.14 on Windows.

- **No automatic fallback.** The modern client never sends `initialize`, and
  you can't change its version list: the `protocolVersions()` builder method
  is package-private (`McpClient.java` L165), and the list defaults to
  `[2026-07-28]` (L91). The legacy client always sends `initialize`. To
  support both eras, your code picks the client, as `Negotiator` does.
- **No automatic probe.** The modern client calls `server/discover` only when
  you call `discover()`. Without it, a call to an old peer can succeed
  silently, as `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` shows.
- **An absent `resultType` counts as `complete`.** The 2025 reply has no
  `resultType`, and the modern client accepts it. The
  [lesson 18 Java README](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  describes the same gap.
- **A `{}` reply decodes as a `DiscoverResult`.** The SDK fills in defaults
  and logs a warning. `Negotiator` checks the raw reply for
  `supportedVersions`, so `{}` counts as legacy.
- **The modern client doesn't check `outputSchema`.** `Exercise` validates
  `structuredContent` with the SDK's own `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **The legacy client checks `outputSchema`** when you turn on
  `enableCallToolSchemaCaching(true)`. It then throws
  `IllegalArgumentException` ("Tool call result validation failed"). With
  caching on, it also sends `tools/list` inside `initialize()`, which is why
  the fallback trace ends with `tools/list`.
- **`-32022` is retried once** with the first of the client's versions that
  the error's `supported` list contains. Otherwise the client throws
  `McpException`. `-32021` arrives as `McpMissingClientCapabilityException`,
  a subclass of `McpException`.
- **HTTP errors keep their details.** `McpHttpStatusException` has
  `statusCode()`, `headers()`, and `body()`, so you can read the
  `WWW-Authenticate` challenge and start the auth flow.
- **The modern stdio transport drops lines that aren't JSON-RPC**, so a
  garbage peer looks like a silent one: the probe ends with
  `McpTimeoutException`.
- **A stdio fallback restarts the peer.** The two clients don't share a
  transport, so the legacy client starts a fresh process. Over HTTP, it
  reuses the URL.

## Expected unsupported

These are things Java SDK 2.2.0 doesn't offer. The tests treat them as
expected, not as failures:

- **An automatic dual-era mode.** Python's `mode="auto"` and TypeScript's
  `versionNegotiation: { mode: 'auto' }` have no Java equivalent; the
  evidence is in [Observed SDK behavior](#observed-sdk-behavior). So
  Python's `test_sdk_auto_mode_downgrades_on_a_bare_401` has no Java
  counterpart: there's no auto mode to downgrade.
- **Choosing a protocol version on the modern client.**
- **Output-schema validation on the modern client.** `Exercise` does it.
- **Rejecting an absent `resultType`.** The decoded result doesn't say
  whether the field was absent, so the trace guard is the only check.
- **Extensions, including Tasks.** See the
  [card](../../cards/java.md#tier-and-extensions).

## The official SDK, not LangChain4j

This suite uses `io.modelcontextprotocol.sdk:mcp`, the official Java SDK on
the [SDK list](https://modelcontextprotocol.io/docs/sdk). LangChain4j isn't
the official MCP SDK, and a LangChain4j sample doesn't show 2026-07-28
conformance. Spring AI 2.1.0 builds on the official SDK, but it stays on the
legacy protocol unless you set `protocol: MODERN`; see the
[card](../../cards/java.md#choose-the-library).

## UNVERIFIED

- **Sample CI.** The folder is registered in `.github/samples.json`, and
  `python .github/scripts/samples_ci.py --run` passed locally (19 tests).
  It hasn't run in GitHub Actions yet. The Maven job needs Python on the
  runner to start the peers.
- **macOS and Linux.** Only Windows was run. The peers and timeouts don't
  depend on the OS, but the log lines can differ.
- **Spring AI `protocol: MODERN`.** The suite uses the SDK directly.
- **`-32022`, `-32020`, and `-32021` from a real peer.** No frozen peer sends
  them, so these tests use a stub transport.
- **HTTP 5xx, 405, 3xx, and HTTP timeouts.** `Negotiator` treats them as an
  outage (`PeerUnavailable`), but no frozen peer sends them, so no test
  covers them.
- **The garbage line in the trace.** The modern stdio transport drops it
  before `RecordingTransport` sees it, so the trace can't show it.
- **`modern_peer.py`.** It needs the Python SDK. This suite uses the
  standard-library `auth_error_peer.py` with the token as the modern peer, so
  you don't install anything for Python.
- **Python's other checks.** `RegistrationTests` checks a Python server's
  `x-mcp-header` registration, and
  `test_fresh_captures_match_the_committed_traces` re-records the transcripts
  with the Python SDK. This suite is client-only and has neither.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->