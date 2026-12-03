# Example: Basic Host

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

A local reference host that connects to current MCP servers and renders
tool UIs through a separate-origin iframe sandbox. It isn't a production
security boundary for arbitrary untrusted applications.

This basic host can also be used to test MCP Apps during local development.

## Key Files

- [`index.html`](index.html) / [`src/index.tsx`](src/index.tsx) - React UI host with tool selection, parameter input, and iframe management
- [`sandbox.html`](sandbox.html) / [`src/sandbox.ts`](src/sandbox.ts) - Outer iframe proxy with security validation and bidirectional message relay
- [`src/implementation.ts`](src/implementation.ts) - Core logic: server connection, tool calling, and AppBridge setup

## Getting Started

Run `npm test` for the theme regression check with Vitest 4, and
`npm run build` to type-check and bundle both host pages.

```bash
npm ci
npm run start
# Open http://127.0.0.1:8080
```

First build and start the [App server](../../../code/typescript/README.md).
By default, the host connects to `http://127.0.0.1:3001/mcp` using pinned
`2026-07-28` discovery, without SSE or legacy fallback. Both host ports
8080 and 8081 must be free. The servers bind only to `127.0.0.1` and reject
unlisted Hosts and Origins. Configure different MCP endpoints with a JSON
array in `SERVERS`:

```bash
SERVERS='["http://127.0.0.1:1234/mcp"]' npm run start
```

## Architecture

This example uses a double-iframe sandbox pattern for secure UI isolation:

```
Host (port 8080)
  └── Outer iframe (port 8081) - sandbox proxy
        └── Inner iframe (srcdoc) - untrusted tool UI
```

**Why two iframes?**

- The outer iframe runs on a separate origin (port 8081) preventing direct access to the host
- The inner iframe receives HTML via `srcdoc` and is restricted by sandbox attributes
- Messages flow through the outer iframe which validates and relays them bidirectionally

Origin separation and sandbox restrictions reduce access to the host DOM.
Review message validation, CSP, allowed resource domains, authorization,
and deployment configuration before trusting external app content.

## Check your understanding

Do iframe restrictions replace review of an app's security controls? No.
Review message validation, permissions, and deployment settings too.

## What's next

Return to the [MCP Apps lesson](../../../README.md).
