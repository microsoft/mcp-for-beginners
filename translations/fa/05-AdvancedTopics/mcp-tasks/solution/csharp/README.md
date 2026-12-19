# تسک‌ها در C## (.NET)

این درس از [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

این نسخه از
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
بستهٔ رسمی به‌جای نوشتن دستی افزونه استفاده می‌کند. ابتدا
[مروری بر درس](../../README.md) را بخوانید. راهکار [پایتون](../python/README.md)
آزمایشگاه کامل است. این یکی نمونه‌ای کوچک‌تر است. opt-in، شناسهٔ تسک،
handle تسک، polling، لغو و نحوهٔ اتصال هر تسک به فراخواننده‌ای را نشان می‌دهد که آن را
ایجاد کرده است.

## پیش‌نیازها

| ابزار یا بسته | نسخه |
| --- | --- |
| .NET SDK | 10.0.404 (هدف `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Tasks یک افزونه است، بنابراین در بستهٔ جداگانه‌ای عرضه می‌شود. بستهٔ اصلی
`ModelContextProtocol` آن را شامل نمی‌شود.

## فایل‌ها

| فایل | کاربرد |
| --- | --- |
| `TasksReport.csproj` | پروژه و نسخه‌های تثبیت‌شدهٔ بسته‌های آن. |
| `ReportTools.cs` | ابزار کندی که `generate_report` از تسک‌ها اطلاعی ندارد. |
| `OwnedTaskStore.cs` | یک `IMcpTaskStore` wrapper که هر تسک را به فراخواننده‌ای که آن را ایجاد کرده متصل می‌کند. |
| `Program.cs` | سرور stdio. `AddReportServer` ابزار را ثبت می‌کند و فراخوانی می‌کند `WithTasks(store)`. |
| `SelfTest.cs` | پنج بررسی پذیرش در برابر SDK واقعی که با `--self-test`. |

## اجرای خودآزمایی

در این پوشه:

```powershell
dotnet run -- --self-test
```

کد خروجی `0` فقط زمانی صفر است که همهٔ بررسی‌ها موفق شوند. این خروجی را انتظار داشته باشید. شناسه‌های تسک
در هر اجرا متفاوت‌اند.

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

چهار بررسی نخست دو فراخواننده، Alice و Bob، را از طریق جریان‌های درون‌حافظه‌ای به هم متصل می‌کنند.
هر فراخواننده نمونهٔ سرور خودش را دارد، اما هر دو یک مخزن تسک را به اشتراک می‌گذارند؛ درست مانند دو کاربر واردشده به یک استقرار.
آخرین بررسی این برنامه را به‌عنوان سرور stdio در یک فرایند فرزند اجرا می‌کند.
‌

هر کلاینت نسخهٔ `McpClientOptions.ProtocolVersion` را تثبیت می‌کند، `2026-07-28`بنابراین
سروری که فقط با نسخه‌ای قدیمی‌تر صحبت می‌کند، باعث شکست اجرا می‌شود. این برنامه به نسخهٔ
قدیمی‌تر برنمی‌گردد.

## اجرای سرور

بدون `--self-test`، برنامه یک سرور MCP مبتنی بر stdio است. یک میزبان MCP را به آن
متصل کنید:

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

گزارش‌ها به stderr می‌روند، چون stdout حامل پیام‌های JSON-RPC است.

## نحوهٔ کار

سرور فقط یک‌بار opt-in می‌کند:

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` افزونهٔ `io.modelcontextprotocol/tasks` را اعلام می‌کند و
ارائه می‌دهد `tasks/get`, `tasks/update`، و `tasks/cancel`. به‌طور پیش‌فرض هر ابزار
می‌تواند به‌صورت تسک اجرا شود. فراخوانی فقط زمانی به تسک تبدیل می‌شود که درخواست opt-in کند:

- `CallToolAsync` opt-in نمی‌کند، بنابراین نتیجه به‌صورت درون‌خطی همراه با
  `resultType: "complete"`.
- `CallToolAsTaskAsync` افزونه را به درخواست اضافه می‌کند. سرور برمی‌گرداند
  یک `CreateTaskResult` همراه با `resultType: "task"`، یک شناسهٔ تسک و یک بازهٔ polling، سپس ابزار را در پس‌زمینه اجرا می‌کند.
  بازهٔ polling، سپس ابزار را در پس‌زمینه اجرا می‌کند.
- `GetTaskAsync(taskId)` برمی‌گرداند `working` تا زمانی که تسک به وضعیت
  `completed`, `failed`برسد، یا `cancelled`برسد. بین فراخوانی‌ها `PollIntervalMs` مکث کنید.
- `CancelTaskAsync(taskId)` فقط اعلام می‌کند که می‌خواهید تسک متوقف شود. همچنان
  polling کنید تا وضعیت نهایی را ببینید. تسکی که قبلاً تمام شده باشد، وضعیت خود را حفظ می‌کند.
  وضعیت خود را حفظ می‌کند.

## اتصال تسک‌ها به فراخواننده

`InMemoryMcpTaskStore` ردیابی نمی‌کند چه کسی یک تسک را ایجاد کرده است. به‌تنهایی، هر
کلاینتی که شناسهٔ تسک را به دست آورد می‌تواند آن تسک را بخواند یا لغو کند. `OwnedTaskStore`
مخزن مشترک را یک‌بار برای هر فراخواننده درون wrapper قرار می‌دهد:

- `CreateTaskAsync` فراخواننده را به‌عنوان مالک ثبت می‌کند.
- `GetTaskAsync` برمی‌گرداند `null` برای تسکِ فراخواننده‌ای دیگر. سپس SDK
  پاسخ می‌دهد `-32602 Unknown task`؛ همان خطایی که برای شناسهٔ ناموجود برمی‌گرداند، بنابراین
  هیچ‌کس نمی‌تواند شناسه‌های تسکِ فراخوانندگان دیگر را بررسی کند.
- `SetCancelledAsync` و `ResolveInputRequestsAsync` همان خطا را ایجاد می‌کنند
  برای تسکِ فراخواننده‌ای دیگر.

رد درخواست لغو باید **خطا بیندازد**. در SDK 2.4.1، `tasks/cancel` هندلر
نادیده می‌گیرد `bool` که `SetCancelledAsync` برمی‌گرداند. سپس تسک را لغو می‌کند
اگر کارِ در حال اجرا روی همان نمونهٔ سرور باشد، و در هر صورت
تأیید می‌کند. بررسی `different caller denied` در صورت نادیده‌گرفتن فراخواننده توسط مخزن یا برگرداندن
به‌جای خطا انداختن، شکست می‌خورد. `false` به‌جای خطا انداختن، شکست می‌خورد.

## محدودیت‌ها

- **مخزن درون‌حافظه‌ای.** تسک‌ها پس از راه‌اندازی مجدد باقی نمی‌مانند. راهکار
  [پایتون](../python/README.md) یک مخزن SQLite پایدار را نشان می‌دهد که
  تسکی را از فرایند جدیدی از سر می‌گیرد.
- **هویت فراخواننده یک رشتهٔ ثابت است.** stdio یک کاربر محلی دارد، بنابراین
  سرور از `local:stdio`استفاده می‌کند. در HTTP، فراخواننده را از هویتِ
  احراز هویت‌شده استخراج کنید. این اتصال HTTP در این نمونه **تأییدنشده است**: این نمونه
  نه آن را پیاده‌سازی می‌کند و نه می‌آزماید.
- **هر دو بسته را با هم ارتقا دهید.** `ModelContextProtocol.Extensions.Tasks`
  2.4.1 دقیقاً به `ModelContextProtocol` 2.4.1 (`[2.4.1]`)وابسته است، پس
  هر دو را روی یک نسخه تثبیت کنید. پیش از ارتقا،
  [یادداشت‌های انتشار](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  را بخوانید.
- **ابتدا کلاینت‌ها را ارتقا دهید.** از نسخهٔ 2.4.1 به بعد، نتایج Tasks همیشه شامل
  `ttlMs`می‌شوند و طول عمر نامحدود به‌صورت `"ttlMs": null`ارسال می‌شود. کلاینت‌های Tasks
  در نسخهٔ 2.4.0 نمی‌توانند آن را بخوانند `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  این سرور مقدار `DefaultTimeToLive` را روی ۱۵ دقیقه تنظیم می‌کند، بنابراین یک عدد می‌فرستد.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->