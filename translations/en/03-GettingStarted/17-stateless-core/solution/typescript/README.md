# Stateless core in TypeScript

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Learn modern negotiation, per-call metadata, explicit handles, and round-robin
routing. Read the [lesson and local-only identity warning](../../README.md)
before running HTTP mode.

## Prerequisites and setup

Use Node.js 26.14.0 and Python 3.13.17 for the standard-library test runner.
In this directory:

```powershell
npm ci
npm run build
```

Modular client/server/core packages are pinned to 2.4.0, the Node adapter to
2.1.2, Zod to 4.6.7, and TypeScript to 6.0.3. The modular SDK support floor
is 2.0.0; the sample uses the newer repository target.

The `cross-spawn` override pins the upstream 7.1.1 release commit
`f408280b07671b1c24d22c7282259016da80403a`, following the repository convention
for the patched Windows process-spawning dependency. npm verifies the
lockfile's archive integrity; no TLS bypass is needed.

## Run

```powershell
npm run client
```

The client probes a real STDIO server with modern-only auto-negotiation.
Expect discovery, the two tool names, and a result containing `guide`.

For HTTP, keep this server running:

```powershell
npm start -- --http
```

In another terminal:

```powershell
npm run client -- --url http://127.0.0.1:8017/mcp
```

Expect `guide` in the result. The tests verify that the returned replica differs
from the creation replica. Stop the server with Ctrl+C.

## Verify

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.17.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
npx --yes @modelcontextprotocol/inspector@2.17.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket node build\server.js
```

Expect five passing tests from `test_protocol.py`, then one passing test from
the shared `test_transcript.py`, and two listed tools. The tests launch and stop
their own servers. API provenance and evidence limits are in the [lesson](../../README.md#inspector-and-source-provenance).

## Why the server wraps the stdio transport

The spec says a server **MUST** answer a request whose protocol version it
doesn't implement with `UnsupportedProtocolVersionError` (`-32022`), and that
it accepts or rejects each request independently
([Protocol version negotiation](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).
SDK 2.4.0's `serveStdio` checks the version only while the connection opens.
After the first modern request, it passes later requests through unchecked.

`server.ts` therefore passes a small `VersionCheckedStdio` transport to
`serveStdio`. It returns `-32022` for any request that claims an unsupported
version and forwards everything else. The shared transcript's
`unsupported-version` step fails without it. The HTTP handler checks every
request already, so it needs no wrapper. The
[TypeScript migration card](../../../20-migrate-legacy-peer/cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
has the details.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->