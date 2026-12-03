# Sample

This calculator uses the legacy MCP `2025-11-25` handshake through the
TypeScript SDK 1.x. It is not a `2026-07-28` implementation. Startup messages
go to stderr; stdout is reserved for MCP JSON-RPC messages.

This is a Typescript sample for an MCP Server

Here's what the calculator portion looks like:

```typescript
// Define calculator tools for each operation
server.tool(
  "add",
  {
    a: z.number(),
    b: z.number()
  },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a + b) }]
  })
);

server.tool(
  "subtract",
  {
    a: z.number(),
    b: z.number()
  },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a - b) }]
  })
);

server.tool(
  "multiply",
  {
    a: z.number(),
    b: z.number()
  },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a * b) }]
  })
);

server.tool(
  "divide",
  {
    a: z.number(),
    b: z.number()
  },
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
```

## Install

Run the following command:

```bash
npm install
```

## Run

```bash
npm start
```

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