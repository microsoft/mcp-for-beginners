# کارت مهاجرت# C

> این درس برای [مشخصات MCP نسخهٔ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

از این کارت برای انتقال یک همتای# ‏MCP در C از بازبینی 2025-11-25 به
نسخهٔ 2026-07-28 با# ‏SDK رسمی C نسخهٔ 2.4.1 استفاده کنید. این کارت وصلهٔ 2.4.0 به 2.4.1،
‏HTTP بدون حالت، کلاینت‌های مبتنی بر کشف در اولویت، APIهای منسوخ‌شده و محل قرارگیری افزونهٔ
‏Tasks را پوشش می‌دهد.

## کتابخانه را انتخاب کنید

- **‏SDK رسمی.** از# ‏SDK نسخهٔ 2.4.1 روی .NET SDK 10.0.404 (با زمان اجرای 10.0.15 استفاده کنید),
  که `net10.0`‏C را# در ردهٔ ۱
  [فهرست SDK](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` نسخهٔ 2.4.1: میزبانی، تزریق وابستگی و stdio.
  - `ModelContextProtocol.AspNetCore` نسخهٔ 2.4.1: سرورهای Streamable HTTP
    (`WithHttpTransport` و `MapMcp`).
  - `ModelContextProtocol.Core` نسخهٔ 2.4.1 از طریق هر دو بسته دریافت می‌شود.
- **یک بسته، هر دو بازبینی.** برخلاف Java، بستهٔ جداگانه‌ای برای «مدرن»
  وجود ندارد. بازبینی را با `ProtocolVersion` در سرور و
  در گزینه‌های کلاینت انتخاب می‌کنید.

## از 2.4.0 به 2.4.1

[نسخهٔ 2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
در 2026-12-04 منتشر شد. این یک وصلهٔ سریال‌سازی است، نه تغییری در پروتکل. نمای
[مقایسه](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
کد کشف یا مذاکرهٔ کلاینت را دست نمی‌زند. سه تغییر عبارت‌اند از:

- **محتوای حاشیه‌نویسی‌شده
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  در نسخهٔ 2.4.0، محتوایی که حاوی `annotations` و پیوندهای منبعی که حاوی `icons`
  بودند سریال‌سازی نمی‌شدند. کلاینت `-32603` «خطایی رخ داد.» را دریافت می‌کرد. نسخهٔ 2.4.1
  این مشکل را برطرف می‌کند.
- **ویژگی‌های تهی
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  اکنون گزینه‌های پیش‌فرض سریال‌ساز، `null` ویژگی‌های تعریف‌شده توسط کاربر را
  در `structuredContent` و همچنین در آرگومان‌های ابزاری که کلاینت‌ها می‌فرستند می‌نویسند. انواع
  پروتکل همچنان اعضای تهی را حذف می‌کنند. اکنون سرور Tasks همیشه می‌نویسد `ttlMs`
  (`null` یعنی نامحدود)و کلاینت Tasks نسخهٔ 2.4.0 نمی‌تواند
  `"ttlMs": null`را بخواند. ابتدا کلاینت‌های Tasks را ارتقا دهید یا برای مخزن مقداری محدود تعیین کنید
  `DefaultTimeToLive`.
- **رسانهٔ نمونه‌برداری
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  داده‌های تصویر و صدا در نمونه‌برداری دیگر دوبار کدگذاری base64 نمی‌شوند.

هیچ‌یک از این تغییرها روی فراخوانی‌هایی که نمونه‌های C در این درس انجام می‌دهند اثر ندارند. همهٔ نمونه‌های# ‏C
که با `0 Warning(s)` و `0 Error(s)` ساخته شده‌اند، مجموعهٔ آزمون خود را روی هر دو
نسخه گذراندند. بررسی‌های قراردادی در
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) دو
اصلاح را اثبات می‌کنند. در نسخهٔ 2.4.0 به دلیل درست شکست می‌خورند:

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## سرور: HTTP بدون حالت، حالت پیش‌فرض است

`HttpServerTransportOptions.SessionMode` به‌طور پیش‌فرض از
`HttpServerSessionMode.Stateless` از تاریخ 2026-07-28 (به‌موجب SEP-2567). `Stateless` یک
ویژگیِ سهولت استفاده روی `SessionMode`: `Stateless = true` را انتخاب می‌کند
`HttpServerSessionMode.Stateless`. نمونه‌های این درس آن را صریحاً تنظیم می‌کنند تا
قصد استفاده روشن باشد:

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | درخواست‌های نسخهٔ 2026-07-28 | `initialize` کلاینت‌ها |
| --- | --- | --- |
| `Stateless` (پیش‌فرض) | برای هر درخواست ارائه می‌شود. هیچ `Mcp-Session-Id`وجود ندارد؛ GET، DELETE و `/sse` غیرفعال‌اند. | بدون نشست؛ هر درخواست مستقل است. |
| `Stateful` | با `-32022`رد می‌شود، بنابراین کلاینتی که از هر دو مسیر پشتیبانی می‌کند به نسخهٔ پایین‌تر برمی‌گردد. | یک نشست دریافت کنید. |
| `StatefulForInitializeClients` | برای هر درخواست در همان نقطهٔ پایانی ارائه می‌شود. | یک نشست دریافت کنید. برای مهاجرت تدریجی کلاینت‌ها از این روش استفاده کنید. |

حالت بدون‌حالت نمی‌تواند درخواست‌هایی از سرور به کلاینت ارسال کند. به‌جای آن از درخواست‌های
چندمرحله‌ای (`input_required`) استفاده کنید؛ بنگرید به
[درس ۱۸](../../18-multi-round-trip/README.md). گزینه‌هایی که فقط در
حالت نشست معنا دارند، مانند `IdleTimeout`, `MaxIdleSessionCount`و
`EventStreamStore`در حالت `MCP9006`.

`McpServerOptions.ProtocolVersion` منسوخ شده‌اند. تعیین می‌کند سرور چه چیزی را می‌پذیرد:

- `null`: هر پنج بازبینی. `initialize` کلاینت‌ها نسخه‌ای را که درخواست می‌کنند دریافت می‌کنند
  یا `2025-11-25`. کلاینت‌های کشف، `2026-07-28`.
- `"2026-07-28"`دریافت می‌کنند: سرور رد می‌کند `initialize`.
- مقداری قدیمی‌تر: سرور فرادادهٔ هر درخواستِ نسخهٔ 2026-07-28 را رد می‌کند.

## کلاینت: ابتدا کشف، سپس بازگشت به نسخهٔ پایین‌تر

`McpClientOptions.ProtocolVersion` مذاکره را کنترل می‌کند:

- **`null` (پیش‌فرض).** کلاینت نسخهٔ 2026-07-28 را ترجیح می‌دهد و با
  `server/discover`کاوش می‌کند. اگر کاوش با خطا مواجه شود یا مهلتش تمام شود، به
  `initialize` دست‌دهی برمی‌گردد و به نسخه‌ای که سرور ارائه می‌کند تنزل می‌کند.
- **`"2026-07-28"`.** این هم نسخهٔ درخواستی است و هم حداقل نسخه.
  کلاینت هرگز به نسخهٔ پایین‌تر برنمی‌گردد؛ در عوض `McpException` پرتاب می‌کند. هر
  درخواست شامل `io.modelcontextprotocol/protocolVersion` در `_meta`.
- **نسخه‌ای قدیمی‌تر، مانند `"2025-11-25"`.** کلاینت از کاوش صرف‌نظر می‌کند
  و از `initialize`.

کاوش تا `DiscoverProbeTimeout`منتظر می‌ماند؛ مقدار پیش‌فرض ۵ ثانیه است. فرزند stdio که سرد شروع می‌شود،
مانند `dotnet` بارگذاری یک DLL روی عامل ساخت شلوغ، ممکن است به‌موقع
نرسد. در این صورت کلاینت مقیدشده این خطا را پرتاب می‌کند: «سرور از نسخهٔ پروتکل درخواستی
‏'2026-07-28' پشتیبانی نمی‌کند»؛ کلاینت نامقید نیز بی‌سروصدا به نسخهٔ پایین‌تر برمی‌گردد
`initialize`. برای همتاهایی که شروع سرد دارند، مهلت را افزایش دهید:

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

این اتفاق هنگام اعتبارسنجی نسخهٔ 2.4.1 رخ داد. وقتی چند مجموعهٔ آزمون هم‌زمان اجرا می‌شدند،
آزمون‌های کلاینت SDK مبتنی بر stdio در درس‌های ۱۷ و ۱۸ با آن خطا شکست خوردند. آن‌ها را
به‌تنهایی اجرا کنید؛ هر دو مجموعهٔ آزمون دو بار با موفقیت گذشتند.

## هشدار APIهای منسوخ‌شده هنگام کامپایل

‏Roots، نمونه‌برداری و ثبت گزارش، `MCP9005`تشخیصی مشترکی دارند. متن هر پیام این است:
«ویژگی *از* نسخهٔ مشخصات 2026-07-28 منسوخ شده است
و ممکن است در نسخه‌ای آینده حذف شود. برای اطلاعات بیشتر به SEP-2577 مراجعه کنید.»
اعضای متأثر عبارت‌اند از:

- ‏Roots: `McpClientHandlers.RootsHandler` و `McpServer.RequestRootsAsync`.
- نمونه‌برداری: `McpClientHandlers.SamplingHandler`که هر دو `McpServer.SampleAsync`
  اضافه‌بار دارند، `McpServer.AsSamplingChatClient`و
  `McpServerOptions.MaxSamplingOutputTokens`.
- ثبت گزارش: `McpServer.AsClientLoggerProvider`.

هر هشدار را کاری برای مهاجرت در نظر بگیرید. به‌جای سرکوب هشدار، درخواست‌های سرور به کلاینت را به
درخواست‌های چندمرحله‌ای منتقل کنید. اگر ناچارید
فراخوانی‌ای را برای همتاهای قدیمی‌تر `MCP9005` حفظ کنید، فقط پیرامون همان فراخوانی هشدار
را سرکوب کنید. APIهای منسوخ‌شدهٔ دیگری که باید بررسی شوند: `MCP9004` (‏SSE قدیمی), `MCP9006` (گزینه‌های
‏HTTP مخصوص نشست), و `MCP9007` (`AuthorizationRedirectDelegate`؛ از
`AuthorizationCallbackHandler`)استفاده کنید. بنگرید به
[فهرست تشخیص‌ها](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
نمونه‌های# ‏C
در این مخزن بدون هشدار ساخته می‌شوند، بنابراین هیچ‌یک از این APIها را فراخوانی نمی‌کنند.

## ‏Tasks بسته‌ای جداگانه است

افزونهٔ Tasks با عنوان
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
منتشر می‌شود. وابستگی بسته دقیقاً به `ModelContextProtocol [2.4.1]`است، پس هر دو را
با هم ارتقا دهید. این افزونه آزمایشی علامت‌گذاری نشده است.

- سرور: `WithTasks(store)` نسخهٔ `io.modelcontextprotocol/tasks` را اعلام می‌کند و
  ارائه می‌دهد `tasks/get`, `tasks/update`، و `tasks/cancel`.
- کلاینت: `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`و
  `CallToolWithPollingAsync`.

دو مورد باقی‌مانده را باید خودتان برطرف کنید:

- `InMemoryMcpTaskStore` ‏، وظیفه‌ای را به فراخوانندهٔ آن پیوند نمی‌دهد.
- ‏ `tasks/cancel` گرداننده، درخواست را تأیید می‌کند، حتی اگر مخزن
  آن را نپذیرد. برای رد کردن درخواست لغو، مخزن باید خطا پرتاب کند.

نمونهٔ [‏C# ‏Tasks](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
فعال‌سازی اختیاری، نظرسنجی، لغو و مخزنی را نشان می‌دهد که هر وظیفه را به فراخوانندهٔ آن پیوند می‌دهد.

## اجرای آن

از .NET SDK 10.0.404 و Python 3.13.17 استفاده کنید. آزمون‌های Python فقط از
کتابخانهٔ استاندارد استفاده می‌کنند. هر بلوک از ریشهٔ مخزن آغاز می‌شود.

هستهٔ بدون‌حالت
([درس ۱۷](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

چندمرحله‌ای
([درس ۱۸](../../18-multi-round-trip/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\18-multi-round-trip\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

آزمون‌های دود و بررسی‌های قراردادی SDK برای ماژول ۰۳: هفت پروژهٔ فهرست‌شده در
را بسازید [راهنمای آزمون .NET](../../tests/dotnet/README.md)، سپس اجرا کنید:

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

‏Tasks:

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

در نسخهٔ 2.4.1 انتظار این نتایج را داشته باشید:

- **ساخت:** `0 Warning(s)` و `0 Error(s)` برای هر پروژه.
- **آزمون پروتکل درس ۱۷:** `Ran 5 tests` و `OK`.
- **آزمون رونوشت درس ۱۷:** `Ran 1 test` و `OK`. این آزمون هر
  نه گام رونوشت سیم مشترک را بازپخش می‌کند، از
  `first-request-without-discovery` تا `missing-envelope`.
- **آزمون پروتکل درس ۱۸:** `Ran 5 tests` و `OK`.
- **آزمون‌های دود:** سه `PASS contract` خط (تثبیت پروتکل، خروجی ساخت‌یافتهٔ تهی‌پذیر
  و محتوای حاشیه‌نویسی‌شده)را بررسی می‌کنند، سپس
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **‏Tasks:** پنج `PASS` بررسی را انجام می‌دهد، سپس
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

این بررسی‌ها کشف، پوشش هر درخواست و خطاهای نسخه،
راهنمای کش، شناسه‌های پیوندخورده به فراخواننده، درخواست‌های چندمرحله‌ای و
افزونهٔ Tasks را پوشش می‌دهند. آن‌ها `subscriptions/listen` یا مجوزدهی را پوشش نمی‌دهند.

## آزمایش همتای قدیمی را اجرا کنید

‏ [‏C# آزمون خودکار مهاجرت](../solution/csharp/README.md) همتاهای ثابت‌شدهٔ
‏Python را در [`solution/python`](../solution/python/README.md) با SDK نسخهٔ
2.4.1 به کار می‌گیرد. ارتباط روی سیم را ثبت می‌کند و نشان می‌دهد کدام بازبینی اجرا شده است. به Python
نسخهٔ 3.10 یا بالاتر در `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

انتظار هفت `PASS` بررسی را داشته باشید، سپس
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

این اجرا رفتار کلاینتی را که در بالا شرح داده شد تأیید می‌کند و جزئیاتی را نشان می‌دهد که این
کارت در بخش‌های دیگر به آن‌ها نمی‌پردازد:

- **هر خطای JSON-RPC در کاوش باعث بازگشت به نسخهٔ پایین‌تر می‌شود,** از جمله `-32601`,
  `-32602`, `-32000`، و خطای مجوز `-32010`. در stdio، کلاینت
  نامقید ارسال می‌کند `initialize` پس از یک `-32010`. پوشش آزمایشگاه آن
  `ConnectAsync` را متوقف می‌کند `initialize` پیش از آنکه به سیم برسد.
- **خطاهای HTTP 401 و 403 باعث بازگشت به نسخهٔ پایین‌تر نمی‌شوند.** آن‌ها به‌صورت
  `HttpRequestException`نمایان می‌شوند و فقط `server/discover` ارسال می‌شود. یک
  خطای HTTP 400 خالی باعث بازگشت به نسخهٔ پایین‌تر می‌شود.
- **مهلت زمانی کاوش که تمام شود، ارسال می‌شود `notifications/cancelled`,** و سپس `initialize`.
- **کلاینت مقیدشده همچنان کاوش می‌کند,** و سپس پیش از `McpException` خطا پرتاب می‌کند
  `initialize`. پس از یک `-32010`، پیام همچنان می‌گوید سرور «ظاهراً
  به دست‌دهی initialize نیاز دارد»، پس برای یافتن علت واقعی، ردگیری را بخوانید.
- **یک `{}` نتیجهٔ کشف خالی `JsonException`** به‌جای بازگشت به نسخهٔ پایین‌تر، خطا پرتاب می‌کند
  .
- **کلاینت `structuredContent` را اعتبارسنجی نمی‌کند `outputSchema`.**
  خودتان آن را اعتبارسنجی کنید.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->