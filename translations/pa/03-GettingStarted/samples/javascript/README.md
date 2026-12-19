# JavaScript ਕੈਲਕੁਲੇਟਰ ਦਾ ਨਮੂਨਾ

ਇਹ ਪਾਠ ਇਸ ਲਈ ਹੈ [MCP ਨਿਰਧਾਰਨ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ਇਸ ਕੈਲਕੁਲੇਟਰ ਵਿੱਚ ਮੋਡੀਊਲਰ SDK 2.4.0 ਅਤੇ ਹਰ ਬੇਨਤੀ ਲਈ ਆਧੁਨਿਕ stdio ਵਰਤਿਆ ਗਿਆ ਹੈ। ਸ਼ੁਰੂਆਤੀ
ਸੁਨੇਹੇ stderr ਨੂੰ ਭੇਜੇ ਜਾਂਦੇ ਹਨ; stdout ਸਿਰਫ਼ MCP JSON-RPC ਸੁਨੇਹਿਆਂ ਲਈ ਰਾਖਵਾਂ ਹੈ। ਵਰਤੋ
Node.js 26.14.0 LTS।

ਇਹ ਵਿਕਲਪੀ ਨਮੂਨਾ ਇਸ ਨਾਲ ਸੰਬੰਧਿਤ ਹੈ [ਤੁਹਾਡਾ ਪਹਿਲਾ ਸਰਵਰ](../../01-first-server/README.md).
ਇਹ ਬਿਨਾਂ ਕਿਸੇ AI ਸੇਵਾ ਜਾਂ API ਕੁੰਜੀ ਦੇ, ਸਥਾਨਕ MCP ਕਲਾਇੰਟ ਲਈ ਗਣਿਤ ਦੇ ਟੂਲ ਉਪਲਬਧ ਕਰਦਾ ਹੈ।

## ਤੁਸੀਂ ਕੀ ਸਿੱਖੋਗੇ

ਇੱਕ ਸਥਾਨਕ ਕੈਲਕੁਲੇਟਰ ਚਲਾਓ ਅਤੇ ਜਾਂਚੋ, ਜੋ stdio ਰਾਹੀਂ ਗਣਿਤ ਦੇ ਟੂਲ ਉਪਲਬਧ ਕਰਦਾ ਹੈ।

## ਪੂਰਵ-ਲੋੜਾਂ

ਉੱਪਰ ਦਿੱਤਾ ਪਹਿਲੇ-ਸਰਵਰ ਵਾਲਾ ਪਾਠ ਦੇਖੋ ਅਤੇ Node.js 26.14.0 LTS ਵਰਤੋ।
Stdio ਦਾ ਮਤਲਬ ਮਿਆਰੀ ਇਨਪੁੱਟ ਅਤੇ ਆਉਟਪੁੱਟ ਹੈ; ਸਰਵਰ ਨੂੰ ਬੇਨਤੀਆਂ ਇੱਕ
ਸਥਾਨਕ ਕਲਾਇੰਟ ਤੋਂ ਇਹਨਾਂ ਸਟ੍ਰੀਮਾਂ ਰਾਹੀਂ ਮਿਲਦੀਆਂ ਹਨ।

ਇੱਥੇ ਕੈਲਕੁਲੇਟਰ ਦਾ ਲਾਗੂਕਰਨ ਹੈ [`index.js`](../../../../../03-GettingStarted/samples/javascript/index.js):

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

## ਇੰਸਟਾਲ ਕਰੋ

ਤੋਂ `03-GettingStarted/samples/javascript`, ਚਲਾਓ:

```bash
npm install
```

## ਚਲਾਓ

```bash
npm start
```

ਸਰਵਰ ਮਿਆਰੀ ਇਨਪੁੱਟ ਉੱਤੇ MCP ਸੁਨੇਹਿਆਂ ਦੀ ਉਡੀਕ ਕਰਦਾ ਹੈ; ਇਹ ਵੈੱਬ ਸਰਵਰ ਨਹੀਂ ਹੈ।
ਇਸਨੂੰ ਰੋਕਣ ਲਈ Ctrl+C ਦਬਾਓ। ਇੱਕ ਅਨੁਕੂਲ MCP ਹੋਸਟ ਨੂੰ ਇਸਨੂੰ ਸਬਪ੍ਰੋਸੈੱਸ ਵਜੋਂ ਸ਼ੁਰੂ ਕਰਨਾ ਲਾਜ਼ਮੀ ਹੈ।

## ਜਾਂਚੋ

ਸਥਾਨਕ stdio ਸਮੋਕ ਟੈਸਟ ਚਲਾਓ, ਜੋ ਸਰਵਰ ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ, ਸੂਚੀ ਬਣਾਉਂਦਾ ਹੈ ਅਤੇ ਹਰ
ਕੈਲਕੁਲੇਟਰ ਟੂਲ ਨੂੰ ਚਲਾਉਂਦਾ ਹੈ, ਅਤੇ ਸਿਫ਼ਰ ਨਾਲ ਭਾਗ ਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ:

```bash
npm test
```

ਇਹ ਟੈਸਟ ਖੋਜ, ਗਣਿਤ ਦੀਆਂ ਚਾਰ ਕਾਰਵਾਈਆਂ ਅਤੇ ਸਿਫ਼ਰ ਨਾਲ ਭਾਗ ਦੇਣ ਸਮੇਂ ਆਉਣ ਵਾਲੀ
ਗਲਤੀ ਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ। ਜੇ ਨਿਰਭਰਤਾਵਾਂ ਮੌਜੂਦ ਨਹੀਂ ਹਨ, ਤਾਂ ਇਸ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ ਇੰਸਟਾਲ ਕਰਨ ਵਾਲਾ ਕਦਮ ਚਲਾਓ;
ਜੇ ਸਰਵਰ ਸ਼ੁਰੂ ਨਹੀਂ ਹੁੰਦਾ, ਤਾਂ ਜਾਂਚੋ ਕਿ Node.js 26.14.0 ਚੁਣਿਆ ਹੋਇਆ ਹੈ।

## ਆਪਣੀ ਸਮਝ ਦੀ ਜਾਂਚ ਕਰੋ

ਕਿਉਂ `npm start` ਵੈੱਬ ਪੰਨਾ ਨਹੀਂ ਖੋਲ੍ਹਦਾ? ਇਹ ਸਰਵਰ stdio ਰਾਹੀਂ ਕਲਾਇੰਟ ਤੋਂ ਆਉਣ ਵਾਲੇ MCP ਸੁਨੇਹਿਆਂ ਦੀ ਉਡੀਕ ਕਰਦਾ ਹੈ।
ਕਲਾਇੰਟ ਤੋਂ stdio ਰਾਹੀਂ।

## ਸਾਰ

ਕੈਲਕੁਲੇਟਰ ਸਥਾਨਕ stdio ਕਲਾਇੰਟ ਲਈ ਗਣਿਤ ਦੇ ਟੂਲ ਉਪਲਬਧ ਕਰਦਾ ਹੈ।

## ਅੱਗੇ ਕੀ

ਅੱਗੇ ਵਧੋ [ਆਪਣੇ ਪਹਿਲੇ ਕਲਾਇੰਟ ਨਾਲ](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->