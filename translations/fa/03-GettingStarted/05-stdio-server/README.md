# سرور MCP با انتقال stdio

این درس بر اساس [مشخصات MCP نسخه 2026-07-28 است](https://modelcontextprotocol.io/specification/2026-07-28).

**سطح:** مبتدی. **برآورد زمان:** ۴۵ تا ۹۰ دقیقه، بدون احتساب زمان راه‌اندازی.
**پیش‌نیاز:** [اولین سرور شما](../01-first-server/README.md).

**مسیر یادگیری:** [قبلی: VS Code](../04-vscode/README.md) |
[بعدی: Streamable HTTP](../06-http-streaming/README.md).

از **stdio** وقتی استفاده کنید که کلاینت یک فرایند سرور محلی را اجرا می‌کند. از
**Streamable HTTP** برای سروری جداگانه میزبانی‌شده، همراه با احراز هویت
و کنترل‌های امنیتی HTTP استفاده کنید. هیچ‌یک از این انتقال‌ها ذاتاً امن‌تر
یا سریع‌تر نیست؛ بر اساس مرز استقرار خود انتخاب کنید.

انتقال stdio پیام‌های MCP را از طریق ورودی و خروجی استاندارد فرایند فرزند منتقل می‌کند.
انتقال قدیمی HTTP+SSE منسوخ شده است؛ این موضوع به معنای منسوخ‌شدن
پاسخ‌های SSE در Streamable HTTP فعلی نیست.

## مرور کلی

این درس نحوه ساخت و استفاده از سرورهای MCP با انتقال stdio را پوشش می‌دهد.

## اهداف یادگیری

در پایان این درس، می‌توانید:

- یک سرور MCP با انتقال stdio بسازید.
- یک سرور MCP را با Inspector اشکال‌زدایی کنید.
- با استفاده از Visual Studio Code از یک سرور MCP استفاده کنید.
- برای فرایند محلی تحت مدیریت کلاینت، stdio و برای سرور میزبانی‌شده، HTTP را انتخاب کنید.


## انتقال stdio ــ نحوه کار

انتقال stdio یکی از دو انتقال استاندارد در مشخصات MCP است
`2026-07-28`. نحوه کار آن به این صورت است:

- **ارتباط ساده**: سرور پیام‌های JSON-RPC را از ورودی استاندارد می‌خواند (`stdin`) و پیام‌ها را به خروجی استاندارد می‌فرستد (`stdout`).
- **مبتنی بر فرایند**: کلاینت سرور MCP را به‌صورت یک زیرفرایند اجرا می‌کند.
- **قالب پیام**: پیام‌ها درخواست‌ها، اعلان‌ها یا پاسخ‌های مجزای JSON-RPC هستند که با خط جدید از هم جدا می‌شوند.
- **ثبت گزارش**: سرور می‌تواند رشته‌های UTF-8 را در جریان خطای استاندارد بنویسد (`stderr`) تا برای ثبت گزارش استفاده شوند.

### الزامات اصلی:
- پیام‌ها باید با خط جدید از هم جدا شوند و نباید شامل خط جدید درونی باشند
- سرور نباید هیچ چیزی در `stdout` بنویسد که پیام MCP معتبر نباشد
- کلاینت نباید هیچ چیزی برای ورودی `stdin` سرور بنویسد که پیام MCP معتبر نباشد

### TypeScript

مثال [TypeScript](#typescript-stdio-server-example) از شیوه جدید ارائه سرویس استفاده می‌کند
و نه از اتصال دست‌دهی قدیمی.

### Python

آزمایشگاه [Python](#step-1-create-a-basic-stdio-server) یک `MCPServer`
(به نام `FastMCP` در SDK نسخه ۱.x)ایجاد می‌کند، ابزارها را با دکوراتورها ثبت می‌کند و راه‌اندازی می‌کند
انتقال stdio را با `server.run(transport="stdio")`.

### .NET

این بخش انتقال را پیکربندی می‌کند؛ مثال کامل زیر همچنین
کلاس `Tools` را تعریف می‌کند.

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

برخلاف سرورهایی که از انتقال قدیمی HTTP+SSE استفاده می‌کنند، سرورهای stdio:

- به راه‌اندازی وب‌سرور یا نقاط پایانی HTTP نیاز ندارند
- توسط کلاینت به‌عنوان زیرفرایند اجرا می‌شوند
- از طریق جریان‌های stdin/و stdout ارتباط برقرار می‌کنند
- پیاده‌سازی و اشکال‌زدایی ساده‌تری دارند

## تمرین: ساخت سرور stdio

برای ساخت سرورمان، باید دو نکته را در نظر داشته باشیم:

- کلاینت سرور را به‌عنوان زیرفرایند اجرا می‌کند و از طریق stdin با آن ارتباط برقرار می‌کند/و stdout؛ بنابراین به وب‌سرور یا نقاط پایانی HTTP نیازی نیست.
- stdout برای پیام‌های JSON-RPC رزرو شده است؛ بنابراین همه گزارش‌ها باید در stderr نوشته شوند.

## آزمایشگاه: ساخت یک سرور ساده MCP با stdio

در این آزمایشگاه، یک سرور محلی stdio با ابزارهایی می‌سازید که کلاینت MCP بتواند آن‌ها را فراخوانی کند.

### پیش‌نیازها

- Python 3.10 یا نسخه جدیدتر
- SDK پایتون MCP: `pip install "mcp[cli]>=2.3.0,<3"`
- آشنایی مقدماتی با برنامه‌نویسی ناهمگام

## تفاوت‌های اصلی با رویکرد منسوخ SSE

در اینجا، رویکرد منسوخ به انتقال قدیمی HTTP+SSE اشاره دارد، نه قالب پاسخ
SSE که در Streamable HTTP استفاده می‌شود.

**انتقال stdio (استاندارد فعلی):**

- مدل زیرفرایند ساده ــ کلاینت سرور را به‌عنوان فرایند فرزند اجرا می‌کند
- ارتباط از طریق stdin/و stdout با پیام‌های JSON-RPC
- نیازی به راه‌اندازی سرور HTTP نیست
- برای فرایند سرور محلی، شنونده شبکه‌ای وجود ندارد
- اشکال‌زدایی و توسعه آسان‌تر است

**انتقال HTTP+SSE** (منسوخ‌شده از نسخه
[MCP 2025-03-26](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#backwards-compatibility)):

- به سرور HTTP با نقاط پایانی SSE نیاز داشت
- راه‌اندازی پیچیده‌تر با زیرساخت وب‌سرور
- ملاحظات امنیتی بیشتر برای نقاط پایانی HTTP
- اکنون در سناریوهای مبتنی بر وب، Streamable HTTP جایگزین آن شده است

### ساخت سرور با انتقال stdio

برای ساخت سرور stdio، باید:

1. **کتابخانه‌های موردنیاز را وارد کنیم** - به مؤلفه‌های سرور MCP و انتقال stdio نیاز داریم
2. **یک نمونه سرور ایجاد کنیم** - سرور را با قابلیت‌های آن تعریف کنیم
3. **ابزارها را تعریف کنیم** - قابلیت‌هایی را که می‌خواهیم ارائه دهیم اضافه کنیم
4. **انتقال را راه‌اندازی کنیم** - ارتباط stdio را پیکربندی کنیم
5. **سرور را اجرا کنیم** - سرور را راه‌اندازی کنیم و پیام‌ها را مدیریت کنیم

بیایید مرحله‌به‌مرحله آن را بسازیم:

### مرحله ۱: ساخت یک سرور پایه stdio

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

### مرحله ۲: افزودن ابزارهای بیشتر

این توابع را به `server.py` پیش از بخش `if __name__ == "__main__"`
اضافه کنید. در غیر این صورت، سرور پیش از ثبت آن‌ها اجرا می‌شود.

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

### مرحله ۳: اجرای سرور

کد را با نام `server.py` ذخیره کنید و آن را از خط فرمان اجرا کنید:

```bash
python server.py
```

سرور راه‌اندازی می‌شود و منتظر ورودی از stdin می‌ماند. ارتباط آن با استفاده از پیام‌های JSON-RPC روی انتقال stdio انجام می‌شود.

### مرحله ۴: آزمایش با Inspector

می‌توانید سرور خود را با MCP Inspector آزمایش کنید:

1. Inspector را راه‌اندازی کنید: `npx @modelcontextprotocol/inspector@2.18.0 python server.py`
2. گزینه **دوره پروتکل جدید** را انتخاب کنید و به سرور خود متصل شوید
3. ابزارهایی را که ساخته‌اید آزمایش کنید

## اشکال‌زدایی سرور stdio

### استفاده از MCP Inspector

MCP Inspector ابزاری ارزشمند برای اشکال‌زدایی و آزمایش سرورهای MCP است. در ادامه نحوه استفاده از آن با سرور stdio آمده است:

1. **Inspector را اجرا کنید**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **حالت پروتکل جدید را انتخاب و متصل شوید**, سپس سرور خود را آزمایش کنید:
   - قابلیت‌های سرور را مشاهده کنید
   - ابزارها را با پارامترهای مختلف آزمایش کنید
   - پیام‌های JSON-RPC را پایش کنید
   - مشکلات اتصال را اشکال‌زدایی کنید

اگر رجیستری npm شما Inspector 2.18.0 را ارائه نمی‌دهد، به
[روش جایگزین ساخت از کد منبع CLI](../13-mcp-inspector/README.md#installation).

### استفاده کنید

Inspector فرایند سرور خودش را اجرا می‌کند. اجرای اشکال‌زدایی جداگانه در VS Code
فرایند دیگری را آغاز می‌کند؛ بنابراین نقاط توقف آن، سرور Inspector را
پایش نخواهند کرد. از گزارش‌های stderr استفاده کنید یا به فرایندی که توسط
کلاینت اجرا شده است، اشکال‌زدا متصل کنید.

### نکته‌های رایج اشکال‌زدایی

- از `stderr` برای ثبت گزارش استفاده کنید؛ هرگز در `stdout` ننویسید، چون برای پیام‌های MCP رزرو شده است
- مطمئن شوید همه پیام‌های JSON-RPC با خط جدید از هم جدا شده‌اند
- پیش از افزودن قابلیت‌های پیچیده، ابتدا ابزارهای ساده را آزمایش کنید
- برای بررسی قالب پیام‌ها از Inspector استفاده کنید

<!-- markdownlint-disable-next-line MD033 -->
<a id="consuming-your-stdio-server-in-vs-code"></a>

## سرور stdio خود را به Claude Desktop متصل کنید

پس از ساخت سرور stdio مربوط به MCP، می‌توانید آن را به Claude Desktop
به‌عنوان میزبانی جداگانه متصل کنید، به شرطی که کلاینت MCP آن از نسخه پروتکل سرور پشتیبانی کند.
برای VS Code همراه Copilot، از
[درس VS Code](../04-vscode/README.md) پیروی کنید.

### پیکربندی

1. **یک ورودی سرور MCP اضافه کنید** به `%APPDATA%\Claude\claude_desktop_config.json`
   (Windows) یا `~/Library/Application Support/Claude/claude_desktop_config.json`
   (Mac)اضافه کنید. اگر فایل وجود ندارد، آن را بسازید و ورودی‌های موجود را حفظ کنید.
   مسیر نمونه را با مسیر مطلق سرور خود جایگزین کنید:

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

   مقدار `command` را روی فایل اجرایی Python در محیطی تنظیم کنید که
   وابستگی‌های سرور را در آن نصب کرده‌اید. در مسیرهای Windows، بک‌اسلش‌ها را
   به‌شکل `\\` در JSON درآورید.

2. **Claude را راه‌اندازی مجدد کنید**: Claude را ببندید و دوباره باز کنید تا پیکربندی جدید سرور بارگذاری شود.

3. **اتصال را آزمایش کنید**: گفت‌وگویی را با Claude آغاز کنید و استفاده از ابزارهای سرورتان را امتحان کنید:
   - «می‌توانی با استفاده از ابزار greeting به من سلام کنی؟»
   - «مجموع ۱۵ و ۲۷ را حساب کن»
   - «اطلاعات سرور چیست؟»

### نمونه سرور stdio با TypeScript

راه‌حل موجود در مخزن [TypeScript](solution/typescript/README.md) این چهار ابزار را پیاده‌سازی می‌کند. نقطه ورود کامل آن چنین است:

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

### نمونه سرور stdio با .NET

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

## خلاصه

در این درس به‌روزشده، یاد گرفتید که چگونه:

- سرورهای محلی MCP را با انتقال فعلی **stdio**
- انتقال منسوخ HTTP+SSE را از stdio و Streamable HTTP تشخیص دهید
- ابزارهایی بسازید که کلاینت‌های MCP بتوانند فراخوانی کنند
- با MCP Inspector سرور خود را اشکال‌زدایی کنید
- سرور stdio خود را با VS Code و Claude یکپارچه کنید

stdio از بازکردن شنونده HTTP برای یک فرایند فرزند محلی جلوگیری می‌کند. این انتقال
جایگزین مجوزدهی، طراحی ایمن ابزار یا انتقال مدرن HTTP برای استقرارهای
راه‌دور نمی‌شود.


## تمرین: آزمایش سرور stdio

حالا که سرور stdio خود را ساخته‌اید، بیایید آن را آزمایش کنیم تا مطمئن شویم درست کار می‌کند.

### پیش‌نیازها

1. Node.js و npm را برای Inspector 2.18.0 در دسترس داشته باشید.
2. کد سرور خود را با نام ذخیره کنید `server.py`.

### آزمایش با Inspector

1. **Inspector را همراه با سرور خود راه‌اندازی کنید**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **رابط وب را باز کنید**, حالت پروتکل جدید را انتخاب کنید و متصل شوید.

3. **ابزارها را آزمایش کنید**: 
   - ابزار `get_greeting` را با نام‌های مختلف امتحان کنید
   - ابزار `calculate_sum` را با اعداد گوناگون آزمایش کنید
   - ابزار `get_server_info` را فراخوانی کنید تا فراداده‌های سرور را ببینید

4. **ارتباط را پایش کنید**: Inspector پیام‌های JSON-RPC ردوبدل‌شده بین کلاینت و سرور را نشان می‌دهد.

### آنچه باید ببینید

وقتی سرور به‌درستی راه‌اندازی شود، باید موارد زیر را ببینید:
- قابلیت‌های سرور که در Inspector فهرست شده‌اند
- ابزارهای آماده آزمایش
- تبادل موفق پیام‌های JSON-RPC
- پاسخ ابزارها که در رابط نمایش داده می‌شوند

### مشکلات رایج و راه‌حل‌ها

**سرور راه‌اندازی نمی‌شود:**
- بررسی کنید که همه وابستگی‌ها نصب شده باشند: `pip install "mcp[cli]>=2.3.0,<3"`
- نحو و تورفتگی Python را بررسی کنید
- به دنبال پیام‌های خطا در کنسول بگردید

**ابزارها نمایش داده نمی‌شوند:**
- مطمئن شوید دکوراتورهای `@server.tool()` وجود دارند
- بررسی کنید که توابع ابزار پیش از `main()`
- تعریف شده باشند و پیکربندی سرور را بررسی کنید

**مشکلات اتصال:**
- مطمئن شوید سرور از انتقال stdio به‌درستی استفاده می‌کند
- بررسی کنید که فرایند دیگری تداخلی ایجاد نمی‌کند
- نحو فرمان Inspector را بررسی کنید

## تکلیف

یک ابزار محلی به سرور خود اضافه کنید و آن را با چند ورودی آزمایش کنید. اگر
تصمیم گرفتید یک API خارجی را فراخوانی کنید، از ارسال داده‌های حساس خودداری کنید و با پاسخ آن
به‌عنوان داده‌ای غیرقابل‌اعتماد برخورد کنید.
## راه‌حل

[راه‌حل](./solution/README.md) در اینجا یک راه‌حل احتمالی همراه با کد اجرایی آمده است.

## نکات کلیدی

نکات کلیدی این فصل عبارت‌اند از:

- انتقال stdio سازوکار پیشنهادی برای سرورهای محلی MCP است.
- انتقال stdio با استفاده از جریان‌های ورودی و خروجی استاندارد، ارتباطی بی‌وقفه میان سرورها و کلاینت‌های MCP فراهم می‌کند.
- می‌توانید مستقیماً با Inspector و Visual Studio Code از سرورهای stdio استفاده کنید؛ در نتیجه اشکال‌زدایی و یکپارچه‌سازی آسان است.

## دانسته‌های خود را بیازمایید

سرور stdio باید گزارش‌های تشخیصی را کجا بنویسد؟ از stderr استفاده کنید؛ stdout حامل
پیام‌های MCP برای کلاینت است.

## نمونه‌ها 

- [ماشین‌حساب Java](../samples/java/calculator/README.md)
- [ماشین‌حساب .NET](../../../../03-GettingStarted/samples/csharp)
- [ماشین‌حساب JavaScript](../samples/javascript/README.md)
- [ماشین‌حساب TypeScript](../samples/typescript/README.md)
- [ماشین‌حساب Python](../../../../03-GettingStarted/samples/python) 

## گام بعدی

حالا که ساخت سرورهای MCP با انتقال stdio را آموخته‌اید، می‌توانید موضوعات پیشرفته‌تری را بررسی کنید:

- **بعدی**: [پخش جریانی HTTP با MCP (Streamable HTTP)](../06-http-streaming/README.md) - درباره سازوکار انتقال پشتیبانی‌شده دیگر برای سرورهای راه‌دور بیاموزید
- **پیشرفته**: [بهترین شیوه‌های امنیت MCP](../../02-Security/README.md) - امنیت را در سرورهای MCP خود پیاده‌سازی کنید
- **محیط عملیاتی**: [راهبردهای استقرار](../09-deployment/README.md) - سرورهای خود را برای استفاده عملیاتی مستقر کنید

## منابع بیشتر

- [SSE](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- [مشخصات MCP نسخه 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - مشخصات فعلی
- [مستندات SDK مربوط به MCP](https://github.com/modelcontextprotocol) - مرجع SDK برای همه زبان‌ها
- [نمونه‌های جامعه](../../06-CommunityContributions/README.md) - نمونه‌های بیشتر سرور از جامعه

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->