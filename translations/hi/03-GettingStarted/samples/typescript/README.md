# TypeScript कैलकुलेटर का नमूना

यह पाठ इनके लिए है [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## आप क्या सीखेंगे

stdio के माध्यम से अंकगणितीय टूल उपलब्ध कराने वाले स्थानीय कैलकुलेटर को चलाएँ और उसकी जाँच करें।

## पूर्वापेक्षाएँ

यह कैलकुलेटर मॉड्यूलर SDK 2.4.0 और आधुनिक प्रति-अनुरोध stdio का उपयोग करता है। स्टार्टअप
संदेश stderr पर जाते हैं; stdout केवल MCP JSON-RPC संदेशों के लिए आरक्षित है। उपयोग करें
Node.js 26.14.0 LTS।

यह वैकल्पिक नमूना इसके साथ दिया गया है [आपका पहला सर्वर](../../01-first-server/README.md).
यह किसी AI सेवा या API कुंजी के बिना स्थानीय MCP क्लाइंट के लिए अंकगणितीय टूल उपलब्ध कराता है।
Stdio का अर्थ है मानक इनपुट और आउटपुट; सर्वर इन स्ट्रीम के माध्यम से
स्थानीय क्लाइंट से अनुरोध प्राप्त करता है।

यहाँ कैलकुलेटर का कार्यान्वयन है [`src/index.ts`](../../../../../03-GettingStarted/samples/typescript/src/index.ts):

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

## इंस्टॉल करें

से `03-GettingStarted/samples/typescript`, चलाएँ:

```bash
npm install
```

## चलाएँ

```bash
npm start
```

सर्वर मानक इनपुट पर MCP संदेशों की प्रतीक्षा करता है; यह वेब सर्वर नहीं है।
इसे रोकने के लिए Ctrl+C दबाएँ। किसी संगत MCP होस्ट को इसे सबप्रोसेस के रूप में लॉन्च करना होगा।

## बिल्ड करें और जाँचें

लंबे समय तक चलने वाला सर्वर शुरू किए बिना बिल्ड करें:

```bash
npm run build
```

स्थानीय stdio स्मोक टेस्ट चलाएँ, जो नमूने को बिल्ड करता है, कैलकुलेटर के हर टूल की सूची बनाता है और उन्हें कॉल करता है,
और शून्य से भाग देने की जाँच करता है:

```bash
npm test
```

यह टेस्ट खोज, चारों अंकगणितीय संक्रियाओं और शून्य से भाग देने की
त्रुटि की जाँच करता है। अगर निर्भरताएँ मौजूद नहीं हैं, तो इस निर्देशिका में इंस्टॉल चरण चलाएँ;
अगर बिल्ड विफल होता है, तो जाँचें कि Node.js 26.14.0 चुना गया है।

## अपनी समझ जाँचें

क्यों `npm start` वेब पेज नहीं खोलता? यह सर्वर क्लाइंट से stdio के माध्यम से MCP संदेशों
की प्रतीक्षा करता है।

## सारांश

यह वैकल्पिक कैलकुलेटर स्थानीय stdio क्लाइंट को अंकगणितीय टूल उपलब्ध कराता है।

## आगे क्या करें

आगे बढ़ें [आपके पहले क्लाइंट](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->