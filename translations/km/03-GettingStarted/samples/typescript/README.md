# ឧទាហរណ៍ម៉ាស៊ីនគិតលេខ TypeScript

មេរៀននេះផ្តោតលើ [លក្ខណៈបច្ចេកទេស MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## អ្វីដែលអ្នកនឹងរៀន

ដំណើរការ និងសាកល្បងម៉ាស៊ីនគិតលេខក្នុងតំបន់ដែលផ្តល់ឧបករណ៍គណនានព្វន្តតាមរយៈ stdio។

## តម្រូវការជាមុន

ម៉ាស៊ីនគិតលេខនេះប្រើ SDK ម៉ូឌុល 2.4.0 និង stdio ទំនើបសម្រាប់សំណើនីមួយៗ។ សារ
ចាប់ផ្តើមត្រូវបានផ្ញើទៅ stderr; stdout ទុកសម្រាប់សារផ្ញើតាម MCP JSON-RPC ប៉ុណ្ណោះ។ សូមប្រើ
Node.js 26.14.0 LTS។

ឧទាហរណ៍ជាជម្រើសនេះភ្ជាប់មកជាមួយ [ម៉ាស៊ីនមេដំបូងរបស់អ្នក](../../01-first-server/README.md).
វាផ្តល់ឧបករណ៍គណនានព្វន្តដល់កម្មវិធីអតិថិជន MCP ក្នុងតំបន់ ដោយមិនចាំបាច់មានសេវា AI ឬសោ API ទេ។
Stdio មានន័យថា ការបញ្ចូល និងលទ្ធផលស្តង់ដារ; ម៉ាស៊ីនមេទទួលសំណើពីកម្មវិធីអតិថិជនក្នុងតំបន់
តាមរយៈស្ទ្រីមទាំងនោះ។

នេះជាការអនុវត្តម៉ាស៊ីនគិតលេខនៅក្នុង [`src/index.ts`](../../../../../03-GettingStarted/samples/typescript/src/index.ts):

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

## ដំឡើង

ពី `03-GettingStarted/samples/typescript`សូមដំណើរការ៖

```bash
npm install
```

## ដំណើរការ

```bash
npm start
```

ម៉ាស៊ីនមេរង់ចាំសាររបស់ MCP នៅលើការបញ្ចូលស្តង់ដារ; វាមិនមែនជាម៉ាស៊ីនមេបណ្ដាញទេ។
ចុច Ctrl+C ដើម្បីបញ្ឈប់វា។ ម៉ាស៊ីនរៀបចំ MCP ដែលត្រូវគ្នាត្រូវបើកដំណើរការវាជាដំណើរការរង។

## បង្កើត និងសាកល្បង

បង្កើតដោយមិនចាប់ផ្តើមម៉ាស៊ីនមេដែលដំណើរការរយៈពេលយូរ៖

```bash
npm run build
```

ដំណើរការការសាកល្បង stdio ក្នុងតំបន់ ដែលបង្កើតឧទាហរណ៍ រាយបញ្ជី និងហៅឧបករណ៍ម៉ាស៊ីនគិតលេខទាំងអស់
ហើយពិនិត្យមើលការចែកនឹងសូន្យ៖

```bash
npm test
```

ការសាកល្បងពិនិត្យមើលការស្វែងរកឧបករណ៍ ប្រតិបត្តិការនព្វន្តទាំងបួន និងកំហុសចែកនឹងសូន្យ។
ប្រសិនបើបាត់ភាពអាស្រ័យ សូមដំណើរការជំហានដំឡើងនៅក្នុងថតនេះ;
ប្រសិនបើការបង្កើតបរាជ័យ សូមពិនិត្យថាបានជ្រើសរើស Node.js 26.14.0។

## ពិនិត្យការយល់ដឹងរបស់អ្នក

ហេតុអ្វីបានជា `npm start` មិនបើកទំព័របណ្ដាញ? ម៉ាស៊ីនមេនេះរង់ចាំសាររបស់ MCP
តាម stdio ពីកម្មវិធីអតិថិជន។

## សេចក្តីសង្ខេប

ម៉ាស៊ីនគិតលេខជាជម្រើសនេះផ្តល់ឧបករណ៍គណនានព្វន្តដល់កម្មវិធីអតិថិជន stdio ក្នុងតំបន់។

## ជំហានបន្ទាប់

បន្តជាមួយ [កម្មវិធីអតិថិជនដំបូងរបស់អ្នក](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->