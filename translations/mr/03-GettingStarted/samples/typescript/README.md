# TypeScript कॅल्क्युलेटरचा नमुना

हा धडा लक्ष्यित करतो [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## तुम्ही काय शिकाल

stdio वर अंकगणिताची साधने उपलब्ध करून देणारा स्थानिक कॅल्क्युलेटर चालवा आणि त्याची चाचणी करा.

## पूर्वतयारी

हा कॅल्क्युलेटर modular SDK 2.4.0 आणि आधुनिक प्रति-विनंती stdio वापरतो. सुरुवातीचे
संदेश stderr कडे जातात; stdout MCP JSON-RPC संदेशांसाठी राखीव असतो. वापरा
Node.js 26.14.0 LTS.

हा ऐच्छिक नमुना सोबत दिला आहे [तुमच्या पहिल्या सर्व्हरसह](../../01-first-server/README.md).
तो AI सेवा किंवा API key शिवाय स्थानिक MCP क्लायंटसाठी अंकगणिताची साधने उपलब्ध करून देतो.
Stdio म्हणजे standard input आणि output; सर्व्हरला विनंत्या स्थानिक क्लायंटकडून या
प्रवाहांद्वारे मिळतात.

येथे कॅल्क्युलेटरची अंमलबजावणी दिली आहे [`src/index.ts`](../../../../../03-GettingStarted/samples/typescript/src/index.ts):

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

## स्थापना करा

येथून `03-GettingStarted/samples/typescript`, चालवा:

```bash
npm install
```

## चालवा

```bash
npm start
```

सर्व्हर standard input वर MCP संदेशांची वाट पाहतो; तो वेब सर्व्हर नाही.
तो थांबवण्यासाठी Ctrl+C दाबा. सुसंगत MCP होस्टने तो सबप्रोसेस म्हणून सुरू करणे आवश्यक आहे.

## बिल्ड करा आणि चाचणी घ्या

दीर्घकाळ चालणारा सर्व्हर सुरू न करता बिल्ड करा:

```bash
npm run build
```

स्थानिक stdio smoke test चालवा. तो नमुना बिल्ड करतो, कॅल्क्युलेटरची प्रत्येक
साधने सूचीबद्ध करतो आणि वापरतो, तसेच शून्याने भागाकार तपासतो:

```bash
npm test
```

ही चाचणी शोधक्षमता, चार अंकगणितीय क्रिया आणि शून्याने भागाकार केल्यावर येणारी
त्रुटी तपासते. अवलंबने नसल्यास, या निर्देशिकेत स्थापना करण्याची पायरी चालवा;
बिल्ड अयशस्वी झाल्यास, Node.js 26.14.0 निवडले आहे का ते तपासा.

## तुमची समज तपासा

का `npm start` वेब पृष्ठ उघडत नाही? हा सर्व्हर क्लायंटकडून stdio द्वारे येणाऱ्या
MCP संदेशांची वाट पाहतो.

## सारांश

हा ऐच्छिक कॅल्क्युलेटर स्थानिक stdio क्लायंटसाठी अंकगणिताची साधने उपलब्ध करून देतो.

## पुढे काय

पुढे सुरू ठेवा [तुमच्या पहिल्या क्लायंटसह](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->