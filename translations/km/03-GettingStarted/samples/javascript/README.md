# គំរូម៉ាស៊ីនគិតលេខ JavaScript

មេរៀននេះផ្អែកលើ [លក្ខណៈបច្ចេកទេស MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ម៉ាស៊ីនគិតលេខនេះប្រើ SDK ម៉ូឌុល 2.4.0 និង stdio ទំនើបសម្រាប់សំណើនីមួយៗ។ សារ
ពេលចាប់ផ្ដើមត្រូវបានផ្ញើទៅ stderr; stdout ទុកសម្រាប់សារ MCP JSON-RPC ប៉ុណ្ណោះ។ សូមប្រើ
Node.js 26.14.0 LTS។

គំរូជាជម្រើសនេះភ្ជាប់មកជាមួយ [ម៉ាស៊ីនមេដំបូងរបស់អ្នក](../../01-first-server/README.md).
វាផ្ដល់ឧបករណ៍គណនានព្វន្តដល់ម៉ាស៊ីនភ្ញៀវ MCP ក្នុងតំបន់ ដោយមិនចាំបាច់មានសេវា AI ឬ API key។

## អ្វីដែលអ្នកនឹងរៀន

ដំណើរការ និងសាកល្បងម៉ាស៊ីនគិតលេខក្នុងតំបន់ដែលផ្ដល់ឧបករណ៍គណនានព្វន្តតាម stdio។

## តម្រូវការជាមុន

ពិនិត្យមេរៀនម៉ាស៊ីនមេដំបូងខាងលើ ហើយប្រើ Node.js 26.14.0 LTS។
Stdio មានន័យថា standard input និង output; ម៉ាស៊ីនមេទទួលសំណើពី
ម៉ាស៊ីនភ្ញៀវក្នុងតំបន់តាមរយៈស្ទ្រីមទាំងនេះ។

នេះជាការអនុវត្តម៉ាស៊ីនគិតលេខនៅក្នុង [`index.js`](../../../../../03-GettingStarted/samples/javascript/index.js):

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

## ដំឡើង

ពី `03-GettingStarted/samples/javascript`សូមដំណើរការ៖

```bash
npm install
```

## ដំណើរការ

```bash
npm start
```

ម៉ាស៊ីនមេរង់ចាំសារ MCP តាម standard input; វាមិនមែនជាម៉ាស៊ីនមេគេហទំព័រទេ។
ចុច Ctrl+C ដើម្បីបញ្ឈប់វា។ ម៉ាស៊ីន host MCP ដែលឆបគ្នាត្រូវចាប់ផ្ដើមវាជាដំណើរការរង។

## សាកល្បង

ដំណើរការការសាកល្បង smoke test ក្នុងតំបន់តាម stdio ដែលចាប់ផ្ដើមម៉ាស៊ីនមេ រាយបញ្ជី និងហៅឧបករណ៍
ម៉ាស៊ីនគិតលេខទាំងអស់ ហើយពិនិត្យការចែកនឹងសូន្យ៖

```bash
npm test
```

ការសាកល្បងពិនិត្យការរកឃើញ ឧបករណ៍គណនានព្វន្តទាំងបួន និងកំហុសការចែកនឹងសូន្យ។
ប្រសិនបើបាត់ dependencies សូមដំណើរការជំហានដំឡើងក្នុងថតនេះ;
ប្រសិនបើម៉ាស៊ីនមេមិនចាប់ផ្ដើម សូមពិនិត្យថាបានជ្រើស Node.js 26.14.0។

## ពិនិត្យការយល់ដឹងរបស់អ្នក

ហេតុអ្វីបានជា `npm start` មិនបើកទំព័របណ្ដាញទេ? ម៉ាស៊ីនមេនេះរង់ចាំសារ MCP
តាម stdio ពីម៉ាស៊ីនភ្ញៀវ។

## សេចក្ដីសង្ខេប

ម៉ាស៊ីនគិតលេខផ្ដល់ឧបករណ៍គណនានព្វន្តដល់ម៉ាស៊ីនភ្ញៀវ stdio ក្នុងតំបន់។

## បន្ទាប់

បន្តទៅ [ម៉ាស៊ីនភ្ញៀវដំបូងរបស់អ្នក](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->