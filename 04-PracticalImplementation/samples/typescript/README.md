# TypeScript practical server

**Targets, checked 2026-12-03:** MCP `2026-07-28`, Node.js `26.14.0`,
`@modelcontextprotocol/server` `2.4.0`, Zod `4.6.7`.

[src/index.ts](src/index.ts) demonstrates typed tool registration, validation,
monitoring events, and the `test://{query}` resource template. Its `demo-model`
completion and search results are simulated; no provider credentials are
required. Completion options don't constitute a real streaming or model
generation implementation.

## Install, build, and run

From this directory:

```powershell
npm ci
npm run build
npm start
```

The server waits for a stdio client. It uses `serveStdio` with legacy rejection,
not the older direct-transport initialization flow. All logs go to stderr.

## Test both Node implementations

The shared suite lives in
[../javascript/protocol.test.mjs](../javascript/protocol.test.mjs).
Install its client dependency as well:

```powershell
Push-Location ..\javascript
npm ci
Pop-Location
npm ci
npm run build
npm test
```

The four real-process checks cover both languages, actual current-protocol
discovery and tool/resource operations, invalid models, result/cache metadata,
unsupported versions, and no legacy handshake. The suite depends on both
sample directories; changing either must rerun it.

## Inspect the compiled server

Follow the [Inspector CLI setup](../../README.md#inspector-cli-setup) first:

```powershell
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

The sample has no HTTP listener or OAuth implementation. Don't expose a
subprocess transport as an unauthenticated remote service.
