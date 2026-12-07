# Rock-paper-scissors App assignment

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

This is a stdio starter, not a set of files to copy over another project.

## What you'll learn

Extend the presentation of a tool result in an MCP App.

## Prerequisites

Review the [MCP Apps lesson](../../README.md) and use Node.js 26.14.0 LTS
with a full repository clone.

## Build and run

From this directory:

```sh
cd my-app
npm ci
npm run build
```

From `my-app`, configure a modern MCP Apps-capable host to start the server
with `node --import tsx main.ts`, or use Inspector to start and call it:

```sh
npx @modelcontextprotocol/inspector@2.17.0 --cli node --import tsx main.ts \
  --protocol-era modern --method tools/call --tool-name play-rps \
  --tool-arg choice=rock
```

The result reports a win, loss, or tie; the server's choice is random.
The host or Inspector starts the server over standard input and output
(stdio), so don't run a separate `npm start` for that connection.

## Extend the app

The `play-rps` tool links to the bundled `ui://get-time/mcp-app.html` resource.
Extend the result presentation in `src/mcp-app.ts`, then rebuild. Use the
[complete HTTP example](../../code/typescript/README.md) to connect the
included browser host instead of configuring a desktop stdio host.

## Troubleshooting

If the UI resource can't load, rebuild from `my-app` to generate its HTML.
If Inspector can't install from your registry, see the
[source-build alternative](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md).

## Check your understanding

Does this stdio starter include the browser host? No. Use the linked HTTP
example and its host for browser testing.

## Summary

The host renders an app resource linked to the `play-rps` tool.

## What’s next

Compare your changes with the [complete HTTP example](../../code/typescript/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->