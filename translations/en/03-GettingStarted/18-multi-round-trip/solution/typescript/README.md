# Multi-round-trip input in TypeScript

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Learn typed elicitation helpers, signed state, explicit user input, and a retry
with a new ID. Read the [identity and replay boundaries](../../README.md#protect-continuation-state).

## Prerequisites and setup

Use Node.js 26.14.0 and Python 3.13.17 for the standard-library test runner.
In this directory:

```powershell
npm ci
npm run build
```

Modular client/server/core packages are pinned to 2.4.0, the Node adapter to
2.1.2, Zod to 4.6.7, and TypeScript to 6.0.3. The modular SDK support floor
is 2.0.0; this sample uses the newer repository target.

The `cross-spawn` override pins the upstream 7.1.1 release commit
`f408280b07671b1c24d22c7282259016da80403a`, following the repository convention
for the patched Windows process-spawning dependency. npm verifies the
lockfile's archive integrity; no TLS bypass is needed.

## Run

```powershell
npm run client
```

Expect `input_required: original request has ended`. Type `brief` when
prompted. The `complete:` content array contains `brief note about MCP`.
Repeat with `decline` or `cancel`; expect an error result with no note.

For HTTP, keep this server running:

```powershell
npm start -- --http
```

In another terminal:

```powershell
npm run client -- --url http://127.0.0.1:8018/mcp
```

The interaction is the same. Stop the server with Ctrl+C.

## Verify

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.17.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
```

Expect five passing tests and the `preview_note` tool. Tests launch and stop
their own servers. Inspector checks discovery; the SDK client tests exercise
the full round trip. See [API sources and evidence](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->