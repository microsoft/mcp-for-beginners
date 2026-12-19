# سرور کا جدید استعمال

یہ سبق ہدف بناتا ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**سطح:** اعلیٰ؛ اختیاری۔ **منصوبہ بندی کا تخمینہ:** 60–120 منٹ، اس کے علاوہ
سیٹ اپ۔ **ضروری پیشگی معلومات:** اس میں سرور بنائیں اور اس کی جانچ کریں
[بنیادی تعلیمی راستہ](../README.md#your-learning-path).

**اختیاری راستہ:** سے [تعلیمی راستہ](../README.md#your-learning-path);
پھر اس پر واپس آئیں یا دریافت کریں
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## آپ کیا سیکھیں گے

اعلیٰ سطح کی رجسٹریشن کا موازنہ نچلی سطح کے ہینڈلرز سے کریں اور ٹول کے
آرگومنٹس کی توثیق Pydantic یا Zod کے ذریعے کریں۔

ذیل کے کوڈ کے ٹکڑے نفاذ کے انفرادی حصوں کی وضاحت کرتے ہیں۔
مکمل سیٹ اپ اور قابلِ عمل مثالوں کے لیے منتخب کریں
[Python یا TypeScript گائیڈ](./code/README.md).

MCP SDK میں دو مختلف قسم کے سرور دستیاب ہیں: آپ کا معمول کا سرور اور نچلی سطح کا سرور۔ عام طور پر، آپ خصوصیات شامل کرنے کے لیے باقاعدہ سرور استعمال کریں گے۔ تاہم، بعض صورتوں میں آپ نچلی سطح کے سرور پر انحصار کرنا چاہیں گے، مثلاً:

- بہتر آرکیٹیکچر۔ باقاعدہ سرور اور نچلی سطح کے سرور دونوں کے ساتھ صاف ستھرا آرکیٹیکچر بنانا ممکن ہے، لیکن یہ کہا جا سکتا ہے کہ نچلی سطح کے سرور کے ساتھ یہ قدرے آسان ہے۔
- پروٹوکول پر کنٹرول۔ نچلی سطح کا سرور ٹائپ شدہ درخواست ہینڈلرز کو
  براہِ راست ظاہر کرتا ہے۔ کلائنٹ کی ملکیت والی ماڈل کالز کے لیے استعمال کریں
  [براہِ راست فراہم کنندہ کے LLM کلائنٹس](../03-llm-client/README.md)، فرسودہ شدہ نہیں
  نمونہ سازی۔ غیر حساس صارف ان پٹ کے لیے استعمال کریں
  [MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## باقاعدہ سرور بمقابلہ نچلی سطح کا سرور

یہاں دکھایا گیا ہے کہ باقاعدہ سرور کے ساتھ MCP Server کیسے بنایا جاتا ہے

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

بات یہ ہے کہ آپ سرور میں شامل کرنے کے لیے ہر ٹول، ریسورس یا پرامپٹ کو واضح طور پر شامل کرتے ہیں۔ اس میں کوئی حرج نہیں۔  

### نچلی سطح کے سرور کا طریقہ

نچلی سطح کے طریقے میں، آپ پروٹوکول کے طریقوں کو براہِ راست ہینڈل کرتے ہیں۔ اس مثال کے
ٹولز کے لیے دو ہینڈلرز متعین کریں:

- تمام ٹولز کی فہرست بنانا۔ ایک فنکشن ٹولز کی فہرست بنانے کی تمام درخواستوں کا ذمہ دار ہوگا۔
- تمام ٹولز کی کال ہینڈل کرنا۔ یہاں بھی، ٹول کی کالز کو صرف ایک فنکشن ہینڈل کرتا ہے

یہ ممکنہ طور پر کم کام لگتا ہے، ہے نا؟ یعنی ٹول رجسٹر کرنے کے بجائے مجھے بس یہ یقینی بنانا ہے کہ تمام ٹولز کی فہرست بناتے وقت ٹول اس میں موجود ہو، اور ٹول کو کال کرنے کی آنے والی درخواست پر اسے کال کیا جائے۔ 

آئیے دیکھتے ہیں کہ اب کوڈ کیسا نظر آتا ہے:

**Python:** SDK 2.x میں (`mcp>=2.3.0,<3`)، async ہینڈلرز کو
`Server` کنسٹرکٹر میں دیں۔ ہر ہینڈلر کو درخواست کا سیاق و سباق اور ٹائپ شدہ پیرامیٹرز ملتے ہیں
اور وہ ایک مکمل نتیجے کا آبجیکٹ واپس کرتا ہے۔ مشق میں دکھایا گیا ہے
[فہرست سازی کا ہینڈلر](#-3--handle-tool-listing).

یہ [TypeScript فہرست سازی کا ہینڈلر](#-3--handle-tool-listing) اسی
مشق میں موجود ہے۔

یہ ہینڈلرز ٹول کی تعریفیں واپس کرتے ہیں۔ ہر ٹول کا ایک نام اور ان پٹ
اسکیما ہوتا ہے؛ Python کی مشق میں وضاحت بھی شامل ہے۔ تعریفیں
ایک الگ فولڈر میں رکھی جا سکتی ہیں، مثلاً:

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

بہت خوب، ہمارا آرکیٹیکچر کافی صاف ستھرا بنایا جا سکتا ہے۔

ٹولز کو کال کرنے کے بارے میں کیا خیال ہے؟ کیا اس میں بھی یہی تصور ہے، یعنی ٹول کال کرنے کے لیے ایک ہینڈلر، چاہے کوئی بھی ٹول ہو؟ ہاں، بالکل، اس کا کوڈ یہ ہے:

**Python:** دیکھیں [کال ہینڈلر](#-4--handle-calling-a-tool) مشق میں۔
یہ نامزد ٹول منتخب کرتا ہے، اس کے آرگومنٹس کی توثیق کرتا ہے اور ٹول کا نتیجہ واپس کرتا ہے۔

یہ [TypeScript مثال](#-3--handle-tool-listing) دونوں ہینڈلرز پر مشتمل ہے: یہ
نامزد ٹول تلاش کرتی ہے، آرگومنٹس کی توثیق کرتی ہے اور اس کے کال بیک کو چلاتی ہے۔

## توثیق کے ذریعے طریقۂ کار کو بہتر بنانا

ٹول ہینڈلرز کو موصول ہونے والے آرگومنٹس کی توثیق بھی کرنی چاہیے۔ اس مثال میں Python
Pydantic اور TypeScript، Zod استعمال کرتا ہے۔ اس کا مقصد یہ ہے کہ:

- کسی خصوصیت بنانے کی منطق کو منتقل کریں (ٹول، ریسورس یا پرامپٹ) کے مخصوص فولڈر میں۔
- آنے والی درخواست کی توثیق کا طریقہ شامل کریں، مثلاً ٹول کال کرنے کی درخواست۔

### ایک خصوصیت بنائیں

خصوصیات کے لیے درکار فیلڈز مختلف ہوتے ہیں۔ [ٹول کی مشق](#-2--creating-a-tool)
ایک `add` ٹول اور اس کے ان پٹ اسکیما کی وضاحت کرتی ہے۔ Python ہینڈلر اپنے
آرگومنٹس کی Pydantic کے ذریعے توثیق کرتا ہے؛ توثیق کی خرابی کی اطلاع کلائنٹ کو
کال ہینڈلر دیتا ہے۔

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

یہ [TypeScript کال ہینڈلر](#-3--handle-tool-listing) آنے والے آرگومنٹس کو
اس کے کال بیک کو چلانے سے پہلے ٹول کے Zod اسکیما کے ذریعے پارس کرتا ہے۔ اس طرح
توثیق اور ٹول کی منطق سرور کے درخواست ہینڈلرز سے الگ رہتی ہے۔

## مشق: نچلی سطح کا سرور بنانا

اس مشق میں ہم یہ کریں گے:

1. ایک نچلی سطح کا سرور بنائیں جو ٹولز کی فہرست بنانے اور ٹولز کو کال کرنے کو ہینڈل کرے۔
1. ایسا آرکیٹیکچر نافذ کریں جسے آگے بڑھایا جا سکے۔
1. یہ یقینی بنانے کے لیے توثیق شامل کریں کہ آپ کی ٹول کالز کی درست توثیق ہو۔

### -1- آرکیٹیکچر بنائیں

سب سے پہلے ہمیں ایسا آرکیٹیکچر بنانا ہے جو مزید خصوصیات شامل کرتے ہوئے وسعت اختیار کرنے میں مدد دے۔ یہ کچھ یوں دکھائی دیتا ہے:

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

اب ہم نے ایسا آرکیٹیکچر ترتیب دے دیا ہے جس کے تحت tools فولڈر میں نئے ٹولز آسانی سے شامل کیے جا سکتے ہیں۔ اسی طریقے پر چلتے ہوئے resources اور prompts کے لیے ذیلی ڈائریکٹریز بھی بنائیں۔

### -2- ایک ٹول بنانا

آئیے دیکھتے ہیں کہ ٹول بنانا کیسا ہوتا ہے۔ پہلے اسے اس کی *tool* ذیلی ڈائریکٹری میں یوں بنانا ہوگا:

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

یہ `add` ڈکشنری میں نام، تفصیل، ان پٹ اسکیما اور ہینڈلر شامل ہوتے ہیں۔

ایک اور فائل *schema.py* بھی ہے، جو ہمارے ٹول کے استعمال کردہ ان پٹ اسکیما کی تعریف کے لیے کام آتی ہے:

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

ہمیں *__init__.py* کو بھی پُر کرنا ہوگا تاکہ tools ڈائریکٹری کو ایک ماڈیول سمجھا جائے۔ اس کے علاوہ، ہمیں اس میں موجود ماڈیولز کو یوں ظاہر کرنا ہوگا:

```python
from .add import add

tools = {
  add["name"] : add
}
```

مزید ٹولز شامل کرتے ہوئے ہم اس فائل میں اضافہ کرتے رہ سکتے ہیں۔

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

یہاں ہم خصوصیات پر مشتمل ایک ڈکشنری بناتے ہیں:

- name، یہ ٹول کا نام ہے۔
- rawSchema، یہ Zod اسکیما ہے، جو اس ٹول کو کال کرنے کی آنے والی درخواستوں کی توثیق کے لیے استعمال ہوگا۔
- inputSchema، ٹولز کی فہرست بناتے وقت کلائنٹس کو دیا جانے والا JSON اسکیما۔
- callback، یہ ٹول چلانے کے لیے استعمال ہوتا ہے۔

یہ `schema.ts` فائل ان پٹ اسکیما کی تعریف کرتی ہے:

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

یہ `index.ts` فائل سرور کے لیے ٹولز جمع کرتی ہے:

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

بہت خوب، اب آگے بڑھتے ہیں اور اپنے ٹولز کی فہرست سازی کو ہینڈل کرتے ہیں۔

### -3- ٹولز کی فہرست سازی ہینڈل کریں

اب ٹولز کی فہرست سازی ہینڈل کرنے کے لیے ہمیں ایک درخواست ہینڈلر ترتیب دینا ہوگا۔ سرور کی فائل میں ہمیں یہ شامل کرنا ہے:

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

یہاں ہم فنکشن نافذ کرتے ہیں `handle_list_tools` اور بعد میں اسے سرور کو بطور `on_list_tools=handle_list_tools`دیتے ہیں۔ اس فنکشن میں ہمیں ٹولز کی فہرست بنانی ہوگی۔ نوٹ کریں کہ ہر ٹول کے لیے نام، تفصیل اور ان پٹ اسکیما درکار ہیں (`input_schema` Python میں، `inputSchema` وائر پر). `convert_to_json` Pydantic ماڈل کو JSON اسکیما میں تبدیل کرتا ہے؛ اس کے نفاذ کے لیے دیکھیں [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) .   

**TypeScript**

استعمال کریں `setRequestHandler` میتھڈ اسٹرنگ کے ساتھ `"tools/list"` فہرست سازی کا ہینڈلر نصب کرنے کے لیے:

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

بہت خوب، اب ہم نے ٹولز کی فہرست سازی کا مرحلہ حل کر لیا ہے۔ آئیے دیکھتے ہیں کہ اگلا مرحلہ، یعنی ٹولز کو کال کرنا، کیسے انجام دے سکتے ہیں۔

### -4- ٹول کی کال ہینڈل کریں

ٹول کال کرنے کے لیے ہمیں ایک اور درخواست ہینڈلر ترتیب دینا ہوگا، جو اس درخواست کو سنبھالنے پر مرکوز ہو کہ کون سی خصوصیت کال کرنی ہے اور کن آرگومنٹس کے ساتھ۔

**Python**

آئیے ایسا فنکشن نافذ کریں جیسے `handle_call_tool` اور اسے سرور کو بطور `on_call_tool=handle_call_tool`دیں۔ اس فنکشن میں ہمیں ٹول کا نام اور اس کا آرگومنٹ نکالنا ہے، اور یہ یقینی بنانا ہے کہ متعلقہ ٹول کے لیے آرگومنٹس درست ہیں۔ ہم آرگومنٹس کی توثیق اس فنکشن میں یا اصل ٹول میں آگے کر سکتے ہیں۔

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

یہاں کیا ہوتا ہے:

- ٹول کا نام اور اس کے آرگومنٹس درخواست کے پیرامیٹرز سے آتے ہیں، `params.name` اور `params.arguments`.

- ٹول کو اس کے ذریعے کال کیا جاتا ہے `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`. آرگومنٹس کی توثیق `handler` پراپرٹی میں ہوتی ہے، جو ایک فنکشن کی طرف اشارہ کرتی ہے؛ اگر توثیق ناکام ہو تو استثنا اٹھایا جائے گا۔ 

لیجیے، اب ہمیں نچلی سطح کے سرور کے ذریعے ٹولز کی فہرست سازی اور کال کرنے کی مکمل سمجھ آ گئی ہے۔

دیکھیں [مکمل مثال](./code/README.md) یہاں

## اسائنمنٹ

tools ڈائریکٹری اور اس کے index میں ایک ٹول شامل کریں۔ ریسورسز یا پرامپٹس کے لیے،
متعلقہ ہینڈلرز اور رجسٹریشنز بھی شامل کریں۔

استعمال کریں [مکمل مثالیں](./code/README.md) ابتدائی نقطۂ آغاز کے طور پر۔

## خلاصہ

اس باب میں ہم نے دیکھا کہ نچلی سطح کے سرور کا طریقہ کیسے کام کرتا ہے اور یہ ایسا عمدہ آرکیٹیکچر بنانے میں کس طرح ہماری مدد کر سکتا ہے جسے ہم آگے بڑھاتے رہیں۔ ہم نے توثیق پر بھی بات کی اور آپ کو دکھایا کہ ان پٹ کی توثیق کے لیے اسکیما بنانے کی خاطر توثیقی لائبریریوں کے ساتھ کیسے کام کیا جاتا ہے۔

## اپنی سمجھ جانچیں

نچلی سطح کے ہینڈلر میں آرگومنٹس کی توثیق کیوں کریں؟ کال کرنے والا غلط ان پٹ بھیج سکتا ہے؛
ہینڈلر کو یہ فرض کرنے کے بجائے اسے مسترد کرنا چاہیے کہ ان پٹ مشتہر کردہ اسکیما سے مطابقت رکھتا ہے۔

## اگلا کیا ہے

واپس جائیں [تعلیمی راستے](../README.md#your-learning-path) یا دریافت کریں
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->