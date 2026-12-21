# JavaScript கணிப்பான் மாதிரி

இந்தப் பாடம் இலக்காகக் கொள்வது [MCP விவரக்குறிப்பு 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

இந்தக் கணிப்பான் modular SDK 2.4.0-ஐயும் ஒவ்வொரு கோரிக்கைக்கும் நவீன stdio முறையையும் பயன்படுத்துகிறது. தொடக்க
செய்திகள் stderr-க்கு அனுப்பப்படுகின்றன; stdout MCP JSON-RPC செய்திகளுக்காக ஒதுக்கப்பட்டுள்ளது. பயன்படுத்தவும்
Node.js 26.14.0 LTS.

இந்த விருப்பத் தேர்வு மாதிரி இதனுடன் வருகிறது [உங்கள் முதல் சேவையகம்](../../01-first-server/README.md).
இது AI சேவை அல்லது API விசை இல்லாமல், உள்ளூர் MCP கிளையண்டுக்கு கணிதச் செயல்பாட்டுக் கருவிகளை வழங்குகிறது.

## நீங்கள் கற்றுக்கொள்வது

stdio வழியாக கணிதச் செயல்பாட்டுக் கருவிகளை வழங்கும் உள்ளூர் கணிப்பானை இயக்கி சோதிக்கவும்.

## முன்தேவைகள்

மேலுள்ள முதல் சேவையகப் பாடத்தைப் படித்து, Node.js 26.14.0 LTS-ஐப் பயன்படுத்தவும்.
Stdio என்பது நிலையான உள்ளீடு மற்றும் வெளியீட்டைக் குறிக்கும்; சேவையகம் கோரிக்கைகளைப் பெறுவது
இந்தத் தரவோடைகள் வழியாக உள்ளூர் கிளையண்டிடமிருந்து.

கணிப்பானின் செயலாக்கக் கோப்பு [`index.js`](../../../../../03-GettingStarted/samples/javascript/index.js):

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

## நிறுவுதல்

இந்தக் கோப்பகத்திலிருந்து `03-GettingStarted/samples/javascript`, இயக்கவும்:

```bash
npm install
```

## இயக்குதல்

```bash
npm start
```

சேவையகம் நிலையான உள்ளீட்டில் MCP செய்திகளுக்காகக் காத்திருக்கிறது; இது வலைச் சேவையகம் அல்ல.
அதை நிறுத்த Ctrl+C அழுத்தவும். இணக்கமான MCP ஹோஸ்ட், அதைத் துணைச் செயல்முறையாகத் தொடங்க வேண்டும்.

## சோதித்தல்

சேவையகத்தைத் தொடங்கி, கணிப்பான் கருவிகள் அனைத்தையும் பட்டியலிட்டு அழைத்து, பூஜ்ஜியத்தால் வகுப்பதைச் சரிபார்க்கும் உள்ளூர் stdio புகைச் சோதனையை இயக்கவும்:
சோதனை

```bash
npm test
```

கருவிகளைக் கண்டறிதல், நான்கு கணிதச் செயல்பாடுகள் மற்றும் பூஜ்ஜியத்தால் வகுத்தல் பிழை ஆகியவற்றைச் சரிபார்க்கிறது. சார்புகள் இல்லையெனில்,
இந்தக் கோப்பகத்தில் நிறுவல் படியை இயக்கவும்;
சேவையகம் தொடங்கவில்லை என்றால், Node.js 26.14.0 தேர்ந்தெடுக்கப்பட்டுள்ளதா எனச் சரிபார்க்கவும்.

## உங்கள் புரிதலைச் சரிபார்க்கவும்

ஏன் `npm start` ஒரு வலைப்பக்கத்தைத் திறப்பதில்லை? இந்தச் சேவையகம் MCP செய்திகளுக்காகக் காத்திருக்கிறது
கிளையண்டிடமிருந்து stdio வழியாக.

## சுருக்கம்

கணிப்பான், உள்ளூர் stdio கிளையண்டுக்கு கணிதச் செயல்பாட்டுக் கருவிகளை வழங்குகிறது.

## அடுத்து என்ன

தொடரவும் [உங்கள் முதல் கிளையண்டுடன்](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->