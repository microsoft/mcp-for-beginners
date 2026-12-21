# Example: Simple Host

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Local reference host wey dey connect to current MCP servers and dey show
tool UIs through iframe sandbox wey get different origin. E no be production
security boundary for any untrusted applications.

You fit also use dis basic host test MCP Apps during local development.

## Wetin you go learn

Connect the host to local app server and check how e dey show tool UI.

## Wetin you need first

Use Node.js 26.14.0 LTS and browser. Start from full repository clone and
check [MCP Apps lesson](../../../README.md).

## Important Files

- [`index.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/index.html) / [`src/index.tsx`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/index.tsx) - React host
  for choosing tools, setting parameters, and managing iframes.
- [`sandbox.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/sandbox.html) / [`src/sandbox.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/sandbox.ts) - Outer
  iframe proxy wey dey validate and relay messages both ways.
- [`src/implementation.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/implementation.ts) - Server connection,
  calling tools, and AppBridge setup.

## How to Start

Run `npm test` for the theme regression check with Vitest 4, and
`npm run build` to check types and bundle both host pages.
First build and start the [App server](../../../code/typescript/README.md).
Den, from dis directory, start the host:

```bash
npm ci
npm run start
# Open http://127.0.0.1:8080
```

By default, the host dey connect to `http://127.0.0.1:3001/mcp` using pinned
`2026-07-28` discovery, without SSE or legacy fallback. Both host ports
8080 and 8081 must dey free. The servers dey bind only to `127.0.0.1` and dey reject
Hosts and Origins wey no dey listed. Set different MCP endpoints with JSON
array inside `SERVERS`:

```bash
SERVERS='["http://127.0.0.1:1234/mcp"]' npm run start
```

For the browser, choose the server and `get-time` tool, den choose **Call
Tool**. Check the returned timestamp and the interface wey show; the timestamp
dey change.

## Architecture

Dis example dey use double-iframe sandbox pattern to isolate the UI:

```text
Host (port 8080)
  └── Outer iframe (port 8081) - sandbox proxy
        └── Inner iframe (srcdoc) - untrusted tool UI
```

**Why two iframes??**

- The outer iframe dey run for another origin (port 8081), wey dey stop direct
  access to the host.
- The inner iframe dey receive HTML through `srcdoc` and sandbox
  attributes dey restrict am.
- Messages dey pass through the outer iframe, wey dey validate and relay dem.

Different origins and sandbox restrictions dey reduce access to the host DOM.
Check message validation, CSP, allowed resource domains, authorization,
and deployment settings before you trust content from external apps.

## How to Fix Problems

If the host no fit connect, check say the app server dey run at
`http://127.0.0.1:3001/mcp` and ports 8080 and 8081 dey free.
If the interface no show, check the tool result and rebuild the app
server UI.

## Check wetin you don understand

Do iframe restrictions replace checking an app security controls? No.
Check message validation, permissions, and deployment settings too.

## Summary

The host dey connect to MCP server and show the app resource wey e link to.

## Wetin to do next

Go back to the [MCP Apps lesson](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->