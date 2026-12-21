# Core wey no dey keep state for TypeScript

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Learn modern negotiation, metadata for each call, handles wey clear, and turn-by-turn
routing. Read di [lesson and warning say identity na local only](../../README.md)
before you run HTTP mode.

## Wetín you need before you start and setup

Use Node.js 26.14.0 and Python 3.13.17 for di standard-library test runner.
For dis directory:

```powershell
npm ci
npm run build
```

Modular client/server/core packages dey pinned to 2.4.0, di Node adapter to
2.1.2, Zod to 4.6.7, and TypeScript to 6.0.3. Di modular SDK support floor
na 2.0.0; di sample dey use di newer repository target.

Di `cross-spawn` override pins di upstream 7.1.1 release commit
`f408280b07671b1c24d22c7282259016da80403a`, as repository convention dey do
for di patched Windows process-spawning dependency. npm dey verify di
lockfile archive integrity; no need to bypass TLS.

## Run am

```powershell
npm run client
```

Di client dey test real STDIO server wit modern-only auto-negotiation.
Expect discovery, di two tool names, and result wey get `guide`.

For HTTP, make dis server dey run:

```powershell
npm start -- --http
```

For another terminal:

```powershell
npm run client -- --url http://127.0.0.1:8017/mcp
```

Expect `guide` for di result. Di tests dey verify say di replica wey e return dey different
from di replica wey e create. Stop di server wit Ctrl+C.

## Check am

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket node build\server.js
```

Expect five tests to pass from `test_protocol.py`, then one test to pass from
di shared `test_transcript.py`, and two tools listed. Di tests dey start and stop
their own servers. Di API provenance and evidence limits dey for di [lesson](../../README.md#inspector-and-source-provenance).

## Why di server dey wrap di stdio transport

Di spec talk say server **MUST** answer request wey protocol version e
no implement wit `UnsupportedProtocolVersionError` (`-32022`), and say
e dey accept or reject each request on its own
([Protocol version negotiation](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).
SDK 2.4.0's `serveStdio` dey check di version only when di connection dey open.
After di first modern request, e dey pass later requests through without checking.

`server.ts` so e dey pass small `VersionCheckedStdio` transport give
`serveStdio`. E dey return `-32022` for any request wey claim say e dey use unsupported
version and e dey forward everything else. Di shared transcript
`unsupported-version` step no dey pass without am. Di HTTP handler dey check every
request already, so e no need wrapper. Di
[TypeScript migration card](../../../20-migrate-legacy-peer/cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
get di details.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->