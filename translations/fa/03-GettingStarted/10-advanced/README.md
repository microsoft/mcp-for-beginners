# استفادهٔ پیشرفته از سرور

این درس با هدف [مشخصات MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**سطح:** پیشرفته؛ اختیاری. **برآورد زمان:** ۶۰ تا ۱۲۰ دقیقه، بدون احتساب
راه‌اندازی. **پیش‌نیاز:** ساخت و آزمایش یک سرور در
[مسیر یادگیری اصلی](../README.md#your-learning-path).

**مسیر اختیاری:** از [مسیر یادگیری](../README.md#your-learning-path);
سپس به آن برگردید یا
[دریافت اطلاعات از کاربر در MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## آنچه خواهید آموخت

ثبت سطح‌بالا را با مدیریت‌کننده‌های سطح‌پایین مقایسه کنید و آرگومان‌های ابزار را با استفاده از Pydantic یا Zod
اعتبارسنجی کنید.

قطعه‌کدهای زیر بخش‌های جداگانه‌ای از پیاده‌سازی را نشان می‌دهند.
برای راه‌اندازی کامل و نمونه‌های قابل اجرا، راهنمای
[پایتون یا TypeScript](./code/README.md).

در SDK مربوط به MCP، دو نوع سرور ارائه می‌شود: سرور معمولی و سرور سطح‌پایین. معمولاً برای افزودن قابلیت‌ها از سرور معمولی استفاده می‌کنید. بااین‌حال، در بعضی موارد می‌خواهید از سرور سطح‌پایین استفاده کنید، مثلاً در این شرایط:

- معماری بهتر. می‌توان با سرور معمولی و سرور سطح‌پایین معماری تمیزی ایجاد کرد، اما می‌توان گفت انجام این کار با سرور سطح‌پایین کمی آسان‌تر است.
- کنترل پروتکل. سرور سطح‌پایین، مدیریت‌کننده‌های درخواستِ نوع‌دار را
  مستقیماً در اختیار می‌گذارد. برای فراخوانی مدل به‌دستِ کلاینت، از
  [کلاینت‌های LLM مستقیمِ ارائه‌دهنده](../03-llm-client/README.md)استفاده کنید، نه از گزینه‌های منسوخ‌شدهٔ
  نمونه‌برداری. برای ورودی غیرحساس کاربر، از
  [دریافت اطلاعات از کاربر در MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## سرور معمولی در برابر سرور سطح‌پایین

در ادامه می‌بینید که ایجاد یک سرور MCP با سرور معمولی چگونه است

**پایتون**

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

نکته این است که هر ابزار، منبع یا فرمانی را که می‌خواهید سرور داشته باشد، صریحاً اضافه می‌کنید. این روش هیچ ایرادی ندارد.  

### رویکرد سرور سطح‌پایین

در رویکرد سطح‌پایین، روش‌های پروتکل را مستقیماً مدیریت می‌کنید. برای
ابزارهای این مثال، دو مدیریت‌کننده تعریف کنید:

- فهرست‌کردن همهٔ ابزارها. یک تابع مسئول همهٔ درخواست‌های فهرست‌کردن ابزارها خواهد بود.
- مدیریت فراخوانی همهٔ ابزارها. در اینجا نیز فقط یک تابع فراخوانی ابزارها را مدیریت می‌کند

به نظر می‌رسد این کار بالقوه زحمت کمتری دارد، درست است؟ پس به‌جای ثبت یک ابزار، کافی است مطمئن شوم هنگام فهرست‌کردن همهٔ ابزارها، آن ابزار هم فهرست می‌شود و وقتی درخواستی برای فراخوانی آن می‌رسد، فراخوانی می‌شود. 

بیایید ببینیم کد حالا چه شکلی است:

**پایتون:** در SDK 2.x (`mcp>=2.3.0,<3`)مدیریت‌کننده‌های ناهمگام را به
`Server` سازنده بدهید. هرکدام یک زمینهٔ درخواست و پارامترهای نوع‌دار دریافت می‌کنند
و یک شیء نتیجهٔ کامل برمی‌گردانند. این تمرین،
[مدیریت‌کنندهٔ فهرست‌کردن](#-3--handle-tool-listing).

را نشان می‌دهد. [مدیریت‌کنندهٔ فهرست‌کردن در TypeScript](#-3--handle-tool-listing) نیز در همان
تمرین آمده است.

این مدیریت‌کننده‌ها تعریف‌های ابزار را برمی‌گردانند. هر ابزار نام و شِمای ورودی دارد؛
تمرین پایتون همچنین توضیحی هم دارد. تعریف‌ها می‌توانند
در پوشه‌ای جداگانه قرار بگیرند، برای مثال:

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

عالی است؛ معماری ما می‌تواند بسیار تمیز باشد.

فراخوانی ابزارها چطور؟ آیا ایده همان است و یک مدیریت‌کننده هر ابزاری را فراخوانی می‌کند؟ بله، دقیقاً؛ کدش این است:

**پایتون:** ببینید [مدیریت‌کنندهٔ فراخوانی](#-4--handle-calling-a-tool) در تمرین.
این مدیریت‌کننده ابزارِ نام‌برده‌شده را انتخاب می‌کند، آرگومان‌های آن را اعتبارسنجی می‌کند و نتیجهٔ ابزار را برمی‌گرداند.

نمونهٔ [TypeScript](#-3--handle-tool-listing) هر دو مدیریت‌کننده را در بر می‌گیرد: این نمونه
ابزارِ نام‌برده‌شده را پیدا می‌کند، آرگومان‌ها را اعتبارسنجی می‌کند و تابع بازگشتی آن را فراخوانی می‌کند.

## بهبود رویکرد با اعتبارسنجی

مدیریت‌کننده‌های ابزار باید آرگومان‌هایی را هم که دریافت می‌کنند اعتبارسنجی کنند. در این مثال، پایتون از
Pydantic و TypeScript از Zod استفاده می‌کند. ایده این است که:

- منطق ایجاد یک قابلیت را (ابزار، منبع یا فرمان) به پوشهٔ اختصاصی خودش منتقل کنید.
- روشی برای اعتبارسنجی درخواست ورودی اضافه کنید؛ مثلاً درخواستی برای فراخوانی یک ابزار.

### ایجاد یک قابلیت

قابلیت‌ها فیلدهای الزامی متفاوتی دارند. تمرین [ابزار](#-2--creating-a-tool)
یک `add` ابزار و شِمای ورودی آن را تعریف می‌کند. مدیریت‌کنندهٔ پایتون
آرگومان‌های آن را با Pydantic اعتبارسنجی می‌کند؛ خطای اعتبارسنجی از طریق
مدیریت‌کنندهٔ فراخوانی به کلاینت گزارش می‌شود.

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

مدیریت‌کنندهٔ فراخوانی [در TypeScript](#-3--handle-tool-listing) آرگومان‌های ورودی را با شِمای Zod ابزار
پیش از فراخوانی تابع بازگشتی آن تجزیه می‌کند. این کار
اعتبارسنجی و منطق ابزار را از مدیریت‌کننده‌های درخواست سرور جدا می‌کند.

## تمرین: ایجاد یک سرور سطح‌پایین

در این تمرین، کارهای زیر را انجام می‌دهیم:

1. یک سرور سطح‌پایین ایجاد می‌کنیم که فهرست‌کردن و فراخوانی ابزارها را مدیریت کند.
1. معماری‌ای پیاده‌سازی می‌کنیم که بتوانید آن را گسترش دهید.
1. اعتبارسنجی اضافه می‌کنیم تا مطمئن شویم فراخوانی‌های ابزار به‌درستی اعتبارسنجی می‌شوند.

### -۱- ایجاد یک معماری

نخستین کاری که باید انجام دهیم، طراحی معماری‌ای است که با افزودن قابلیت‌های بیشتر بتواند گسترش یابد. شکل آن چنین است:

**پایتون**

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

اکنون معماری‌ای راه‌اندازی کرده‌ایم که افزودن ابزارهای جدید به پوشهٔ tools را آسان می‌کند. برای منابع و فرمان‌ها هم می‌توانید از همین الگو استفاده کنید و زیرپوشه‌هایی ایجاد کنید.

### -۲- ایجاد یک ابزار

حالا ببینیم ایجاد یک ابزار چگونه است. ابتدا باید آن را در زیرپوشهٔ *ابزار* ایجاد کنید، به این صورت:

**پایتون**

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

دیکشنری `add` شامل نام، توضیح، شِمای ورودی و مدیریت‌کننده است.

همچنین فایلی به نام *schema.py* وجود دارد که برای تعریف شِمای ورودی ابزارمان استفاده می‌شود:

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

همچنین باید فایل *__init__.py* را تکمیل کنیم تا مطمئن شویم پوشهٔ ابزارها به‌عنوان یک ماژول در نظر گرفته می‌شود. علاوه‌براین، باید ماژول‌های داخل آن را به این شکل در دسترس قرار دهیم:

```python
from .add import add

tools = {
  add["name"] : add
}
```

با افزودن ابزارهای بیشتر، می‌توانیم این فایل را هم گسترش دهیم.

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

در اینجا دیکشنری‌ای با ویژگی‌های زیر ایجاد می‌کنیم:

- name، نام ابزار است.
- rawSchema، شِمای Zod است که برای اعتبارسنجی درخواست‌های ورودیِ فراخوانی این ابزار استفاده می‌شود.
- inputSchema، شِمای JSON است که هنگام فهرست‌کردن ابزارها به کلاینت‌ها اعلام می‌شود.
- callback، برای فراخوانی ابزار استفاده می‌شود.

فایل `schema.ts` شِمای ورودی را تعریف می‌کند:

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

فایل `index.ts` ابزارهای سرور را گردآوری می‌کند:

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

عالی است، حالا بیایید فهرست‌کردن ابزارهایمان را مدیریت کنیم.

### -۳- مدیریت فهرست‌کردن ابزارها

برای مدیریت فهرست‌کردن ابزارها، باید یک مدیریت‌کنندهٔ درخواست راه‌اندازی کنیم. مواردی که باید به فایل سرور اضافه کنیم، این‌ها هستند:

**پایتون**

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

در اینجا تابع `handle_list_tools` را پیاده‌سازی می‌کنیم و بعد آن را به‌عنوان `on_list_tools=handle_list_tools`به سرور می‌دهیم. در این تابع باید فهرستی از ابزارها تولید کنیم. توجه کنید که هر ابزار باید نام، توضیح و شِمای ورودی داشته باشد (`input_schema` در پایتون، `inputSchema` هنگام انتقال). `convert_to_json` مدل Pydantic را به شِمای JSON تبدیل می‌کند؛ برای دیدن پیاده‌سازی، به [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) مراجعه کنید.   

**TypeScript**

از `setRequestHandler` با رشتهٔ متد `"tools/list"` برای نصب مدیریت‌کنندهٔ فهرست‌کردن استفاده کنید:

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

عالی است؛ حالا بخش فهرست‌کردن ابزارها را حل کردیم. بیایید ببینیم بعداً چگونه می‌توانیم ابزارها را فراخوانی کنیم.

### -۴- مدیریت فراخوانی یک ابزار

برای فراخوانی یک ابزار، باید مدیریت‌کنندهٔ درخواست دیگری راه‌اندازی کنیم؛ این‌بار برای رسیدگی به درخواستی که مشخص می‌کند کدام قابلیت و با چه آرگومان‌هایی فراخوانی شود.

**پایتون**

تابعی مانند `handle_call_tool` را پیاده‌سازی کنیم و آن را به‌عنوان `on_call_tool=handle_call_tool`به سرور بدهیم. درون این تابع باید نام ابزار و آرگومان‌های آن را استخراج کنیم و مطمئن شویم آرگومان‌ها برای ابزار موردنظر معتبرند. می‌توانیم آرگومان‌ها را در همین تابع یا در ادامه، داخل خود ابزار، اعتبارسنجی کنیم.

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

روند کار به این صورت است:

- نام ابزار و آرگومان‌هایش از پارامترهای درخواست می‌آیند، `params.name` و `params.arguments`.

- ابزار با استفاده از `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`فراخوانی می‌شود. اعتبارسنجی آرگومان‌ها در ویژگی `handler` انجام می‌شود که به یک تابع اشاره می‌کند؛ اگر اعتبارسنجی ناموفق باشد، استثنا ایجاد می‌شود. 

خب، حالا درک کاملی از فهرست‌کردن و فراخوانی ابزارها با استفاده از سرور سطح‌پایین داریم.

نمونهٔ [کامل](./code/README.md) را اینجا ببینید

## تکلیف

ابزاری به پوشهٔ tools و فهرست آن اضافه کنید. برای منابع یا فرمان‌ها،
مدیریت‌کننده‌ها و ثبت‌های متناظر را هم اضافه کنید.

از [نمونه‌های کامل](./code/README.md) به‌عنوان نقطهٔ شروع استفاده کنید.

## خلاصه

در این فصل دیدیم که رویکرد سرور سطح‌پایین چگونه کار می‌کند و چطور به ما کمک می‌کند معماری مناسبی بسازیم که بتوانیم آن را گسترش دهیم. همچنین دربارهٔ اعتبارسنجی گفت‌وگو کردیم و نشان دادیم چگونه از کتابخانه‌های اعتبارسنجی برای ایجاد شِماهای اعتبارسنجی ورودی استفاده کنید.

## درک خود را بیازمایید

چرا باید آرگومان‌ها را در مدیریت‌کنندهٔ سطح‌پایین اعتبارسنجی کرد؟ فراخواننده ممکن است ورودی نامعتبر بفرستد؛
مدیریت‌کننده باید آن را رد کند، نه اینکه فرض کند با شِمای اعلام‌شده مطابقت دارد.

## گام بعدی

به [مسیر یادگیری](../README.md#your-learning-path) برگردید یا
[دریافت اطلاعات از کاربر در MRTR را بررسی کنید](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->