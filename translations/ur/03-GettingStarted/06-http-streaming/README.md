# ماڈل کانٹیکسٹ پروٹوکول کے ساتھ Streamable HTTP (MCP)

یہ سبق ہدف بناتا ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**سطح:** ابتدائی۔ **منصوبہ بندی کا تخمینہ:** 45–90 منٹ، سیٹ اپ کے وقت کے علاوہ۔
**پیشگی تقاضا:** [stdio ٹرانسپورٹ](../05-stdio-server/README.md) اور
HTTP سے بنیادی واقفیت۔

**سفر:** [پچھلا: stdio ٹرانسپورٹ](../05-stdio-server/README.md) |
[اگلا: MCP Inspector](../13-mcp-inspector/README.md).

اس سبق میں Streamable HTTP کے ذریعے اسٹریمنگ کا تعارف کرایا گیا ہے۔ مقامی مثالوں میں استعمال ہوتا ہے
لوپ بیک پر HTTP؛ ریموٹ تعیناتی کے لیے HTTPS اور موزوں اجازت درکار ہے
اور نیٹ ورک کنٹرولز۔ آپ ٹرانسپورٹس، پیش رفت کی اطلاعات، اور
پرانے HTTP+SSE ٹرانسپورٹ سے منتقلی کا جائزہ لیں گے۔

## آپ کیا سیکھیں گے

- تعیناتی کے لیے stdio اور Streamable HTTP میں سے انتخاب کریں۔
- درخواست کے دائرۂ کار میں پیش رفت کی اطلاعات کی وضاحت کریں۔
- مقامی HTTP مثال چلائیں اور ریموٹ تعیناتی کے لیے درکار کنٹرولز کی شناخت کریں۔

> [!NOTE]
> ذخیرے میں شامل حل ہدف بناتے ہیں **MCP Specification `2026-07-28`**.
> موجودہ Streamable HTTP درخواستیں خود کفیل ہوتی ہیں
> POST درخواستیں جن میں `MCP-Protocol-Version` اور `Mcp-Method` ہیڈرز شامل ہوتے ہیں، نیز
> `Mcp-Name` جہاں درکار ہو۔ استعمال کرنے سے پہلے دیکھیں
> [MCP میں کیا بدلا ہے: 2026-07-28 کی Specification](../../01-CoreConcepts/mcp-2026-07-28.md)
> نئی implementation میں ان مثالوں کو استعمال کرنے سے پہلے۔

## MCP میں ٹرانسپورٹ کے طریقے اور اسٹریمنگ

اس حصے میں MCP میں دستیاب ٹرانسپورٹ کے مختلف طریقوں اور کلائنٹس اور سرورز کے درمیان حقیقی وقت کی مواصلت کے لیے اسٹریمنگ کی صلاحیتیں فراہم کرنے میں ان کے کردار کا جائزہ لیا گیا ہے۔

### ٹرانسپورٹ کا طریقہ کیا ہے؟

ٹرانسپورٹ کا طریقہ طے کرتا ہے کہ کلائنٹ اور سرور کے درمیان ڈیٹا کا تبادلہ کیسے ہوتا ہے۔ MCP مختلف ماحول اور ضروریات کے مطابق ٹرانسپورٹ کی متعدد اقسام کو سپورٹ کرتا ہے:

- **stdio**: معیاری اِن پٹ/آؤٹ پٹ، مقامی اور CLI پر مبنی ٹولز کے لیے موزوں۔ سادہ، مگر ویب یا کلاؤڈ کے لیے موزوں نہیں۔
- **HTTP+SSE**: پرانا ریموٹ ٹرانسپورٹ، جسے MCP میں متروک قرار دیا گیا ہے `2025-03-26`
    اور جس کی جگہ Streamable HTTP نے لے لی ہے۔ نئی implementations میں اسے استعمال نہ کریں۔
- **Streamable HTTP**: جدید HTTP پر مبنی اسٹریمنگ ٹرانسپورٹ، جو اطلاعات اور بہتر اسکیل ایبلٹی کو سپورٹ کرتا ہے۔ زیادہ تر پروڈکشن اور کلاؤڈ حالات کے لیے تجویز کردہ۔

### موازنہ جدول

