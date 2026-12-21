# JavaScript कॅल्क्युलेटरचे उदाहरण

हा धडा यासाठी आहे [MCP तपशील 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

या कॅल्क्युलेटरमध्ये मॉड्युलर SDK 2.4.0 आणि प्रत्येक विनंतीसाठी आधुनिक stdio वापरले आहे. स्टार्टअप
संदेश stderr कडे जातात; stdout हे MCP JSON-RPC संदेशांसाठी राखीव आहे. वापरा
Node.js 26.14.0 LTS.

हे ऐच्छिक उदाहरण यासोबत दिले आहे [तुमचा पहिला सर्व्हर](../../01-first-server/README.md).
हे AI सेवा किंवा API की न वापरता स्थानिक MCP क्लायंटला अंकगणिताची साधने उपलब्ध करून देते.

## तुम्ही काय शिकाल

stdio द्वारे अंकगणिताची साधने उपलब्ध करून देणाऱ्या स्थानिक कॅल्क्युलेटरला चालवा आणि त्याची चाचणी घ्या.

## पूर्वतयारी

वरील पहिल्या-सर्व्हरचा धडा पाहा आणि Node.js 26.14.0 LTS वापरा.
Stdio म्हणजे मानक इनपुट आणि आउटपुट; सर्व्हरला विनंत्या
या प्रवाहांद्वारे स्थानिक क्लायंटकडून मिळतात.

येथे कॅल्क्युलेटरची अंमलबजावणी आहे [`index.js`](../../../../../03-GettingStarted/samples/javascript/index.js):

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

## स्थापित करा

येथून `03-GettingStarted/samples/javascript`चालवा:

```bash
npm install
```

## चालवा

```bash
npm start
```

सर्व्हर मानक इनपुटवर MCP संदेशांची वाट पाहतो; तो वेब सर्व्हर नाही.
तो थांबवण्यासाठी Ctrl+C दाबा. सुसंगत MCP होस्टने तो उपप्रक्रिया म्हणून सुरू करणे आवश्यक आहे.

## चाचणी करा

स्थानिक stdio स्मोक टेस्ट चालवा. ती सर्व्हर सुरू करते, प्रत्येक कॅल्क्युलेटर साधनाची यादी आणि त्यांना कॉल करते,
आणि शून्याने भागाकाराची चाचणी करते:

```bash
npm test
```

ही चाचणी शोध, चार अंकगणितीय क्रिया आणि शून्याने भागाकार केल्यावर येणारी
त्रुटी तपासते. अवलंबित्वे नसल्यास, या निर्देशिकेत स्थापना करण्याची पायरी चालवा;
सर्व्हर सुरू होत नसल्यास, Node.js 26.14.0 निवडले आहे याची खात्री करा.

## तुमचे आकलन तपासा

असे का की `npm start` वेबपृष्ठ उघडत नाही? हा सर्व्हर क्लायंटकडून stdio द्वारे येणाऱ्या MCP संदेशांची
वाट पाहतो.

## सारांश

कॅल्क्युलेटर स्थानिक stdio क्लायंटला अंकगणिताची साधने उपलब्ध करून देतो.

## पुढे काय

पुढे सुरू ठेवा [तुमच्या पहिल्या क्लायंटसह](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->