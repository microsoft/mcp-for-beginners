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

The `cross-spawn` override pins the upstream 7.1.0 release commit
`515dc55a97592a3d96745b8ed47d084baff00f1f`, following the repository convention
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

Expect five passing tests and two listed tools. The tests launch and stop their
own servers. API provenance and evidence limits are in the [lesson](../../README.md#inspector-and-source-provenance).
