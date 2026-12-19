# TypeScript क्याल्कुलेटरको नमुना

यो पाठले लक्ष्य राख्छ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## तपाईंले के सिक्नुहुनेछ

stdio मार्फत अंकगणितीय उपकरणहरू उपलब्ध गराउने स्थानीय क्याल्कुलेटर चलाउनुहोस् र परीक्षण गर्नुहोस्।

## पूर्वापेक्षाहरू

यो क्याल्कुलेटरले modular SDK 2.4.0 र प्रत्येक अनुरोधका लागि आधुनिक stdio प्रयोग गर्छ। सुरुवातका
सन्देशहरू stderr मा जान्छन्; stdout MCP JSON-RPC सन्देशहरूका लागि छुट्याइएको छ। प्रयोग गर्नुहोस्
Node.js 26.14.0 LTS।

यो वैकल्पिक नमुना यससँगै आउँछ [तपाईंको पहिलो सर्भर](../../01-first-server/README.md).
यसले AI सेवा वा API key बिना स्थानीय MCP क्लाइन्टका लागि अंकगणितीय उपकरणहरू उपलब्ध गराउँछ।
Stdio भनेको standard input र output हो; सर्भरले अनुरोधहरू
ती stream मार्फत स्थानीय क्लाइन्टबाट प्राप्त गर्छ।

यहाँ क्याल्कुलेटरको कार्यान्वयन यो फाइलमा छ: [`src/index.ts`](../../../../../03-GettingStarted/samples/typescript/src/index.ts):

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

## स्थापना गर्नुहोस्

यहाँबाट `03-GettingStarted/samples/typescript`चलाउनुहोस्:

```bash
npm install
```

## चलाउनुहोस्

```bash
npm start
```

सर्भरले standard input मा MCP सन्देशहरूको प्रतीक्षा गर्छ; यो वेब सर्भर होइन।
रोक्न Ctrl+C थिच्नुहोस्। उपयुक्त MCP होस्टले यसलाई subprocess का रूपमा सुरु गर्नुपर्छ।

## बिल्ड र परीक्षण

लामो समय चल्ने सर्भर सुरु नगरी बिल्ड गर्नुहोस्:

```bash
npm run build
```

स्थानीय stdio smoke test चलाउनुहोस्, जसले नमुना बिल्ड गर्छ, क्याल्कुलेटरका सबै उपकरणहरू सूचीबद्ध गरी आह्वान गर्छ, र शून्यले भाग गर्दा हुने अवस्थाको जाँच गर्छ:
स्थानीय stdio smoke test चलाउनुहोस्, जसले नमुना बिल्ड गर्छ, क्याल्कुलेटरका सबै उपकरणहरू सूचीबद्ध गरी आह्वान गर्छ, र शून्यले भाग गर्दा हुने अवस्थाको जाँच गर्छ:

```bash
npm test
```

परीक्षणले उपकरणहरू पत्ता लगाउने काम, चारवटा अंकगणितीय क्रिया र शून्यले भाग गर्दा आउने
त्रुटि जाँच्छ। निर्भरताहरू हराइरहेका छन् भने, यो डाइरेक्टरीमा स्थापना चरण चलाउनुहोस्;
बिल्ड असफल भए Node.js 26.14.0 चयन गरिएको छ कि छैन जाँच्नुहोस्।

## आफ्नो बुझाइ जाँच्नुहोस्

किन `npm start` ले वेब पृष्ठ खोल्दैन? यो सर्भर MCP सन्देशहरूको प्रतीक्षा गर्छ
क्लाइन्टबाट stdio मार्फत।

## सारांश

यो वैकल्पिक क्याल्कुलेटरले स्थानीय stdio क्लाइन्टका लागि अंकगणितीय उपकरणहरू उपलब्ध गराउँछ।

## अब के गर्ने

अगाडि बढ्नुहोस् [तपाईंको पहिलो क्लाइन्ट](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->