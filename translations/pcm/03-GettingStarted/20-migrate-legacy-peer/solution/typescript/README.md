# Old-peer test for TypeScript

> Dis lesson target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Na TypeScript version of di lesson old-peer/modern-peer test.
You go connect di official TypeScript client to di same frozen peers wey di
[Python solution](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) use, then prove from di wire which protocol
revision run. Di tests show where SDK 2.4.0 fall back to 2025-11-25, where
e refuse, and how to make silent downgrade fail.

Read di [lesson](../../README.md) and di
[TypeScript migration card](../../cards/typescript.md) first. Dem explain di
rules wey dis suite dey check.

## Wetin you need

- Node.js 26.14.0.
- Python 3.10 or later for your `PATH` as `python`. Di peers use only di
  Python standard library, so you no need install anything for dem. If your
  interpreter na `python3`, set `PYTHON=python3` before you run di
  tests.

Di client na `@modelcontextprotocol/client` pinned to 2.4.0. TypeScript na
pinned to 6.0.3 and `@types/node` to 26.0.0. Di `cross-spawn` override pin
di upstream 7.1.1 release commit `f408280b07671b1c24d22c7282259016da80403a`,
di same repository convention wey di [stateless core solution](../../../17-stateless-core/solution/typescript/README.md)
dey use. npm dey check di lockfile archive integrity.

## Run di tests

From dis folder:

```powershell
npm ci
npm run build
npm test
```

Expect `tests 30`, `pass 30` and `fail 0` inside 15 seconds. Each test
dey start im own peer process and stop am when di test end.

## How di suite dey work

Di tests no include MCP server. Dem dey start di Python peers from
`../python` with `python <peer>.py`:

| Peer | Wetin e be |
| --- | --- |
| `auth_error_peer.py` | Strict 2026-07-28 stdio server. `get_forecast` need `WEATHER_TOKEN=let-me-in`, or e go return `-32010`. E dey answer `initialize` with `-32022`. |
| `legacy_peer.py` | Frozen 2025-11-25 stdio server. `--discover-error` dey choose how e go answer `server/discover`. |
| `broken_peer.py` | Dead peer wey no talk or write rubbish. |
| `http_peer.py` | Frozen 2025-11-25 Streamable HTTP server wey dey answer `server/discover` with 400, 401 or 403. |

Di helpers for `src` dey do di lab work:

- `trace.ts` dey record every JSON-RPC message, for stdio (`recordTransport`) or
  HTTP (`recordingFetch`). `proveRevision()` dey decide from di trace alone
  which revision run. `requireModern()` dey throw `SilentDowngradeError` unless
  di trace show say `server/discover` succeed and every later request
  carry `2026-07-28` inside `_meta`. Use am as CI guard.
- `peers.ts` dey start di peers. `InPlaceStdioClientTransport` na empty
  subclass of `StdioClientTransport`. SDK 2.4.0 dey run di stdio probe on one
  short-lived sibling process for di base class only, so di subclass dey keep
  di probe for di session process, where di trace fit see am.
- `outcomes.ts` dey report `unsupported` when di peer no advertise one
  capability or list one tool, without sending di request. E dey report
  `failed` when request don go out and fail.
