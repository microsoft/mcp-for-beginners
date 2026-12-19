# HTTP جریانی با پروتکل Model Context Protocol (MCP)

این درس بر اساس [مشخصات MCP نسخهٔ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**سطح:** مبتدی. **زمان تقریبی:** ۴۵ تا ۹۰ دقیقه، بدون احتساب راه‌اندازی.
**پیش‌نیاز:** [انتقال stdio](../05-stdio-server/README.md) و
آشنایی مقدماتی با HTTP.

**مسیر یادگیری:** [قبلی: انتقال stdio](../05-stdio-server/README.md) |
[بعدی: MCP Inspector](../13-mcp-inspector/README.md).

در این درس با جریان‌سازی از طریق Streamable HTTP آشنا می‌شوید. نمونه‌های محلی از
HTTP روی loopback استفاده می‌کنند؛ استقرار راه‌دور به HTTPS و مجوزدهی مناسب
و کنترل‌های شبکه نیاز دارد. با انتقال‌ها، اعلان‌های پیشرفت و
مهاجرت از انتقال قدیمی‌تر HTTP+SSE آشنا می‌شوید.

## آنچه یاد می‌گیرید

- برای استقرار، بین stdio و Streamable HTTP انتخاب کنید.
- اعلان‌های پیشرفتِ محدود به درخواست را توضیح دهید.
- یک نمونهٔ HTTP محلی اجرا کنید و کنترل‌های لازم برای استقرار راه‌دور را مشخص کنید.

> [!NOTE]
> راهکارهای موجود در مخزن بر اساس **مشخصات MCP `2026-07-28`**.
> درخواست‌های فعلی Streamable HTTP خودبسنده هستند
> درخواست‌های POST به همراه `MCP-Protocol-Version` و `Mcp-Method` سرآیندها، به‌علاوهٔ
> `Mcp-Name` در صورت نیاز. پیش از استفاده از این نمونه‌ها در پیاده‌سازی جدید،
> [تغییرات MCP: مشخصات 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md)
> را ببینید.

## سازوکارهای انتقال و جریان‌سازی در MCP

این بخش سازوکارهای انتقال مختلف موجود در MCP و نقش آن‌ها را در فراهم‌کردن قابلیت‌های جریان‌سازی برای ارتباط بلادرنگ بین کلاینت‌ها و سرورها بررسی می‌کند.

### سازوکار انتقال چیست؟

سازوکار انتقال مشخص می‌کند که داده‌ها چگونه بین کلاینت و سرور مبادله شوند. MCP برای محیط‌ها و نیازمندی‌های مختلف از چند نوع انتقال پشتیبانی می‌کند:

- **stdio**: ورودی استاندارد/و خروجی استاندارد، مناسب ابزارهای محلی و مبتنی بر CLI. ساده است، اما برای وب یا ابر مناسب نیست.
- **HTTP+SSE**: انتقال راه‌دور قدیمی که در MCP منسوخ شده است `2025-03-26`
    و Streamable HTTP جایگزین آن شده است. در پیاده‌سازی‌های جدید از آن استفاده نکنید.
- **Streamable HTTP**: انتقال جریان‌سازی مدرن مبتنی بر HTTP که از اعلان‌ها پشتیبانی می‌کند و مقیاس‌پذیری بهتری دارد. برای بیشتر سناریوهای تولید و ابری توصیه می‌شود.

### جدول مقایسه

برای درک تفاوت‌های این سازوکارهای انتقال، جدول مقایسهٔ زیر را ببینید:

| انتقال | وضعیت | اعلان‌ها | کاربرد معمول |
|---|---|---|---|
| stdio | فعلی | بله | زیرپردازه‌های محلی |
| HTTP+SSE | منسوخ | بله | پیاده‌سازی‌های راه‌دور قدیمی |
| Streamable HTTP | فعلی | بله | سرورهای راه‌دور و ابری |

> **نکته:** انتخاب انتقال مناسب بر عملکرد، مقیاس‌پذیری و تجربهٔ کاربری تأثیر می‌گذارد. **Streamable HTTP** برای برنامه‌های مدرن، مقیاس‌پذیر و آمادهٔ استفاده در ابر توصیه می‌شود.

انتقال‌های استاندارد عبارت‌اند از stdio و Streamable HTTP. HTTP+SSE فقط در
نمونه‌های قدیمی‌تر دیده می‌شود.

## جریان‌سازی: مفاهیم و انگیزه

درک مفاهیم بنیادی و انگیزه‌های جریان‌سازی برای پیاده‌سازی سیستم‌های ارتباط بلادرنگ مؤثر ضروری است.

**جریان‌سازی** روشی در برنامه‌نویسی شبکه است که داده‌ها را به‌جای منتظرماندن تا آماده‌شدن کل پاسخ، در قطعه‌های کوچک و قابل‌مدیریت یا به‌صورت دنباله‌ای از رویدادها ارسال و دریافت می‌کند. این روش به‌ویژه برای موارد زیر مفید است:

- فایل‌ها یا مجموعه‌داده‌های بزرگ.
- به‌روزرسانی‌های بلادرنگ (برای مثال، گفت‌وگو و نوارهای پیشرفت).
- محاسبات طولانی‌مدتی که می‌خواهید کاربر را در جریان آن‌ها نگه دارید.

در ادامه، نکات اصلی جریان‌سازی را به‌طور کلی می‌بینید:

- داده‌ها به‌تدریج تحویل داده می‌شوند، نه یک‌باره.
- کلاینت می‌تواند داده‌ها را هم‌زمان با رسیدن پردازش کند.
- تأخیر ادراک‌شده را کاهش می‌دهد و تجربهٔ کاربری را بهبود می‌بخشد.

### چرا از جریان‌سازی استفاده کنیم؟

دلایل استفاده از جریان‌سازی عبارت‌اند از:

- کاربران بلافاصله بازخورد دریافت می‌کنند، نه فقط در پایان
- برنامه‌های بلادرنگ و رابط‌های کاربری واکنش‌گرا را ممکن می‌کند
- استفادهٔ بهینه‌تر از منابع شبکه و محاسبات

### نمونه: جریان‌سازی فعلی MCP و HTTP عمومی

نمونهٔ Python از MCP فعلی استفاده می‌کند. مقایسهٔ کوتاه Java WebFlux
در ادامه، HTTP عمومی است، **نه پیاده‌سازی MCP**: نقطهٔ پایانی GET آن
کشف، ابزارها یا فرادادهٔ درخواست را پیاده‌سازی نمی‌کند. برای پیاده‌سازی‌های کامل و فعلی MCP در
Java، از راهنمای [سرور و کلاینت](solution/java/README.md),
استفاده کنید؛ این راهنما هنگام `calculate` فراخوانی ابزار، پیشرفت را گزارش می‌کند.

#### Python

**سرور (Python با استفاده از برنامهٔ رسمی MCP برای HTTP):**

```python
"""Stateless MCP Streamable HTTP with request-scoped progress."""

import asyncio

from mcp.server import MCPServer
from mcp.server.mcpserver import Context
from mcp.server.transport_security import TransportSecuritySettings

mcp = MCPServer("File processing")
security = TransportSecuritySettings(
    enable_dns_rebinding_protection=True,
    allowed_hosts=["127.0.0.1:*", "localhost:*"],
    allowed_origins=["http://127.0.0.1:*", "http://localhost:*"],
)


@mcp.tool()
async def process_files(message: str, ctx: Context) -> dict[str, object]:
    """Simulate processing three files and stream increasing progress."""
    files = [f"file_{index}.txt" for index in range(1, 4)]
    for completed, name in enumerate(files, 1):
        await asyncio.sleep(0.05)
        await ctx.report_progress(completed, total=len(files), message=f"Processed {name}")
    return {"files": files, "message": message}


app = mcp.streamable_http_app(
    stateless_http=True, transport_security=security, host="127.0.0.1",
)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8000)
```

**کلاینت (Python با استفاده از کلاینت رسمی MCP):**

```python
"""Consume MCP progress on the POST response, without a legacy GET stream."""

import asyncio

from mcp import Client
from mcp.types import DiscoverResult


async def show_progress(progress: float, total: float | None, message: str | None) -> None:
    print(f"{progress}/{total}: {message}")


async def main() -> None:
    async with Client("http://127.0.0.1:8000/mcp", mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        result = await client.call_tool(
            "process_files", {"message": "hello"}, progress_callback=show_progress,
        )
        if result.is_error:
            raise RuntimeError(str(result.content))
        print(result.structured_content)


if __name__ == "__main__":
    asyncio.run(main())
```

سرور پیش از بازگرداندن یک نتیجهٔ کامل برای ابزار، سه اعلان پیشرفت گزارش می‌کند.
SDK جریان پاسخ POST را مدیریت می‌کند و پیشرفت را به فراخوانی مربوط پیوند می‌دهد.
برای این کار نیازی به `requests` یا وابستگی به FastAPI نیست.

#### Java

**سرور (Java با استفاده از Spring Boot و Server-Sent Events):**

```java
@RestController
public class CalculatorController {

    @GetMapping(value = "/calculate", produces = MediaType.TEXT_EVENT_STREAM_VALUE)
    public Flux<ServerSentEvent<String>> calculate(@RequestParam double a,
                                                   @RequestParam double b,
                                                   @RequestParam String op) {
        
        double result;
        switch (op) {
            case "add": result = a + b; break;
            case "sub": result = a - b; break;
            case "mul": result = a * b; break;
            case "div": result = b != 0 ? a / b : Double.NaN; break;
            default: result = Double.NaN;
        }

        return Flux.<ServerSentEvent<String>>just(
                    ServerSentEvent.<String>builder()
                        .event("info")
                        .data("Calculating: " + a + " " + op + " " + b)
                        .build(),
                    ServerSentEvent.<String>builder()
                        .event("result")
                        .data(String.valueOf(result))
                        .build()
                )
                .delayElements(Duration.ofSeconds(1));
    }
}
```

**کلاینت (Java با استفاده از Spring WebFlux WebClient):**

```java
@SpringBootApplication
public class CalculatorClientApplication implements CommandLineRunner {

    private final WebClient client = WebClient.builder()
            .baseUrl("http://localhost:8080")
            .build();

    @Override
    public void run(String... args) {
        client.get()
                .uri(uriBuilder -> uriBuilder
                        .path("/calculate")
                        .queryParam("a", 7)
                        .queryParam("b", 5)
                        .queryParam("op", "mul")
                        .build())
                .accept(MediaType.TEXT_EVENT_STREAM)
                .retrieve()
                .bodyToFlux(String.class)
                .doOnNext(System.out::println)
                .blockLast();
    }
}
```

**نکات پیاده‌سازی Java:**

- از پشتهٔ واکنشی Spring Boot به همراه `Flux` برای جریان‌سازی استفاده می‌کند
- `ServerSentEvent` جریان رویدادهای ساختاریافته را با نوع رویدادهای
- `WebClient` فراهم می‌کند `bodyToFlux()` مصرف واکنشی جریان‌سازی را ممکن می‌کند
- `delayElements()` زمان پردازش بین رویدادها را شبیه‌سازی می‌کند
- رویدادها می‌توانند از نوع‌های (`info`, `result`) باشند تا کلاینت بتواند آن‌ها را بهتر مدیریت کند

### مقایسه: جریان‌سازی کلاسیک در برابر جریان‌سازی MCP

تفاوت‌های جریان‌سازی به شیوهٔ «کلاسیک» و شیوهٔ MCP را می‌توان به این صورت نشان داد:

| ویژگی                | جریان‌سازی کلاسیک HTTP         | جریان‌سازی MCP (اعلان‌ها)      |
|------------------------|-------------------------------|-------------------------------------|
| پاسخ اصلی          | قطعه‌بندی‌شده                       | یک پاسخ در پایان                      |
| به‌روزرسانی‌های پیشرفت       | به‌صورت قطعه‌های داده ارسال می‌شوند           | به‌صورت اعلان ارسال می‌شوند               |
| نیازمندی‌های کلاینت    | باید جریان را پردازش کند           | فراخوانی بازخورد پیشرفت SDK برای هر درخواست      |
| مورد استفاده               | فایل‌های بزرگ، جریان توکن‌های هوش مصنوعی | پیشرفت محدود به درخواست             |

### توصیه‌ها

بر اساس قرارداد کلاینت، بین یک نقطهٔ پایانی عمومی HTTP، مانند نمونهٔ `/calculate`
مقایسهٔ Java، و MCP انتخاب کنید. نقطهٔ پایانی عمومی ممکن است برای
جریان‌های دادهٔ ساده مناسب باشد؛ اعلان‌های پیشرفت MCP به گزارش وضعیت
فراخوانی‌های طولانی‌مدت ابزار کمک می‌کنند و در عین حال نتیجهٔ نهایی را جدا نگه می‌دارند.

## جریان‌سازی در MCP

در MCP، پاسخ نهایی ابزار همچنان یک نتیجهٔ کامل JSON-RPC است.
هنگام اجرای یک درخواست، جریان پاسخ آن می‌تواند حامل
`notifications/progress` پیام‌هایی باشد که با توکن پیشرفت همان درخواست مرتبط‌اند.

### نحوهٔ کار

نتیجهٔ اصلی همچنان به‌صورت یک پاسخ واحد ارسال می‌شود. بااین‌حال، هنگام پردازش می‌توان اعلان‌ها را به‌صورت پیام‌های جداگانه فرستاد و کلاینت را به‌روز نگه داشت. کلاینت باید بتواند این اعلان‌ها را دریافت و نمایش دهد.

### تمرین: دریافت پیشرفتِ محدود به درخواست

سرور محلی [Python را اجرا کنید](./solution/python/README.md). این کلاینت
از ابزار موجود در مخزن استفاده می‌کند، `process_files` نه با این فرض که یک سرویس میزبانی‌شدهٔ خارجی از مشخصات فعلی پشتیبانی می‌کند. هیچ داده‌ای از loopback خارج نمی‌شود.
با CPython 3.13.17 و پس از فعال‌کردن محیط مجازی، SDK را نصب کنید:

این را با نام

```sh
python -m pip install "mcp==2.3.0"
```

ذخیره کنید `progress_client.py` و اجرا کنید `python progress_client.py`:

```python
"""Consume MCP progress on the POST response, without a legacy GET stream."""

import asyncio

from mcp import Client
from mcp.types import DiscoverResult


async def show_progress(progress: float, total: float | None, message: str | None) -> None:
    print(f"{progress}/{total}: {message}")


async def main() -> None:
    async with Client("http://127.0.0.1:8000/mcp", mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        result = await client.call_tool(
            "process_files", {"message": "hello"}, progress_callback=show_progress,
        )
        if result.is_error:
            raise RuntimeError(str(result.content))
        print(result.structured_content)


if __name__ == "__main__":
    asyncio.run(main())
```

انتظار می‌رود سه به‌روزرسانی پیشرفتِ افزایشی و سپس نتیجهٔ کامل فایل را ببینید.
این اسکریپت بررسی می‌کند `is_error` زیرا ممکن است ابزار حتی در صورت موفقیت HTTP هم با شکست روبه‌رو شود.
پیشرفت به همین پاسخ POST تعلق دارد؛ نیازی به نشست پروتکلی پایدار،
جریان مستقل GET یا شناسهٔ نشست نیست.

## اعلان چیست؟

گفتیم «اعلان»؛ این واژه در بافت MCP چه معنایی دارد؟

اعلان پیامی از نوع JSON-RPC است که `id` ندارد و
پاسخی دریافت نمی‌کند. MCP از اعلان‌ها برای پیشرفت، لغو و
رویدادهای یک‌طرفهٔ دیگر استفاده می‌کند.

MCP `2026-07-28` دست‌دهی آغازین یا
`notifications/initialized`ندارد. SDK فرادادهٔ درخواست را مستقل از هم
در هر عملیات ارسال می‌کند.

اعلان در قالب پیام JSON به این شکل است:

```json
{
  "jsonrpc": "2.0",
  "method": "notifications/progress",
  "params": {
    "progressToken": "request-42",
    "progress": 1,
    "total": 3,
    "message": "Processed file 1"
  }
}
```

کلاینت توکن پیشرفت را در فرادادهٔ درخواست آغازکننده قرار می‌دهد.
به‌جای ساخت دستی توکن‌ها، از فراخوانی‌های بازخورد پیشرفت SDK استفاده کنید.
پیشرفت یک کانال خارج از باند نیست؛ به درخواست فعال تعلق دارد.
برای عیب‌یابی، از stderr در stdio یا ابزارهای مشاهده‌پذیری ساختاریافته مانند
OpenTelemetry استفاده کنید، نه قابلیت ثبت گزارش پروتکلیِ منسوخ‌شده.

## پیاده‌سازی اعلان‌ها در MCP

برای پیاده‌سازی اعلان‌ها در MCP باید هم سمت سرور و هم سمت کلاینت را برای مدیریت به‌روزرسانی‌های بلادرنگ آماده کنید. این کار به برنامه اجازه می‌دهد هنگام عملیات طولانی‌مدت، بازخورد فوری به کاربران ارائه دهد.

### سمت سرور: ارسال اعلان‌ها

ابتدا از سمت سرور شروع کنیم. در MCP، ابزارهایی تعریف می‌کنید که هنگام پردازش درخواست‌ها بتوانند اعلان بفرستند. سرور از شیء زمینه استفاده می‌کند (که معمولاً `ctx`) برای ارسال پیام به کلاینت به کار می‌رود.

#### Python

```python
from mcp.server.mcpserver import Context

@mcp.tool()
async def process_files(message: str, ctx: Context) -> dict[str, object]:
    """Simulate processing three files and stream increasing progress."""
    files = [f"file_{index}.txt" for index in range(1, 4)]
    for completed, name in enumerate(files, 1):
        await asyncio.sleep(0.05)
        await ctx.report_progress(completed, total=len(files), message=f"Processed {name}")
    return {"files": files, "message": message}
```

ابزار `process_files` هنگام پردازش فایل‌ها، پیشرفت را گزارش می‌کند.
`ctx.report_progress(...)` ارسال می‌کند `notifications/progress`؛ از فراخوانی بازخورد ثبت گزارش منسوخ‌شده استفاده نمی‌کند.
جریان‌سازی پاسخ HTTP را برای پیشرفت فعال نگه دارید و هنگام فراخوانی ابزار، یک

فراهم کنید. سرور موجود در مخزن به این صورت اجرا می‌شود:
`progress_callback` .NET

```python
# app was built with stateless_http=True and Host/Origin checks.
import uvicorn
uvicorn.run(app, host="127.0.0.1", port=8000)
```

#### در این نمونهٔ .NET، ابزار

```csharp
using System.ComponentModel;
using ModelContextProtocol;
using ModelContextProtocol.Server;

[McpServerToolType]
public sealed class FileTools
{
    [McpServerTool, Description("A tool that sends progress notifications")]
    public static async Task<string> ProcessFiles(
        string message,
        IProgress<ProgressNotificationValue> progress,
        CancellationToken cancellationToken)
    {
        for (int i = 1; i <= 3; i++)
        {
            progress.Report(new ProgressNotificationValue
            {
                Progress = i,
                Total = 3,
                Message = $"Processing file {i}/3..."
            });
            await Task.Delay(500, cancellationToken);
        }

        return $"Done: {message}";
    }
}
```

با ویژگی `ProcessFiles` علامت‌گذاری شده و هنگام پردازش هر فایل، سه اعلان پیشرفت برای کلاینت می‌فرستد. SDK پارامتر `[McpServerTool]` را به‌طور خودکار تزریق می‌کند `IProgress<ProgressNotificationValue>` این پارامتر در طرح‌وارهٔ ورودی ابزار دیده نمی‌شود (و هر فراخوانی)یک پیام `progress.Report(...)` برای کلاینت ارسال می‌کند. `notifications/progress` برای فعال‌کردن اعلان‌ها در سرور MCP مبتنی بر .NET، مطمئن شوید از انتقال Streamable HTTP در بستهٔ

استفاده می‌کنید: `ModelContextProtocol.AspNetCore` سمت کلاینت: دریافت اعلان‌ها

```csharp
var builder = WebApplication.CreateBuilder(args);
builder.Configuration["AllowedHosts"] = "localhost;127.0.0.1;[::1]";
builder.WebHost.UseUrls("http://127.0.0.1:5000");

builder.Services
    .AddMcpServer()
    .WithHttpTransport(options => options.Stateless = true)
    .WithTools<FileTools>();

var app = builder.Build();
app.Use(async (context, next) =>
{
    var origin = context.Request.Headers.Origin;
    if (origin.Count > 0 &&
        (origin.Count != 1 || !string.Equals(origin[0],
            $"{context.Request.Scheme}://{context.Request.Host}", StringComparison.OrdinalIgnoreCase)))
    {
        context.Response.StatusCode = StatusCodes.Status403Forbidden;
        return;
    }
    await next(context);
});
app.MapMcp("/mcp");
app.Run();
```

### کلاینت باید یک گردانندهٔ پیام پیاده‌سازی کند تا اعلان‌ها را هنگام رسیدن پردازش و نمایش دهد.

Python

#### در کلاینت تمرین

، [پیشرفت فراخوانی را مدیریت می‌کند. کشف صریح روی سیم، قابلیت‌های سرور را پیش از](#exercise-consume-request-scoped-progress),
`show_progress` نصب می‌کند؛ SDK به‌روزرسانی‌ها را به
درخواست آغازکننده پیوند می‌دهد. `call_tool`.NET
در این نمونهٔ .NET، کلاینت یک گردانندهٔ

#### به

```csharp
using ModelContextProtocol;
using ModelContextProtocol.Client;
using ModelContextProtocol.Protocol;

var transport = new HttpClientTransport(new()
{
    Endpoint = new Uri("http://127.0.0.1:5000/mcp")
});

await using var client = await McpClient.CreateAsync(transport,
    new McpClientOptions { ProtocolVersion = "2026-07-28" });

// Handle progress notifications as they arrive
var progress = new Progress<ProgressNotificationValue>(p =>
    Console.WriteLine($"NOTIFICATION: {p.Progress}/{p.Total} {p.Message}"));

var result = await client.CallToolAsync(
    "process_files",
    new Dictionary<string, object?> { ["message"] = "hello" },
    progress);

Console.WriteLine(result.Content.OfType<TextContentBlock>().First().Text);
```

می‌دهد. SDK توکن پیشرفت را به درخواست متصل می‌کند `IProgress<ProgressNotificationValue>`
و پیام‌های `CallToolAsync`منطبق را به آن گرداننده هدایت می‌کند.
زمان‌بندی فراخوانی می‌تواند بر زمان نمایش خروجی تأثیر بگذارد. برای نوع‌های دیگر اعلان، `notifications/progress` می‌توانید یک گرداننده با
ثبت کنید.
برای Streamable HTTP، جریان‌سازی پاسخ را فعال نگه دارید و در درخواست، یک فراخوانی بازخورد پیشرفت فراهم کنید. `client.RegisterNotificationHandler(...)`.

stdio نیز از اعلان‌ها پشتیبانی می‌کند.
اعلان‌های پیشرفت و سناریوها

## این بخش مفهوم اعلان‌های پیشرفت در MCP، اهمیت آن‌ها و نحوهٔ پیاده‌سازی‌شان با Streamable HTTP را توضیح می‌دهد. همچنین تمرینی عملی برای تقویت درک شما ارائه شده است.

اعلان‌های پیشرفت پیام‌های بلادرنگی هستند که هنگام عملیات طولانی‌مدت از سرور به کلاینت فرستاده می‌شوند. سرور به‌جای آنکه منتظر بماند تا کل فرایند تمام شود، کلاینت را از وضعیت فعلی آگاه می‌کند. این کار شفافیت و تجربهٔ کاربری را بهبود می‌دهد و عیب‌یابی را آسان‌تر می‌کند.

نمونه

**نحوهٔ پیاده‌سازی اعلان‌های پیشرفت:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### روش پیاده‌سازی اعلان‌های پیشرفت در MCP به این صورت است:

در سرور

- **از:** برای هر مورد هنگام پردازش استفاده کنید `ctx.report_progress(progress, total, message)` و این کار را پیش از بازگرداندن نتیجهٔ نهایی انجام دهید.
  در کلاینت
- **یک گردانندهٔ پیام پیاده‌سازی کنید که اعلان‌ها را هنگام رسیدن دریافت و نمایش دهد. این گرداننده اعلان‌ها را از نتیجهٔ نهایی متمایز می‌کند.:** تمرین

پیاده‌سازی کامل کلاینت Python را در بر دارد و به سرور آن پیوند می‌دهد. [ملاحظات امنیتی](#exercise-consume-request-scoped-progress) امنیت باید در پیاده‌سازی هر سروری اولویت اصلی باشد، به‌ویژه هنگام استفاده از انتقال‌های مبتنی بر HTTP مانند Streamable HTTP در MCP.
هنگام پیاده‌سازی سرورهای MCP با انتقال‌های مبتنی بر HTTP، امنیت به مسئله‌ای بسیار مهم تبدیل می‌شود که مستلزم توجه دقیق به بردارهای حمله و سازوکارهای حفاظتی گوناگون است.

## مرور کلی

امنیت برای در معرض دسترس قرار دادن سرورهای MCP از طریق HTTP حیاتی است. Streamable HTTP سطح‌های حملهٔ جدیدی ایجاد می‌کند و به پیکربندی دقیق نیاز دارد.

در ادامه چند ملاحظهٔ امنیتی مهم آمده است:

### اعتبارسنجی Host و Origin

میزبان HTTP و هر سرآیند

دیگری را که انتقال برای کمک به دفاع در برابر DNS rebinding لازم می‌داند، اعتبارسنجی کنید.

- **بررسی Origin به‌معنای احراز هویت نیست؛ کلاینت‌های غیربرگرفته از مرورگر می‌توانند این سرآیند را حذف کنند.**: اتصال به loopback `Origin`
  برای توسعهٔ محلی، به یک نشانی loopback مانند
  متصل شوید، نه به یک رابط عمومی.
- **احراز هویت**: برای استقرارهای تولیدی، احراز هویت را پیاده‌سازی کنید
  برای مثال، با کلیدهای API یا OAuth `127.0.0.1` .
- **CORS**: سیاست‌های اشتراک‌گذاری منابع بین‌مبدأ (CORS) را برای محدودکردن دسترسی پیکربندی کنید.
- **HTTPS**: در محیط تولید از HTTPS برای رمزگذاری ترافیک استفاده کنید. (بهترین روش‌ها) همچنین هنگام پیاده‌سازی امنیت در سرور جریان‌سازی MCP، این بهترین روش‌ها را دنبال کنید:
- **هرگز به درخواست‌های ورودی بدون اعتبارسنجی اعتماد نکنید.**: دسترسی‌ها و خطاها را پایش کنید، بی‌آنکه اعتبارنامه‌ها یا ورودی‌های حساس را ثبت کنید.

### برای رفع آسیب‌پذیری‌های امنیتی، وابستگی‌ها را مرتب به‌روزرسانی کنید.

چالش‌ها

- هنگام پیاده‌سازی امنیت در سرورهای جریان‌سازی MCP با این چالش‌ها روبه‌رو خواهید شد:
- ایجاد توازن میان امنیت و سهولت توسعه
- اطمینان از سازگاری با محیط‌های گوناگون کلاینت

### مهاجرت از SSE به Streamable HTTP

از SSE به Streamable HTTP ارتقا دهید

- ؟
- ?

## ?

برای برنامه‌هایی که از انتقال قدیمی HTTP+SSE استفاده می‌کنند، به Streamable
HTTP. رویدادهای ارسالی از سرور (SSE) همچنان قالبی برای پاسخ در Streamable HTTP هستند.

### چرا باید ارتقا داد؟

برای سرورهای MCP راه‌دور از Streamable HTTP مدرن استفاده کنید. SSE همچنان می‌تواند
پیشرفت را در پاسخ POST منتقل کند؛ این دلیلی برای حفظ انتقال مستقل و منسوخ‌شدهٔ
HTTP+SSE یا یک نشست پروتکل نیست.

### مراحل مهاجرت

در ادامه روش مهاجرت از HTTP+SSE به Streamable HTTP آمده است:

- **سرور را به‌روزرسانی کنید** تا از برنامهٔ HTTP بدون حالتِ نشان‌داده‌شده در راه‌حل موجود در مخزن استفاده کند.
- **نسخهٔ کلاینت را ثابت کنید** روی `2026-07-28` و قابلیت‌های واقعی را به‌صراحت شناسایی کنید.
- **یک تابع فراخوانیِ پیشرفت متصل کنید** به هر فراخوانی ابزارِ طولانی‌مدت.
- **قرارداد روی سیم را آزمایش کنید**: فرادادهٔ درخواست، سرآیندهای مسیریابی، نتایج کامل،
  بررسی‌های Host/و Origin.

### حفظ سازگاری

این نمونه‌ها مذاکرهٔ قدیمی را رد می‌کنند، به‌جای آنکه بی‌سروصدا به نسخهٔ پایین‌تر تنزل دهند.
کلاینت‌ها و سرورها را هم‌زمان مهاجرت دهید. اگر به یک نقطهٔ پایانی سازگاری
مجزا برای محیط عملیاتی نیاز است، آن را ایزوله کنید و زمان‌بندی بازنشستگی‌اش را مستند کنید؛ این نقطهٔ پایانی بخشی
از نمونه‌های مبتنی بر مشخصات فعلی نیست.

### چالش‌ها

در طول مهاجرت، چالش‌های زیر را برطرف کنید:

- اطمینان از به‌روزرسانی همهٔ کلاینت‌ها
- مدیریت تفاوت‌ها در تحویل اعلان‌ها

### تکلیف: برنامهٔ MCP جریانی خودتان را بسازید

**سناریو:**
یک سرور و کلاینت MCP بسازید که سرور در آن فهرستی از موارد را پردازش کند (مثلاً فایل‌ها یا اسناد) و برای هر موردِ پردازش‌شده یک اعلان بفرستد. کلاینت باید هر اعلان را به‌محض رسیدن نمایش دهد.

**مراحل:**

1. ابزاری برای سرور پیاده‌سازی کنید که فهرستی را پردازش کند و برای هر مورد اعلان بفرستد.
2. کلاینتی با تابع فراخوانیِ پیشرفتِ اختصاصی برای هر فراخوانی پیاده‌سازی کنید تا به‌روزرسانی‌ها را نمایش دهد.
3. با اجرای سرور و کلاینت و مشاهدهٔ اعلان‌ها، پیاده‌سازی خود را آزمایش کنید.

[راه‌حل](./solution/README.md)

## خلاصه

Streamable HTTP درخواست‌های مستقل می‌فرستد و می‌تواند هنگام اجرای درخواست، اعلان‌های
پیشرفت را برگرداند. نمونه‌های حلقه‌بستهٔ محلی پیش از استقرار راه‌دور به
کنترل‌های امنیتی بیشتری نیاز دارند.

## سنجش آموخته‌ها

اعلان‌های پیشرفتِ وابسته به درخواست کجا دریافت می‌شوند؟ در جریان پاسخِ
درخواستی که آن‌ها را ایجاد کرده است، پیش از پاسخ نهایی آن.

## مطالعهٔ بیشتر و گام بعدی

برای ادامهٔ مسیر خود در زمینهٔ جریان‌سازی MCP و گسترش دانشتان، این بخش منابع بیشتری و گام‌های بعدی پیشنهادی را برای ساخت برنامه‌های پیشرفته‌تر ارائه می‌کند.

### مطالعهٔ بیشتر

- [Microsoft: خواندن جریان‌های پاسخ HTTP در .NET](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft: رویدادهای ارسالی از سرور (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft: ‏CORS در ASP.NET Core](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests: درخواست‌های جریانی](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### گام بعدی چیست؟

- ساخت ابزارهای پیشرفته‌تر MCP را امتحان کنید که از جریان‌سازی برای تحلیل بلادرنگ، گفت‌وگو یا ویرایش مشارکتی استفاده می‌کنند.
- یکپارچه‌سازی جریان‌سازی MCP با چارچوب‌های فرانت‌اند را بررسی کنید (React، Vue و غیره) برای به‌روزرسانی زندهٔ رابط کاربری.
- بعدی: [اشکال‌زدایی با MCP Inspector](../13-mcp-inspector/README.md).
- اختیاری: [از Microsoft Foundry Toolkit استفاده کنید](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->