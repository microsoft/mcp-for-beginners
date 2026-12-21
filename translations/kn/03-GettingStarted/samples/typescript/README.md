# TypeScript ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಮಾದರಿ

ಈ ಪಾಠವು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## ನೀವು ಏನು ಕಲಿಯುವಿರಿ

stdio ಮೂಲಕ ಅಂಕಗಣಿತದ ಉಪಕರಣಗಳನ್ನು ಒದಗಿಸುವ ಸ್ಥಳೀಯ ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಅನ್ನು ಚಲಾಯಿಸಿ ಮತ್ತು ಪರೀಕ್ಷಿಸಿ.

## ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು

ಈ ಕ್ಯಾಲ್ಕುಲೇಟರ್ modular SDK 2.4.0 ಮತ್ತು ಪ್ರತಿ ವಿನಂತಿಗೆ ಆಧುನಿಕ stdio ವಿಧಾನವನ್ನು ಬಳಸುತ್ತದೆ. ಪ್ರಾರಂಭದ
ಸಂದೇಶಗಳನ್ನು stderr ಗೆ ಕಳುಹಿಸಲಾಗುತ್ತದೆ; stdout ಅನ್ನು MCP JSON-RPC ಸಂದೇಶಗಳಿಗಾಗಿ ಮೀಸಲಿಡಲಾಗಿದೆ. ಬಳಸಿ
Node.js 26.14.0 LTS.

ಈ ಐಚ್ಛಿಕ ಮಾದರಿಯು ಇದರ ಜೊತೆಯಲ್ಲಿದೆ [ನಿಮ್ಮ ಮೊದಲ ಸರ್ವರ್](../../01-first-server/README.md).
ಇದು AI ಸೇವೆ ಅಥವಾ API ಕೀ ಇಲ್ಲದೆ ಸ್ಥಳೀಯ MCP ಕ್ಲೈಂಟ್‌ಗೆ ಅಂಕಗಣಿತದ ಉಪಕರಣಗಳನ್ನು ಒದಗಿಸುತ್ತದೆ.
Stdio ಎಂದರೆ ಪ್ರಮಾಣಿತ ಇನ್‌ಪುಟ್ ಮತ್ತು ಔಟ್‌ಪುಟ್; ಸರ್ವರ್ ವಿನಂತಿಗಳನ್ನು
ಆ ಸ್ಟ್ರೀಮ್‌ಗಳ ಮೂಲಕ ಸ್ಥಳೀಯ ಕ್ಲೈಂಟ್‌ನಿಂದ ಸ್ವೀಕರಿಸುತ್ತದೆ.

ಕ್ಯಾಲ್ಕುಲೇಟರ್‌ನ ಅನುಷ್ಠಾನ ಇಲ್ಲಿದೆ [`src/index.ts`](../../../../../03-GettingStarted/samples/typescript/src/index.ts):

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

## ಸ್ಥಾಪಿಸಿ

ಈ ಕೆಳಗಿನ ಆಜ್ಞೆಯನ್ನು `03-GettingStarted/samples/typescript`ಚಲಾಯಿಸಿ:

```bash
npm install
```

## ಚಲಾಯಿಸಿ

```bash
npm start
```

ಸರ್ವರ್ ಪ್ರಮಾಣಿತ ಇನ್‌ಪುಟ್‌ನಲ್ಲಿ MCP ಸಂದೇಶಗಳಿಗಾಗಿ ಕಾಯುತ್ತದೆ; ಇದು ವೆಬ್ ಸರ್ವರ್ ಅಲ್ಲ.
ಅದನ್ನು ನಿಲ್ಲಿಸಲು Ctrl+C ಒತ್ತಿರಿ. ಹೊಂದಾಣಿಕೆಯ MCP ಹೋಸ್ಟ್ ಇದನ್ನು ಉಪಪ್ರಕ್ರಿಯೆಯಾಗಿ ಪ್ರಾರಂಭಿಸಬೇಕು.

## ಬಿಲ್ಡ್ ಮಾಡಿ ಮತ್ತು ಪರೀಕ್ಷಿಸಿ

ದೀರ್ಘಕಾಲ ಚಲಿಸುವ ಸರ್ವರ್ ಅನ್ನು ಪ್ರಾರಂಭಿಸದೆ ಬಿಲ್ಡ್ ಮಾಡಿ:

```bash
npm run build
```

ಸ್ಥಳೀಯ stdio ಸ್ಮೋಕ್ ಪರೀಕ್ಷೆಯನ್ನು ಚಲಾಯಿಸಿ. ಇದು ಮಾದರಿಯನ್ನು ಬಿಲ್ಡ್ ಮಾಡಿ, ಪ್ರತಿಯೊಂದು ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಉಪಕರಣವನ್ನೂ ಪಟ್ಟಿ ಮಾಡಿ ಕರೆಮಾಡುತ್ತದೆ
ಮತ್ತು ಶೂನ್ಯದಿಂದ ಭಾಗಿಸುವುದನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ:

```bash
npm test
```

ಈ ಪರೀಕ್ಷೆಯು ಪತ್ತೆಹಚ್ಚುವಿಕೆ, ನಾಲ್ಕು ಅಂಕಗಣಿತದ ಕಾರ್ಯಾಚರಣೆಗಳು ಮತ್ತು ಶೂನ್ಯದಿಂದ ಭಾಗಿಸುವಾಗ ಉಂಟಾಗುವ
ದೋಷವನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ. ಅವಲಂಬನೆಗಳು ಇಲ್ಲದಿದ್ದರೆ, ಈ ಡೈರೆಕ್ಟರಿಯಲ್ಲಿ ಸ್ಥಾಪನೆಯ ಹಂತವನ್ನು ಚಲಾಯಿಸಿ;
ಬಿಲ್ಡ್ ವಿಫಲವಾದರೆ, Node.js 26.14.0 ಆಯ್ಕೆಯಾಗಿದೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸಿ.

## ನಿಮ್ಮ ತಿಳುವಳಿಕೆಯನ್ನು ಪರಿಶೀಲಿಸಿ

ಏಕೆ `npm start` ವೆಬ್ ಪುಟವನ್ನು ತೆರೆಯುವುದಿಲ್ಲ? ಈ ಸರ್ವರ್ ಕ್ಲೈಂಟ್‌ನಿಂದ stdio ಮೂಲಕ MCP ಸಂದೇಶಗಳಿಗಾಗಿ ಕಾಯುತ್ತದೆ.
—ಕ್ಲೈಂಟ್‌ನಿಂದ stdio ಮೂಲಕ.

## ಸಾರಾಂಶ

ಈ ಐಚ್ಛಿಕ ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಸ್ಥಳೀಯ stdio ಕ್ಲೈಂಟ್‌ಗೆ ಅಂಕಗಣಿತದ ಉಪಕರಣಗಳನ್ನು ಒದಗಿಸುತ್ತದೆ.

## ಮುಂದೇನು

ಇದರೊಂದಿಗೆ ಮುಂದುವರಿಯಿರಿ [ನಿಮ್ಮ ಮೊದಲ ಕ್ಲೈಂಟ್](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->