# JavaScript ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಮಾದರಿ

ಈ ಪಾಠವು ಗುರಿಯಾಗಿರಿಸುವುದು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ಈ ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಮಾಡ್ಯುಲರ್ SDK 2.4.0 ಮತ್ತು ಪ್ರತಿ ವಿನಂತಿಗೆ ಆಧುನಿಕ stdio ಅನ್ನು ಬಳಸುತ್ತದೆ. ಪ್ರಾರಂಭದ
ಸಂದೇಶಗಳು stderr ಗೆ ಹೋಗುತ್ತವೆ; stdout ಅನ್ನು MCP JSON-RPC ಸಂದೇಶಗಳಿಗಾಗಿ ಮೀಸಲಿಡಲಾಗಿದೆ. ಬಳಸಿ
Node.js 26.14.0 LTS.

ಈ ಐಚ್ಛಿಕ ಮಾದರಿಯು ಜೊತೆಯಾಗಿ ಬರುತ್ತದೆ [ನಿಮ್ಮ ಮೊದಲ ಸರ್ವರ್](../../01-first-server/README.md).
ಇದು AI ಸೇವೆ ಅಥವಾ API ಕೀ ಇಲ್ಲದೆ ಸ್ಥಳೀಯ MCP ಕ್ಲೈಂಟ್‌ಗೆ ಅಂಕಗಣಿತದ ಟೂಲ್‌ಗಳನ್ನು ಒದಗಿಸುತ್ತದೆ.

## ನೀವು ಕಲಿಯುವುದು

stdio ಮೂಲಕ ಅಂಕಗಣಿತದ ಟೂಲ್‌ಗಳನ್ನು ಒದಗಿಸುವ ಸ್ಥಳೀಯ ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಅನ್ನು ಚಲಾಯಿಸಿ ಮತ್ತು ಪರೀಕ್ಷಿಸಿ.

## ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು

ಮೇಲಿನ ಮೊದಲ-ಸರ್ವರ್ ಪಾಠವನ್ನು ಪರಿಶೀಲಿಸಿ ಮತ್ತು Node.js 26.14.0 LTS ಬಳಸಿ.
Stdio ಎಂದರೆ ಪ್ರಮಾಣಿತ ಇನ್‌ಪುಟ್ ಮತ್ತು ಔಟ್‌ಪುಟ್; ಸರ್ವರ್ ವಿನಂತಿಗಳನ್ನು ಸ್ವೀಕರಿಸುತ್ತದೆ
ಆ ಸ್ಟ್ರೀಮ್‌ಗಳ ಮೂಲಕ ಸ್ಥಳೀಯ ಕ್ಲೈಂಟ್‌ನಿಂದ.

ಇಲ್ಲಿ ಕ್ಯಾಲ್ಕುಲೇಟರ್‌ನ ಅನುಷ್ಠಾನವಿದೆ [`index.js`](../../../../../03-GettingStarted/samples/javascript/index.js):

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

## ಸ್ಥಾಪಿಸಿ

ಇದರಿಂದ `03-GettingStarted/samples/javascript`, ಚಲಾಯಿಸಿ:

```bash
npm install
```

## ಚಲಾಯಿಸಿ

```bash
npm start
```

ಸರ್ವರ್ ಪ್ರಮಾಣಿತ ಇನ್‌ಪುಟ್‌ನಲ್ಲಿ MCP ಸಂದೇಶಗಳಿಗಾಗಿ ಕಾಯುತ್ತದೆ; ಇದು ವೆಬ್ ಸರ್ವರ್ ಅಲ್ಲ.
ಅದನ್ನು ನಿಲ್ಲಿಸಲು Ctrl+C ಒತ್ತಿರಿ. ಹೊಂದಾಣಿಕೆಯ MCP ಹೋಸ್ಟ್ ಅದನ್ನು ಉಪಪ್ರಕ್ರಿಯೆಯಾಗಿ ಪ್ರಾರಂಭಿಸಬೇಕು.

## ಪರೀಕ್ಷಿಸಿ

ಸ್ಥಳೀಯ stdio ಸ್ಮೋಕ್ ಪರೀಕ್ಷೆಯನ್ನು ಚಲಾಯಿಸಿ. ಅದು ಸರ್ವರ್ ಅನ್ನು ಪ್ರಾರಂಭಿಸಿ, ಪ್ರತಿಯೊಂದು ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಟೂಲ್ ಅನ್ನು ಪಟ್ಟಿ ಮಾಡಿ ಕರೆಮಾಡುತ್ತದೆ
ಮತ್ತು ಶೂನ್ಯದಿಂದ ಭಾಗಿಸುವುದನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ:

```bash
npm test
```

ಈ ಪರೀಕ್ಷೆಯು ಅನ್ವೇಷಣೆ, ನಾಲ್ಕು ಅಂಕಗಣಿತದ ಕಾರ್ಯಾಚರಣೆಗಳು ಮತ್ತು ಶೂನ್ಯದಿಂದ ಭಾಗಿಸುವಾಗ ಉಂಟಾಗುವ
ದೋಷವನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ. ಅವಲಂಬನೆಗಳು ಇಲ್ಲದಿದ್ದರೆ, ಈ ಡೈರೆಕ್ಟರಿಯಲ್ಲಿ ಸ್ಥಾಪನೆಯ ಹಂತವನ್ನು ಚಲಾಯಿಸಿ;
ಸರ್ವರ್ ಪ್ರಾರಂಭವಾಗದಿದ್ದರೆ, Node.js 26.14.0 ಆಯ್ಕೆಯಾಗಿದೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸಿ.

## ನಿಮ್ಮ ತಿಳುವಳಿಕೆಯನ್ನು ಪರಿಶೀಲಿಸಿ

ಏಕೆ `npm start` ವೆಬ್ ಪುಟವನ್ನು ತೆರೆಯುವುದಿಲ್ಲ? ಈ ಸರ್ವರ್ ಕ್ಲೈಂಟ್‌ನಿಂದ stdio ಮೂಲಕ
MCP ಸಂದೇಶಗಳಿಗಾಗಿ ಕಾಯುತ್ತದೆ.

## ಸಾರಾಂಶ

ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಸ್ಥಳೀಯ stdio ಕ್ಲೈಂಟ್‌ಗೆ ಅಂಕಗಣಿತದ ಟೂಲ್‌ಗಳನ್ನು ಒದಗಿಸುತ್ತದೆ.

## ಮುಂದೇನು

ಮುಂದುವರಿಯಿರಿ [ನಿಮ್ಮ ಮೊದಲ ಕ್ಲೈಂಟ್](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->