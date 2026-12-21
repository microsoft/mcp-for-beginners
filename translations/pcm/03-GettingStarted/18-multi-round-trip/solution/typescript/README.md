# Multi-round-trip input for TypeScript

Dis lesson target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Learn how to use typed elicitation helpers, signed state, explicit user input, and one retry
wey get new ID. Read di [identity and replay boundaries](../../README.md#protect-continuation-state).

## Prerequisites and setup

Use Node.js 26.14.0 and Python 3.13.17 for di standard-library test runner.
For dis directory:

```powershell
npm ci
npm run build
```

Modular client/server/core packages dey pinned to 2.4.0, and di Node adapter to
2.1.2, Zod to 4.6.7, and TypeScript to 6.0.3. Di modular SDK support floor
na 2.0.0; dis sample dey use di newer repository target.

Di `cross-spawn` override pins di upstream 7.1.1 release commit
`f408280b07671b1c24d22c7282259016da80403a`, as di repository convention dey do
for di patched Windows process-spawning dependency. npm dey verify di
lockfile archive integrity; no TLS bypass dey needed.

## Run

```powershell
npm run client
```

Expect `input_required: original request has ended`. Type `brief` when
dem prompt you. Di `complete:` content array get `brief note about MCP`.
Repeat am with `decline` or `cancel`; expect error result wey no get note.

For HTTP, make dis server keep dey run:

```powershell
npm start -- --http
```

For another terminal:

```powershell
npm run client -- --url http://127.0.0.1:8018/mcp
```

Di interaction na di same. Stop di server with Ctrl+C.

## Verify

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
```

Expect five tests to pass and di `preview_note` tool. Tests dey launch and stop
their own servers. Inspector dey check discovery; di SDK client tests dey exercise
di full round trip. See [API sources and evidence](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->