- `policy.ts` hold di lab permission rule, wey dem describe for
  [SDK behavior wey dem observe](#observed-sdk-behavior).

## Wetin each test dey prove

Dem show test names as `suite > test`.

| Test | Wetin e dey prove | Rule |
| --- | --- | --- |
| 2026-07-28 peer for auto mode > dey discover 2026-07-28, e no ever send initialize, and e dey get structured content wey follow schema | `mode: 'auto'` dey give `getProtocolEra() === 'modern'` and `2026-07-28`. Di trace na `server/discover`, `tools/list`, `tools/call`, every request carry `2026-07-28` inside `_meta`, and `requireModern()` pass. | stdio: client wey fit use both eras "**SHOULD** probe with `server/discover` before e send any oda request" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| 2026-07-28 peer for auto mode > dey probe for sibling process with base StdioClientTransport, so di session trace no fit prove di era | With di base `StdioClientTransport`, di session trace dey start from `tools/list`, so `proveRevision()` dey talk `unproven` and `requireModern()` dey throw, even though `getProtocolEra()` dey talk `modern`. | Practice: prove di era from wire wey you record |
| 2025-11-25 peer for auto mode > dey fall back to initialize when server/discover return method-not-found, invalid-params, implementation-defined or empty-result (4 tests) | `-32601`, `-32602`, `-32000` and empty result all dey fall back to `initialize` for `2025-11-25`. Di call still dey work, and `requireModern()` dey throw. | stdio: “Di fallback **MUST NOT** depend on one particular error code” |
| 2025-11-25 peer for auto mode > dey show initialize but no probe when base StdioClientTransport dey probe for sibling process | With di sibling probe, di session trace dey show `initialize` and `notifications/initialized` and no `server/discover`. | Practice, as above |
| silent downgrade dey fail > pin mode dey refuse 2025-11-25 peer before initialize | `{ pin: '2026-07-28' }` dey reject with `SdkError` code `EraNegotiationFailed`. Na only `server/discover` go out. | [Versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix): modern client against legacy server: “For stdio, clients **SHOULD** send `server/discover` first so dem go fail for one certain way” |
| silent downgrade dey fail > pin mode with sibling probe no ever start di session own process | With di sibling probe, pin mode dey fail before di session process send anything. | Versioning, as above |
| silent downgrade dey fail > default mode dey speak 2025-11-25 without probe, and di trace guard dey catch am | Di default mode (`'legacy'`) dey send `initialize` first, connect for `2025-11-25`, and di call dey work. Na only `requireModern()` dey notice am. | Practice: di lab trace guard |
| silent downgrade dey fail > default mode dey fail loud against 2026-07-28-only peer | Di strict peer dey refuse `initialize` with `UnsupportedProtocolVersionError` (`-32022`) and `supported: ['2026-07-28']`, so `connect()` dey reject. | [Versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix): legacy client dey fail against modern server, and di error code dey depend on implementation. Modern-only server "**SHOULD** name di protocol versions wey e support for any error wey e return to `initialize` request” |
| peer wey no ever answer di probe > dey count as legacy for stdio after di 500 ms probe timeout for auto mode | If no reply come within `probe.timeoutMs` e dey fall back to `initialize`. | stdio: “if e no respond within reasonable timeout: di server na legacy” |
| peer wey no ever answer di probe > dey fail for pin mode instead of falling back | Di same silence dey reject with `EraNegotiationFailed` for pin mode. | Versioning, as above: fail for one certain way |
| peer wey no ever answer di probe > dey fail within di time limit when di peer don die (silent, or dey write rubbish) | Dead peer dey reject with `SdkError` code `RequestTimeout` within di probe and request timeouts. Di trace dey remain `unproven`. | Practice: put time limit for every wait |
| auth no ever choose era over Streamable HTTP > 401 for di probe dey reject connect() and e no ever send initialize | 401 dey reject with `SdkHttpError` code `ClientHttpAuthentication`, status 401. Na only di probe dey happen over HTTP. | Practice: 401 and 403 dey come from [authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), no be versioning |
| auth no ever choose era over Streamable HTTP > 403 with insufficient_scope dey come out as InsufficientScopeError and e no ever send initialize | 403 with `WWW-Authenticate: Bearer error="insufficient_scope"` dey reject with `InsufficientScopeError`, wey no be an `SdkError`. No `initialize`. | Same as above |
| auth no ever choose era over Streamable HTTP > plain 403 for di probe dey reject with ClientHttpForbidden | 403 without dat header dey reject with `SdkHttpError` code `ClientHttpForbidden`. Di test dey answer di probe with local `fetch` stub. | Same as above |
| service outage no be evidence about era over Streamable HTTP > 500 for di probe dey reject with EraNegotiationFailed | 500 dey reject with `SdkHttpError` code `EraNegotiationFailed`, status 500. E dey use stub. | Practice: service outage no be evidence about era |
| service outage no be evidence about era over Streamable HTTP > If no answer come within di probe timeout, e dey reject with RequestTimeout | Probe wey hang dey reject with `SdkError` code `RequestTimeout` over HTTP. E no dey fall back. E dey use stub. | Same as above |
| empty 400 for di probe > dey fall back to 2025-11-25 for auto mode | Empty 400 dey fall back to `initialize`, then `tools/list` and `tools/call` dey work. | Streamable HTTP: for 400, di client "**SHOULD** check di response body”; empty body mean “fall back to `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| empty 400 for di probe > dey fail for pin mode instead of falling back | Di same 400 dey reject with `EraNegotiationFailed` for pin mode. | Same as above |
| unsupported no mean say e fail > dey report missing capability and missing tool as unsupported without sending dem | `resources` and `get_alerts` na `unsupported`. Neither `resources/list` nor `tools/call` dey go out. | Practice: unsupported and failed need different fixes |
| permission error na failure, no be reason to downgrade > denied tools/call don fail, and di session still dey use 2026-07-28 | `-32010` for `tools/call` na `failed`, di era still dey `modern`, and no `initialize` dey go out. With di token, di call dey `ok`. | Practice: fix credentials, no downgrade |
| permission error na failure, no be reason to downgrade > SDK 2.4.0 auto mode dey read denied stdio probe as legacy and send initialize | With `--guard-discover`, di probe dey get `-32010`, and `'auto'` dey send `initialize` anyway. E dey record SDK behavior. | stdio, according to di exact wording: “any oda error ... di server na legacy” |
| permission error na failure, no be reason to downgrade > di lab guard dey stop denied stdio probe before initialize | `refusePermissionFallback()` dey reject `connect()` with `PermissionDeniedError` before `initialize` dem send am. | Practice: how di lab deliberately no follow di exact wording |
| permission error na failure, no be reason to downgrade > pin mode too dey stop denied stdio probe before initialize | Pin mode dey reject with `EraNegotiationFailed`, and na only `server/discover` go out. | Versioning, as above: fail for one certain way |
| structured content wey no follow output schema > client go reject am and report say e fail (modern, legacy) | Wit `--bad-output`, `callTool()` dey throw `ProtocolError` `-32602` "Structured content does not match the tool's output schema", for both eras. The bad content dey on the wire, so the tool really run. | [Tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema): "Servers **MUST** " and "Clients **SHOULD** check structured results against this schema" |
| structured content wey no follow output schema > SDK 2.4.0 no dey check am when callTool() run before listTools() | Without one earlier `listTools()`, `callTool()` e return the bad content without error. E record SDK behavior. | Same as above |

## SDK behavior wey dem observe

These come from the test runs wey dem do on 2026-12-05 with SDK 2.4.0, Node.js 26.14.0
and Python 3.13.14 for Windows.

- **The stdio probe dey run for another process wey dey alongside.** The base
  `StdioClientTransport` probes dey run for another short-lived process, so your
  session trace no dey show `server/discover`. Use subclass, like
  `InPlaceStdioClientTransport`, if you need the probe for the same trace.
- **Auth for HTTP no dey ever choose era.** A 401 dey give
  `SdkHttpError(ClientHttpAuthentication)` and bare 403 dey give
  `SdkHttpError(ClientHttpForbidden)`. A 403 with
  `error="insufficient_scope"` dey give `InsufficientScopeError` instead: the
  transport scope step-up path dey throw am when you never configure
  OAuth provider, and the error reach `connect()` as e be. Catch both if
  you dey handle 403. Python SDK 2.3.0 dey fall back for bare 401; TypeScript SDK
  2.4.0 no dey.
- **Permission error for the stdio probe dey choose era.** `'auto'`
  dey treat `-32010` like any other error wey e no recognize and send `initialize`.
  That follow the exact wording of the stdio rule, but e hide the real problem.
  Use pin mode, or guard like `refusePermissionFallback()`.
- **Output validation need cache wey don warm up.** `callTool()` dey check
  `structuredContent` against the `outputSchema` wey earlier
  `listTools()`cache, for both eras. Without that call, e no dey validate. Na
  why `tryTool()` dey list tools first.
- **Dead stdio peer dey reach `initialize`.** Silence for the stdio probe
  mean legacy, so `'auto'` dey send `initialize` and then e time out with
  `RequestTimeout`. Pass `{ timeout }` to `connect()` to limit how long that wait fit last.

## Wey dem no cover

**UNVERIFIED:**

- **Linux and macOS.** The suite run only for Windows. Sample CI dey run am for
  Linux, but no CI run don execute am yet.
- **The `-32022` corrective retry.** The Python suite dey check say client
  retry once with a version wey both sides support after `-32022`. This port no dey do am, because
  e go need client wey first offer version wey dem no know. The SDK
  `supportedProtocolVersions` option fit allow am, but dem no try am.
- **`-32020` and `-32021` for the probe.** No frozen peer dey send dem, so the
  SDK way of handling dem no get tested.
- **Public `npm ci`.** The lockfile record the internal npm proxy wey the
  other committed lockfiles dey use. `npm ci` from the public registry no get
  run.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->