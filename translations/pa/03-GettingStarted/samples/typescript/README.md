# TypeScript ਕੈਲਕੁਲੇਟਰ ਨਮੂਨਾ

ਇਹ ਪਾਠ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ [MCP ਨਿਰਧਾਰਨ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## ਤੁਸੀਂ ਕੀ ਸਿੱਖੋਗੇ

stdio ਰਾਹੀਂ ਅੰਕਗਣਿਤ ਟੂਲ ਉਪਲਬਧ ਕਰਾਉਣ ਵਾਲੇ ਸਥਾਨਕ ਕੈਲਕੁਲੇਟਰ ਨੂੰ ਚਲਾਓ ਅਤੇ ਜਾਂਚੋ।

## ਪੂਰਵ-ਲੋੜਾਂ

ਇਹ ਕੈਲਕੁਲੇਟਰ modular SDK 2.4.0 ਅਤੇ ਹਰ ਬੇਨਤੀ ਲਈ ਆਧੁਨਿਕ stdio ਵਰਤਦਾ ਹੈ। ਸ਼ੁਰੂਆਤੀ
ਸੁਨੇਹੇ stderr ਵੱਲ ਭੇਜੇ ਜਾਂਦੇ ਹਨ; stdout ਸਿਰਫ਼ MCP JSON-RPC ਸੁਨੇਹਿਆਂ ਲਈ ਰਾਖਵਾਂ ਹੈ। ਵਰਤੋ
Node.js 26.14.0 LTS।

ਇਹ ਵਿਕਲਪਿਕ ਨਮੂਨਾ ਇਸ ਦੇ ਨਾਲ ਹੈ [ਤੁਹਾਡਾ ਪਹਿਲਾ ਸਰਵਰ](../../01-first-server/README.md).
ਇਹ ਕਿਸੇ AI ਸੇਵਾ ਜਾਂ API ਕੁੰਜੀ ਤੋਂ ਬਿਨਾਂ ਸਥਾਨਕ MCP ਕਲਾਇੰਟ ਨੂੰ ਅੰਕਗਣਿਤ ਟੂਲ ਉਪਲਬਧ ਕਰਾਉਂਦਾ ਹੈ।
stdio ਦਾ ਅਰਥ ਹੈ ਮਿਆਰੀ ਇਨਪੁੱਟ ਅਤੇ ਆਉਟਪੁੱਟ; ਸਰਵਰ ਨੂੰ ਬੇਨਤੀਆਂ ਇੱਕ
ਸਥਾਨਕ ਕਲਾਇੰਟ ਤੋਂ ਇਹਨਾਂ ਸਟ੍ਰੀਮਾਂ ਰਾਹੀਂ ਮਿਲਦੀਆਂ ਹਨ।

ਇੱਥੇ ਕੈਲਕੁਲੇਟਰ ਦੀ ਕਾਰਜ-ਵਿਧੀ ਹੈ [`src/index.ts`](../../../../../03-GettingStarted/samples/typescript/src/index.ts):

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

## ਇੰਸਟਾਲ ਕਰੋ

ਤੋਂ `03-GettingStarted/samples/typescript`, ਚਲਾਓ:

```bash
npm install
```

## ਚਲਾਓ

```bash
npm start
```

ਸਰਵਰ ਮਿਆਰੀ ਇਨਪੁੱਟ ਉੱਤੇ MCP ਸੁਨੇਹਿਆਂ ਦੀ ਉਡੀਕ ਕਰਦਾ ਹੈ; ਇਹ ਵੈੱਬ ਸਰਵਰ ਨਹੀਂ ਹੈ।
ਇਸਨੂੰ ਰੋਕਣ ਲਈ Ctrl+C ਦਬਾਓ। ਇੱਕ ਅਨੁਕੂਲ MCP ਹੋਸਟ ਨੂੰ ਇਸਨੂੰ ਸਬਪ੍ਰੋਸੈੱਸ ਵਜੋਂ ਸ਼ੁਰੂ ਕਰਨਾ ਲਾਜ਼ਮੀ ਹੈ।

## ਬਿਲਡ ਕਰੋ ਅਤੇ ਜਾਂਚੋ

ਲੰਮਾ ਸਮਾਂ ਚੱਲਣ ਵਾਲਾ ਸਰਵਰ ਸ਼ੁਰੂ ਕੀਤੇ ਬਿਨਾਂ ਬਿਲਡ ਕਰੋ:

```bash
npm run build
```

ਸਥਾਨਕ stdio ਸਮੋਕ ਟੈਸਟ ਚਲਾਓ, ਜੋ ਨਮੂਨੇ ਨੂੰ ਬਿਲਡ ਕਰਦਾ ਹੈ, ਹਰ ਕੈਲਕੁਲੇਟਰ ਟੂਲ ਦੀ ਸੂਚੀ ਬਣਾਉਂਦਾ ਅਤੇ ਉਸਨੂੰ ਕਾਲ ਕਰਦਾ ਹੈ, ਅਤੇ ਜ਼ੀਰੋ ਨਾਲ ਭਾਗ ਦੇਣ ਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ:
ਸਥਾਨਕ stdio ਸਮੋਕ ਟੈਸਟ ਚਲਾਓ, ਜੋ ਨਮੂਨੇ ਨੂੰ ਬਿਲਡ ਕਰਦਾ ਹੈ, ਹਰ ਕੈਲਕੁਲੇਟਰ ਟੂਲ ਦੀ ਸੂਚੀ ਬਣਾਉਂਦਾ ਅਤੇ ਉਸਨੂੰ ਕਾਲ ਕਰਦਾ ਹੈ, ਅਤੇ ਜ਼ੀਰੋ ਨਾਲ ਭਾਗ ਦੇਣ ਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ:

```bash
npm test
```

ਇਹ ਟੈਸਟ ਖੋਜ, ਚਾਰ ਅੰਕਗਣਿਤ ਕਿਰਿਆਵਾਂ ਅਤੇ ਜ਼ੀਰੋ ਨਾਲ ਭਾਗ ਦੇਣ ਦੀ ਗਲਤੀ ਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ।
ਜੇ ਨਿਰਭਰਤਾਵਾਂ ਮੌਜੂਦ ਨਹੀਂ ਹਨ, ਤਾਂ ਇਸ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ ਇੰਸਟਾਲ ਕਰਨ ਵਾਲਾ ਕਦਮ ਚਲਾਓ;
ਜੇ ਬਿਲਡ ਅਸਫਲ ਹੋਵੇ, ਤਾਂ ਜਾਂਚੋ ਕਿ Node.js 26.14.0 ਚੁਣਿਆ ਹੋਇਆ ਹੈ।

## ਆਪਣੀ ਸਮਝ ਦੀ ਜਾਂਚ ਕਰੋ

ਕੀ ਕਾਰਨ ਹੈ ਕਿ `npm start` ਵੈੱਬ ਪੰਨਾ ਨਹੀਂ ਖੋਲ੍ਹਦਾ? ਇਹ ਸਰਵਰ stdio ਰਾਹੀਂ ਕਲਾਇੰਟ ਤੋਂ MCP ਸੁਨੇਹਿਆਂ ਦੀ ਉਡੀਕ ਕਰਦਾ ਹੈ।
stdio ਰਾਹੀਂ ਕਲਾਇੰਟ ਤੋਂ MCP ਸੁਨੇਹਿਆਂ ਦੀ ਉਡੀਕ ਕਰਦਾ ਹੈ।

## ਸਾਰ

ਇਹ ਵਿਕਲਪਿਕ ਕੈਲਕੁਲੇਟਰ ਸਥਾਨਕ stdio ਕਲਾਇੰਟ ਲਈ ਅੰਕਗਣਿਤ ਟੂਲ ਉਪਲਬਧ ਕਰਾਉਂਦਾ ਹੈ।

## ਅੱਗੇ ਕੀ

ਅੱਗੇ ਵਧੋ [ਤੁਹਾਡੇ ਪਹਿਲੇ ਕਲਾਇੰਟ ਨਾਲ](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->