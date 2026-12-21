# JavaScript calculator sample

Dis lesson target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Messages wey e send wen e start
go to stderr; stdout na for MCP JSON-RPC messages only. Use
Node.js 26.14.0 LTS.

Dis optional sample dey go with [your first server](../../01-first-server/README.md).
E dey provide arithmetic tools to local MCP client without AI service or API key.

## Wetin you go learn

Run and test local calculator wey dey provide arithmetic tools through stdio.

## Wetin you need first

Check the first-server lesson wey dey above and use Node.js 26.14.0 LTS.
Stdio mean standard input and output; server dey receive requests from
local client through those streams.

Na so dem implement the calculator for [`index.js`](../../../../../03-GettingStarted/samples/javascript/index.js):

```javascript
// index.js - Sample MCP Calculator Server implementation in JavaScript
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer() {
const server = new McpServer({
  name: "Calculator MCP Server",
  version: "1.0.0"
});

// Define calculator tools for each operation
server.registerTool(
  "add",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a + b) }]
  })
);

server.registerTool(
  "subtract",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a - b) }]
  })
);

server.registerTool(
  "multiply",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a * b) }]
  })
);

server.registerTool(
  "divide",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => {
    if (b === 0) {
      return {
        content: [{ type: "text", text: "Error: Cannot divide by zero" }],
        isError: true
      };
    }
    return {
      content: [{ type: "text", text: String(a / b) }]
    };
  }
);

return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
console.error("Calculator MCP Server started");
```

## Install

From `03-GettingStarted/samples/javascript`, run am:

```bash
npm install
```

## Run

```bash
npm start
```

The server dey wait for MCP messages for standard input; e no be web server.
Press Ctrl+C to stop am. Compatible MCP host gats launch am as subprocess.

## Test am

Run the local stdio smoke test, wey dey start the server, list and call every
calculator tool, and check wetin happen if dem divide by zero:

```bash
npm test
```

The test dey check discovery, the four arithmetic operations, and division-by-zero
error. If dependencies no dey, run the install step for dis directory;
if the server no start, check say dem select Node.js 26.14.0.

## Check wetin you understand

Why e no `npm start` open web page? Dis server dey wait for MCP messages
through stdio from client.

## Summary

The calculator dey provide arithmetic tools to local stdio client.

## Wetin next

Continue with [your first client](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->