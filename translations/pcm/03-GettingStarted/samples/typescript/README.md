# TypeScript calculator example

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Wetin you go learn

Run and test one local calculator wey dey expose arithmetic tools through stdio.

## Wetin you need first

Dis calculator dey use modular SDK 2.4.0 and modern per-request stdio. Startup
messages dey go stderr; stdout na only for MCP JSON-RPC messages. Use
Node.js 26.14.0 LTS.

Dis optional sample dey go with [ya first server](../../01-first-server/README.md).
E dey expose arithmetic tools to one local MCP client without any AI service or API key.
Stdio mean standard input and output; the server dey receive requests from one
local client through those streams.

Na dis be the calculator implementation for [`src/index.ts`](../../../../../03-GettingStarted/samples/typescript/src/index.ts):

```typescript
// src/index.ts - Sample MCP Calculator Server implementation in TypeScript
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

From `03-GettingStarted/samples/typescript`, run am:

```bash
npm install
```

## Run

```bash
npm start
```

The server dey wait for MCP messages on standard input; e no be web server.
Press Ctrl+C to stop am. One compatible MCP host must launch am as a subprocess.

## Build and test

Build am without starting one server wey go run for long:

```bash
npm run build
```

Run the local stdio smoke test, wey dey build the sample, list and call every
calculator tool, and check division by zero:

```bash
npm test
```

The test dey check discovery, the four arithmetic operations, and one division-by-zero
error. If dependencies dey miss, run the install step for dis directory;
if the build fail, check say Node.js 26.14.0 don select.

## Check wetin you understand

Why `npm start` no dey open one web page? Dis server dey wait for MCP messages
through stdio from one client.

## Summary

Dis optional calculator dey expose arithmetic tools to one local stdio client.

## Wetin next

Continue with [ya first client](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->