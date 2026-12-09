# Low-level tool handlers

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Run a local server with a typed tool registry and low-level request handlers.

## What you'll learn

List tools and validate their arguments before invoking a handler.

## Prerequisites

Use Node.js 26.14.0 LTS and modular SDK 2.4.0. This example keeps a typed
tool registry and installs low-level string-method handlers for `tools/list`
and `tools/call` through `McpServer.server`. Zod validates arguments before
callbacks run; the SDK adds the modern request and response envelope.
Review the [advanced server lesson](../../README.md) first.

## Install, build, and run

From this directory:

```sh
npm ci
npm run build
npm start
```

The server writes startup diagnostics to stderr and waits for JSON-RPC on
stdin. Silence on stdout isn't a failure. Stop it with **Ctrl+C**.

## Test

```sh
npm test
```

The test builds the sample, checks arithmetic callbacks and JSON schemas,
and calls both tools through the official SDK client pinned to `2026-07-28`.

With Inspector 2.17.0:

```sh
npx @modelcontextprotocol/inspector@2.17.0 --cli node build/app.js \
  --protocol-era modern --method tools/list
npx @modelcontextprotocol/inspector@2.17.0 --cli node build/app.js \
  --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

The list contains `add` and `subtract`, each requiring numeric `a` and `b`.
The call returns a text result containing the callback's answer `3`.
The tool result also includes the supplied arguments; use non-sensitive
values when trying the example.

Use `--tool-name add2` to try an unknown tool, or `--tool-arg a=1 c=2`
to omit required `b`. Inspector can reject unknown names before dispatch;
a direct call reaches the server's `isError: true` result. Invalid
arguments return a tool error with the Zod diagnostic, not a successful
arithmetic result.

See the [shared protocol suite](../../../tests/javascript/README.md) for
raw wire checks and the official-source Inspector fallback when a registry
doesn't contain the pinned release.

## Troubleshooting

If a command can't find a built file or package, run `npm ci` and
`npm run build` in this directory before retrying.

## Check your understanding

What happens when a caller omits a required argument? The validator reports
a tool error instead of returning an arithmetic result.

## Summary

The registry describes tools and validates their arguments before dispatch.

## What's next

Return to the [advanced server lesson](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->