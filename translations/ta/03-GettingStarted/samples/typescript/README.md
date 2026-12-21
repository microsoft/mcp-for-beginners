# TypeScript கால்குலேட்டர் மாதிரி

இந்தப் பாடம் இலக்காகக் கொள்வது [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## நீங்கள் கற்றுக்கொள்வது

stdio வழியாக கணிதக் கருவிகளை வழங்கும் உள்ளூர் கால்குலேட்டரை இயக்கிச் சோதிக்கவும்.

## முன்தேவைகள்

இந்தக் கால்குலேட்டர் modular SDK 2.4.0-ஐயும், ஒவ்வொரு கோரிக்கைக்கும் பயன்படுத்தப்படும் நவீன stdio முறையையும் பயன்படுத்துகிறது. தொடக்க
செய்திகள் stderr-க்கு அனுப்பப்படுகின்றன; stdout MCP JSON-RPC செய்திகளுக்காக ஒதுக்கப்பட்டுள்ளது. இதைப் பயன்படுத்தவும்:
Node.js 26.14.0 LTS.

இந்த விருப்ப மாதிரி இதனுடன் வழங்கப்படுகிறது: [உங்கள் முதல் சேவையகம்](../../01-first-server/README.md).
AI சேவை அல்லது API key இல்லாமலேயே, உள்ளூர் MCP client-க்கு இது கணிதக் கருவிகளை வழங்குகிறது.
Stdio என்பது standard input மற்றும் output என்பதைக் குறிக்கும்; சேவையகம் கோரிக்கைகளை
இந்த stream-கள் வழியாக உள்ளூர் client-இலிருந்து பெறுகிறது.

இதோ கால்குலேட்டர் செயலாக்கம்: [`src/index.ts`](../../../../../03-GettingStarted/samples/typescript/src/index.ts):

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

## நிறுவுதல்

இலிருந்து `03-GettingStarted/samples/typescript`, இயக்கவும்:

```bash
npm install
```

## இயக்குதல்

```bash
npm start
```

சேவையகம் standard input-இல் MCP செய்திகளுக்காகக் காத்திருக்கிறது; இது ஒரு web server அல்ல.
அதை நிறுத்த Ctrl+C அழுத்தவும். இணக்கமான MCP host, இதை ஒரு subprocess ஆகத் தொடங்க வேண்டும்.

## உருவாக்கி சோதித்தல்

நீண்ட நேரம் இயங்கும் சேவையகத்தைத் தொடங்காமல் உருவாக்கவும்:

```bash
npm run build
```

மாதிரியை உருவாக்கி, ஒவ்வொரு கால்குலேட்டர் கருவியையும் பட்டியலிட்டு அழைத்து, பூஜ்ஜியத்தால் வகுத்தலைச் சரிபார்க்கும் உள்ளூர் stdio smoke test-ஐ இயக்கவும்:
இயக்கவும்:

```bash
npm test
```

இந்தச் சோதனை, கண்டறிதல், நான்கு கணிதச் செயல்பாடுகள் மற்றும் பூஜ்ஜியத்தால் வகுத்தல் பிழை ஆகியவற்றைச் சரிபார்க்கிறது.
சார்புகள் இல்லாவிட்டால், இந்தக் கோப்பகத்தில் நிறுவல் படியை இயக்கவும்;
உருவாக்கம் தோல்வியடைந்தால், Node.js 26.14.0 தேர்ந்தெடுக்கப்பட்டுள்ளதா எனச் சரிபார்க்கவும்.

## உங்கள் புரிதலைச் சரிபார்க்கவும்

ஏன் `npm start` வலைப்பக்கத்தைத் திறப்பதில்லை? இந்தச் சேவையகம் MCP செய்திகளுக்காகக் காத்திருக்கிறது
client-இலிருந்து stdio வழியாக.

## சுருக்கம்

இந்த விருப்ப கால்குலேட்டர், உள்ளூர் stdio client-க்கு கணிதக் கருவிகளை வழங்குகிறது.

## அடுத்து என்ன

தொடரவும்: [உங்கள் முதல் client](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->