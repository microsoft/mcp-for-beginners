# HTTP القابل للبث مع بروتوكول سياق النماذج (MCP)

يستهدف هذا الدرس [مواصفات MCP بتاريخ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**المستوى:** مبتدئ. **الوقت التقديري:** 45–90 دقيقة، باستثناء وقت الإعداد.
**المتطلب السابق:** [نقل stdio](../05-stdio-server/README.md) و
إلمام أساسي بـ HTTP.

**المسار:** [السابق: نقل stdio](../05-stdio-server/README.md) |
[التالي: MCP Inspector](../13-mcp-inspector/README.md).

يقدّم هذا الدرس البث باستخدام Streamable HTTP. تستخدم الأمثلة المحلية
HTTP على واجهة loopback؛ ويتطلب النشر عن بُعد HTTPS وضوابط التفويض
والشبكة المناسبة. ستتعرّف على وسائل النقل وإشعارات التقدّم والترحيل
من نقل HTTP+SSE الأقدم.

## ما ستتعلّمه

- اختيار stdio أو Streamable HTTP للنشر.
- شرح إشعارات التقدّم المرتبطة بالطلب.
- تشغيل مثال HTTP محلي وتحديد الضوابط اللازمة للنشر عن بُعد.

> [!NOTE]
> تستهدف الحلول المضمّنة في المستودع **مواصفات MCP `2026-07-28`**.
> تكون طلبات Streamable HTTP الحالية مكتفية ذاتيًا
> طلبات POST مع `MCP-Protocol-Version` و `Mcp-Method` رؤوس، بالإضافة إلى
> `Mcp-Name` عند الحاجة. راجع
> [ما الذي تغيّر في MCP: مواصفات 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md)
> قبل استخدام هذه الأمثلة في تنفيذ جديد.

## آليات النقل والبث في MCP

يتناول هذا القسم آليات النقل المختلفة المتاحة في MCP ودورها في إتاحة إمكانات البث للتواصل الفوري بين العملاء والخوادم.

### ما آلية النقل؟

تحدّد آلية النقل كيفية تبادل البيانات بين العميل والخادم. يدعم MCP أنواعًا متعددة من النقل لتناسب البيئات والمتطلبات المختلفة:

- **stdio**: الإدخال القياسي/والإخراج القياسي، وهي مناسبة للأدوات المحلية والقائمة على سطر الأوامر. بسيطة، لكنها غير مناسبة للويب أو السحابة.
- **HTTP+SSE**: وسيلة النقل البعيدة القديمة، التي أُهملت في MCP `2025-03-26`
    واستُبدلت بـ Streamable HTTP. لا تستخدمها في عمليات التنفيذ الجديدة.
- **Streamable HTTP**: وسيلة نقل حديثة للبث قائمة على HTTP، وتدعم الإشعارات وقابلية توسّع أفضل. موصى بها لمعظم سيناريوهات الإنتاج والسحابة.

### جدول المقارنة

ألقِ نظرة على جدول المقارنة أدناه لفهم الاختلافات بين آليات النقل هذه:

| وسيلة النقل | الحالة | الإشعارات | الاستخدام المعتاد |
|---|---|---|---|
| stdio | حالية | نعم | العمليات الفرعية المحلية |
| HTTP+SSE | مهملة | نعم | التنفيذات البعيدة القديمة |
| Streamable HTTP | حالية | نعم | الخوادم البعيدة والسحابية |

> **نصيحة:** يؤثر اختيار وسيلة النقل المناسبة في الأداء وقابلية التوسّع وتجربة المستخدم. **Streamable HTTP** موصى بها للتطبيقات الحديثة والقابلة للتوسّع والجاهزة للسحابة.

وسيلتا النقل القياسيتان هما stdio وStreamable HTTP. لا تظهر HTTP+SSE إلا في
الأمثلة الأقدم.

## البث: المفاهيم والدوافع

يُعد فهم المفاهيم والدوافع الأساسية وراء البث أمرًا ضروريًا لتنفيذ أنظمة فعّالة للتواصل الفوري.

**البث** تقنية في برمجة الشبكات تتيح إرسال البيانات واستقبالها في أجزاء صغيرة يمكن التعامل معها، أو كسلسلة من الأحداث، بدلًا من انتظار اكتمال الاستجابة بأكملها. وهذا مفيد على وجه الخصوص في حالات مثل:

- الملفات أو مجموعات البيانات الكبيرة.
- التحديثات الفورية (مثل المحادثات وأشرطة التقدّم).
- العمليات طويلة الأمد التي تريد فيها إبقاء المستخدم على اطّلاع.

إليك ما ينبغي معرفته عن البث بصورة عامة:

- تُسلّم البيانات تدريجيًا، لا دفعة واحدة.
- يمكن للعميل معالجة البيانات فور وصولها.
- يقلّل التأخير المُدرَك ويحسّن تجربة المستخدم.

### لماذا نستخدم البث؟

فيما يلي أسباب استخدام البث:

- يحصل المستخدمون على ملاحظات فورية، لا في النهاية فحسب
- يتيح تطبيقات فورية وواجهات مستخدم سريعة الاستجابة
- استخدام أكفأ لموارد الشبكة والحوسبة

### مثال: البث الحالي في MCP وبث HTTP العام

يستخدم مثال Python إصدار MCP الحالي. أما المقارنة الموجزة مع Java WebFlux
أدناه فهي مثال عام لـ HTTP، **وليست تنفيذًا لـ MCP**: نقطة نهاية GET فيها
لا تنفّذ اكتشاف الإمكانات أو الأدوات أو بيانات تعريف الطلب. للحصول على تطبيقات MCP
كاملة وحديثة في Java، استخدم [دليل الخادم والعميل](solution/java/README.md),
الذي يبلّغ عن التقدّم أثناء `calculate` استدعاء أداة.

#### Python

**الخادم (Python، باستخدام تطبيق HTTP الرسمي لـ MCP):**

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

**العميل (Python، باستخدام عميل MCP الرسمي):**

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

يرسل الخادم ثلاثة إشعارات تقدّم قبل إرجاع نتيجة أداة واحدة مكتملة.
تتولى حزمة SDK إدارة تدفّق استجابة POST وربط التقدّم بعملية الاستدعاء.
لا حاجة إلى `requests` أو إلى اعتماد على FastAPI.

#### Java

**الخادم (Java، باستخدام Spring Boot وServer-Sent Events):**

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

**العميل (Java، باستخدام WebClient من Spring WebFlux):**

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

**ملاحظات حول تنفيذ Java:**

- يستخدم حزمة Spring Boot التفاعلية مع `Flux` للبث
- `ServerSentEvent` يوفّر بثًا منظّمًا للأحداث باستخدام أنواع الأحداث
- `WebClient` مع `bodyToFlux()` يتيح استهلاك البث التفاعلي
- `delayElements()` يحاكي وقت المعالجة بين الأحداث
- يمكن أن تكون للأحداث أنواع (`info`, `result`) لتسهيل معالجتها من جانب العميل

### مقارنة: البث التقليدي مقابل البث في MCP

يمكن توضيح الاختلافات بين طريقة عمل البث «التقليدية» وطريقة عمله في MCP كما يلي:

| الميزة                | بث HTTP التقليدي         | البث في MCP (الإشعارات)      |
|------------------------|-------------------------------|-------------------------------------|
| الاستجابة الرئيسية          | مقسّمة إلى أجزاء                       | واحدة في النهاية                      |
| تحديثات التقدّم       | تُرسل كأجزاء من البيانات           | تُرسل كإشعارات               |
| متطلبات العميل    | يجب معالجة التدفق           | ردّ نداء التقدّم في حزمة SDK لكل طلب      |
| حالة الاستخدام               | ملفات كبيرة، وتدفّقات رموز الذكاء الاصطناعي | تقدّم مرتبط بالطلب             |

### التوصيات

اختر بين نقطة نهاية HTTP عامة، مثل `/calculate`
مثال المقارنة في Java، وMCP، وفقًا لعقد العميل. قد تناسب نقطة النهاية العامة
تدفّقات البيانات البسيطة؛ وتساعد إشعارات التقدّم في MCP على الإبلاغ عن حالة
استدعاءات الأدوات طويلة الأمد مع إبقاء النتيجة النهائية منفصلة.

## البث في MCP

في MCP، تظل استجابة الأداة النهائية نتيجة JSON-RPC مكتملة.
أثناء تنفيذ الطلب، يمكن أن يحمل تدفّق استجابته
`notifications/progress` رسائل مرتبطة برمز التقدّم الخاص بذلك الطلب.

### آلية العمل

تظل النتيجة الرئيسية مُرسلة في استجابة واحدة. لكن يمكن إرسال الإشعارات في رسائل منفصلة أثناء المعالجة، وبذلك تُحدّث العميل في الوقت الفعلي. يجب أن يكون العميل قادرًا على معالجة هذه الإشعارات وعرضها.

### تمرين: استهلاك التقدّم المرتبط بالطلب

شغّل [خادم Python المحلي](./solution/python/README.md)يستخدم هذا العميل
الأداة المضمّنة في المستودع بدلًا من افتراض أن خدمة خارجية `process_files` مستضافة تدعم المواصفات الحالية. لا تغادر أي بيانات واجهة loopback.
لا تغادر أي بيانات واجهة loopback.

بعد تفعيل بيئة افتراضية باستخدام CPython 3.13.17، ثبّت حزمة SDK:

```sh
python -m pip install "mcp==2.3.0"
```

احفظ هذا باسم `progress_client.py` وشغّله `python progress_client.py`:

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

توقّع ظهور ثلاثة تحديثات متزايدة للتقدّم، يتبعها ناتج الملف الكامل.
يتحقق النص البرمجي من `is_error` لأن الأداة قد تفشل حتى عندما ينجح HTTP.
ينتمي التقدّم إلى استجابة POST هذه؛ ولا حاجة إلى جلسة بروتوكول دائمة،
أو تدفّق GET مستقل، أو معرّف جلسة.

## ما الإشعار؟

قلنا «إشعار»، فما المقصود بذلك في سياق MCP؟

الإشعار رسالة JSON-RPC لا تحتوي على `id` ولا
تتلقى استجابة. يستخدم MCP الإشعارات للتقدّم والإلغاء
وغيرها من الأحداث أحادية الاتجاه.

لا يتضمن MCP `2026-07-28` أي مصافحة تهيئة أو
`notifications/initialized`. وترسل حزمة SDK بيانات تعريف الطلب بصورة مستقلة
في كل عملية.

يبدو الإشعار على هيئة رسالة JSON كما يلي:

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

يزوّد العميل بيانات تعريف الطلب الذي يبدأ العملية برمز التقدّم.
استخدم ردود نداء التقدّم في حزمة SDK بدلًا من إنشاء الرموز يدويًا.
التقدّم ليس قناة جانبية خارج النطاق؛ بل يرتبط بالطلب النشط.
لأغراض التشخيص، استخدم stderr مع stdio أو أدوات رصد منظّمة مثل
OpenTelemetry، لا ميزة Logging المهملة في البروتوكول.

## تنفيذ الإشعارات في MCP

لتنفيذ الإشعارات في MCP، عليك إعداد جانبي الخادم والعميل لمعالجة التحديثات الفورية. ويتيح ذلك لتطبيقك تقديم ملاحظات فورية للمستخدمين أثناء العمليات طويلة الأمد.

### من جانب الخادم: إرسال الإشعارات

لنبدأ بجانب الخادم. في MCP، تعرّف الأدوات التي يمكنها إرسال إشعارات أثناء معالجة الطلبات. ويستخدم الخادم كائن السياق (عادةً `ctx`) لإرسال الرسائل إلى العميل.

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

تُبلّغ أداة `process_files` عن التقدّم أثناء معالجة الملفات.
`ctx.report_progress(...)` ترسل `notifications/progress`؛ ولا تستخدم
ردّ نداء التسجيل المهمل.

أبقِ بث استجابة HTTP مفعّلًا من أجل التقدّم، ومرّر
`progress_callback` عند استدعاء الأداة. يعمل الخادم المضمّن في المستودع كما يلي:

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

في مثال .NET هذا، تم تعليم أداة `ProcessFiles` باستخدام السمة `[McpServerTool]` وترسل ثلاثة إشعارات تقدّم إلى العميل أثناء معالجة كل ملف. وتُدخل حزمة SDK المعلمة `IProgress<ProgressNotificationValue>` تلقائيًا (ولا تظهر في مخطط مدخلات الأداة)، ويرسل كل استدعاء `progress.Report(...)` رسالة `notifications/progress` إلى العميل.

لتمكين الإشعارات في خادم MCP الخاص بك على .NET، تأكد من استخدام نقل Streamable HTTP من الحزمة `ModelContextProtocol.AspNetCore` :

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

### من جانب العميل: تلقي الإشعارات

يجب أن ينفّذ العميل معالج رسائل لمعالجة الإشعارات وعرضها عند وصولها.

#### Python

في [تمرين العميل](#exercise-consume-request-scoped-progress),
`show_progress` يعالج التقدّم الخاص بالاستدعاء. ويثبّت اكتشاف السلك الصريح إمكانات
الخادم قبل `call_tool`؛ وتربط حزمة SDK التحديثات
بالطلب الذي بدأ العملية.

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

في مثال .NET هذا، يمرّر العميل معالجًا `IProgress<ProgressNotificationValue>`
إلى `CallToolAsync`. وتُرفق حزمة SDK رمز تقدّم بالطلب
وتوجّه رسائل `notifications/progress` المطابقة إلى ذلك المعالج.
قد يؤثر توقيت جدولة ردود النداء في وقت ظهور المخرجات. أما الأنواع الأخرى من الإشعارات،
فيمكنك تسجيل معالج لها باستخدام `client.RegisterNotificationHandler(...)`.

بالنسبة إلى Streamable HTTP، أبقِ بث الاستجابة مفعّلًا وقدّم رد نداء للتقدّم
في الطلب. كما يدعم stdio الإشعارات.

## إشعارات التقدّم والسيناريوهات

يشرح هذا القسم مفهوم إشعارات التقدّم في MCP وأهميتها وكيفية تنفيذها باستخدام Streamable HTTP. وستجد أيضًا تمرينًا عمليًا لترسيخ فهمك.

إشعارات التقدّم رسائل فورية يرسلها الخادم إلى العميل أثناء العمليات طويلة الأمد. وبدلًا من انتظار انتهاء العملية بأكملها، يبقي الخادم العميل على اطّلاع بالحالة الراهنة. وهذا يعزّز الشفافية وتجربة المستخدم، ويسهّل تصحيح الأخطاء.

**مثال:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### كيفية تنفيذ إشعارات التقدّم

إليك طريقة تنفيذ إشعارات التقدّم في MCP:

- **على الخادم:** استخدم `ctx.report_progress(progress, total, message)` معالجة كل عنصر
  أثناء معالجته، وقبل إرجاع النتيجة النهائية.
- **على العميل:** نفّذ معالج رسائل يستمع إلى الإشعارات ويعرضها فور وصولها. ويميّز هذا المعالج بين الإشعارات والنتيجة النهائية.

يتضمن [التمرين](#exercise-consume-request-scoped-progress) عميلًا كاملًا بلغة
Python ورابطًا إلى خادمه.

## اعتبارات الأمان

ينبغي أن يكون الأمان أولوية قصوى عند تنفيذ أي خادم، لا سيما عند استخدام وسائل النقل القائمة على HTTP مثل Streamable HTTP في MCP.

عند تنفيذ خوادم MCP بوسائل نقل قائمة على HTTP، يصبح الأمان أمرًا بالغ الأهمية ويتطلب الانتباه بعناية إلى نواقل الهجوم المتعددة وآليات الحماية.

### نظرة عامة

الأمان ضروري عند إتاحة خوادم MCP عبر HTTP. إذ يطرح Streamable HTTP أسطح هجوم جديدة ويتطلب إعدادًا دقيقًا.

فيما يلي بعض اعتبارات الأمان الرئيسية:

- **التحقق من Host وOrigin**: تحقّق من مضيف HTTP وأي ترويسة `Origin`
  وفقًا لما تتطلبه وسيلة النقل للمساعدة في الحماية من إعادة ربط DNS.
  لا تُعد فحوص Origin وسيلة مصادقة؛ إذ يمكن للعملاء من خارج المتصفح حذف الترويسة.
- **الربط بواجهة loopback**: في التطوير المحلي، اربط الخدمة بعنوان loopback
  مثل `127.0.0.1` بدلًا من واجهة عامة.
- **المصادقة**: نفّذ المصادقة (مثل مفاتيح API أو OAuth) في عمليات النشر الإنتاجية.
- **CORS**: اضبط مشاركة الموارد عبر الأصول (CORS) لتقييد الوصول.
- **HTTPS**: استخدم HTTPS في بيئة الإنتاج لتشفير حركة المرور.

### أفضل الممارسات

إضافةً إلى ذلك، إليك بعض أفضل الممارسات التي ينبغي اتباعها عند تطبيق الأمان في خادم البث الخاص بـ MCP:

- لا تثق أبدًا بالطلبات الواردة من دون التحقق منها.
- راقب الوصول والأخطاء من دون تسجيل بيانات الاعتماد أو المدخلات الحساسة.
- حدّث التبعيات بانتظام لسد الثغرات الأمنية.

### التحديات

ستواجه بعض التحديات عند تطبيق الأمان في خوادم البث الخاصة بـ MCP:

- تحقيق التوازن بين الأمان وسهولة التطوير
- ضمان التوافق مع بيئات العملاء المختلفة

## الترقية من SSE إلى Streamable HTTP

بالنسبة إلى التطبيقات التي تستخدم نقل HTTP+SSE القديم، انتقل إلى HTTP القابل
للبث. تظل الأحداث المرسلة من الخادم (SSE) صيغةً للاستجابة ضمن HTTP القابل للبث.

### لماذا الترقية؟

استخدم HTTP الحديث القابل للبث لخوادم MCP البعيدة. لا يزال بإمكان SSE ترميز
التقدم في استجابة POST؛ وهذا ليس سببًا للإبقاء على نقل HTTP+SSE
المستقل أو جلسة بروتوكول.

### خطوات الترحيل

إليك كيفية الانتقال من HTTP+SSE إلى HTTP القابل للبث:

- **حدّث الخادم** ليستخدم تطبيق HTTP عديم الحالة الموضح في الحل المضمّن في المستودع.
- **ثبّت إصدار العميل** على `2026-07-28` واكتشف الإمكانات الفعلية صراحةً.
- **أرفق دالة ردّ للتقدم** بكل استدعاء أداة طويل الأمد.
- **اختبر عقد الاتصال**: بيانات تعريف الطلب، وترويسات التوجيه، والنتائج الكاملة،
  وأخطاء الإصدارات غير المدعومة، وفحوصات Host و/Origin.

### الحفاظ على التوافق

ترفض هذه الأمثلة التفاوض على الإصدارات القديمة بدلًا من الرجوع إليها بصمت.
رحّل العملاء والخوادم معًا. إذا كانت هناك حاجة إلى نقطة نهاية منفصلة للتوافق
في بيئة الإنتاج، فاعزلها ووثّق موعد إيقافها؛ فهي ليست جزءًا
من أمثلة المواصفات الحالية.

### التحديات

احرص على معالجة التحديات التالية أثناء الترحيل:

- التأكد من تحديث جميع العملاء
- التعامل مع الاختلافات في تسليم الإشعارات

### مهمة: أنشئ تطبيق MCP للبث بنفسك

**السيناريو:**
أنشئ خادم MCP وعميلًا يعالج فيه الخادم قائمة من العناصر (مثل الملفات أو المستندات) ويرسل إشعارًا لكل عنصر تتم معالجته. ينبغي أن يعرض العميل كل إشعار فور وصوله.

**الخطوات:**

1. نفّذ أداة خادم تعالج قائمة وترسل إشعارات لكل عنصر.
2. نفّذ عميلًا يتضمن دالة ردّ للتقدم خاصة بكل استدعاء لعرض التحديثات.
3. اختبر تنفيذك بتشغيل الخادم والعميل معًا، ولاحظ الإشعارات.

[الحل](./solution/README.md)

## الملخص

يرسل HTTP القابل للبث طلبات مستقلة بذاتها، ويمكنه إعادة إشعارات التقدم
أثناء تنفيذ الطلب. تحتاج أمثلة الاسترجاع المحلي إلى
ضوابط أمنية إضافية قبل النشر عن بُعد.

## تحقّق من فهمك

أين تصل إشعارات التقدم المرتبطة بالطلب؟ في تدفق الاستجابة
للطلب الذي أنتجها، قبل استجابته النهائية.

## قراءات إضافية، وما الخطوة التالية؟

لمواصلة رحلتك مع البث في MCP وتوسيع معرفتك، يوفّر هذا القسم موارد إضافية وخطوات تالية مقترحة لبناء تطبيقات أكثر تقدمًا.

### قراءات إضافية

- [Microsoft: قراءة تدفقات استجابة HTTP في .NET](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft: الأحداث المرسلة من الخادم (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft: مشاركة الموارد عبر الأصول (CORS) في ASP.NET Core](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests: الطلبات المتدفقة](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### ما الخطوة التالية؟

- جرّب إنشاء أدوات MCP أكثر تقدمًا تستخدم البث للتحليلات الآنية أو الدردشة أو التحرير التعاوني.
- استكشف دمج البث في MCP مع أُطر عمل الواجهات الأمامية (مثل React وVue وغيرها) لإجراء تحديثات مباشرة لواجهة المستخدم.
- التالي: [تصحيح الأخطاء باستخدام MCP Inspector](../13-mcp-inspector/README.md).
- اختياري: [استخدم Microsoft Foundry Toolkit](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->