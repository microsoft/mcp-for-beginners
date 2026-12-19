# stdio ٹرانسپورٹ کے ساتھ MCP سرور

یہ سبق ہدف بناتا ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**سطح:** ابتدائی۔ **تخمینی وقت:** 45–90 منٹ، سیٹ اپ کے وقت کے بغیر۔
**پیشگی تقاضا:** [آپ کا پہلا سرور](../01-first-server/README.md).

**سفر:** [پچھلا: VS Code](../04-vscode/README.md) |
[اگلا: Streamable HTTP](../06-http-streaming/README.md).

استعمال کریں **stdio** جب کوئی کلائنٹ مقامی سرور کا عمل شروع کرے۔ استعمال کریں
**Streamable HTTP** تصدیق کے ساتھ علیحدہ میزبانی والے سرور کے لیے
اور HTTP سکیورٹی کنٹرولز۔ کوئی بھی ٹرانسپورٹ ہر صورت زیادہ محفوظ
یا تیز نہیں؛ اپنی تعیناتی کی حدود کے مطابق انتخاب کریں۔

stdio ٹرانسپورٹ، چائلڈ پروسیس کے معیاری
ان پٹ اور آؤٹ پٹ کے ذریعے MCP پیغامات منتقل کرتی ہے۔ پرانی HTTP+SSE ٹرانسپورٹ متروک ہے؛ اس سے
موجودہ Streamable HTTP میں SSE جوابات متروک نہیں ہوتے۔

## جائزہ

اس سبق میں stdio ٹرانسپورٹ کے ذریعے MCP سرورز بنانے اور استعمال کرنے کا طریقہ شامل ہے۔

## سیکھنے کے مقاصد

اس سبق کے اختتام تک، آپ یہ کر سکیں گے:

- stdio ٹرانسپورٹ کا استعمال کرتے ہوئے MCP سرور بنانا۔
- Inspector کا استعمال کرتے ہوئے MCP سرور کی ڈیبگنگ کرنا۔
- Visual Studio Code کے ذریعے MCP سرور استعمال کرنا۔
- کلائنٹ کے زیرِ انتظام مقامی عمل کے لیے stdio اور میزبانی والے سرور کے لیے HTTP کا انتخاب کرنا۔


## stdio ٹرانسپورٹ — یہ کیسے کام کرتی ہے

stdio ٹرانسپورٹ، MCP Specification میں دو معیاری ٹرانسپورٹس میں سے ایک ہے
`2026-07-28`۔ یہ اس طرح کام کرتی ہے:

- **سادہ مواصلت**: سرور معیاری ان پٹ سے JSON-RPC پیغامات پڑھتا ہے (`stdin`) اور معیاری آؤٹ پٹ پر پیغامات بھیجتا ہے (`stdout`).
- **پروسیس پر مبنی**: کلائنٹ MCP سرور کو ذیلی پروسیس کے طور پر شروع کرتا ہے۔
- **پیغام کی شکل**: پیغامات الگ الگ JSON-RPC درخواستیں، اطلاعات یا جوابات ہوتے ہیں، جو نئی سطور سے جدا کیے جاتے ہیں۔
- **لاگنگ**: سرور معیاری خرابی کے آؤٹ پٹ پر UTF-8 سٹرنگز لکھ سکتا ہے (`stderr`) لاگنگ کے لیے۔

### اہم تقاضے:
- پیغامات نئی سطور سے جدا ہونے چاہییں اور ان میں اندرونی نئی سطور نہیں ہونی چاہییں
- سرور کو ایسی کوئی چیز نہیں لکھنی چاہیے `stdout` جو درست MCP پیغام نہ ہو
- کلائنٹ کو سرور کے `stdin` پر ایسی کوئی چیز نہیں لکھنی چاہیے جو درست MCP پیغام نہ ہو

### TypeScript

