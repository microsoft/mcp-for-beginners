# TypeScript stdio server

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use Node.js 26.14.0 LTS and the modular SDK 2.4.0.

```sh
npm ci
npm run build
npm run inspector
```

Select the modern protocol era in Inspector. For a CLI-only check:

```sh
npx @modelcontextprotocol/inspector@2.17.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Call `add(a,b)`, `multiply(a,b)`, `get_greeting(name)`, and `get_server_info()`.
`serveStdio(createServer)` handles discovery and modern request envelopes.
The SDK adds wire `resultType` and cache fields; callers don't initialize an
MCP session. Startup diagnostics go to stderr, never stdout.

`npm start` waits for JSON-RPC input and doesn't open an HTTP port. A host
normally starts this process itself. Use a host that supports `2026-07-28`
discovery and pin that version rather than assuming an SDK's default.

## Check your understanding

Does `npm start` open an HTTP port? No. The server waits for stdio messages.

## What's next

Continue with [Streamable HTTP](../../../06-http-streaming/README.md).
