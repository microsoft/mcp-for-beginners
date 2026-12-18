# JavaScript कैलकुलेटर का नमूना

यह पाठ [MCP विनिर्देश 2026-07-28 के लिए है](https://modelcontextprotocol.io/specification/2026-07-28).

यह कैलकुलेटर मॉड्यूलर SDK 2.4.0 और आधुनिक प्रति-अनुरोध stdio का उपयोग करता है। स्टार्टअप
संदेश stderr पर जाते हैं; stdout MCP JSON-RPC संदेशों के लिए आरक्षित है। उपयोग करें
Node.js 26.14.0 LTS।

यह वैकल्पिक नमूना इसके साथ है [आपका पहला सर्वर](../../01-first-server/README.md).
यह बिना किसी AI सेवा या API कुंजी के स्थानीय MCP क्लाइंट को अंकगणितीय टूल उपलब्ध कराता है।

## आप क्या सीखेंगे

ऐसा स्थानीय कैलकुलेटर चलाएँ और जाँचें, जो stdio के ज़रिए अंकगणितीय टूल उपलब्ध कराता है।

## आवश्यकताएँ

ऊपर दिया गया पहले सर्वर वाला पाठ पढ़ें और Node.js 26.14.0 LTS का उपयोग करें।
Stdio का अर्थ है मानक इनपुट और आउटपुट; सर्वर अनुरोध प्राप्त करता है
इन स्ट्रीम के ज़रिए किसी स्थानीय क्लाइंट से।

यहाँ कैलकुलेटर का कार्यान्वयन है [`index.js`](../../../../../03-GettingStarted/samples/javascript/index.js):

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

## इंस्टॉल करें

से `03-GettingStarted/samples/javascript`, चलाएँ:

```bash
npm install
```

## चलाएँ

```bash
npm start
```

सर्वर मानक इनपुट पर MCP संदेशों की प्रतीक्षा करता है; यह वेब सर्वर नहीं है।
इसे रोकने के लिए Ctrl+C दबाएँ। किसी संगत MCP होस्ट को इसे सबप्रोसेस के रूप में लॉन्च करना होगा।

## परीक्षण करें

स्थानीय stdio स्मोक टेस्ट चलाएँ, जो सर्वर शुरू करता है, कैलकुलेटर के हर टूल को सूचीबद्ध करके कॉल करता है
और शून्य से भाग देने की जाँच करता है:

```bash
npm test
```

यह परीक्षण खोज, चार अंकगणितीय संक्रियाओं और शून्य से भाग देने पर आने वाली
त्रुटि की जाँच करता है। यदि निर्भरताएँ मौजूद नहीं हैं, तो इस डायरेक्टरी में इंस्टॉल वाला चरण चलाएँ;
यदि सर्वर शुरू नहीं होता है, तो जाँचें कि Node.js 26.14.0 चुना गया है।

## अपनी समझ जाँचें

ऐसा क्यों है कि `npm start` एक वेब पेज नहीं खोलता? यह सर्वर क्लाइंट से stdio के ज़रिए MCP संदेशों की प्रतीक्षा करता है।
क्लाइंट से stdio के ज़रिए।

## सारांश

कैलकुलेटर स्थानीय stdio क्लाइंट को अंकगणितीय टूल उपलब्ध कराता है।

## आगे क्या

आगे बढ़ें [अपने पहले क्लाइंट के साथ](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->