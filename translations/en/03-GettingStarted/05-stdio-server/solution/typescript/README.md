# TypeScript stdio server

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Run a local MCP server that communicates over standard input and output.
The host starts the server as a subprocess and exchanges structured JSON-RPC
requests and responses through those streams.

## What you'll learn

Discover and call tools using the stdio transport.

## Prerequisites

Use Node.js 26.14.0 LTS and the modular SDK 2.4.0.
This sample accompanies the [stdio lesson](../../README.md).

## Set up and run

From this directory:

```sh
npm ci
npm run build
npm run inspector
```

Select the modern protocol era in Inspector. For a CLI-only check:

```sh
npx @modelcontextprotocol/inspector@2.17.0 --cli node build/index.js --protocol-era modern --method tools/list
```

The tool list includes `add`, `multiply`, `get_greeting`, and `get_server_info`.
For example, `add` with `a` set to `2` and `b` set to `3` returns
`2 + 3 = 5`.

If your package registry can't find Inspector 2.17.0, use the
[source-build instructions](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
for a CLI-only alternative.

Call `add(a,b)`, `multiply(a,b)`, `get_greeting(name)`, and `get_server_info()`.
`serveStdio(createServer)` handles discovery and modern request envelopes
(the information accompanying each request). The SDK adds wire `resultType`
and cache fields to describe response completeness and reuse; callers don't
initialize an MCP session. Startup diagnostics go to stderr, never stdout.

`npm start` waits for JSON-RPC input and doesn't open an HTTP port. A host
normally starts this process itself. Use a host that supports `2026-07-28`
discovery and pin that version rather than assuming an SDK's default.

## Troubleshooting

If Inspector can't start the server, check that `npm ci` and `npm run build`
completed in this directory before retrying.

## Check your understanding

Does `npm start` open an HTTP port? No. The server waits for stdio messages.

## Summary

An MCP host starts the server as a subprocess and exchanges messages over stdio.

## What's next

Continue with [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->