ان ٹرانسپورٹ طریقوں کے فرق سمجھنے کے لیے نیچے دیے گئے موازنہ جدول پر نظر ڈالیں:

| ٹرانسپورٹ | حیثیت | اطلاعات | عام استعمال |
|---|---|---|---|
| stdio | موجودہ | ہاں | مقامی ذیلی عمل |
| HTTP+SSE | متروک | ہاں | پرانے ریموٹ نفاذ |
| Streamable HTTP | موجودہ | ہاں | ریموٹ اور کلاؤڈ سرورز |

> **مشورہ:** درست ٹرانسپورٹ کا انتخاب کارکردگی، اسکیل ایبلٹی اور صارف کے تجربے پر اثر انداز ہوتا ہے۔ **Streamable HTTP** جدید، اسکیل ایبل اور کلاؤڈ کے لیے تیار ایپلی کیشنز کے لیے تجویز کردہ ہے۔

معیاری ٹرانسپورٹس stdio اور Streamable HTTP ہیں۔ HTTP+SSE صرف
پرانے نمونوں میں نظر آتا ہے۔

## اسٹریمنگ: تصورات اور محرکات

موثر، حقیقی وقت کے مواصلاتی نظام نافذ کرنے کے لیے اسٹریمنگ کے بنیادی تصورات اور محرکات کو سمجھنا ضروری ہے۔

**اسٹریمنگ** نیٹ ورک پروگرامنگ کی ایک ایسی تکنیک ہے جو ڈیٹا کو مکمل جواب تیار ہونے کا انتظار کرنے کے بجائے چھوٹے، قابلِ انتظام حصوں یا واقعات کے سلسلے کی صورت میں بھیجنے اور وصول کرنے کی سہولت دیتی ہے۔ یہ خاص طور پر ان کے لیے مفید ہے:

- بڑی فائلیں یا ڈیٹا سیٹس۔
- حقیقی وقت کی اپ ڈیٹس (مثلاً، چیٹ، پیش رفت کی سلاخیں).
- طویل دورانیے کی کارروائیاں، جن کے دوران آپ صارف کو باخبر رکھنا چاہتے ہیں۔

اعلیٰ سطح پر اسٹریمنگ کے بارے میں یہ باتیں جاننا ضروری ہیں:

- ڈیٹا بتدریج پہنچایا جاتا ہے، ایک ساتھ نہیں۔
- کلائنٹ ڈیٹا موصول ہوتے ہی اس پر کارروائی کر سکتا ہے۔
- محسوس ہونے والی تاخیر کم ہوتی ہے اور صارف کا تجربہ بہتر ہوتا ہے۔

### اسٹریمنگ کیوں استعمال کریں؟

اسٹریمنگ استعمال کرنے کی وجوہات یہ ہیں:

- صارفین کو صرف آخر میں نہیں، فوراً جواب ملتا ہے
- حقیقی وقت کی ایپلی کیشنز اور جواب دہ UIs ممکن ہوتے ہیں
- نیٹ ورک اور کمپیوٹنگ وسائل کا زیادہ مؤثر استعمال

### مثال: موجودہ MCP اور عمومی HTTP اسٹریمنگ

Python کی مثال موجودہ MCP استعمال کرتی ہے۔ Java WebFlux کا مختصر موازنہ
ذیل میں عمومی HTTP ہے، **یہ MCP implementation نہیں**: اس کا GET اینڈپوائنٹ
دریافت، ٹولز یا درخواست کا میٹاڈیٹا نافذ نہیں کرتا۔ موجودہ مکمل
Java MCP implementations کے لیے استعمال کریں [سرور اور کلائنٹ کی رہنما](solution/java/README.md),
جو ایک `calculate` ٹول کال کے دوران پیش رفت کی اطلاع دیتی ہے۔

#### Python

**سرور (Python، سرکاری MCP HTTP ایپ کے ساتھ):**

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

**کلائنٹ (Python، سرکاری MCP کلائنٹ کے ساتھ):**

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

سرور ایک مکمل ٹول نتیجہ واپس کرنے سے پہلے پیش رفت کی تین اطلاعات بھیجتا ہے۔
SDK، POST جوابی اسٹریم کو سنبھالتا اور پیش رفت کو
کال کے callback کے ساتھ منسلک کرتا ہے۔ `requests` یا FastAPI کی dependency درکار نہیں۔

