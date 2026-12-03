# Rock-paper-scissors App assignment

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

This is a complete stdio starter, not a set of files to copy over another
project. Use Node.js 26.14.0 LTS:

```sh
cd my-app
npm ci
npm run build
npm start
```

The server waits for JSON-RPC on stdin. Connect a modern MCP Apps-capable host
using `node --import tsx main.ts` from this directory, or inspect its tool:

```sh
npx @modelcontextprotocol/inspector@2.17.0 --cli node --import tsx main.ts --protocol-era modern --method tools/call --tool-name play-rps --tool-arg choice=rock
```

The `play-rps` tool links to the bundled `ui://get-time/mcp-app.html` resource.
Extend the result presentation in `src/mcp-app.ts`, then rebuild. Use the
[complete HTTP example](../../code/typescript/README.md) to connect the
included browser host instead of configuring a desktop stdio host.

## Check your understanding

Does this stdio starter include the browser host? No. Use the linked HTTP
example and its host for browser testing.

## What's next

Compare your changes with the [complete HTTP example](../../code/typescript/README.md).
