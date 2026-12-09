# TypeScript migration card

> This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use this card to move a TypeScript MCP server and client from the v1
`@modelcontextprotocol/sdk` package (2025-11-25 and earlier) to the v2.4.0
modular packages (2026-07-28). Every API name here was checked against the
[v2.4.0 tag](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
of the SDK source.

> [!IMPORTANT]
> Step 5 was run with Node.js 26.14.0 and Python 3.13.14 (2026-12-04). The
> other snippets weren't run separately. Their API names and quoted behavior
> come from the tagged source and docs linked in each section.

The two official guides are:

- [Upgrading from v1.x to v2](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  the package move.
- [Supporting the 2026-07-28 revision](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  the protocol move. Line numbers below refer to this file unless noted.

## Step 1: Leave the v1 monolith

v1 shipped everything in `@modelcontextprotocol/sdk`. v2 splits it:

| Package | Version | What you import from it |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`. Stdio is on the `./stdio` subpath: `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`. Stdio is on the `./stdio` subpath: `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` constants. |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`. The Node adapter has its own version sequence. |

Run the codemod at the package root, not `./src`, because it also rewrites
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

The codemod handles most renames. The ones you'll notice:

- **Stdio imports move to a subpath**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` becomes
  `@modelcontextprotocol/client/stdio`.
- **The variadic `server.tool()` is removed**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17). Use `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` is now `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9, L33-35). Local failures are `SdkError`, and HTTP failures are
  `SdkHttpError` with a typed `.status`.

## Step 2: The upgrade alone still speaks 2025-11-25

Moving packages doesn't change the wire. The upgrade guide says so in step 7
(`SKILL.md` L38-44): a server that still calls
`server.connect(new StdioServerTransport())` serves 2025-era clients only, and
"a client pinned to 2026-07-28 cannot connect to it". On the client side,
"By default `Client.connect()` performs the same 2025 `initialize` handshake
as v1.x, byte for byte" (L43-44).

So a hand-built default client is still a legacy client:

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## Step 3: Opt in on the client

Add `versionNegotiation` to the client options (L47-58;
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

`VersionNegotiationMode` is `'legacy' | 'auto' | { pin: string }`
(`packages/client/src/client/versionNegotiation.ts` L90). `getProtocolEra()`
and `getNegotiatedProtocolVersion()` are at `client.ts` L1397 and L1386.

| `mode` | What happens against a 2025-only peer |
| --- | --- |
| absent or `'legacy'` (default) | No probe. `initialize`, as in v1. |
| `'auto'` | Probes `server/discover`, then falls back to `initialize`. `getProtocolEra()` returns `'legacy'`. |
| `{ pin: '2026-07-28' }` | No fallback. `connect()` rejects with `SdkError(EraNegotiationFailed)` (L57-58; "no fallback in pin mode" at `versionNegotiation.ts` L528-530). |

The pin row is this lab's "silent downgrade fails" rule, built into the SDK.

### What `'auto'` treats as era evidence

The guide's probe policy (L68-89) matches the spec's
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
and
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
backward-compatibility rules, and it's stricter than Python SDK 2.3.0 on auth:

- **Auth never selects an era.** "An HTTP `401` or `403` rejecting the probe is
  never era evidence". `connect()` rejects with an `SdkHttpError` whose code is
  `ClientHttpAuthentication` or `ClientHttpForbidden`, and doesn't fall back
  (L75-82). In the source, the probe classifies it as `'auth-required'`
  (`versionNegotiation.ts` L410).
- **A 5xx isn't era evidence either.** It rejects with
  `SdkHttpError(EraNegotiationFailed)` (L82-83).
- **Timeouts depend on the transport.** On stdio, no answer within `timeoutMs`
  means legacy, so the client falls back. On HTTP, it rejects with
  `SdkError(RequestTimeout)` (L83-87). `timeoutMs` is at
  `versionNegotiation.ts` L53.
- **The stdio probe runs in a sibling process.** On `StdioClientTransport`, the
  SDK probes from a short-lived second process. Your session's own process
  never sees `server/discover` (L91-98). The guide's reason: rmcp servers exit
  on any request that arrives before `initialize`. So a TypeScript wire
  recording of a fallback won't show the probe the way this lab's Python trace
  does. Record the sibling, or check `getProtocolEra()`.

The guide also says who shouldn't default to `'auto'`: spawn-per-invocation CLI
and debugging tools, because the probe changes recorded transcripts (L118-123).

## Step 4: Serve both eras on the server

A server built on `McpServer` doesn't change. Its entry point does.

**Stdio.** Replace `await server.connect(new StdioServerTransport())` with
`serveStdio(() => buildServer())` from `@modelcontextprotocol/server/stdio`
(L197-213). Pass `{ legacy: 'reject' }` to refuse 2025-era openings. The
option is declared as `legacy?: 'serve' | 'reject'` at
`packages/server/src/server/serveStdio.ts` L98, and `serveStdio` is at L375.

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
(L138-155; `createMcpHandler.ts` L682). Its default `legacy: 'stateless'`
serves 2025-era requests without sessions, and `'reject'` refuses them
(`createMcpHandler.ts` L168). On Node, wrap it once with `toNodeHandler(handler)`
from `@modelcontextprotocol/node` (L176; `packages/middleware/node/src/toNodeHandler.ts`
L129). If you have a sessionful v1 HTTP server, route 2025 traffic to it with
`isLegacyRequest(request)` in front of a `{ legacy: 'reject' }` handler
(L157-174).

The SDK's own
[dual-era example](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
shows both: `serveStdio(buildServer)` (`server.ts` L47) and
`createMcpHandler(buildServer)` (`server.ts` L50), with a client that connects
once with `mode: 'legacy'` and once with `mode: 'auto'` (`client.ts` L24-43).

## Step 5: Run the shared transcript

The [stateless core lesson's TypeScript solution](../../17-stateless-core/solution/typescript/README.md)
already uses `serveStdio(..., { legacy: 'reject' })` and
`createMcpHandler(..., { legacy: 'reject' })` with packages pinned to 2.4.0
and the Node adapter at 2.1.2. Use Node.js 26.14.0 and Python 3.13.17. From
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

Expect `Ran 1 test` and `OK`. `npm test` runs this transcript after the
lesson's own `test_protocol.py`, and sample CI runs `npm test`. The test
replays the shared
[wire transcript](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json), the same one
every other language replays.

### Known issue: SDK 2.4.0 stdio checks the version only while opening

The spec says that if a server doesn't implement the requested version, it
**MUST** respond with `UnsupportedProtocolVersionError`, and that "the server
accepts or rejects each request independently"
([Protocol version negotiation](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

In SDK 2.4.0, `serveStdio` classifies only the opening messages. After the
first modern request that isn't `server/discover`, the connection is pinned
and later requests pass straight to the server with no version check. The
transcript's `unsupported-version` step caught this: after `tools/list` at
`2026-07-28`, a `tools/list` claiming `1900-01-01` returned a result instead
of `-32022`. The HTTP handler isn't affected, because it checks every request.

The lesson's server works around it with a small `VersionCheckedStdio`
transport, passed through `serveStdio`'s `transport` option. The transport
answers any request that claims an unsupported version with `-32022` and the
`supported` and `requested` values, and passes everything else through. Remove
it once an SDK release checks every stdio request. **UNVERIFIED:** whether a
later SDK release fixes this. No upstream issue has been filed from this
course.

## Step 6: Run the old-peer exercise

The [TypeScript old-peer solution](../solution/typescript/README.md) runs
`@modelcontextprotocol/client` 2.4.0 against the same frozen Python peers as
the Python solution, and records every message on the wire. Use Node.js
26.14.0 and Python 3.10 or later. From
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

Expect `tests 30` and `pass 30`. The tests confirm the mode table in Step 3:
`'auto'` stays modern against a 2026-07-28 peer, falls back to `initialize`
for every legacy probe answer, and `{ pin: '2026-07-28' }` rejects with
`EraNegotiationFailed` before `initialize`. They also observed these details,
which the bullets in Step 3 don't spell out:

- **The sibling probe hides the era from your own trace.** With
  `StdioClientTransport`, the session's trace has no `server/discover`, so it
  can't prove `2026-07-28` either. An empty subclass of
  `StdioClientTransport` probes on the session's own process, where you can
  record it.
- **A 403 can escape as `InsufficientScopeError`.** A bare 403 gives
  `SdkHttpError(ClientHttpForbidden)`, but a 403 with
  `error="insufficient_scope"` and no OAuth provider gives
  `InsufficientScopeError`, which isn't an `SdkError`. Neither sends
  `initialize`.
- **On stdio, a permission error on the probe does select an era.** If the
  probe gets `-32010`, `'auto'` treats it as legacy and sends `initialize`.
  Use pin mode, or refuse the fallback yourself as the solution's
  `refusePermissionFallback()` does. That guard is this lab's practice, not
  a spec rule.
- **Output validation needs `listTools()` first.** `callTool()` rejects
  structured content that breaks the tool's `outputSchema`, in both eras, but
  only when an earlier `listTools()` cached the schema.

Return to the [lesson overview](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->