#### Java

**سرور (Java، Spring Boot اور Server-Sent Events کے ساتھ):**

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

**کلائنٹ (Java، Spring WebFlux WebClient کے ساتھ):**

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

**Java implementation کے نوٹس:**

- Spring Boot کا reactive stack استعمال کرتا ہے، جس میں `Flux` اسٹریمنگ کے لیے
- `ServerSentEvent` واقعات کی اقسام کے ساتھ منظم event streaming فراہم کرتا ہے
- `WebClient` کے ساتھ `bodyToFlux()` reactive streaming کے استعمال کو ممکن بناتا ہے
- `delayElements()` واقعات کے درمیان کارروائی کے وقت کی نقل کرتا ہے
- واقعات کی اقسام ہو سکتی ہیں (`info`, `result`) تاکہ کلائنٹ انہیں بہتر طور پر سنبھال سکے

### موازنہ: روایتی اسٹریمنگ بمقابلہ MCP اسٹریمنگ

روایتی انداز اور MCP میں اسٹریمنگ کے کام کرنے کے طریقوں کا فرق یوں دکھایا جا سکتا ہے:

| خصوصیت                | روایتی HTTP اسٹریمنگ         | MCP اسٹریمنگ (اطلاعات)      |
|------------------------|-------------------------------|-------------------------------------|
| مرکزی جواب          | حصوں میں بھیجا گیا                       | آخر میں ایک ہی بار                      |
| پیش رفت کی اپ ڈیٹس       | ڈیٹا کے حصوں کی صورت میں بھیجی جاتی ہیں           | اطلاعات کی صورت میں بھیجی جاتی ہیں               |
| کلائنٹ کے تقاضے    | اسٹریم پر کارروائی کرنا ضروری ہے           | ہر کال کے لیے SDK کا progress callback      |
| استعمال کی صورت               | بڑی فائلیں، AI ٹوکن اسٹریمز | درخواست کے دائرۂ کار میں پیش رفت             |

### سفارشات

عمومی HTTP اینڈپوائنٹ، جیسے Java `/calculate`
موازنہ، اور MCP میں سے انتخاب کلائنٹ کے معاہدے کی بنیاد پر کریں۔ عمومی اینڈپوائنٹ
سادہ ڈیٹا اسٹریمز کے لیے موزوں ہو سکتا ہے؛ MCP کی پیش رفت کی اطلاعات
حتمی نتیجے کو الگ رکھتے ہوئے طویل دورانیے کی ٹول کالز کی حالت بتانے میں مدد دیتی ہیں۔

## MCP میں اسٹریمنگ

MCP میں ٹول کا حتمی جواب مکمل JSON-RPC نتیجہ ہی رہتا ہے۔
درخواست کے جاری رہنے کے دوران، اس کا جوابی اسٹریم
`notifications/progress` اس درخواست کے progress token سے وابستہ پیغامات لے جا سکتا ہے۔

### یہ کیسے کام کرتا ہے

مرکزی نتیجہ اب بھی ایک ہی جواب کے طور پر بھیجا جاتا ہے۔ تاہم، کارروائی کے دوران اطلاعات علیحدہ پیغامات کے طور پر بھیجی جا سکتی ہیں، جس سے کلائنٹ کو حقیقی وقت میں اپ ڈیٹ ملتا ہے۔ کلائنٹ کو ان اطلاعات کو سنبھالنے اور دکھانے کے قابل ہونا چاہیے۔

### مشق: درخواست کے دائرۂ کار میں پیش رفت وصول کرنا

شروع کریں [مقامی Python سرور](./solution/python/README.md)یہ کلائنٹ
ذخیرے میں شامل `process_files` ٹول استعمال کرتا ہے، بجائے اس کے کہ یہ فرض کرے کہ کوئی بیرونی
میزبان کردہ سروس موجودہ specification کو سپورٹ کرتی ہے۔ کوئی ڈیٹا لوپ بیک سے باہر نہیں جاتا۔

CPython 3.13.17 اور فعال ورچوئل ماحول کے ساتھ، SDK انسٹال کریں:

