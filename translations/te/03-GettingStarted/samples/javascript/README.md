# JavaScript కాలిక్యులేటర్ నమూనా

ఈ పాఠం లక్ష్యంగా చేసుకునే ప్రమాణం [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ఈ కాలిక్యులేటర్ మాడ్యులర్ SDK 2.4.0 మరియు ఆధునిక ప్రతి-అభ్యర్థన stdioను ఉపయోగిస్తుంది. ప్రారంభ
సందేశాలు stderrకు వెళ్తాయి; stdout MCP JSON-RPC సందేశాల కోసం కేటాయించబడింది. ఉపయోగించండి
Node.js 26.14.0 LTSని.

ఈ ఐచ్ఛిక నమూనా దీనితో పాటు అందించబడింది [మీ మొదటి సర్వర్](../../01-first-server/README.md).
ఇది AI సేవ లేదా API కీ అవసరం లేకుండా స్థానిక MCP క్లయింట్‌కు అంకగణిత సాధనాలను అందిస్తుంది.

## మీరు నేర్చుకునేవి

stdio ద్వారా అంకగణిత సాధనాలను అందించే స్థానిక కాలిక్యులేటర్‌ను అమలు చేసి పరీక్షించండి.

## అవసరాలు

పైన ఉన్న మొదటి-సర్వర్ పాఠాన్ని సమీక్షించి, Node.js 26.14.0 LTSని ఉపయోగించండి.
Stdio అంటే ప్రామాణిక ఇన్‌పుట్ మరియు అవుట్‌పుట్; సర్వర్ అభ్యర్థనలను ఒక
స్థానిక క్లయింట్ నుంచి ఈ స్ట్రీమ్‌ల ద్వారా స్వీకరిస్తుంది.

ఇదిగో, కాలిక్యులేటర్ అమలు [`index.js`](../../../../../03-GettingStarted/samples/javascript/index.js):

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

## ఇన్‌స్టాల్ చేయండి

ఈ డైరెక్టరీలో `03-GettingStarted/samples/javascript`, అమలు చేయండి:

```bash
npm install
```

## అమలు చేయండి

```bash
npm start
```

సర్వర్ ప్రామాణిక ఇన్‌పుట్‌లో MCP సందేశాల కోసం వేచి ఉంటుంది; ఇది వెబ్ సర్వర్ కాదు.
దాన్ని ఆపడానికి Ctrl+C నొక్కండి. అనుకూలమైన MCP హోస్ట్ దాన్ని ఉపప్రక్రియగా ప్రారంభించాలి.

## పరీక్షించండి

స్థానిక stdio స్మోక్ టెస్ట్‌ను అమలు చేయండి. ఇది సర్వర్‌ను ప్రారంభించి, ప్రతి
కాలిక్యులేటర్ సాధనాన్ని జాబితా చేసి పిలుస్తుంది, అలాగే సున్నాతో భాగించడాన్ని తనిఖీ చేస్తుంది:

```bash
npm test
```

ఈ పరీక్ష సాధనాల గుర్తింపు, నాలుగు అంకగణిత కార్యకలాపాలు, అలాగే సున్నాతో భాగించినప్పుడు వచ్చే
లోపాన్ని తనిఖీ చేస్తుంది. డిపెండెన్సీలు లేకపోతే, ఈ డైరెక్టరీలో ఇన్‌స్టాలేషన్ దశను అమలు చేయండి;
సర్వర్ ప్రారంభం కాకపోతే, Node.js 26.14.0 ఎంపికై ఉందో లేదో తనిఖీ చేయండి.

## మీ అవగాహనను పరీక్షించుకోండి

ఎందుకు `npm start` వెబ్ పేజీని తెరవదు? ఈ సర్వర్ క్లయింట్ నుంచి stdio ద్వారా వచ్చే MCP సందేశాల
కోసం వేచి ఉంటుంది.

## సారాంశం

కాలిక్యులేటర్ స్థానిక stdio క్లయింట్‌కు అంకగణిత సాధనాలను అందిస్తుంది.

## తర్వాత ఏమి చేయాలి

దీనితో కొనసాగించండి [మీ మొదటి క్లయింట్](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->