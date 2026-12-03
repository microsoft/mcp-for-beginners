# TypeScript practical server

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use Node.js `26.14.0`, `@modelcontextprotocol/server` `2.4.0`, and Zod
`4.6.7`. This is one option in the
[practical implementation lesson](../../README.md), estimated at 60–120
minutes excluding setup and downloads. Know basic TypeScript and MCP tools.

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
Press Ctrl+C to stop it. To exercise it without Inspector, stop it and run
the shared tests below; they launch their own server.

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
Expect four passing tests and no failures. If a dependency is missing, check
that `npm ci` succeeded in both directories. If the build is missing, rerun
`npm run build` in this directory.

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

## Check and continue

Find the typed `completion` registration in [src/index.ts](src/index.ts).
Its results are simulated and no provider is contacted. Return to the
[lesson exercise](../../README.md#exercise) or try
[pagination](../../pagination/README.md).