```sh
python -m pip install "mcp==2.3.0"
```

اسے اس نام سے محفوظ کریں `progress_client.py` اور چلائیں `python progress_client.py`:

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

توقع کریں کہ پیش رفت کی تین بڑھتی ہوئی اپ ڈیٹس آئیں گی، جن کے بعد فائل کا مکمل نتیجہ ملے گا۔
اسکرپٹ جانچتا ہے `is_error` کیونکہ HTTP کامیاب ہونے کے باوجود ٹول ناکام ہو سکتا ہے۔
پیش رفت اسی POST جواب سے وابستہ ہے؛ مستقل پروٹوکول سیشن،
علیحدہ GET اسٹریم یا سیشن شناخت کار کی ضرورت نہیں۔

## اطلاع کیا ہے؟

ہم نے "اطلاع" کہا، MCP کے تناظر میں اس کا کیا مطلب ہے؟

اطلاع ایک JSON-RPC پیغام ہے جس میں `id` شامل نہیں ہوتا اور اسے
جواب موصول نہیں ہوتا۔ MCP پیش رفت، منسوخی اور
دیگر یک طرفہ واقعات کے لیے اطلاعات استعمال کرتا ہے۔

MCP `2026-07-28` میں initialization handshake یا
`notifications/initialized`موجود نہیں۔ SDK ہر آپریشن کے لیے درخواست کا میٹاڈیٹا الگ سے بھیجتا ہے
۔

JSON پیغام میں اطلاع اس طرح دکھائی دیتی ہے:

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

کلائنٹ، شروع کی جانے والی درخواست کے میٹاڈیٹا میں progress token فراہم کرتا ہے۔
ٹوکن خود بنانے کے بجائے SDK کے progress callbacks استعمال کریں۔
پیش رفت کسی الگ چینل پر نہیں ہوتی: یہ فعال درخواست سے وابستہ ہوتی ہے۔
تشخیصی معلومات کے لیے، stdio کے ساتھ stderr یا منظم مشاہدہ پذیری، مثلاً
OpenTelemetry، استعمال کریں؛ متروک protocol Logging فیچر نہیں۔

## MCP میں اطلاعات نافذ کرنا

MCP میں اطلاعات نافذ کرنے کے لیے، حقیقی وقت کی اپ ڈیٹس سنبھالنے کے لیے سرور اور کلائنٹ دونوں جانب سیٹ اپ کرنا ضروری ہے۔ اس سے آپ کی ایپلی کیشن طویل دورانیے کی کارروائیوں کے دوران صارفین کو فوری ردِعمل دے سکتی ہے۔

### سرور کی جانب: اطلاعات بھیجنا

آئیے سرور کی جانب سے شروع کرتے ہیں۔ MCP میں، آپ ایسے ٹولز متعین کرتے ہیں جو درخواستوں پر کارروائی کے دوران اطلاعات بھیج سکتے ہیں۔ سرور context آبجیکٹ استعمال کرتا ہے (عموماً `ctx`) کلائنٹ کو پیغامات بھیجنے کے لیے۔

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

یہ `process_files` ٹول فائلوں پر کارروائی کے دوران پیش رفت کی اطلاع دیتا ہے۔
`ctx.report_progress(...)` بھیجتا ہے `notifications/progress`؛ یہ
متروک logging callback استعمال نہیں کرتا۔

پیش رفت کے لیے HTTP جوابی اسٹریم فعال رکھیں، اور ایک
`progress_callback` ٹول کو کال کرتے وقت فراہم کریں۔ ذخیرے میں شامل سرور یوں چلتا ہے:

```python
# app was built with stateless_http=True and Host/Origin checks.
import uvicorn
uvicorn.run(app, host="127.0.0.1", port=8000)
```

#### .NET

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

اس .NET مثال میں، `ProcessFiles` ٹول کو `[McpServerTool]` attribute سے نشان زد کیا گیا ہے اور ہر فائل پر کارروائی کے دوران کلائنٹ کو پیش رفت کی تین اطلاعات بھیجتا ہے۔ SDK خودکار طور پر `IProgress<ProgressNotificationValue>` پیرامیٹر داخل کرتا ہے (یہ ٹول کے اِن پٹ schema میں ظاہر نہیں ہوتا)، اور ہر `progress.Report(...)` کال کلائنٹ کو ایک `notifications/progress` پیغام بھیجتی ہے۔

