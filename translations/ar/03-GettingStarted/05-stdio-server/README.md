# خادم MCP مع نقل stdio

يستهدف هذا الدرس [مواصفة MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**المستوى:** مبتدئ. **الوقت التقديري:** 45–90 دقيقة، باستثناء وقت الإعداد.
**المتطلب السابق:** [خادمك الأول](../01-first-server/README.md).

**المسار:** [السابق: VS Code](../04-vscode/README.md) |
[التالي: Streamable HTTP](../06-http-streaming/README.md).

استخدم **stdio** عندما يشغّل العميل عملية خادم محلية. استخدم
**Streamable HTTP** لخادم مستضاف بشكل منفصل، مع المصادقة
وضوابط أمان HTTP. لا يُعد أي من وسيلتي النقل أكثر أمانًا
أو أسرع بشكل مطلق؛ اختر ما يناسب حدود النشر لديك.

ينقل نقل stdio رسائل MCP عبر الإدخال والإخراج القياسيين للعملية الفرعية.
نقل HTTP+SSE القديم مهمل؛ لكن ذلك لا يعني إهمال استجابات SSE
ضمن Streamable HTTP الحالي.

## نظرة عامة

يتناول هذا الدرس كيفية إنشاء خوادم MCP واستخدامها عبر نقل stdio.

## أهداف التعلم

بنهاية هذا الدرس، ستتمكن من:

- إنشاء خادم MCP باستخدام نقل stdio.
- تصحيح أخطاء خادم MCP باستخدام Inspector.
- استخدام خادم MCP عبر Visual Studio Code.
- اختيار stdio لعملية محلية يديرها العميل، وHTTP لخادم مستضاف.


## نقل stdio - آلية العمل

نقل stdio هو أحد وسيلتي النقل القياسيتين في مواصفة MCP
`2026-07-28`. إليك آلية عمله:

- **اتصال بسيط**: يقرأ الخادم رسائل JSON-RPC من الإدخال القياسي (`stdin`) ويرسل الرسائل إلى الإخراج القياسي (`stdout`).
- **قائم على العمليات**: يشغّل العميل خادم MCP كعملية فرعية.
- **تنسيق الرسائل**: الرسائل هي طلبات أو إشعارات أو استجابات JSON-RPC منفردة، تفصل بينها أسطر جديدة.
- **التسجيل**: يجوز للخادم كتابة سلاسل UTF-8 إلى الخطأ القياسي (`stderr`) لأغراض التسجيل.

### المتطلبات الأساسية:
- يجب فصل الرسائل بأسطر جديدة، ويجب ألا تحتوي على أسطر جديدة مضمّنة
- يجب ألا يكتب الخادم إلى `stdout` أي شيء ليس رسالة MCP صالحة
- يجب ألا يكتب العميل إلى `stdin` الخادم أي شيء ليس رسالة MCP صالحة

### TypeScript

إنّ [مثال TypeScript](#typescript-stdio-server-example) يستخدم مدخل الخدمة الحديث بدلًا من اتصال المصافحة القديم.
مدخل الخدمة

### Python

إنّ [مختبر Python](#step-1-create-a-basic-stdio-server) ينشئ كائنًا `MCPServer`
(يُسمى `FastMCP` في SDK 1.x)، ويسجّل الأدوات باستخدام الدوال المزخرفة ويبدأ نقل
stdio باستخدام `server.run(transport="stdio")`.

### .NET

يهيئ هذا المقتطف وسيلة النقل؛ كما يعرّف المثال الكامل أدناه
الفئة `Tools` .

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;

var builder = Host.CreateApplicationBuilder(args);

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithTools<Tools>();

// The console logger writes to stdout by default; stdout carries the JSON-RPC
// messages, so send all log output to stderr instead
builder.Logging.AddConsole(options => options.LogToStandardErrorThreshold = LogLevel.Trace);

var app = builder.Build();
await app.RunAsync();
```

على خلاف الخوادم التي تستخدم نقل HTTP+SSE القديم، فإن خوادم stdio:

- لا تتطلب إعداد خادم ويب أو نقاط نهاية HTTP
- يشغّلها العميل كعمليات فرعية
- تتواصل عبر تدفقي stdin/وstdout
- أسهل في التنفيذ وتصحيح الأخطاء

## تمرين: إنشاء خادم stdio

لإنشاء خادمنا، علينا مراعاة أمرين:

- يشغّل العميل الخادم كعملية فرعية ويتواصل معه عبر stdin/وstdout، لذا لا حاجة إلى خادم ويب أو نقاط نهاية HTTP.
- يُخصّص stdout لرسائل JSON-RPC، لذا يجب إرسال جميع السجلات إلى stderr.

## مختبر: إنشاء خادم MCP بسيط باستخدام stdio

في هذا المختبر، أنشئ خادم stdio محليًا بأدوات يمكن لعميل MCP استدعاؤها.

### المتطلبات الأساسية

- Python 3.10 أو أحدث
- حزمة MCP لـ Python SDK: `pip install "mcp[cli]>=2.3.0,<3"`
- فهم أساسي للبرمجة غير المتزامنة

## الفروق الأساسية عن نهج SSE المهمل

المقصود بالنهج المهمل هنا هو نقل HTTP+SSE القديم، وليس تنسيق
استجابة SSE الذي يستخدمه Streamable HTTP.

**نقل stdio (المعيار الحالي):**

- نموذج بسيط للعمليات الفرعية - يشغّل العميل الخادم كعملية فرعية
- التواصل عبر stdin/وstdout باستخدام رسائل JSON-RPC
- لا يتطلب إعداد خادم HTTP
- لا يوجد مستمع شبكة لعملية الخادم المحلية
- أسهل في تصحيح الأخطاء والتطوير

**نقل HTTP+SSE** (مهمل منذ
[MCP 2025-03-26](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#backwards-compatibility)):

- يتطلب خادم HTTP مع نقاط نهاية SSE
- إعداد أكثر تعقيدًا ببنية تحتية لخادم ويب
- اعتبارات أمان إضافية لنقاط نهاية HTTP
- استُبدل الآن بـ Streamable HTTP للسيناريوهات القائمة على الويب

### إنشاء خادم باستخدام نقل stdio

لإنشاء خادم stdio، علينا:

1. **استيراد المكتبات المطلوبة** - نحتاج إلى مكونات خادم MCP ونقل stdio
2. **إنشاء مثيل للخادم** - تعريف الخادم وقدراته
3. **تعريف الأدوات** - إضافة الوظائف التي نريد إتاحتها
4. **إعداد وسيلة النقل** - تهيئة الاتصال عبر stdio
5. **تشغيل الخادم** - بدء تشغيل الخادم ومعالجة الرسائل

لنبنِ ذلك خطوة بخطوة:

### الخطوة 1: إنشاء خادم stdio أساسي

```python
import logging

from mcp.server import MCPServer

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Create the server
server = MCPServer("example-stdio-server")

@server.tool()
def get_greeting(name: str) -> str:
    """Generate a personalized greeting"""
    return f"Hello, {name}! Welcome to MCP stdio server."

if __name__ == "__main__":
    # Run the server over the stdio transport
    server.run(transport="stdio")
```

### الخطوة 2: إضافة المزيد من الأدوات

أضف هذه الدوال إلى `server.py` قبل الكتلة `if __name__ == "__main__"`
. وإلا فسيبدأ الخادم قبل تسجيلها.

```python
@server.tool()
def calculate_sum(a: int, b: int) -> int:
    """Calculate the sum of two numbers"""
    return a + b

@server.tool()
def calculate_product(a: int, b: int) -> int:
    """Calculate the product of two numbers"""
    return a * b

@server.tool()
def get_server_info() -> dict:
    """Get information about this MCP server"""
    return {
        "server_name": "example-stdio-server",
        "version": "1.0.0",
        "transport": "stdio",
        "capabilities": ["tools"]
    }
```

### الخطوة 3: تشغيل الخادم

احفظ التعليمات البرمجية باسم `server.py` وشغّله من سطر الأوامر:

```bash
python server.py
```

سيبدأ الخادم وينتظر الإدخال من stdin. ويتواصل باستخدام رسائل JSON-RPC عبر نقل stdio.

### الخطوة 4: الاختبار باستخدام Inspector

يمكنك اختبار خادمك باستخدام MCP Inspector:

1. شغّل Inspector: `npx @modelcontextprotocol/inspector@2.18.0 python server.py`
2. اختر **حقبة البروتوكول الحديثة** واتصل بخادمك
3. اختبر الأدوات التي أنشأتها

## تصحيح أخطاء خادم stdio

### استخدام MCP Inspector

يُعد MCP Inspector أداة مفيدة لتصحيح أخطاء خوادم MCP واختبارها. إليك كيفية استخدامه مع خادم stdio:

1. **شغّل Inspector**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **اختر وضع البروتوكول الحديث واتصل**, ثم اختبر خادمك:
   - اعرض قدرات الخادم
   - اختبر الأدوات باستخدام معلمات مختلفة
   - راقب رسائل JSON-RPC
   - صحّح مشكلات الاتصال

إذا لم يوفر سجل npm لديك Inspector 2.18.0، فراجع
[البديل: بناء CLI من المصدر](../13-mcp-inspector/README.md#installation).

### استخدام VS Code

يشغّل Inspector عملية خادم خاصة به. ويبدأ تشغيل تصحيح أخطاء منفصل في VS Code
عملية مختلفة، لذا لن تراقب نقاط التوقف فيه خادم Inspector.
استخدم سجلات stderr أو أرفق مصحح أخطاء بالعملية التي يشغّلها
العميل.

### نصائح شائعة لتصحيح الأخطاء

- استخدم `stderr` للتسجيل - ولا تكتب مطلقًا إلى `stdout` لأنه مخصص لرسائل MCP
- تأكد من أن جميع رسائل JSON-RPC مفصولة بأسطر جديدة
- ابدأ الاختبار بأدوات بسيطة قبل إضافة وظائف معقدة
- استخدم Inspector للتحقق من تنسيقات الرسائل

<!-- markdownlint-disable-next-line MD033 -->
<a id="consuming-your-stdio-server-in-vs-code"></a>

## وصّل خادم stdio بـ Claude Desktop

بعد إنشاء خادم MCP باستخدام stdio، يمكنك وصله بـ Claude Desktop
كمضيف منفصل، إذا كان عميل MCP لديه يدعم إصدار البروتوكول الخاص بالخادم.
بالنسبة إلى VS Code مع Copilot، اتبع
[درس VS Code](../04-vscode/README.md) بدلًا من ذلك.

### الإعداد

1. **أضف إدخال خادم MCP** إلى `%APPDATA%\Claude\claude_desktop_config.json`
   (Windows) أو `~/Library/Application Support/Claude/claude_desktop_config.json`
   (Mac). أنشئ الملف إذا لم يكن موجودًا، واحتفظ بالإدخالات الحالية.
   استبدل المسار النموذجي بالمسار المطلق لخادمك:

   ```json
   {
     "mcpServers": {
       "example-stdio-server": {
         "command": "python",
         "args": ["path/to/your/server.py"]
       }
     }
   }
   ```

   عيّن `command` إلى ملف Python التنفيذي في البيئة التي
   ثبّت فيها تبعيات الخادم. استخدم محارف الهروب للشرطات العكسية في مسارات Windows
   على شكل `\\` في JSON.

2. **أعد تشغيل Claude**: أغلق Claude وأعد فتحه لتحميل إعدادات الخادم الجديدة.

3. **اختبر الاتصال**: ابدأ محادثة مع Claude وجرّب استخدام أدوات خادمك:
   - «هل يمكنك تحيتي باستخدام أداة التحية؟»
   - «احسب مجموع 15 و27»
   - «ما معلومات الخادم؟»

### مثال لخادم stdio باستخدام TypeScript

يطبّق [حل TypeScript](solution/typescript/README.md) المتحقق منه هذه الأدوات الأربع. وهذه نقطة الدخول الكاملة:

```typescript
#!/usr/bin/env node
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
  const server = new McpServer({ name: "example-stdio-server", version: "1.0.0" });
  const numbers = z.object({
    a: z.number().describe("First number"),
    b: z.number().describe("Second number"),
  });
  server.registerTool("add", { description: "Add two numbers", inputSchema: numbers },
    async ({ a, b }) => ({ content: [{ type: "text", text: `${a} + ${b} = ${a + b}` }] }));
  server.registerTool("multiply", { description: "Multiply two numbers", inputSchema: numbers },
    async ({ a, b }) => ({ content: [{ type: "text", text: `${a} * ${b} = ${a * b}` }] }));
  server.registerTool("get_greeting", {
    description: "Generate a personalized greeting",
    inputSchema: z.object({ name: z.string() }),
  }, async ({ name }) => ({
    content: [{ type: "text", text: `Hello, ${name}! Welcome to the MCP stdio server.` }],
  }));
  server.registerTool("get_server_info", { description: "Get information about this server" }, async () => ({
    content: [{ type: "text", text: JSON.stringify({
      server_name: "example-stdio-server",
      version: "1.0.0",
      transport: "stdio",
      protocol: "2026-07-28",
    }) }],
  }));
  return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
console.error("MCP server serving modern stdio (2026-07-28)");
```

### مثال لخادم stdio باستخدام .NET

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);

builder.Logging.AddConsole(options => options.LogToStandardErrorThreshold = LogLevel.Trace);

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithTools<Tools>();

var app = builder.Build();
await app.RunAsync();

[McpServerToolType]
public class Tools
{
    [McpServerTool, Description("Get a personalized greeting")]
    public string GetGreeting(string name)
    {
        return $"Hello, {name}! Welcome to MCP stdio server.";
    }

    [McpServerTool, Description("Calculate the sum of two numbers")]
    public int CalculateSum(int a, int b)
    {
        return a + b;
    }
}
```

## الملخص

في هذا الدرس المحدّث، تعلمت كيفية:

- إنشاء خوادم MCP محلية باستخدام نقل **stdio الحالي**
- التمييز بين نقل HTTP+SSE المهمل ونقلي stdio وStreamable HTTP
- إنشاء أدوات يمكن لعملاء MCP استدعاؤها
- تصحيح أخطاء خادمك باستخدام MCP Inspector
- دمج خادم stdio مع VS Code وClaude

يتجنب stdio فتح مستمع HTTP لعملية فرعية محلية. لكنه لا
يستبدل التفويض أو التصميم الآمن للأدوات أو نقل HTTP الحديث
لعمليات النشر عن بُعد.


## تمرين: اختبار خادم stdio

بعد أن أنشأت خادم stdio، لنختبره للتأكد من أنه يعمل على نحو صحيح.

### المتطلبات الأساسية

1. تأكد من توفر Node.js وnpm لاستخدام Inspector 2.18.0.
2. احفظ رمز الخادم باسم `server.py`.

### الاختبار باستخدام Inspector

1. **شغّل Inspector مع خادمك**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **افتح واجهة الويب**, واختر وضع البروتوكول الحديث واتصل.

3. **اختبر الأدوات**: 
   - جرّب أداة `get_greeting` باستخدام أسماء مختلفة
   - اختبر أداة `calculate_sum` باستخدام أرقام متنوعة
   - استدعِ أداة `get_server_info` لعرض بيانات الخادم الوصفية

4. **راقب الاتصال**: يعرض Inspector رسائل JSON-RPC المتبادلة بين العميل والخادم.

### ما ينبغي أن تراه

عند بدء تشغيل خادمك على نحو صحيح، ينبغي أن ترى:
- قدرات الخادم مدرجة في Inspector
- أدوات متاحة للاختبار
- تبادلات ناجحة لرسائل JSON-RPC
- استجابات الأدوات معروضة في الواجهة

### مشكلات شائعة وحلولها

**لا يبدأ الخادم:**
- تحقق من تثبيت جميع التبعيات: `pip install "mcp[cli]>=2.3.0,<3"`
- تحقق من صياغة Python والمسافات البادئة
- ابحث عن رسائل الخطأ في وحدة التحكم

**الأدوات غير ظاهرة:**
- تأكد من وجود `@server.tool()` المزخرفات
- تحقق من تعريف دوال الأدوات قبل `main()`
- تحقق من إعداد الخادم على نحو صحيح

**مشكلات الاتصال:**
- تأكد من استخدام الخادم نقل stdio على نحو صحيح
- تحقق من عدم وجود عمليات أخرى تتداخل معه
- تحقق من صياغة أمر Inspector

## الواجب

أضف أداة محلية إلى خادمك واختبرها بمدخلات متعددة. إذا
اخترت استدعاء واجهة API خارجية، فتجنب إرسال بيانات حساسة وتعامل مع
استجابتها على أنها غير موثوقة.
## الحل

[الحل](./solution/README.md) إليك حلًا ممكنًا يتضمن تعليمات برمجية عاملة.

## أهم النقاط

أهم النقاط المستفادة من هذا الفصل هي:

- نقل stdio هو الآلية الموصى بها لخوادم MCP المحلية.
- يتيح نقل stdio اتصالًا سلسًا بين خوادم MCP وعملائها باستخدام تدفقات الإدخال والإخراج القياسية.
- يمكنك استخدام كل من Inspector وVisual Studio Code للتعامل مباشرةً مع خوادم stdio، مما يجعل تصحيح الأخطاء والدمج أمرًا مباشرًا.

## تحقق من فهمك

أين ينبغي لخادم stdio كتابة سجلات التشخيص؟ استخدم stderr؛ إذ ينقل stdout
رسائل MCP إلى العميل.

## أمثلة 

- [آلة حاسبة Java](../samples/java/calculator/README.md)
- [آلة حاسبة .NET](../../../../03-GettingStarted/samples/csharp)
- [آلة حاسبة JavaScript](../samples/javascript/README.md)
- [آلة حاسبة TypeScript](../samples/typescript/README.md)
- [آلة حاسبة Python](../../../../03-GettingStarted/samples/python) 

## ما الخطوة التالية

بعد أن تعلمت كيفية إنشاء خوادم MCP باستخدام نقل stdio، يمكنك استكشاف موضوعات أكثر تقدمًا:

- **التالي**: [البث عبر HTTP باستخدام MCP (Streamable HTTP)](../06-http-streaming/README.md) - تعرّف على آلية النقل الأخرى المدعومة للخوادم البعيدة
- **متقدم**: [أفضل ممارسات أمان MCP](../../02-Security/README.md) - طبّق الأمان في خوادم MCP
- **الإنتاج**: [استراتيجيات النشر](../09-deployment/README.md) - انشر خوادمك للاستخدام في بيئة الإنتاج

## موارد إضافية

- [SSE](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- [مواصفة MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - المواصفة الحالية
- [وثائق MCP SDK](https://github.com/modelcontextprotocol) - مراجع SDK لجميع اللغات
- [أمثلة المجتمع](../../06-CommunityContributions/README.md) - مزيد من أمثلة الخوادم من المجتمع

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->