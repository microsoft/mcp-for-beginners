# الاستخدام المتقدم للخادم

يستهدف هذا الدرس [مواصفة MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**المستوى:** متقدم؛ اختياري. **التقدير الزمني:** من 60 إلى 120 دقيقة، باستثناء
الإعداد. **المتطلب السابق:** إنشاء خادم واختباره ضمن
[مسار التعلّم الأساسي](../README.md#your-learning-path).

**مسار اختياري:** ابدأ من [مسار التعلّم](../README.md#your-learning-path);
ثم عُد إليه أو استكشف
[استجلاء MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## ما ستتعلمه

مقارنة التسجيل عالي المستوى بمعالجات المستوى المنخفض، والتحقق من صحة وسيطات الأدوات
باستخدام Pydantic أو Zod.

توضّح مقتطفات التعليمات البرمجية أدناه أجزاءً منفردة من التنفيذ.
للحصول على إعداد كامل وأمثلة قابلة للتشغيل، اختر دليل
[Python أو TypeScript](./code/README.md).

يوجد نوعان مختلفان من الخوادم التي تتيحها حزمة تطوير البرامج (SDK) لـ MCP: الخادم العادي وخادم المستوى المنخفض. عادةً، تستخدم الخادم العادي لإضافة ميزات إليه. لكن في بعض الحالات، قد ترغب في الاعتماد على خادم المستوى المنخفض، مثل:

- بنية أفضل. من الممكن إنشاء بنية نظيفة باستخدام الخادم العادي وخادم المستوى المنخفض معًا، لكن يمكن القول إن الأمر أسهل قليلًا باستخدام خادم المستوى المنخفض.
- التحكم بالبروتوكول. يتيح خادم المستوى المنخفض معالجات طلبات ذات أنواع محددة
  مباشرةً. لاستدعاءات النماذج التي يتحكم بها العميل، استخدم
  [عملاء LLM المباشرين لموفري الخدمة](../03-llm-client/README.md)، وليس واجهات
  أخذ العينات. لإدخال المستخدم غير الحساس، استخدم
  [استجلاء MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## الخادم العادي مقابل خادم المستوى المنخفض

إليك شكل إنشاء خادم MCP باستخدام الخادم العادي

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

الفكرة هي أنك تضيف صراحةً كل أداة أو مورد أو مطالبة تريد أن يتضمنها الخادم. ولا بأس في ذلك.  

### نهج خادم المستوى المنخفض

في النهج منخفض المستوى، تتعامل مباشرةً مع أساليب البروتوكول. بالنسبة إلى
الأدوات في هذا المثال، عرّف معالجين:

- عرض قائمة بجميع الأدوات. تتولى دالة واحدة جميع الطلبات لعرض قائمة الأدوات.
- التعامل مع استدعاء جميع الأدوات. هنا أيضًا، تتولى دالة واحدة معالجة استدعاءات الأدوات

يبدو ذلك وكأنه يتطلب جهدًا أقل، أليس كذلك؟ فبدلًا من تسجيل أداة، أحتاج فقط إلى التأكد من إدراجها عند عرض قائمة الأدوات، واستدعائها عند ورود طلب لاستدعاء أداة. 

لنلقِ نظرة على شكل التعليمات البرمجية الآن:

**Python:** في SDK 2.x، (`mcp>=2.3.0,<3`)مرّر المعالجات غير المتزامنة إلى
`Server` المُنشئ. يتلقى كل معالج سياق الطلب والمعلمات ذات الأنواع المحددة
ويعيد كائن نتيجة كاملًا. يوضّح التمرين
[معالج عرض القائمة](#-3--handle-tool-listing).

يظهر [معالج عرض القائمة في TypeScript](#-3--handle-tool-listing) في التمرين نفسه
.

تعيد هذه المعالجات تعريفات الأدوات. لكل أداة اسم ومخطط
للإدخال؛ ويتضمن تمرين Python وصفًا أيضًا. يمكن وضع التعريفات
في مجلد منفصل، على سبيل المثال:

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

رائع، يمكننا جعل بنيتنا تبدو مرتبة جدًا.

ماذا عن استدعاء الأدوات؟ هل الفكرة نفسها، أي معالج واحد لاستدعاء أي أداة؟ نعم، بالضبط. إليك التعليمات البرمجية لذلك:

**Python:** اطّلع على [معالج الاستدعاء](#-4--handle-calling-a-tool) في التمرين.
يختار الأداة المحددة بالاسم، ويتحقق من صحة وسيطاتها، ويعيد نتيجة الأداة.

يتضمن [مثال TypeScript](#-3--handle-tool-listing) المعالجين معًا: فهو
يعثر على الأداة المحددة بالاسم، ويتحقق من صحة الوسيطات، ويستدعي دالة رد النداء الخاصة بها.

## تحسين النهج باستخدام التحقق من الصحة

يجب على معالجات الأدوات أيضًا التحقق من صحة الوسيطات التي تتلقاها. يستخدم Python
Pydantic في هذا المثال، ويستخدم TypeScript مكتبة Zod. والفكرة هي:

- نقل منطق إنشاء ميزة (أداة أو مورد أو مطالبة) إلى مجلدها المخصص.
- إضافة طريقة للتحقق من صحة الطلب الوارد، كطلب استدعاء أداة مثلًا.

### إنشاء ميزة

تختلف الحقول المطلوبة باختلاف الميزات. يعرّف [تمرين الأداة](#-2--creating-a-tool)
أداةً `add` ومخطط إدخالها. يتحقق معالج Python من صحة
وسيطاتها باستخدام Pydantic؛ ويُبلّغ العميل عن خطأ التحقق من الصحة بواسطة
معالج الاستدعاء.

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

يتولى [معالج الاستدعاء في TypeScript](#-3--handle-tool-listing) تحليل
الوسيطات الواردة باستخدام مخطط Zod الخاص بالأداة قبل استدعاء دالة رد النداء. وهذا
يفصل منطق التحقق من الصحة ومنطق الأداة عن معالجات طلبات الخادم.

## تمرين: إنشاء خادم منخفض المستوى

في هذا التمرين، سننفذ ما يلي:

1. إنشاء خادم منخفض المستوى يتولى عرض قائمة الأدوات واستدعاءها.
1. تنفيذ بنية يمكنك البناء عليها.
1. إضافة التحقق لضمان التحقق من صحة استدعاءات أدواتك.

### -1- إنشاء بنية

أول ما نحتاج إلى معالجته هو إنشاء بنية تساعدنا على التوسع مع إضافة المزيد من الميزات. إليك شكلها:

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

أعددنا الآن بنية تضمن سهولة إضافة أدوات جديدة إلى مجلد الأدوات. لا تتردد في اتباع هذا النهج لإضافة مجلدات فرعية للموارد والمطالبات.

### -2- إنشاء أداة

لنرَ الآن كيفية إنشاء أداة. أولًا، ينبغي إنشاؤها في المجلد الفرعي *tool* كما يلي:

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

يحتوي `add` القاموس على الاسم والوصف ومخطط الإدخال والمعالج.

هناك أيضًا ملف *schema.py* يُستخدم لتعريف مخطط الإدخال الذي تستخدمه أداتنا:

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

نحتاج أيضًا إلى تعبئة الملف *__init__.py* لضمان التعامل مع مجلد الأدوات بوصفه وحدة نمطية. بالإضافة إلى ذلك، نحتاج إلى إتاحة الوحدات الموجودة فيه كما يلي:

```python
from .add import add

tools = {
  add["name"] : add
}
```

يمكننا مواصلة إضافة العناصر إلى هذا الملف كلما أضفنا أدوات جديدة.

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

ننشيء هنا قاموسًا يتألف من الخصائص التالية:

- name، وهو اسم الأداة.
- rawSchema، وهو مخطط Zod الذي سيُستخدم للتحقق من صحة الطلبات الواردة لاستدعاء هذه الأداة.
- inputSchema، وهو مخطط JSON الذي يُعرض على العملاء عند استعراض قائمة الأدوات.
- callback، وتُستخدم لاستدعاء الأداة.

يعرّف الملف `schema.ts` مخطط الإدخال:

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

يجمع الملف `index.ts` الأدوات الخاصة بالخادم:

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

رائع، لننتقل الآن إلى التعامل مع عرض قائمة الأدوات.

### -3- التعامل مع عرض قائمة الأدوات

بعد ذلك، للتعامل مع عرض قائمة أدواتنا، نحتاج إلى إعداد معالج طلبات لذلك. إليك ما ينبغي إضافته إلى ملف الخادم:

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

ننّفذ هنا الدالة `handle_list_tools` ثم نمررها إلى الخادم باعتبارها `on_list_tools=handle_list_tools`. نحتاج في هذه الدالة إلى إنشاء قائمة بالأدوات. لاحظ أن كل أداة يجب أن تتضمن اسمًا ووصفًا ومخطط إدخال (`input_schema` في Python، `inputSchema` على السلك). `convert_to_json` يحوّل نموذج Pydantic إلى مخطط JSON؛ راجع [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) للاطلاع على تنفيذه.   

**TypeScript**

استخدم `setRequestHandler` مع سلسلة الأسلوب `"tools/list"` لتثبيت معالج عرض القائمة:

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

رائع، لقد عالجنا الآن مسألة عرض قائمة الأدوات. لننظر بعد ذلك في كيفية استدعائها.

### -4- التعامل مع استدعاء أداة

لاستدعاء أداة، نحتاج إلى إعداد معالج طلبات آخر، يركّز هذه المرة على معالجة طلب يحدد الميزة المطلوب استدعاؤها والوسيطات التي يجب تمريرها إليها.

**Python**

لننفذ دالة مثل `handle_call_tool` ونمررها إلى الخادم باعتبارها `on_call_tool=handle_call_tool`. نحتاج داخل هذه الدالة إلى استخراج اسم الأداة ووسيطاتها، والتأكد من صلاحية الوسيطات للأداة المعنية. يمكننا التحقق من صحة الوسيطات في هذه الدالة أو لاحقًا ضمن الأداة نفسها.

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

إليك ما يحدث:

- يأتي اسم الأداة ووسيطاتها من معلمات الطلب، `params.name` و `params.arguments`.

- تُستدعى الأداة باستخدام `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`. يجري التحقق من صحة الوسيطات ضمن الخاصية `handler` التي تشير إلى دالة؛ وإذا فشل ذلك، فسيُرفع استثناء. 

وهكذا، أصبح لدينا فهم كامل لعرض قائمة الأدوات واستدعائها باستخدام خادم منخفض المستوى.

اطّلع على [المثال الكامل](./code/README.md) هنا

## المهمة

أضف أداة إلى مجلد الأدوات وفهرسه. وبالنسبة إلى الموارد أو المطالبات،
أضف المعالجات وعمليات التسجيل المقابلة أيضًا.

استخدم [الأمثلة الكاملة](./code/README.md) نقطةً للانطلاق.

## الملخص

في هذا الفصل، رأينا كيفية عمل نهج الخادم منخفض المستوى وكيف يمكن أن يساعدنا على إنشاء بنية جيدة نواصل البناء عليها. وناقشنا أيضًا التحقق من الصحة، وتعرّفت إلى كيفية استخدام مكتبات التحقق من الصحة لإنشاء مخططات للتحقق من صحة المدخلات.

## تحقق من فهمك

لماذا نتحقق من صحة الوسيطات في معالج منخفض المستوى؟ قد يرسل المستدعي مدخلات غير صالحة؛
لذا يجب على المعالج رفضها بدلًا من افتراض أنها تطابق المخطط المعلن عنه.

## ما الخطوة التالية؟

عُد إلى [مسار التعلّم](../README.md#your-learning-path) أو استكشف
[استجلاء MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->