یہ [TypeScript مثال](#typescript-stdio-server-example) پرانے ہینڈشیک کنکشن کے بجائے جدید
سروسنگ انٹری استعمال کرتی ہے۔

### Python

یہ [Python لیب](#step-1-create-a-basic-stdio-server) ایک `MCPServer`
(بناتی ہے جسے `FastMCP` SDK 1.x میں کہا جاتا ہے)، ڈیکوریٹرز کے ذریعے ٹولز رجسٹر کرتی ہے اور
stdio ٹرانسپورٹ کو `server.run(transport="stdio")`.

### .NET

یہ حصہ ٹرانسپورٹ ترتیب دیتا ہے؛ ذیل کی مکمل مثال میں یہ بھی
متعین کیا گیا ہے `Tools` کلاس۔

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

پرانے HTTP+SSE ٹرانسپورٹ والے سرورز کے برعکس، stdio سرورز:

- ویب سرور کے سیٹ اپ یا HTTP اینڈپوائنٹس کے متقاضی نہیں ہوتے
- کلائنٹ ان کو ذیلی پروسیس کے طور پر شروع کرتا ہے
- stdin/اور stdout اسٹریمز کے ذریعے مواصلت کرتے ہیں
- نافذ کرنا اور ڈیبگ کرنا زیادہ آسان ہوتا ہے

## مشق: stdio سرور بنانا

اپنا سرور بنانے کے لیے ہمیں دو باتیں ذہن میں رکھنی ہوں گی:

- کلائنٹ سرور کو ذیلی پروسیس کے طور پر شروع کرتا ہے اور stdin کے ذریعے اس سے بات کرتا ہے/اور stdout، اس لیے ویب سرور یا HTTP اینڈپوائنٹس کی ضرورت نہیں۔
- stdout صرف JSON-RPC پیغامات کے لیے مختص ہے، اس لیے تمام لاگ stderr پر لکھے جانے چاہییں۔

## لیب: ایک سادہ MCP stdio سرور بنانا

اس لیب میں، ایک مقامی stdio سرور بنائیں جس میں ایسے ٹولز ہوں جنہیں MCP کلائنٹ کال کر سکے۔

### پیشگی تقاضے

- Python 3.10 یا اس کے بعد کا ورژن
- MCP Python SDK: `pip install "mcp[cli]>=2.3.0,<3"`
- async پروگرامنگ کی بنیادی سمجھ

## متروک SSE طریقۂ کار سے اہم فرق

یہاں متروک طریقۂ کار سے مراد پرانی HTTP+SSE ٹرانسپورٹ ہے، نہ کہ
SSE جوابی فارمیٹ جو Streamable HTTP استعمال کرتا ہے۔

**stdio ٹرانسپورٹ (موجودہ معیار):**

- سادہ ذیلی پروسیس ماڈل — کلائنٹ سرور کو چائلڈ پروسیس کے طور پر شروع کرتا ہے
- stdin/اور stdout کے ذریعے JSON-RPC پیغامات کی صورت میں مواصلت
- HTTP سرور سیٹ اپ کرنے کی ضرورت نہیں
- مقامی سرور پروسیس کے لیے نیٹ ورک لسنر نہیں
- ڈیبگنگ اور ڈیولپمنٹ زیادہ آسان

**HTTP+SSE ٹرانسپورٹ** (سے متروک ہے
[MCP 2025-03-26](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#backwards-compatibility)):

- SSE اینڈپوائنٹس کے ساتھ HTTP سرور درکار تھا
- ویب سرور انفراسٹرکچر کے ساتھ زیادہ پیچیدہ سیٹ اپ
- HTTP اینڈپوائنٹس کے لیے اضافی سکیورٹی امور
- اب ویب پر مبنی صورتِ حالوں کے لیے Streamable HTTP نے اس کی جگہ لے لی ہے

### stdio ٹرانسپورٹ کے ساتھ سرور بنانا

اپنا stdio سرور بنانے کے لیے ہمیں یہ کرنا ہوگا:

1. **درکار لائبریریاں درآمد کریں** - ہمیں MCP سرور کے اجزا اور stdio ٹرانسپورٹ درکار ہیں
2. **سرور کی ایک مثال بنائیں** - سرور کی صلاحیتیں متعین کریں
3. **ٹولز متعین کریں** - وہ فعالیت شامل کریں جسے ہم دستیاب کرنا چاہتے ہیں
4. **ٹرانسپورٹ سیٹ اپ کریں** - stdio مواصلت ترتیب دیں
5. **سرور چلائیں** - سرور شروع کریں اور پیغامات سنبھالیں

آئیے اسے مرحلہ وار بناتے ہیں:

### مرحلہ 1: بنیادی stdio سرور بنائیں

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

### مرحلہ 2: مزید ٹولز شامل کریں

ان فنکشنز کو شامل کریں `server.py` سے پہلے `if __name__ == "__main__"`
بلاک۔ بصورتِ دیگر سرور ان کے رجسٹر ہونے سے پہلے شروع ہو جاتا ہے۔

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

### مرحلہ 3: سرور چلانا

کوڈ کو اس نام سے محفوظ کریں `server.py` اور کمانڈ لائن سے چلائیں:

```bash
python server.py
```

سرور شروع ہو جائے گا اور stdin سے ان پٹ کا انتظار کرے گا۔ یہ stdio ٹرانسپورٹ پر JSON-RPC پیغامات کے ذریعے مواصلت کرتا ہے۔

### مرحلہ 4: Inspector سے جانچ

آپ MCP Inspector کے ذریعے اپنے سرور کی جانچ کر سکتے ہیں:

1. Inspector شروع کریں: `npx @modelcontextprotocol/inspector@2.18.0 python server.py`
2. منتخب کریں **جدید** پروٹوکول دور اور اپنے سرور سے منسلک ہوں
3. اپنے بنائے ہوئے ٹولز آزمائیں

## اپنے stdio سرور کی ڈیبگنگ

### MCP Inspector استعمال کرنا

MCP Inspector، MCP سرورز کی ڈیبگنگ اور جانچ کے لیے ایک مفید ٹول ہے۔ اپنے stdio سرور کے ساتھ اسے استعمال کرنے کا طریقہ یہ ہے:

1. **Inspector چلائیں**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **جدید پروٹوکول موڈ منتخب کریں اور منسلک ہوں**, پھر اپنے سرور کی جانچ کریں:
   - سرور کی صلاحیتیں دیکھیں
   - مختلف پیرامیٹرز کے ساتھ ٹولز آزمائیں
   - JSON-RPC پیغامات کی نگرانی کریں
   - کنکشن کے مسائل ڈیبگ کریں

اگر آپ کی npm رجسٹری Inspector 2.18.0 فراہم نہیں کرتی، تو دیکھیں
[CLI سے سورس بنانے کا متبادل](../13-mcp-inspector/README.md#installation).

### VS Code استعمال کرنا

Inspector اپنا سرور پروسیس شروع کرتا ہے۔ VS Code کی الگ ڈیبگ لانچ
ایک مختلف پروسیس شروع کرتی ہے، اس لیے اس کے بریک پوائنٹس Inspector کے
سرور کو نہیں دیکھیں گے۔ stderr لاگز استعمال کریں یا کلائنٹ کے شروع کردہ
پروسیس سے ڈیبگر منسلک کریں۔

### ڈیبگنگ کے عام مشورے

- استعمال کریں `stderr` لاگنگ کے لیے — کبھی بھی `stdout` پر نہ لکھیں کیونکہ یہ MCP پیغامات کے لیے مختص ہے
- یقینی بنائیں کہ تمام JSON-RPC پیغامات نئی سطور سے جدا ہوں
- پیچیدہ فعالیت شامل کرنے سے پہلے سادہ ٹولز سے جانچ کریں
- پیغام کی شکلوں کی تصدیق کے لیے Inspector استعمال کریں

<!-- markdownlint-disable-next-line MD033 -->
<a id="consuming-your-stdio-server-in-vs-code"></a>

## اپنے stdio سرور کو Claude Desktop سے منسلک کریں

MCP stdio سرور بنانے کے بعد، آپ اسے Claude Desktop سے
ایک الگ میزبان کے طور پر منسلک کر سکتے ہیں، بشرطیکہ اس کا MCP کلائنٹ سرور کے پروٹوکول ورژن کو سپورٹ کرتا ہو۔
Copilot کے ساتھ VS Code کے لیے،
[VS Code کا سبق](../04-vscode/README.md) اس کے بجائے دیکھیں۔

### ترتیب

1. **ایک MCP سرور کا اندراج شامل کریں** میں `%APPDATA%\Claude\claude_desktop_config.json`
   (Windows) یا `~/Library/Application Support/Claude/claude_desktop_config.json`
   (Mac)۔ اگر فائل موجود نہ ہو تو اسے بنائیں، اور موجودہ اندراجات برقرار رکھیں۔
   مثالی راستے کی جگہ اپنے سرور کا مکمل راستہ درج کریں:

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

   مقرر کریں `command` اس Python ایگزیکیوٹیبل پر جو اس ماحول میں موجود ہے جہاں آپ نے
   سرور کے انحصارات انسٹال کیے ہیں۔ Windows کے راستوں میں بیک سلیشز کو
   کی صورت میں `\\` JSON میں ایسکیپ کریں۔

2. **Claude دوبارہ شروع کریں**: نئی سرور ترتیب لوڈ کرنے کے لیے Claude بند کرکے دوبارہ کھولیں۔

3. **کنکشن کی جانچ کریں**: Claude کے ساتھ گفتگو شروع کریں اور اپنے سرور کے ٹولز استعمال کرنے کی کوشش کریں:
   - کیا آپ greeting ٹول کے ذریعے مجھے سلام کر سکتے ہیں؟
   - 15 اور 27 کا مجموعہ نکالیں
   - سرور کی معلومات کیا ہیں؟

### TypeScript stdio سرور کی مثال

ریپوزٹری میں شامل [TypeScript حل](solution/typescript/README.md) ان چار ٹولز کو نافذ کرتا ہے۔ اس کا مکمل انٹری پوائنٹ یہ ہے:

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

### .NET stdio سرور کی مثال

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

## خلاصہ

اس تازہ کردہ سبق میں، آپ نے سیکھا کہ کیسے:

- موجودہ **stdio ٹرانسپورٹ استعمال کرتے ہوئے مقامی MCP سرور بنانا**
- متروک HTTP+SSE ٹرانسپورٹ کو stdio اور Streamable HTTP سے الگ پہچاننا
- ایسے ٹولز بنانا جنہیں MCP کلائنٹس کال کر سکیں
- MCP Inspector کے ذریعے اپنے سرور کی ڈیبگنگ کرنا
- اپنے stdio سرور کو VS Code اور Claude کے ساتھ مربوط کرنا

مقامی چائلڈ پروسیس کے لیے stdio، HTTP لسنر کھولنے سے بچاتا ہے۔ یہ
تصدیق، محفوظ ٹول ڈیزائن یا ریموٹ تعیناتیوں کے لیے جدید HTTP ٹرانسپورٹ کا
متبادل نہیں ہے۔


## مشق: اپنے stdio سرور کی جانچ

اب جب کہ آپ نے اپنا stdio سرور بنا لیا ہے، آئیے اس کی جانچ کریں تاکہ یقین ہو کہ یہ درست طور پر کام کرتا ہے۔

### پیشگی تقاضے

1. Inspector 2.18.0 کے لیے Node.js اور npm دستیاب ہوں۔
2. اپنے سرور کا کوڈ اس نام سے محفوظ کریں `server.py`.

### Inspector کے ذریعے جانچ

1. **اپنے سرور کے ساتھ Inspector شروع کریں**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **ویب انٹرفیس کھولیں**, جدید پروٹوکول موڈ منتخب کریں، اور منسلک ہوں۔

3. **ٹولز کی جانچ کریں**: 
   - آزمائیں `get_greeting` مختلف ناموں کے ساتھ ٹول
   - جانچیں `calculate_sum` مختلف اعداد کے ساتھ ٹول
   - کال کریں `get_server_info` سرور کا میٹا ڈیٹا دیکھنے کے لیے ٹول

4. **مواصلت کی نگرانی کریں**: Inspector کلائنٹ اور سرور کے درمیان تبادلہ ہونے والے JSON-RPC پیغامات دکھاتا ہے۔

### آپ کو کیا نظر آنا چاہیے

جب آپ کا سرور درست طور پر شروع ہو، تو آپ کو یہ نظر آنا چاہیے:
- Inspector میں سرور کی صلاحیتوں کی فہرست
- جانچ کے لیے دستیاب ٹولز
- JSON-RPC پیغامات کا کامیاب تبادلہ
- انٹرفیس میں دکھائے گئے ٹول کے جوابات

### عام مسائل اور ان کے حل

**سرور شروع نہیں ہوتا:**
- یقینی بنائیں کہ تمام انحصارات انسٹال ہیں: `pip install "mcp[cli]>=2.3.0,<3"`
- Python کے نحوی قواعد اور انڈینٹیشن کی تصدیق کریں
- کنسول میں خرابی کے پیغامات تلاش کریں

**ٹولز نظر نہیں آ رہے:**
- یقینی بنائیں کہ `@server.tool()` ڈیکوریٹرز موجود ہیں
- جانچیں کہ ٹول فنکشنز کی تعریف اس سے پہلے کی گئی ہے `main()`
- تصدیق کریں کہ سرور درست طور پر ترتیب دیا گیا ہے

**کنکشن کے مسائل:**
- یقینی بنائیں کہ سرور stdio ٹرانسپورٹ درست طور پر استعمال کر رہا ہے
- جانچیں کہ کوئی دوسرا پروسیس مداخلت نہیں کر رہا
- Inspector کمانڈ کے نحو کی تصدیق کریں

## اسائنمنٹ

اپنے سرور میں ایک مقامی ٹول شامل کریں اور مختلف ان پٹس کے ساتھ اس کی جانچ کریں۔ اگر آپ
کسی بیرونی API کو کال کرنے کا انتخاب کریں، تو حساس ڈیٹا بھیجنے سے گریز کریں اور اس کے
جواب کو ناقابلِ اعتماد سمجھیں۔
## حل

[حل](./solution/README.md) یہ کام کرنے والے کوڈ کے ساتھ ایک ممکنہ حل ہے۔

## اہم نکات

اس باب کے اہم نکات یہ ہیں:

- stdio ٹرانسپورٹ مقامی MCP سرورز کے لیے تجویز کردہ طریقۂ کار ہے۔
- stdio ٹرانسپورٹ، معیاری ان پٹ اور آؤٹ پٹ اسٹریمز کے ذریعے MCP سرورز اور کلائنٹس کے درمیان آسان مواصلت ممکن بناتی ہے۔
- آپ stdio سرورز کو براہِ راست استعمال کرنے کے لیے Inspector اور Visual Studio Code دونوں استعمال کر سکتے ہیں، جس سے ڈیبگنگ اور انضمام آسان ہو جاتا ہے۔

## اپنی سمجھ جانچیں

stdio سرور کو تشخیصی لاگز کہاں لکھنے چاہییں؟ stderr پر؛ stdout پر
کلائنٹ کو MCP پیغامات بھیجے جاتے ہیں۔

## نمونے 

- [Java کیلکولیٹر](../samples/java/calculator/README.md)
- [.NET کیلکولیٹر](../../../../03-GettingStarted/samples/csharp)
- [JavaScript کیلکولیٹر](../samples/javascript/README.md)
- [TypeScript کیلکولیٹر](../samples/typescript/README.md)
- [Python کیلکولیٹر](../../../../03-GettingStarted/samples/python) 

## اگلا کیا ہے

اب جب کہ آپ نے stdio ٹرانسپورٹ کے ساتھ MCP سرور بنانا سیکھ لیا ہے، آپ مزید اعلیٰ موضوعات کا مطالعہ کر سکتے ہیں:

- **اگلا**: [MCP کے ساتھ HTTP اسٹریمنگ (Streamable HTTP)](../06-http-streaming/README.md) - ریموٹ سرورز کے لیے دوسرے معاون ٹرانسپورٹ طریقۂ کار کے بارے میں جانیں
- **اعلیٰ درجے کا**: [MCP سکیورٹی کے بہترین طریقے](../../02-Security/README.md) - اپنے MCP سرورز میں سکیورٹی نافذ کریں
- **پروڈکشن**: [تعیناتی کی حکمتِ عملیاں](../09-deployment/README.md) - اپنے سرورز کو پروڈکشن استعمال کے لیے تعینات کریں

## اضافی وسائل

- [SSE](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - موجودہ specification
- [MCP SDK دستاویزات](https://github.com/modelcontextprotocol) - تمام زبانوں کے لیے SDK حوالہ جات
- [کمیونٹی کی مثالیں](../../06-CommunityContributions/README.md) - کمیونٹی کی جانب سے سرور کی مزید مثالیں

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->