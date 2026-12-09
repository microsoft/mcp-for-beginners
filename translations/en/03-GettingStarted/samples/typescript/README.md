# TypeScript calculator sample

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## What you'll learn

Run and test a local calculator that exposes arithmetic tools over stdio.

## Prerequisites

This calculator uses modular SDK 2.4.0 and modern per-request stdio. Startup
messages go to stderr; stdout is reserved for MCP JSON-RPC messages. Use
Node.js 26.14.0 LTS.

This optional sample accompanies [your first server](../../01-first-server/README.md).
It exposes arithmetic tools to a local MCP client without an AI service or API key.
Stdio means standard input and output; the server receives requests from a
local client through those streams.

Here's the calculator implementation in [`src/index.ts`](../../../../../03-GettingStarted/samples/typescript/src/index.ts):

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

From `03-GettingStarted/samples/typescript`, run:

```bash
npm install
```

## Run

```bash
npm start
```

The server waits for MCP messages on standard input; it isn't a web server.
Press Ctrl+C to stop it. A compatible MCP host must launch it as a subprocess.

## Build and test

Build without starting a long-running server:

```bash
npm run build
```

Run the local stdio smoke test, which builds the sample, lists and calls every
calculator tool, and checks division by zero:

```bash
npm test
```

The test checks discovery, the four arithmetic operations, and a division-by-zero
error. If dependencies are missing, run the install step in this directory;
if the build fails, check that Node.js 26.14.0 is selected.

## Check your understanding

Why doesn't `npm start` open a web page? This server waits for MCP messages
over stdio from a client.

## Summary

This optional calculator exposes arithmetic tools to a local stdio client.

## What's next

Continue with [your first client](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->