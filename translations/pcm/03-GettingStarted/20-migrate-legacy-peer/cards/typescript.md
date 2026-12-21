# TypeScript migration card

> Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use dis card move TypeScript MCP server and client from v1
`@modelcontextprotocol/sdk` package (2025-11-25 and earlier) go v2.4.0
modular packages (2026-07-28). Dem don check every API name here against di
[v2.4.0 tag](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
for di SDK source.

> [!IMPORTANT]
> Dem run Step 5 with Node.js 26.14.0 and Python 3.13.14 (2026-12-04). Di
> other snippets dem no run separately. Dem take di API names and quoted behavior
> from di tagged source and docs wey dem link for each section.

Di two official guides na:

- [Upgrading from v1.x to v2](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  how di package change.
- [Supporting the 2026-07-28 revision](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  how di protocol change. Line numbers below na for dis file unless dem talk say otherwise.

## Step 1: Comot from di v1 monolith

v1 come with everything for `@modelcontextprotocol/sdk`. v2 divide am:

| Package | Version | Wetín you import from am |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`. Stdio dey for di `./stdio` subpath: `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`. Stdio dey for di `./stdio` subpath: `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` constants. |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`. Di Node adapter get im own version sequence. |

Run di codemod for di package root, no be for `./src`, because e dey rewrite
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

Codemod handle most of di name changes. Na dis ones you go notice:

- **Stdio imports move go one subpath**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` turn to
  `@modelcontextprotocol/client/stdio`.
- **Di variadic `server.tool()` don comot**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17). Use `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` na now `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9, L33-35). Local failures na `SdkError`, and HTTP failures na
  `SdkHttpError` wey get typed `.status`.

## Step 2: Di upgrade by itself still dey use 2025-11-25

Package change no change wetin dey go through di wire. Di upgrade guide talk so for step 7
(`SKILL.md` L38-44): server wey still dey call
`server.connect(new StdioServerTransport())` dey serve only clients from 2025, and
"client wey lock to 2026-07-28 no fit connect to am". For di client side,
"By default `Client.connect()` dey do di same 2025 `initialize` handshake
wey v1.x dey do, byte for byte" (L43-44).

So client wey you build yourself with default settings still be legacy client:

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## Step 3: Opt in for di client

Add `versionNegotiation` to di client options (L47-58;
`packages/client/src/client/client.ts` L234):

```typescript
const client = new Client(
    { name: 'migration-lab', version: '1.0.0' },
    { versionNegotiation: { mode: 'auto', probe: { timeoutMs: 5000 } } }
);
await client.connect(transport);
client.getProtocolEra(); // 'modern' | 'legacy'
client.getNegotiatedProtocolVersion(); // '2026-07-28' against a modern server
```

`VersionNegotiationMode` dey for `'legacy' | 'auto' | { pin: string }`
(`packages/client/src/client/versionNegotiation.ts` L90). `getProtocolEra()`
and `getNegotiatedProtocolVersion()` dey for `client.ts` L1397 and L1386.

| `mode` | Wetin go happen with peer wey support only 2025 |
| --- | --- |
| no dey or `'legacy'` (default) | E no dey probe. `initialize`, just like v1. |
| `'auto'` | E dey probe `server/discover`, then e fall back to `initialize`. `getProtocolEra()` e return `'legacy'`. |
| `{ pin: '2026-07-28' }` | E no dey fall back. `connect()` e reject with `SdkError(EraNegotiationFailed)` (L57-58; "no fallback in pin mode" for `versionNegotiation.ts` L528-530). |

Di pin row na dis lab rule wey talk say "silent downgrade fails", and SDK don build am inside.

### Wetin `'auto'` dey count as evidence of era

Di guide probe policy (L68-89) match di spec
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
and
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
backward-compatibility rules, and e stricter pass Python SDK 2.3.0 for auth:

- **Auth no dey choose era.** "An HTTP `401` or `403` to reject di probe no be
  evidence of era at all". `connect()` e reject with `SdkHttpError` wey code na
  `ClientHttpAuthentication` or `ClientHttpForbidden`, and e no fall back
  (L75-82). For di source code, di probe classifies am as `'auth-required'`
  (`versionNegotiation.ts` L410).
- **5xx no be evidence of era too.** E reject with
  `SdkHttpError(EraNegotiationFailed)` (L82-83).
- **Timeouts depend on di transport.** For stdio, if answer no come within `timeoutMs`
  e mean say na legacy, so di client fall back. For HTTP, e reject with
  `SdkError(RequestTimeout)` (L83-87). `timeoutMs` dey for
  `versionNegotiation.ts` L53.
- **Di stdio probe dey run for another process.** For `StdioClientTransport`, di
  SDK dey do probe from one second process wey no dey last long. Di process wey own your session
  no dey see `server/discover` (L91-98). Di guide explain say rmcp servers dey comot
  any request wey reach dem before `initialize`. So TypeScript wire
  recording of fallback no go show di probe the way dis lab Python trace
  dey show. Record di other process, or check `getProtocolEra()`.

Di guide still talk who no suppose use `'auto'`by default: CLI wey dey start for every invocation
and debugging tools, because di probe dey change recorded transcripts (L118-123).

## Step 4: Make di server serve both eras

Server wey dem build on `McpServer` no change. Na im entry point change.

**Stdio.** Replace `await server.connect(new StdioServerTransport())` with
`serveStdio(() => buildServer())` from `@modelcontextprotocol/server/stdio`
(L197-213). Pass `{ legacy: 'reject' }` to reject 2025-era openings. Dem declare di
option as `legacy?: 'serve' | 'reject'` for
`packages/server/src/server/serveStdio.ts` L98, and `serveStdio` dey for L375.

```typescript
// Before: v1 stdio entry point
import { McpServer } from '@modelcontextprotocol/sdk/server/mcp.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
await server.connect(new StdioServerTransport());

// After: one factory, both eras (or legacy: 'reject' for 2026-07-28 only)
import { McpServer } from '@modelcontextprotocol/server';
import { serveStdio } from '@modelcontextprotocol/server/stdio';
await serveStdio(() => buildServer());
```

**HTTP.** Use `createMcpHandler(factory)` from `@modelcontextprotocol/server`
(L138-155; `createMcpHandler.ts` L682). By default, e `legacy: 'stateless'`
dey serve 2025-era requests without sessions, and e `'reject'` reject dem
(`createMcpHandler.ts` L168). For Node, wrap am once with `toNodeHandler(handler)`
from `@modelcontextprotocol/node` (L176; `packages/middleware/node/src/toNodeHandler.ts`
L129). If you get v1 HTTP server wey dey use sessions, route 2025 traffic go am with
`isLegacyRequest(request)` in front of one `{ legacy: 'reject' }` handler
(L157-174).

Di SDK own
[dual-era example](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
show both: `serveStdio(buildServer)` (`server.ts` L47) and
`createMcpHandler(buildServer)` (`server.ts` L50), with client wey connect
once with `mode: 'legacy'` and once with `mode: 'auto'` (`client.ts` L24-43).

## Step 5: Run di shared transcript

Di [TypeScript solution for di stateless core lesson](../../17-stateless-core/solution/typescript/README.md)
don already use `serveStdio(..., { legacy: 'reject' })` and
`createMcpHandler(..., { legacy: 'reject' })` with packages wey dem lock to 2.4.0
and di Node adapter to 2.1.2. Use Node.js 26.14.0 and Python 3.13.17. From
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

Expect `Ran 1 test` and `OK`. `npm test` dey run dis transcript after di
lesson own `test_protocol.py`, and sample CI runs `npm test`Di test
replay di shared
[wire transcript](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json), na di same one
wey every other language dey replay.

### Known issue: SDK 2.4.0 stdio dey check di version only when e dey open

Di spec talk say if server no implement di version wey dem request, e
**MUST** reply with `UnsupportedProtocolVersionError`, and say "di server
accept or reject every request on im own"
([Protocol version negotiation](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

For SDK 2.4.0, `serveStdio` dey classify only di opening messages. After di
first modern request wey no be `server/discover`, di connection don lock to am
and later requests go straight to di server without version check. Di
transcript `unsupported-version` step catch dis: after `tools/list` for
`2026-07-28`, one `tools/list` wey claim say `1900-01-01` return result instead
of `-32022`. Dis one no affect di HTTP handler, because e dey check every request.

Di lesson server dey work around am with small `VersionCheckedStdio`
transport, wey dem pass through `serveStdio`'s `transport` option. Di transport
dey answer any request wey claim unsupported version with `-32022` and di
`supported` and `requested` values, and e dey pass everything else through. Comot
am once one SDK release dey check every stdio request. **NO DON VERIFY:** whether any
later SDK release don fix dis. Nobody don file upstream issue from dis
course.

## Step 6: Run di old-peer exercise

Di [TypeScript solution for old-peer](../solution/typescript/README.md) dey run
`@modelcontextprotocol/client` 2.4.0 against di same frozen Python peers wey di
Python solution use, and e dey record every message wey pass for wire. Use Node.js
26.14.0 and Python 3.10 or newer. From
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

Expect `tests 30` and `pass 30`. Di tests confirm di mode table for Step 3:
`'auto'` dey stay modern with 2026-07-28 peer, fall back to `initialize`
for every legacy probe answer, and `{ pin: '2026-07-28' }` reject with
`EraNegotiationFailed` before `initialize`. Dem still observe dis details,
wey di bullets for Step 3 no explain:

- **Di probe from another process dey hide di era from your own trace.** With
  `StdioClientTransport`, di session trace no get `server/discover`, so e
  no fit prove `2026-07-28` either. Empty subclass of
  `StdioClientTransport` dey probe for di session own process, where you fit
  record am.
- **A 403 fit come out as `InsufficientScopeError`.** A plain 403 dey give
  `SdkHttpError(ClientHttpForbidden)`, but 403 wey get
  `error="insufficient_scope"` and no OAuth provider dey give
  `InsufficientScopeError`, wey no be an `SdkError`. Dem no send any
  `initialize`.
- **For stdio, permission error for probe really dey choose era.** If di
  probe get `-32010`, `'auto'` e treat am as old-style and send `initialize`.
  Use pin mode, or reject di fallback by yourself the way di solution
  `refusePermissionFallback()` dey do. Dat guard na dis lab's practice, no be
  spec rule.
- **Output validation need `listTools()` first.** `callTool()` reject
  structured content wey break di tool `outputSchema`, for both eras, but
  only wen one earlier `listTools()` don cache di schema.

Go back to di [overview of di lesson](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->