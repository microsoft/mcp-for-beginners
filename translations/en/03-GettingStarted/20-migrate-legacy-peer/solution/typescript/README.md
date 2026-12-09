# Old-peer exercise in TypeScript

> This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

This is the TypeScript version of the lesson's old-peer/modern-peer exercise.
You connect the official TypeScript client to the same frozen peers that the
[Python solution](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) uses, then prove from the wire which protocol
revision ran. The tests show where SDK 2.4.0 falls back to 2025-11-25, where
it refuses, and how to make a silent downgrade fail.

Read the [lesson](../../README.md) and the
[TypeScript migration card](../../cards/typescript.md) first. They explain the
rules this suite checks.

## What you need

- Node.js 26.14.0.
- Python 3.10 or later on your `PATH` as `python`. The peers use only the
  Python standard library, so you don't install anything for them. If your
  interpreter is called `python3`, set `PYTHON=python3` before you run the
  tests.

The client is `@modelcontextprotocol/client` pinned to 2.4.0. TypeScript is
pinned to 6.0.3 and `@types/node` to 26.0.0. The `cross-spawn` override pins
the upstream 7.1.1 release commit `f408280b07671b1c24d22c7282259016da80403a`,
the same repository convention the [stateless core solution](../../../17-stateless-core/solution/typescript/README.md)
uses. npm checks the lockfile's archive integrity.

## Run the tests

From this folder:

```powershell
npm ci
npm run build
npm test
```

Expect `tests 30`, `pass 30` and `fail 0` in under 15 seconds. Each test
starts its own peer process and stops it when the test ends.

## How the suite works

The tests don't include an MCP server. They start the Python peers from
`../python` with `python <peer>.py`:

| Peer | What it is |
| --- | --- |
| `auth_error_peer.py` | A strict 2026-07-28 stdio server. `get_forecast` needs `WEATHER_TOKEN=let-me-in`, or it returns `-32010`. It answers `initialize` with `-32022`. |
| `legacy_peer.py` | A frozen 2025-11-25 stdio server. `--discover-error` picks how it answers `server/discover`. |
| `broken_peer.py` | A dead peer that's silent or writes garbage. |
| `http_peer.py` | A frozen 2025-11-25 Streamable HTTP server that answers `server/discover` with 400, 401 or 403. |

The helpers in `src` do the lab's work:

- `trace.ts` records every JSON-RPC message, on stdio (`recordTransport`) or
  HTTP (`recordingFetch`). `proveRevision()` decides from the trace alone
  which revision ran. `requireModern()` throws `SilentDowngradeError` unless
  the trace shows a successful `server/discover` and every later request
  carried `2026-07-28` in `_meta`. Use it as a CI guard.
- `peers.ts` starts the peers. `InPlaceStdioClientTransport` is an empty
  subclass of `StdioClientTransport`. SDK 2.4.0 runs the stdio probe on a
  short-lived sibling process only for the base class, so the subclass keeps
  the probe on the session's process, where the trace can see it.
- `outcomes.ts` reports `unsupported` when the peer doesn't advertise a
  capability or list a tool, without sending the request. It reports
  `failed` when a request went out and broke.
