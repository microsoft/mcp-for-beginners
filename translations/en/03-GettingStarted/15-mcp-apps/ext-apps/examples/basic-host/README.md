# Example: Basic Host

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

A local reference host that connects to current MCP servers and renders
tool UIs through a separate-origin iframe sandbox. It isn't a production
security boundary for arbitrary untrusted applications.

This basic host can also be used to test MCP Apps during local development.

## What you'll learn

Connect the host to a local app server and examine how it renders a tool UI.

## Prerequisites

Use Node.js 26.14.0 LTS and a browser. Start from a full repository clone and
review the [MCP Apps lesson](../../../README.md).

## Key Files

- [`index.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/index.html) / [`src/index.tsx`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/index.tsx) - React host
  for tool selection, parameters, and iframe management.
- [`sandbox.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/sandbox.html) / [`src/sandbox.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/sandbox.ts) - Outer
  iframe proxy with validation and bidirectional message relay.
- [`src/implementation.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/implementation.ts) - Server connection,
  tool calling, and AppBridge setup.

## Getting Started

Run `npm test` for the theme regression check with Vitest 4, and
`npm run build` to type-check and bundle both host pages.
First build and start the [App server](../../../code/typescript/README.md).
Then, from this directory, start the host:

```bash
npm ci
npm run start
# Open http://127.0.0.1:8080
```

By default, the host connects to `http://127.0.0.1:3001/mcp` using pinned
`2026-07-28` discovery, without SSE or legacy fallback. Both host ports
8080 and 8081 must be free. The servers bind only to `127.0.0.1` and reject
unlisted Hosts and Origins. Configure different MCP endpoints with a JSON
array in `SERVERS`:

```bash
SERVERS='["http://127.0.0.1:1234/mcp"]' npm run start
```

In the browser, select the server and `get-time` tool, then select **Call
Tool**. Inspect the returned timestamp and rendered interface; the timestamp
varies.

## Architecture

This example uses a double-iframe sandbox pattern to isolate the UI:

```text
Host (port 8080)
  └── Outer iframe (port 8081) - sandbox proxy
        └── Inner iframe (srcdoc) - untrusted tool UI
```

**Why two iframes?**

- The outer iframe runs on a separate origin (port 8081), preventing direct
  access to the host.
- The inner iframe receives HTML via `srcdoc` and is restricted by sandbox
  attributes.
- Messages flow through the outer iframe, which validates and relays them.

Origin separation and sandbox restrictions reduce access to the host DOM.
Review message validation, CSP, allowed resource domains, authorization,
and deployment configuration before trusting external app content.

## Troubleshooting

If the host can't connect, check that the app server is running at
`http://127.0.0.1:3001/mcp` and that ports 8080 and 8081 are free.
If the interface doesn't appear, inspect the tool result and rebuild the app
server's UI.

## Check your understanding

Do iframe restrictions replace a review of an app's security controls? No.
Review message validation, permissions, and deployment settings too.

## Summary

The host connects to an MCP server and renders its linked app resource.

## What's next

Return to the [MCP Apps lesson](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->