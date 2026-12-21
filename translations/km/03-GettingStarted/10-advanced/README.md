# ការប្រើប្រាស់ម៉ាស៊ីនមេកម្រិតខ្ពស់

មេរៀននេះផ្អែកលើ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**កម្រិត:** កម្រិតខ្ពស់; ជាជម្រើស។ **ការប៉ាន់ប្រមាណរយៈពេល:** ៦០–១២០ នាទី ដោយមិនរាប់បញ្ចូល
ការរៀបចំបរិស្ថាន។ **តម្រូវការជាមុន:** បង្កើត និងសាកល្បងម៉ាស៊ីនមេនៅក្នុង
[ផ្លូវសិក្សាស្នូល](../README.md#your-learning-path).

**ផ្លូវជាជម្រើស:** ចាប់ពី [ផ្លូវសិក្សា](../README.md#your-learning-path);
បន្ទាប់មកត្រឡប់មកវិញ ឬស្វែងយល់អំពី
[ការស្នើសុំព័ត៌មានពីអ្នកប្រើ MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## អ្វីដែលអ្នកនឹងរៀន

ប្រៀបធៀបការចុះបញ្ជីកម្រិតខ្ពស់ជាមួយកម្មវិធីដោះស្រាយកម្រិតទាប ហើយធ្វើសុពលកម្មអាគុយម៉ង់របស់ឧបករណ៍
ដោយប្រើ Pydantic ឬ Zod។

ផ្នែកកូដខាងក្រោមបង្ហាញពីផ្នែកនីមួយៗនៃការអនុវត្ត។
សម្រាប់ការរៀបចំពេញលេញ និងឧទាហរណ៍ដែលអាចដំណើរការបាន សូមជ្រើសរើសមគ្គុទ្ទេសក៍
[Python ឬ TypeScript](./code/README.md).

មានម៉ាស៊ីនមេពីរប្រភេទផ្សេងគ្នាដែលបង្ហាញក្នុង MCP SDK គឺម៉ាស៊ីនមេធម្មតា និងម៉ាស៊ីនមេកម្រិតទាប។ ជាទូទៅ អ្នកនឹងប្រើម៉ាស៊ីនមេធម្មតាដើម្បីបន្ថែមមុខងារផ្សេងៗទៅក្នុងវា។ ប៉ុន្តែក្នុងករណីខ្លះ អ្នកចង់ពឹងផ្អែកលើម៉ាស៊ីនមេកម្រិតទាប ដូចជា៖

- ស្ថាបត្យកម្មកាន់តែប្រសើរ។ អាចបង្កើតស្ថាបត្យកម្មស្អាតមួយដោយប្រើទាំងម៉ាស៊ីនមេធម្មតា និងម៉ាស៊ីនមេកម្រិតទាប ប៉ុន្តែអាចនិយាយបានថា ការធ្វើបែបនេះងាយស្រួលជាងបន្តិចជាមួយម៉ាស៊ីនមេកម្រិតទាប។
- ការគ្រប់គ្រងពិធីការ។ ម៉ាស៊ីនមេកម្រិតទាបបង្ហាញកម្មវិធីដោះស្រាយសំណើដែលមានប្រភេទ
  ដោយផ្ទាល់។ សម្រាប់ការហៅម៉ូដែលដែលគ្រប់គ្រងដោយកម្មវិធីអតិថិជន សូមប្រើ
  [កម្មវិធីអតិថិជន LLM របស់អ្នកផ្តល់សេវាផ្ទាល់](../03-llm-client/README.md)មិនមែន
  ការស្នើសុំគំរូ។ សម្រាប់ការបញ្ចូលរបស់អ្នកប្រើដែលមិនមានព័ត៌មានរសើប សូមប្រើ
  [ការស្នើសុំព័ត៌មានពីអ្នកប្រើ MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## ម៉ាស៊ីនមេធម្មតា ប្រៀបធៀបនឹងម៉ាស៊ីនមេកម្រិតទាប

នេះជារូបរាងនៃការបង្កើត MCP Server ដោយប្រើម៉ាស៊ីនមេធម្មតា

**Python**

```python
from mcp.server import MCPServer

mcp = MCPServer("Demo")

# Add an addition tool

@mcp.tool()

def add(a: int, b: int) -> int:

    """Add two numbers"""

    return a + b
```

**TypeScript**

```typescript
import { McpServer } from "@modelcontextprotocol/server";
import { z } from "zod";
const server = new McpServer({ name: "demo-server", version: "1.0.0" });
server.registerTool("add", { inputSchema: z.object({ a: z.number(), b: z.number() }) }, async ({ a, b }) => ({ content: [{ type: "text", text: String(a + b) }] }));
```

ចំណុចសំខាន់គឺ អ្នកបន្ថែមឧបករណ៍ ធនធាន ឬប្រអប់បញ្ចូលនីមួយៗដែលអ្នកចង់ឱ្យម៉ាស៊ីនមេមាន ដោយច្បាស់លាស់។ វាមិនមានអ្វីខុសទេ។  

### វិធីសាស្ត្រម៉ាស៊ីនមេកម្រិតទាប

ជាមួយវិធីសាស្ត្រកម្រិតទាប អ្នកដោះស្រាយវិធីសាស្ត្រពិធីការដោយផ្ទាល់។ សម្រាប់
ឧបករណ៍ក្នុងឧទាហរណ៍នេះ សូមកំណត់កម្មវិធីដោះស្រាយពីរ៖

- រាយបញ្ជីឧបករណ៍ទាំងអស់។ មុខងារមួយនឹងទទួលខុសត្រូវចំពោះសំណើទាំងអស់ដើម្បីរាយបញ្ជីឧបករណ៍។
- ដោះស្រាយការហៅឧបករណ៍ទាំងអស់។ នៅទីនេះផងដែរ មានមុខងារតែមួយប៉ុណ្ណោះដែលដោះស្រាយការហៅឧបករណ៍។

វាហាក់ដូចជាអាចចំណាយការងារតិចជាងមែនទេ? ដូច្នេះ ជំនួសឱ្យការចុះបញ្ជីឧបករណ៍ ខ្ញុំគ្រាន់តែត្រូវប្រាកដថាឧបករណ៍នោះត្រូវបានរាយបញ្ជីពេលខ្ញុំរាយបញ្ជីឧបករណ៍ទាំងអស់ ហើយត្រូវបានហៅនៅពេលមានសំណើចូលដើម្បីហៅឧបករណ៍។ 

តោះមើលថាកូដមានរូបរាងយ៉ាងដូចម្តេច៖

**Python:** នៅក្នុង SDK 2.x (`mcp>=2.3.0,<3`)សូមបញ្ជូនកម្មវិធីដោះស្រាយ async ទៅកាន់
`Server` constructor។ កម្មវិធីនីមួយៗទទួលបានបរិបទសំណើ និងប៉ារ៉ាម៉ែត្រដែលមានប្រភេទច្បាស់លាស់
ហើយត្រឡប់វត្ថុលទ្ធផលពេញលេញមួយ។ លំហាត់នេះបង្ហាញ
[កម្មវិធីដោះស្រាយការរាយបញ្ជី](#-3--handle-tool-listing).

កម្មវិធីដោះស្រាយការរាយបញ្ជី [TypeScript](#-3--handle-tool-listing) បង្ហាញនៅក្នុង
លំហាត់ដូចគ្នា។

កម្មវិធីដោះស្រាយទាំងនេះត្រឡប់និយមន័យឧបករណ៍។ ឧបករណ៍នីមួយៗមានឈ្មោះ និងស្គីម៉ាបញ្ចូល
ហើយលំហាត់ Python ក៏រួមបញ្ចូលការពិពណ៌នាផងដែរ។ និយមន័យអាច
ដាក់នៅក្នុងថតដាច់ដោយឡែក ឧទាហរណ៍៖

```text
app
--| tools
----| add
----| substract
--| resources
----| products
----| schemas
--| prompts
----| product-description
```

ល្អណាស់ យើងអាចរៀបចំស្ថាបត្យកម្មឱ្យមានភាពស្អាតបាន។

ចុះការហៅឧបករណ៍វិញ តើគំនិតដូចគ្នាដែរឬទេ គឺប្រើកម្មវិធីដោះស្រាយតែមួយសម្រាប់ហៅឧបករណ៍ណាមួយ? បាទ/ចាស ត្រឹមត្រូវ នេះជាកូដសម្រាប់ធ្វើដូច្នោះ៖

**Python:** សូមមើល [កម្មវិធីដោះស្រាយការហៅ](#-4--handle-calling-a-tool) នៅក្នុងលំហាត់។
វាជ្រើសរើសឧបករណ៍តាមឈ្មោះ ធ្វើសុពលកម្មអាគុយម៉ង់របស់វា ហើយត្រឡប់លទ្ធផលឧបករណ៍។

ឧទាហរណ៍ [TypeScript](#-3--handle-tool-listing) រួមបញ្ចូលកម្មវិធីដោះស្រាយទាំងពីរ៖ វា
ស្វែងរកឧបករណ៍តាមឈ្មោះ ធ្វើសុពលកម្មអាគុយម៉ង់ ហើយហៅ callback របស់វា។

## កែលម្អវិធីសាស្ត្រដោយប្រើការធ្វើសុពលកម្ម

កម្មវិធីដោះស្រាយឧបករណ៍ក៏ត្រូវធ្វើសុពលកម្មអាគុយម៉ង់ដែលពួកវាទទួលបានផងដែរ។ Python ប្រើ
Pydantic ក្នុងឧទាហរណ៍នេះ ហើយ TypeScript ប្រើ Zod។ គំនិតគឺ៖

- ផ្លាស់ទីតក្កវិជ្ជាសម្រាប់បង្កើតមុខងារ (ឧបករណ៍ ធនធាន ឬប្រអប់បញ្ចូល) ទៅកាន់ថតផ្ទាល់ខ្លួនរបស់វា។
- បន្ថែមវិធីធ្វើសុពលកម្មសំណើចូល ឧទាហរណ៍ សំណើឱ្យហៅឧបករណ៍។

### បង្កើតមុខងារ

មុខងារនីមួយៗមានវាលចាំបាច់ខុសៗគ្នា។ លំហាត់ [ឧបករណ៍](#-2--creating-a-tool)
កំណត់ `add` ឧបករណ៍ និងស្គីម៉ាបញ្ចូលរបស់វា។ កម្មវិធីដោះស្រាយ Python ធ្វើសុពលកម្ម
អាគុយម៉ង់របស់វាដោយប្រើ Pydantic; កំហុសសុពលកម្មត្រូវបានរាយការណ៍ទៅកាន់កម្មវិធីអតិថិជនដោយ
កម្មវិធីដោះស្រាយការហៅ។

**TypeScript**

```typescript
// tools/tool.ts
import { z } from 'zod';
import type { CallToolResult } from "@modelcontextprotocol/server";
import { MathInputSchema } from "./schema.js";

export interface Tool {
    name: string;
    inputSchema: z.core.JSONSchema.JSONSchema;
    rawSchema: typeof MathInputSchema;
    callback: (args: z.infer<typeof MathInputSchema>) => Promise<CallToolResult>;
}
```

កម្មវិធី [ដោះស្រាយការហៅ TypeScript](#-3--handle-tool-listing) ញែកអាគុយម៉ង់ចូល
ដោយប្រើស្គីម៉ា Zod របស់ឧបករណ៍ មុនពេលហៅ callback របស់វា។ វា
ញែកការធ្វើសុពលកម្ម និងតក្កវិជ្ជាឧបករណ៍ចេញពីកម្មវិធីដោះស្រាយសំណើរបស់ម៉ាស៊ីនមេ។

## លំហាត់៖ បង្កើតម៉ាស៊ីនមេកម្រិតទាប

ក្នុងលំហាត់នេះ យើងនឹងធ្វើដូចខាងក្រោម៖

1. បង្កើតម៉ាស៊ីនមេកម្រិតទាបដែលដោះស្រាយការរាយបញ្ជីឧបករណ៍ និងការហៅឧបករណ៍។
1. អនុវត្តស្ថាបត្យកម្មដែលអ្នកអាចបន្តសាងសង់បន្ថែមបាន។
1. បន្ថែមការធ្វើសុពលកម្ម ដើម្បីធានាថាការហៅឧបករណ៍របស់អ្នកត្រូវបានធ្វើសុពលកម្មត្រឹមត្រូវ។

### -១- បង្កើតស្ថាបត្យកម្ម

រឿងដំបូងដែលយើងត្រូវដោះស្រាយគឺស្ថាបត្យកម្មដែលជួយឱ្យយើងពង្រីកបាន នៅពេលបន្ថែមមុខងារបន្ថែម នេះជារូបរាងរបស់វា៖

**Python**

```text
server.py
--| tools
----| __init__.py
----| add.py
----| schema.py
client.py
```

**TypeScript**

```text
server.ts
--| tools
----| add.ts
----| schema.ts
client.ts
```

ឥឡូវនេះ យើងបានរៀបចំស្ថាបត្យកម្មដែលធានាថា យើងអាចបន្ថែមឧបករណ៍ថ្មីៗទៅក្នុងថត tools បានយ៉ាងងាយស្រួល។ អ្នកអាចអនុវត្តតាមនេះ ដើម្បីបន្ថែមថតរងសម្រាប់ធនធាន និងប្រអប់បញ្ចូល។

### -២- បង្កើតឧបករណ៍

បន្ទាប់មក តោះមើលពីរបៀបបង្កើតឧបករណ៍។ ជាដំបូង ត្រូវបង្កើតវានៅក្នុងថតរង *ឧបករណ៍* របស់វា ដូចខាងក្រោម៖

**Python**

```python
from .schema import AddInputModel

async def add_handler(args) -> float:
    """Handler function for the add tool."""
    input_model = AddInputModel.model_validate(args)
    return float(input_model.a) + float(input_model.b)

add = {
    "name": "add",
    "description": "Adds two numbers",
    "input_schema": AddInputModel,
    "handler": add_handler
}
```

វចនានុក្រម `add` មានឈ្មោះ ការពិពណ៌នា ស្គីម៉ាបញ្ចូល និងកម្មវិធីដោះស្រាយ។

ក៏មាន *schema.py* ដែលប្រើសម្រាប់កំណត់ស្គីម៉ាបញ្ចូលដែលឧបករណ៍របស់យើងប្រើផងដែរ៖

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

យើងក៏ត្រូវបំពេញ *__init__.py* ដើម្បីធានាថាថត tools ត្រូវបានចាត់ទុកជាម៉ូឌុល។ លើសពីនេះ យើងត្រូវបង្ហាញម៉ូឌុលនៅក្នុងវា ដូចខាងក្រោម៖

```python
from .add import add

tools = {
  add["name"] : add
}
```

យើងអាចបន្តបន្ថែមទៅក្នុងឯកសារនេះ នៅពេលបន្ថែមឧបករណ៍ថ្មីៗ។

**TypeScript**

```typescript
import { Tool } from "./tool.js";
import { MathInputSchema } from "./schema.js";
import { z } from "zod";

export default {
    name: "add",
    rawSchema: MathInputSchema,
    inputSchema: z.toJSONSchema(MathInputSchema, { target: "draft-7" }),
    callback: async ({ a, b }) => {
        return {
            content: [{ type: "text", text: String(a + b) }]
        };
    }
} as Tool;
```

នៅទីនេះ យើងបង្កើតវចនានុក្រមមួយដែលមានលក្ខណៈសម្បត្តិដូចខាងក្រោម៖

- name គឺជាឈ្មោះរបស់ឧបករណ៍។
- rawSchema គឺជាស្គីម៉ា Zod ដែលនឹងត្រូវប្រើដើម្បីធ្វើសុពលកម្មសំណើចូលសម្រាប់ហៅឧបករណ៍នេះ។
- inputSchema គឺជាស្គីម៉ា JSON ដែលបង្ហាញទៅកាន់កម្មវិធីអតិថិជន នៅពេលពួកគេរាយបញ្ជីឧបករណ៍។
- callback ប្រើសម្រាប់ហៅឧបករណ៍។

ឯកសារ `schema.ts` កំណត់ស្គីម៉ាបញ្ចូល៖

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

ឯកសារ `index.ts` ប្រមូលផ្តុំឧបករណ៍សម្រាប់ម៉ាស៊ីនមេ៖

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

ល្អណាស់ តោះបន្តទៅការដោះស្រាយការរាយបញ្ជីឧបករណ៍របស់យើង។

### -៣- ដោះស្រាយការរាយបញ្ជីឧបករណ៍

បន្ទាប់មក ដើម្បីដោះស្រាយការរាយបញ្ជីឧបករណ៍ យើងត្រូវរៀបចំកម្មវិធីដោះស្រាយសំណើមួយ។ នេះជាអ្វីដែលយើងត្រូវបន្ថែមទៅក្នុងឯកសារម៉ាស៊ីនមេ៖

**Python**

```python
import sys
import mcp.types as types
from mcp.server import ServerRequestContext
from tools import tools

def convert_to_json(model_cls: type) -> dict:
    return model_cls.model_json_schema()

async def handle_list_tools(
    ctx: ServerRequestContext, params: types.PaginatedRequestParams | None
) -> types.ListToolsResult:
    """List available tools."""
    vm_tools = []
    for tool in tools.values():
        # stdio servers must keep stdout for MCP messages, so log to stderr
        print(f"Registered tool: {tool['name']}", file=sys.stderr)
        vm_tools.append(
            types.Tool(
                name=tool["name"],
                description=tool["description"],
                input_schema=convert_to_json(tool["input_schema"]),
            )
        )
    return types.ListToolsResult(tools=vm_tools)
```

នៅទីនេះ យើងអនុវត្តមុខងារ `handle_list_tools` ហើយបន្ទាប់មកបញ្ជូនវាទៅម៉ាស៊ីនមេជា `on_list_tools=handle_list_tools`។ ក្នុងមុខងារនេះ យើងត្រូវបង្កើតបញ្ជីឧបករណ៍។ សូមកត់សម្គាល់ថា ឧបករណ៍នីមួយៗត្រូវមានឈ្មោះ ការពិពណ៌នា និងស្គីម៉ាបញ្ចូល (`input_schema` នៅក្នុង Python, `inputSchema` នៅលើខ្សែបញ្ជូន). `convert_to_json` បម្លែងម៉ូដែល Pydantic ទៅជាស្គីម៉ា JSON សូមមើល [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) សម្រាប់ការអនុវត្តរបស់វា។   

**TypeScript**

ប្រើ `setRequestHandler` ជាមួយខ្សែអក្សរវិធីសាស្ត្រ `"tools/list"` ដើម្បីដំឡើងកម្មវិធីដោះស្រាយការរាយបញ្ជី៖

```typescript
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { tools } from "./tools/index.js";
import { z } from "zod";

function createServer(): McpServer {
  const server = new McpServer({ name: "Demo", version: "1.0.0" }, { capabilities: { tools: {} } });
  server.server.setRequestHandler("tools/list", async () => ({
    tools: tools.map(tool => ({
      name: tool.name, inputSchema: {
        ...tool.inputSchema,
        type: "object" as const,
        properties: z.record(z.string(), z.json()).parse(tool.inputSchema.properties),
      },
    })),
  }));
  server.server.setRequestHandler("tools/call", async request => {
    const tool = tools.find(tool => tool.name === request.params.name);
    if (!tool) {
      return { isError: true, content: [{ type: "text", text: `Tool ${request.params.name} not found.` }] };
    }
    const parsed = tool.rawSchema.safeParse(request.params.arguments);
    if (!parsed.success) {
      return { isError: true, content: [{ type: "text", text: `Invalid arguments: ${parsed.error.message}` }] };
    }
    const input = parsed.data;
    const result = await tool.callback(input);
      return {
        content: [{
          type: "text",
          text: `Tool ${tool.name} called with arguments: ${JSON.stringify(input)}, result: ${JSON.stringify(result)}`,
        }],
      };
  });
  return server;
}

export async function start(): Promise<void> {
  serveStdio(createServer, { legacy: "reject", onerror: console.error });
  console.error("Starting modern MCP server...");
}
```

ល្អណាស់ ឥឡូវនេះយើងបានបញ្ចប់ផ្នែករាយបញ្ជីឧបករណ៍ហើយ តោះមើលពីរបៀបហៅឧបករណ៍បន្ទាប់។

### -៤- ដោះស្រាយការហៅឧបករណ៍

ដើម្បីហៅឧបករណ៍ យើងត្រូវរៀបចំកម្មវិធីដោះស្រាយសំណើមួយទៀត ដែលលើកនេះផ្តោតលើការដោះស្រាយសំណើដែលបញ្ជាក់ថាត្រូវហៅមុខងារណាមួយ និងដោយប្រើអាគុយម៉ង់អ្វីខ្លះ។

**Python**

តោះអនុវត្តមុខងារមួយដូចជា `handle_call_tool` ហើយបញ្ជូនវាទៅម៉ាស៊ីនមេជា `on_call_tool=handle_call_tool`។ នៅក្នុងមុខងារនោះ យើងត្រូវញែកឈ្មោះឧបករណ៍ និងអាគុយម៉ង់របស់វា ហើយធានាថាអាគុយម៉ង់ត្រឹមត្រូវសម្រាប់ឧបករណ៍នោះ។ យើងអាចធ្វើសុពលកម្មអាគុយម៉ង់នៅក្នុងមុខងារនេះ ឬនៅផ្នែកបន្ទាប់ក្នុងឧបករណ៍ផ្ទាល់។

```python
async def handle_call_tool(
    ctx: ServerRequestContext, params: types.CallToolRequestParams
) -> types.CallToolResult:
    name = params.name
    arguments = params.arguments or {}

    # tools is a dictionary with tool names as keys
    if name not in tools:
        return types.CallToolResult(
            content=[types.TextContent(type="text", text=f"Unknown tool: {name}")],
            is_error=True,
        )

    tool = tools[name]

    try:
        result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)
    except ValueError as e:
        # Report tool failures as a result with is_error set, so the client
        # (and the LLM behind it) sees the message instead of a protocol error
        return types.CallToolResult(
            content=[types.TextContent(type="text", text=f"Error calling tool {name}: {e}")],
            is_error=True,
        )

    return types.CallToolResult(
        content=[types.TextContent(type="text", text=str(result))]
    )

server = Server("example-server", on_list_tools=handle_list_tools, on_call_tool=handle_call_tool)
```

នេះជាអ្វីដែលកើតឡើង៖

- ឈ្មោះឧបករណ៍ និងអាគុយម៉ង់របស់វាមកពីប៉ារ៉ាម៉ែត្រសំណើ `params.name` ហើយ `params.arguments`.

- ឧបករណ៍ត្រូវបានហៅដោយប្រើ `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`។ ការធ្វើសុពលកម្មអាគុយម៉ង់កើតឡើងនៅក្នុងលក្ខណៈសម្បត្តិ `handler` ដែលចង្អុលទៅមុខងារមួយ; ប្រសិនបើវាបរាជ័យ វានឹងបង្កើតករណីលើកលែង។ 

ឥឡូវនេះ យើងបានយល់ច្បាស់អំពីការរាយបញ្ជី និងការហៅឧបករណ៍ដោយប្រើម៉ាស៊ីនមេកម្រិតទាបហើយ។

សូមមើល [ឧទាហរណ៍ពេញលេញ](./code/README.md) នៅទីនេះ

## កិច្ចការ

បន្ថែមឧបករណ៍មួយទៅក្នុងថត tools និងលិបិក្រមរបស់វា។ សម្រាប់ធនធាន ឬប្រអប់បញ្ចូល
សូមបន្ថែមកម្មវិធីដោះស្រាយ និងការចុះបញ្ជីដែលត្រូវគ្នាផងដែរ។

ប្រើ [ឧទាហរណ៍ពេញលេញ](./code/README.md) ជាចំណុចចាប់ផ្តើម។

## សេចក្តីសង្ខេប

ក្នុងជំពូកនេះ យើងបានឃើញពីរបៀបដំណើរការរបស់វិធីសាស្ត្រម៉ាស៊ីនមេកម្រិតទាប និងរបៀបដែលវាអាចជួយយើងបង្កើតស្ថាបត្យកម្មដ៏ល្អមួយ ដែលយើងអាចបន្តសាងសង់បន្ថែមបាន។ យើងក៏បានពិភាក្សាអំពីការធ្វើសុពលកម្ម ហើយអ្នកបានរៀនពីរបៀបប្រើបណ្ណាល័យធ្វើសុពលកម្ម ដើម្បីបង្កើតស្គីម៉ាសម្រាប់ធ្វើសុពលកម្មការបញ្ចូល។

## ពិនិត្យការយល់ដឹងរបស់អ្នក

ហេតុអ្វីត្រូវធ្វើសុពលកម្មអាគុយម៉ង់នៅក្នុងកម្មវិធីដោះស្រាយកម្រិតទាប? អ្នកហៅអាចផ្ញើការបញ្ចូលមិនត្រឹមត្រូវ;
កម្មវិធីដោះស្រាយត្រូវបដិសេធវា ជាជាងសន្មតថាវាត្រូវនឹងស្គីម៉ាដែលបានបង្ហាញ។

## បន្ទាប់គឺ

ត្រឡប់ទៅ [ផ្លូវសិក្សា](../README.md#your-learning-path) ឬស្វែងយល់អំពី
[ការស្នើសុំព័ត៌មានពីអ្នកប្រើ MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->