اپنے .NET MCP سرور میں اطلاعات فعال کرنے کے لیے، یقینی بنائیں کہ آپ Streamable HTTP ٹرانسپورٹ استعمال کر رہے ہیں، جو `ModelContextProtocol.AspNetCore` پیکیج میں دستیاب ہے:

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

### کلائنٹ کی جانب: اطلاعات وصول کرنا

اطلاعات موصول ہوتے ہی ان پر کارروائی اور انہیں دکھانے کے لیے کلائنٹ کو ایک message handler نافذ کرنا چاہیے۔

#### Python

میں [مشق کا کلائنٹ](#exercise-consume-request-scoped-progress),
`show_progress` کال کی پیش رفت سنبھالتا ہے۔ واضح wire discovery کے ذریعے
سرور کی صلاحیتیں اس سے پہلے نصب کی جاتی ہیں کہ `call_tool`؛ SDK اپ ڈیٹس کو
شروع کی گئی درخواست کے ساتھ منسلک کرتا ہے۔

#### .NET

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

اس .NET مثال میں، کلائنٹ ایک `IProgress<ProgressNotificationValue>`
handler، `CallToolAsync`کو دیتا ہے۔ SDK درخواست کے ساتھ progress token منسلک کرتا ہے
اور مماثل `notifications/progress` پیغامات اس handler تک پہنچاتا ہے۔
callback کی scheduling اس بات پر اثر انداز ہو سکتی ہے کہ آؤٹ پٹ کب دکھائی دے۔ اطلاعات کی دوسری
اقسام کے لیے، آپ ایک handler رجسٹر کر سکتے ہیں، جو `client.RegisterNotificationHandler(...)`.

Streamable HTTP کے لیے، جوابی اسٹریم فعال رکھیں اور درخواست میں progress
callback فراہم کریں۔ stdio بھی اطلاعات کو سپورٹ کرتا ہے۔

## پیش رفت کی اطلاعات اور استعمال کی صورتیں

اس حصے میں MCP میں پیش رفت کی اطلاعات کا تصور، ان کی اہمیت اور Streamable HTTP استعمال کرتے ہوئے انہیں نافذ کرنے کا طریقہ بیان کیا گیا ہے۔ اپنی سمجھ پختہ کرنے کے لیے ایک عملی اسائنمنٹ بھی موجود ہے۔

پیش رفت کی اطلاعات طویل دورانیے کی کارروائیوں کے دوران سرور سے کلائنٹ کو بھیجے جانے والے حقیقی وقت کے پیغامات ہیں۔ پورا عمل مکمل ہونے کا انتظار کرنے کے بجائے، سرور کلائنٹ کو موجودہ حالت سے باخبر رکھتا ہے۔ اس سے شفافیت اور صارف کا تجربہ بہتر ہوتا ہے، اور ڈیبگ کرنا آسان ہو جاتا ہے۔

**مثال:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### پیش رفت کی اطلاعات کیسے نافذ کریں

MCP میں پیش رفت کی اطلاعات یوں نافذ کی جا سکتی ہیں:

- **سرور پر:** استعمال کریں `ctx.report_progress(progress, total, message)` جب
  ہر شے پر کارروائی ہو جائے، اور پھر حتمی نتیجہ واپس کریں۔
- **کلائنٹ پر:** ایک message handler نافذ کریں جو اطلاعات موصول ہوتے ہی انہیں سنے اور دکھائے۔ یہ handler اطلاعات اور حتمی نتیجے میں فرق کرتا ہے۔

اس [مشق](#exercise-consume-request-scoped-progress) میں مکمل
Python کلائنٹ اور اس کے سرور کا لنک شامل ہے۔

## سیکیورٹی کے پہلو

کسی بھی سرور کو نافذ کرتے وقت سیکیورٹی اولین ترجیح ہونی چاہیے، بالخصوص MCP میں Streamable HTTP جیسے HTTP پر مبنی ٹرانسپورٹس کے استعمال کے دوران۔

HTTP پر مبنی ٹرانسپورٹس کے ساتھ MCP سرور نافذ کرتے وقت، سیکیورٹی نہایت اہم ہو جاتی ہے اور متعدد حملہ آور راستوں اور حفاظتی اقدامات پر محتاط توجہ درکار ہوتی ہے۔

### جائزہ

HTTP پر MCP سرورز ظاہر کرتے وقت سیکیورٹی اہم ہے۔ Streamable HTTP حملے کے نئے راستے متعارف کرتا ہے اور محتاط ترتیب کا تقاضا کرتا ہے۔

سیکیورٹی کے چند اہم پہلو یہ ہیں:

- **Host اور Origin کی توثیق**: HTTP host اور کسی بھی `Origin`
  header کی، ٹرانسپورٹ کی ضرورت کے مطابق، توثیق کریں تاکہ DNS rebinding سے بچاؤ میں مدد ملے۔
  Origin کی جانچ authentication نہیں ہے؛ غیر براؤزر کلائنٹس یہ header چھوڑ سکتے ہیں۔
- **لوپ بیک پر بائنڈنگ**: مقامی ڈیولپمنٹ کے لیے، لوپ بیک ایڈریس پر بائنڈ کریں
  مثلاً `127.0.0.1` کسی عوامی انٹرفیس کے بجائے۔
- **تصدیق**: تصدیق نافذ کریں (مثلاً، API keys، OAuth) پروڈکشن تعیناتیوں کے لیے۔
- **CORS**: Cross-Origin Resource Sharing ترتیب دیں (CORS) رسائی محدود کرنے کے لیے پالیسیاں۔
- **HTTPS**: پروڈکشن میں ٹریفک کو خفیہ کرنے کے لیے HTTPS استعمال کریں۔

### بہترین طریقے

مزید یہ کہ اپنے MCP اسٹریمنگ سرور میں سیکیورٹی نافذ کرتے وقت ان بہترین طریقوں پر عمل کریں:

- تصدیق کے بغیر آنے والی درخواستوں پر کبھی بھروسا نہ کریں۔
- اسناد یا حساس اِن پٹس لاگ کیے بغیر رسائی اور خرابیوں کی نگرانی کریں۔
- سیکیورٹی کی کمزوریاں دور کرنے کے لیے dependencies کو باقاعدگی سے اپ ڈیٹ کریں۔

### چیلنجز

MCP اسٹریمنگ سرورز میں سیکیورٹی نافذ کرتے وقت آپ کو چند چیلنجز درپیش ہوں گے:

- سیکیورٹی اور ڈیولپمنٹ کی آسانی میں توازن قائم کرنا
- متعدد کلائنٹ ماحول کے ساتھ مطابقت یقینی بنانا

## SSE سے Streamable HTTP پر منتقلی

پرانے HTTP+SSE ٹرانسپورٹ استعمال کرنے والی ایپلیکیشنز کے لیے، Streamable
HTTP۔ سرور سے بھیجے گئے ایونٹس (SSE) Streamable HTTP میں جوابی فارمیٹ کے طور پر برقرار رہتے ہیں۔

### اپ گریڈ کیوں کریں؟

ریموٹ MCP سرورز کے لیے جدید Streamable HTTP استعمال کریں۔ SSE اب بھی
POST جواب میں پیش رفت کی معلومات بھیج سکتا ہے؛ یہ فرسودہ
علیحدہ HTTP+SSE ٹرانسپورٹ یا پروٹوکول سیشن برقرار رکھنے کی وجہ نہیں ہے۔

### منتقلی کے مراحل

HTTP+SSE سے Streamable HTTP پر منتقل ہونے کا طریقہ یہ ہے:

- **سرور کو اپ ڈیٹ کریں** تصدیق شدہ حل میں دکھائی گئی اسٹیٹ لیس HTTP ایپ استعمال کرنے کے لیے۔
- **کلائنٹ کو مخصوص کریں** پر `2026-07-28` اور حقیقی صلاحیتوں کو واضح طور پر دریافت کریں۔
- **پیش رفت کا کال بیک منسلک کریں** ہر طویل دورانیے والی ٹول کال کے ساتھ۔
- **وائر کنٹریکٹ کی جانچ کریں**: درخواست کا میٹا ڈیٹا، روٹنگ ہیڈرز، مکمل نتائج،
  غیر معاون ورژن کی خرابیوں، اور Host/Origin کی جانچوں کو۔

### مطابقت برقرار رکھنا

یہ نمونے خاموشی سے پرانے طریقے پر واپس جانے کے بجائے، پرانی نیگوشی ایشن کو مسترد کرتے ہیں۔
کلائنٹس اور سرورز کو ایک ساتھ منتقل کریں۔ اگر پیداوار کے لیے الگ مطابقتی
اینڈپوائنٹ درکار ہو، تو اسے الگ رکھیں اور اس کی ریٹائرمنٹ کی دستاویز بنائیں؛ یہ
موجودہ وضاحتی معیار کے ان نمونوں کا حصہ نہیں ہے۔

### چیلنجز

منتقلی کے دوران درج ذیل چیلنجز سے نمٹنا یقینی بنائیں:

- اس بات کو یقینی بنانا کہ تمام کلائنٹس اپ ڈیٹ ہوں
- اطلاع کی ترسیل میں فرق سے نمٹنا

### اسائنمنٹ: اپنی اسٹریمنگ MCP ایپ بنائیں

**صورتِ حال:**
ایک MCP سرور اور کلائنٹ بنائیں جہاں سرور اشیا کی فہرست پر کارروائی کرے (مثلاً، فائلیں یا دستاویزات) اور ہر پراسیس کی گئی شے کے لیے ایک اطلاع بھیجے۔ کلائنٹ کو ہر اطلاع موصول ہوتے ہی دکھانی چاہیے۔

**مراحل:**

1. ایک سرور ٹول نافذ کریں جو فہرست پر کارروائی کرے اور ہر شے کے لیے اطلاعات بھیجے۔
2. اپ ڈیٹس دکھانے کے لیے فی کال پیش رفت کا کال بیک رکھنے والا کلائنٹ نافذ کریں۔
3. سرور اور کلائنٹ دونوں چلا کر اپنی عمل درآمد کی جانچ کریں، اور اطلاعات کا مشاہدہ کریں۔

[حل](./solution/README.md)

## خلاصہ

Streamable HTTP خود کفیل درخواستیں بھیجتا ہے اور درخواست جاری ہونے کے دوران
پیش رفت کی اطلاعات واپس کر سکتا ہے۔ مقامی لوپ بیک مثالوں کو
ریموٹ تعیناتی سے پہلے اضافی سیکیورٹی کنٹرولز درکار ہوتے ہیں۔

## اپنی سمجھ کو جانچیں

درخواست کے دائرہ کار میں پیش رفت کی اطلاعات کہاں پہنچتی ہیں؟ جواب کے اسٹریم میں
اس درخواست کے لیے جس نے انہیں پیدا کیا ہو، اس کے حتمی جواب سے پہلے۔

## مزید مطالعہ اور آگے کیا؟

MCP اسٹریمنگ کے اپنے سفر کو جاری رکھنے اور اپنے علم کو وسعت دینے کے لیے، یہ حصہ مزید وسائل اور زیادہ جدید ایپلیکیشنز بنانے کے لیے تجویز کردہ اگلے اقدامات فراہم کرتا ہے۔

### مزید مطالعہ

- [Microsoft: .NET میں HTTP جوابی اسٹریمز پڑھیں](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft: سرور سے بھیجے گئے ایونٹس (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft: ASP.NET Core میں CORS](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests: اسٹریمنگ درخواستیں](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### آگے کیا؟

- ایسے زیادہ جدید MCP ٹولز بنانے کی کوشش کریں جو حقیقی وقت کے تجزیات، چیٹ، یا اشتراکی تدوین کے لیے اسٹریمنگ استعمال کرتے ہوں۔
- MCP اسٹریمنگ کو فرنٹ اینڈ فریم ورکس کے ساتھ مربوط کرنے کا جائزہ لیں (React، Vue وغیرہ) لائیو UI اپ ڈیٹس کے لیے۔
- اگلا: [MCP Inspector کے ساتھ ڈیبگنگ](../13-mcp-inspector/README.md).
- اختیاری: [Microsoft Foundry Toolkit استعمال کریں](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->