- `policy.ts` holds the lab's permission rule, described in
  [Observed SDK behavior](#observed-sdk-behavior).

## What each test proves

Test names are shown as `suite > test`.

| Test | What it proves | Rule |
| --- | --- | --- |
| a 2026-07-28 peer in auto mode > discovers 2026-07-28, never sends initialize, and gets schema-valid structured content | `mode: 'auto'` gives `getProtocolEra() === 'modern'` and `2026-07-28`. The trace is `server/discover`, `tools/list`, `tools/call`, every request carries `2026-07-28` in `_meta`, and `requireModern()` passes. | stdio: a dual-era client "**SHOULD** probe with `server/discover` before sending any other request" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| a 2026-07-28 peer in auto mode > probes on a sibling process with the base StdioClientTransport, so the session trace can't prove the era | With the base `StdioClientTransport`, the session trace starts at `tools/list`, so `proveRevision()` says `unproven` and `requireModern()` throws, even though `getProtocolEra()` says `modern`. | Practice: prove the era from a wire you recorded |
| a 2025-11-25 peer in auto mode > falls back to initialize when server/discover gets method-not-found, invalid-params, implementation-defined or empty-result (4 tests) | `-32601`, `-32602`, `-32000` and an empty result all fall back to `initialize` at `2025-11-25`. The call still works, and `requireModern()` throws. | stdio: "The fallback **MUST NOT** be keyed to one specific error code" |
| a 2025-11-25 peer in auto mode > shows initialize but not the probe when the base StdioClientTransport probes on a sibling process | With the sibling probe, the session trace shows `initialize` and `notifications/initialized` and no `server/discover`. | Practice, as above |
| a silent downgrade fails > pin mode refuses a 2025-11-25 peer before initialize | `{ pin: '2026-07-28' }` rejects with `SdkError` code `EraNegotiationFailed`. Only `server/discover` went out. | [Versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix), modern client against legacy server: "On stdio, clients **SHOULD** send `server/discover` first to fail deterministically" |
| a silent downgrade fails > pin mode with a sibling probe never starts the session's own process | With the sibling probe, pin mode fails before the session process sends anything. | Versioning, as above |
| a silent downgrade fails > the default mode speaks 2025-11-25 with no probe, and the trace guard catches it | The default mode (`'legacy'`) sends `initialize` first, connects at `2025-11-25`, and the call works. Only `requireModern()` notices. | Practice: the lab's trace guard |
| a silent downgrade fails > the default mode fails loudly against a 2026-07-28-only peer | The strict peer refuses `initialize` with `UnsupportedProtocolVersionError` (`-32022`) and `supported: ['2026-07-28']`, so `connect()` rejects. | [Versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix): a legacy client against a modern server fails, and the error code is implementation-defined. A modern-only server "**SHOULD** name the protocol versions it supports in any error it returns to an `initialize` request" |
| a peer that never answers the probe > counts as legacy on stdio after the 500 ms probe timeout in auto mode | No reply within `probe.timeoutMs` falls back to `initialize`. | stdio: "does not respond within a reasonable timeout: the server is legacy" |
| a peer that never answers the probe > fails in pin mode instead of falling back | The same silence rejects with `EraNegotiationFailed` in pin mode. | Versioning, as above: fail deterministically |
| a peer that never answers the probe > fails within the bound when the peer is dead (silent, garbage) | A dead peer rejects with `SdkError` code `RequestTimeout` within the probe and request timeouts. The trace stays `unproven`. | Practice: bound every wait |
| auth never selects an era over Streamable HTTP > a 401 on the probe rejects connect() and never sends initialize | A 401 rejects with `SdkHttpError` code `ClientHttpAuthentication`, status 401. The only HTTP exchange is the probe. | Practice: 401 and 403 come from [authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), not versioning |
| auth never selects an era over Streamable HTTP > a 403 with insufficient_scope escapes as InsufficientScopeError and never sends initialize | A 403 with `WWW-Authenticate: Bearer error="insufficient_scope"` rejects with `InsufficientScopeError`, which isn't an `SdkError`. No `initialize`. | Same as above |
| auth never selects an era over Streamable HTTP > a bare 403 on the probe rejects with ClientHttpForbidden | A 403 without that header rejects with `SdkHttpError` code `ClientHttpForbidden`. The test answers the probe with a local `fetch` stub. | Same as above |
| an outage is not era evidence over Streamable HTTP > a 500 on the probe rejects with EraNegotiationFailed | A 500 rejects with `SdkHttpError` code `EraNegotiationFailed`, status 500. Uses a stub. | Practice: an outage isn't era evidence |
| an outage is not era evidence over Streamable HTTP > no answer within the probe timeout rejects with RequestTimeout | A hung probe rejects with `SdkError` code `RequestTimeout` over HTTP. It doesn't fall back. Uses a stub. | Same as above |
| an empty 400 on the probe > falls back to 2025-11-25 in auto mode | An empty 400 falls back to `initialize`, then `tools/list` and `tools/call` work. | Streamable HTTP: on 400, the client "**SHOULD** inspect the response body"; an empty body means "fall back to `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| an empty 400 on the probe > fails in pin mode instead of falling back | The same 400 rejects with `EraNegotiationFailed` in pin mode. | Same as above |
| unsupported is not failed > reports a missing capability and a missing tool as unsupported without sending them | `resources` and `get_alerts` are `unsupported`. Neither `resources/list` nor `tools/call` goes out. | Practice: unsupported and failed need different fixes |
| a permission error is a failure, never a downgrade > a denied tools/call is failed, and the session stays on 2026-07-28 | `-32010` on `tools/call` is `failed`, the era stays `modern`, and no `initialize` goes out. With the token, the call is `ok`. | Practice: fix credentials, never downgrade |
| a permission error is a failure, never a downgrade > SDK 2.4.0 auto mode reads a denied stdio probe as legacy and sends initialize | With `--guard-discover`, the probe gets `-32010`, and `'auto'` sends `initialize` anyway. Records SDK behavior. | stdio, by the letter: "any other error ... the server is legacy" |
| a permission error is a failure, never a downgrade > the lab guard stops a denied stdio probe before initialize | `refusePermissionFallback()` rejects `connect()` with `PermissionDeniedError` before `initialize` is sent. | Practice: the lab's deliberate departure from the letter |
| a permission error is a failure, never a downgrade > pin mode also stops a denied stdio probe before initialize | Pin mode rejects with `EraNegotiationFailed`, and only `server/discover` went out. | Versioning, as above: fail deterministically |
| structured content that breaks the output schema > is rejected by the client and reported as failed (modern, legacy) | With `--bad-output`, `callTool()` throws `ProtocolError` `-32602` "Structured content does not match the tool's output schema", in both eras. The bad content is on the wire, so the tool did run. | [Tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema): "Servers **MUST** provide structured results that conform to this schema" and "Clients **SHOULD** validate structured results against this schema" |
| structured content that breaks the output schema > isn't checked by SDK 2.4.0 when callTool() runs before listTools() | Without an earlier `listTools()`, `callTool()` returns the bad content with no error. Records SDK behavior. | Same as above |

## Observed SDK behavior

These come from the test runs on 2026-12-05 with SDK 2.4.0, Node.js 26.14.0
and Python 3.13.14 on Windows.

- **The stdio probe runs on a sibling process.** The base
  `StdioClientTransport` probes on a short-lived second process, so your
  session's trace never shows `server/discover`. Use a subclass, like
  `InPlaceStdioClientTransport`, if you need the probe in the same trace.
- **Auth on HTTP never selects an era.** A 401 gives
  `SdkHttpError(ClientHttpAuthentication)` and a bare 403 gives
  `SdkHttpError(ClientHttpForbidden)`. A 403 with
  `error="insufficient_scope"` gives `InsufficientScopeError` instead: the
  transport's scope step-up path throws it when you haven't configured an
  OAuth provider, and the error reaches `connect()` unchanged. Catch both if
  you handle 403. Python SDK 2.3.0 falls back on a bare 401; TypeScript SDK
  2.4.0 doesn't.
- **A permission error on the stdio probe does select an era.** `'auto'`
  treats `-32010` like any other unrecognized error and sends `initialize`.
  That follows the letter of the stdio rule, but it hides the real problem.
  Use pin mode, or a guard like `refusePermissionFallback()`.
- **Output validation needs a warm cache.** `callTool()` checks
  `structuredContent` against the `outputSchema` cached by an earlier
  `listTools()`, in both eras. Without that call, it doesn't validate. That's
  why `tryTool()` lists tools first.
- **A dead stdio peer reaches `initialize`.** Silence on the stdio probe
  means legacy, so `'auto'` sends `initialize` and then times out with
  `RequestTimeout`. Pass `{ timeout }` to `connect()` to bound that wait.

## Not covered

**UNVERIFIED:**

- **Linux and macOS.** The suite ran only on Windows. Sample CI runs it on
  Linux, and no CI run has executed it yet.
- **The `-32022` corrective retry.** The Python suite checks that a client
  retries once at a mutual version after `-32022`. This port doesn't, because
  it would need a client that offers an unknown version first. The SDK's
  `supportedProtocolVersions` option might allow it, but that wasn't tried.
- **`-32020` and `-32021` on the probe.** No frozen peer sends them, so the
  SDK's handling of them wasn't run.
- **Public `npm ci`.** The lockfile records the internal npm proxy that the
  other committed lockfiles use. `npm ci` from the public registry wasn't
  run.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->