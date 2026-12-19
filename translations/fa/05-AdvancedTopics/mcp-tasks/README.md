# افزونهٔ Tasks: بازگرداندن یک وظیفه، نه یک وعده

این درس بر اساس [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

اجرای بعضی فراخوانی‌های ابزار بیشتر از زمانی طول می‌کشد که کارخواه باید منتظر بماند. با افزونهٔ Tasks،
یک سرور می‌تواند به‌جای `tools/call` یک نتیجه،
پاسخی حاوی شناسهٔ وظیفه بدهد. کارخواه آن شناسه را ذخیره می‌کند، اتصال را قطع می‌کند و بعداً دوباره سراغ آن می‌آید.
حتی پس از راه‌اندازی مجدد نیز می‌تواند پیگیری کند.

وظیفه را مثل رسید امانت‌داری لباس در نظر بگیرید. لباستان را تحویل می‌دهید و به‌جای انتظار کنار پیشخوان،
رسیدی می‌گیرید. می‌توانید بروید، بعداً فقط با
رسید برگردید و بپرسید آیا لباستان آماده است یا نه. البته رسید ثابت نمی‌کند که
لباس متعلق به شماست، بنابراین متصدی همچنان هویتتان را بررسی می‌کند.

> [!IMPORTANT]
> Tasks یک **افزونهٔ رسمی MCP است،**, نه بخشی از پروتکل اصلی. صفحهٔ
> [مروری بر افزونه‌ها](https://modelcontextprotocol.io/extensions/overview)
> آن را در وضعیت **بتا**, و در مسیر تبدیل‌شدن به هسته (قرار می‌دهد؛ صفحه در تاریخ ۲۰۲۶-۱۲-۰۴ بررسی شده است و
> تاریخی برای رسیدن به آن مرحله ارائه نمی‌کند). کارخواه و سرور فقط پس از
> مذاکره بر سر پشتیبانی از آن، از افزونه استفاده می‌کنند. SDK پایتون 2.3.0 پیاده‌سازی داخلی Tasks ندارد.
> تنها انواع وظیفهٔ آن، انواع آزمایشی قدیمی‌ترِ 2025-11-25 هستند. این آزمایشگاه
> قرارداد سیمی افزونه را خودش و با استفاده از قلاب‌های افزونهٔ SDK پیاده‌سازی
> می‌کند: `Extension` و `MethodBinding` در سمت سرور، و `ClientExtension`
> و `ResultClaim` در سمت کارخواه.

## اهداف یادگیری

- برای هر درخواست، به‌صورت اختیاری از `io.modelcontextprotocol/tasks` پشتیبانی کنید و نشان دهید که یک
  سرور هرگز برای کارخواهی که این گزینه را فعال نکرده است از Tasks استفاده نمی‌کند.
- هر دو شکل نتیجه را از یک ابزار مدیریت کنید: یک نتیجهٔ فوری `CallToolResult` و
  یک `CreateTaskResult` نتیجهٔ دارای وظیفه با `resultType: "task"`.
- شناسهٔ وظیفه را ذخیره کنید، کارخواه و سرور را دوباره راه‌اندازی کنید و همان
  شناسه را تا تکمیل‌شدن، با `tasks/get`.
- به پیشنهاد سرور برای `pollIntervalMs`تأخیر احترام بگذارید و اگر سرور پیشنهادی نداد، از افزایش تدریجی تأخیر
  همراه با نوسان تصادفی استفاده کنید.
- به درخواست ورودیِ حین اجرای وظیفه با `tasks/update`.
- پاسخ دهید. نتایج و خطاهای نهایی را بخوانید و `tasks/cancel` را یک درخواست
  بدانید، نه یک تضمین.
- دسترسی به شناسهٔ وظیفه را برای فراخواننده‌ای دیگر رد کنید.
- قواعد عمومی مذاکرهٔ افزونه‌ها در SEP-2133 را برای هر
  افزونه‌ای، نه فقط Tasks، اعمال کنید.

## پیش‌نیازها

درس‌های [درخواست‌های بدون وضعیت](../../03-GettingStarted/17-stateless-core/README.md),
[درخواست‌های چندمرحله‌ای](../../03-GettingStarted/18-multi-round-trip/README.md),
و [قابلیت‌های پیشرفتهٔ پروتکل](../mcp-protocol-features/README.md)را کامل کنید. درس
درخواست‌های چندمرحله‌ای توضیح می‌دهد `inputRequests` و `inputResponses`را که
Tasks دوباره از آن‌ها استفاده می‌کند.

| زبان | محیط اجرا | نسخهٔ ثابت SDK | دستورالعمل‌ها |
| --- | --- | --- | --- |
| پایتون | Python 3.13.17 | `mcp==2.3.0` | [راهکار پایتون](solution/python/README.md) |

به منابع ابری یا اعتبارنامهٔ مدل نیازی نیست. این نمونه از انتقال
stdio استفاده می‌کند. آزمون‌ها سرور را با HTTP جریانی، درون حافظه و با دو فراخوانندهٔ نمونه نیز اجرا می‌کنند.
حدود ۶۰ تا ۷۵ دقیقه زمان در نظر بگیرید.

## بدانید چه زمانی از وظیفه استفاده کنید

چند قابلیت MCP به مسئلهٔ «این کار زمان می‌برد» می‌پردازند. هرکدام به پرسش متفاوتی پاسخ
می‌دهند.

| سازوکار | پاسخ به چه پرسشی می‌دهد؟ | مدت دوام |
| --- | --- | --- |
| اعلان‌های پیشرفت | «این درخواست چطور پیش می‌رود؟» | فقط تا زمانی که جریان پاسخ درخواست باز است. ببینید [قابلیت‌های پیشرفتهٔ پروتکل](../mcp-protocol-features/README.md#progress-and-cancellation). |
| اشتراک‌ها | «وقتی فهرست تغییر کرد به من خبر بده.» | فقط تا زمانی که یک `subscriptions/listen` جریان باز است. ببینید [اشتراک‌ها](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | «بعداً دوباره پیگیری می‌کنم.» | سرور وضعیت وظیفه را نگه می‌دارد؛ بنابراین تا پایان TTL آن، پس از قطع اتصال نیز باقی می‌ماند. |
| کلید تکرارناپذیری یا کلید عملیات | «آیا این کار را قبلاً انجام داده‌اید؟» | تا زمانی که برنامهٔ شما آن را ذخیره کند. این یک انتخاب طراحی در سطح برنامه است، نه قابلیتی از MCP. |

یک کلید تکرارناپذیری مانع می‌شود که تماسِ تکرارشده عارضهٔ جانبی را دوباره اجرا کند. شناسهٔ
کاری که یک ابزار به‌صورت متن برمی‌گرداند، صرفاً محتوای یک نتیجهٔ معمولی است. در هر دو
حالت، یک کارخواه عمومی MCP نمی‌تواند برای دریافت نتیجه نظرسنجی کند و سرور هرگز
برنمی‌گرداند `resultType: "task"`. اما در Tasks، خود پروتکل
شناسه، روش نظرسنجی، تبادل ورودی و وضعیت‌های نهایی را تعریف می‌کند؛ بنابراین
هر کارخواهی که از افزونه پشتیبانی کند می‌تواند وظیفه را پیگیری کند.

## مذاکره بر سر یک افزونه

قواعد افزونه‌ها، صرف‌نظر از اینکه از کدام‌یک استفاده می‌کنید، یکسان است. صفحهٔ
[نسخه‌بندی](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
می‌گوید:

- شناسه‌های افزونه **باید** از قواعد نام‌گذاری `_meta` کلید پیروی کنند و پیشوندی
  الزامی داشته باشند. شناسه‌ای مانند `tasks` به‌تنهایی معتبر نیست.
- اگر یکی از طرفین از افزونه‌ای پشتیبانی کند و طرف دیگر نکند، طرف پشتیبان
  باید **یا** به رفتار پروتکل اصلی برگردد یا
  درخواست را با خطای مناسب رد کند.
- افزونه‌ها **باید** رفتار جایگزین مورد انتظارشان را مستند کنند.

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) اضافه می‌کند که
پیشوند فروشنده **باید** نام دامنه‌ای وارونه باشد، مانند
`io.modelcontextprotocol` یا `com.example`. افزونه‌های رسمی از
`io.modelcontextprotocol` پیشوند استفاده می‌کنند.

در نسخهٔ 2026-07-28 دست‌دهی‌ای وجود ندارد؛ بنابراین مذاکره در هر درخواست انجام می‌شود.
کارخواه افزونه را در درخواست، زیر `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

اعلام می‌کند. سرور همان شناسه را زیر `capabilities.extensions` در
نتیجهٔ `server/discover` خود اعلام می‌کند. مقدار `{}` یعنی «پشتیبانی می‌شود، بدون تنظیمات».

این آزمایشگاه رفتار جایگزین خود را چنین مستند می‌کند:

| کارخواه Tasks را اعلام نمی‌کند و ... را فراخوانی می‌کند | سرور ... | دلیل |
| --- | --- | --- |
| `generate_report` | گزارش را هم‌زمان اجرا می‌کند و یک نتیجهٔ معمولی و کامل برمی‌گرداند. | بازگشت به رفتار پروتکل اصلی ممکن است؛ بنابراین سرور با ظرافت به حالت ساده‌تر برمی‌گردد. |
| `generate_report` با `require_approval: true` | خطای `-32021` برمی‌گرداند `data.requiredCapabilities.extensions`. | تأیید حین اجرا به یک وظیفه نیاز دارد؛ بنابراین سرور باید درخواست را رد کند. |
| `tasks/get`, `tasks/update`، یا `tasks/cancel` | خطای `-32021`. | مشخصات Tasks این رفتار را برای کارخواهانی که افزونه را اعلام نکرده‌اند الزامی می‌داند. |

SDK نیز قاعدهٔ پیشوند را اعمال می‌کند. تعریف یک زیرکلاس `Extension` از
با شناسه‌ای بدون پیشوند، باعث بروز `TypeError` می‌شود؛ به‌محض اینکه پایتون
کلاس را بخواند.

## نحوهٔ کار یک وظیفه

```mermaid
sequenceDiagram
    autonumber
    participant C1 as Client, first run
    participant S as Server
    participant DB as SQLite task store
    participant C2 as Client, after restart

    C1->>S: tools/call generate_report, _meta declares io.modelcontextprotocol/tasks
    S->>DB: Insert the task and its owner, then commit
    S-->>C1: resultType task, taskId, status working, pollIntervalMs 250
    C1->>C1: Save handle.json and exit
    C2->>S: tasks/get with taskId, Mcp-Name header set to taskId
    S->>DB: Load the task for this caller only
    S-->>C2: status input_required, inputRequests approval-1
    C2->>S: tasks/update with inputResponses approval-1
    S-->>C2: Empty acknowledgment
    C2->>S: tasks/get with taskId
    S-->>C2: status completed, result holds the CallToolResult
```

یک وظیفه همیشه یکی از پنج وضعیت را دارد.

| وضعیت | پایانی | چه چیزی `tasks/get` را شامل می‌شود |
| --- | --- | --- |
| `working` | خیر | `pollIntervalMs` اگر سرور مقداری پیشنهاد کند |
| `input_required` | خیر | `inputRequests`، همراه با همهٔ درخواست‌های در انتظار |
| `completed` | بله | `result`، نتیجهٔ درخواست اصلی، حتی اگر دارای `isError: true` |
| `failed` | بله | `error`، خطای JSON-RPC که وظیفه را پایان داده است |
| `cancelled` | بله | چیز دیگری ندارد |

## اجرای آزمایشگاه

را تنظیم کنید [راهکار پایتون](solution/python/README.md)و سپس این دستور را از
`solution/python`:

```powershell
python -W error client.py
```

اجرا کنید. کارخواه سه فرایند جداگانهٔ سرور را از طریق stdio راه‌اندازی می‌کند. هر سه از
یک فایل SQLite استفاده می‌کنند. خروجی‌ای شبیه این می‌بینید:

```text
1. Call without opting in to Tasks
2. Call with Tasks, save the handle, and disconnect
3. New client and new server process resume from the saved handle
  input requested (approval-1): Publish the report on 'quarterly incidents'? -> approve
{
  "protocolVersion": "2026-07-28",
  "withoutExtension": {
    "resultType": "complete",
    "text": "Report on quarterly incidents: 3 findings, 0 blockers."
  },
  "approvalWithoutExtension": {
    "code": -32021,
    "message": "Client did not declare required extension 'io.modelcontextprotocol/tasks'"
  },
  "handle": {
    "resultType": "task",
    "status": "working"
  },
  "resumed": {
    "status": "completed",
    "text": "Report on quarterly incidents: 3 findings, 0 blockers."
  }
}
```

| خروجی | آنچه نشان می‌دهد |
| --- | --- |
| `protocolVersion` | کارخواه و سرور از 2026-07-28 استفاده کردند. |
| `withoutExtension` | بدون فعال‌کردن گزینه، همان ابزار یک نتیجهٔ معمولی برگرداند. هیچ وظیفه‌ای ایجاد نشد. |
| `approvalWithoutExtension` | فراخوانی‌ای که بدون وظیفه نمی‌توانست تکمیل شود، با `-32021`. |
| `handle` | رد شد. پس از فعال‌کردن گزینه، سرور شناسهٔ وظیفه‌ای برگرداند. کارخواه آن را ذخیره کرد و اتصال را قطع کرد. |
| `input requested` | کارخواهی جدید که با فرایند سرور جدیدی ارتباط داشت، شناسهٔ ذخیره‌شده را نظرسنجی کرد و متوجه شد وظیفه به تأیید نیاز دارد. |
| `resumed` | پس از تأیید، وظیفه با همان متن گزارش تکمیل شد. |

### ردیابی سیمی را بخوانید

اجرایی با HTTP جریانی در
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
ذخیره شده است. این ردیابی هشت تبادل را نشان می‌دهد: `server/discover`، `tools/call` که یک
وظیفه برمی‌گرداند، چهار `tasks/get` نظرسنجی، یک `tasks/update`، و در پایان `tasks/get`.
هر درخواست شامل `io.modelcontextprotocol/protocolVersion: 2026-07-28`
در `_meta`است. شناسه‌های وظیفه با `<taskId>`جایگزین شده‌اند. این هم نظرسنجی‌ای که
وظیفهٔ در انتظار ورودی را پیدا می‌کند:

```json
{
  "request": {
    "headers": {
      "mcp-protocol-version": "2026-07-28",
      "mcp-method": "tasks/get",
      "mcp-name": "<taskId>"
    },
    "body": {
      "jsonrpc": "2.0",
      "id": 6,
      "method": "tasks/get",
      "params": {
        "taskId": "<taskId>",
        "_meta": {
          "io.modelcontextprotocol/protocolVersion": "2026-07-28",
          "io.modelcontextprotocol/clientInfo": { "name": "mcp", "version": "0.1.0" },
          "io.modelcontextprotocol/clientCapabilities": {
            "extensions": { "io.modelcontextprotocol/tasks": {} }
          }
        }
      }
    }
  },
  "response": {
    "status": 200,
    "body": {
      "jsonrpc": "2.0",
      "id": 6,
      "result": {
        "resultType": "complete",
        "taskId": "<taskId>",
        "status": "input_required",
        "statusMessage": "Waiting for approval to publish.",
        "pollIntervalMs": 1000,
        "inputRequests": {
          "approval-1": {
            "method": "elicitation/create",
            "params": { "mode": "form", "message": "Publish the report on 'quarterly incidents'?" }
          }
        }
      }
    }
  }
}
```

این گزیده چند فیلد، مانند `createdAt`, `ttlMs`،
فیلد `requestedSchema`درخواست تأیید و `_meta`فیلد سرور را نشان نمی‌دهد. توجه کنید که
`tasks/get` نتیجه از `resultType: "complete"`استفاده می‌کند. فقط `CreateTaskResult`
از `tools/call` استفاده می‌کند. `"task"`.

برای بررسی ردیابی ثبت‌شده، اجرا کنید `python -W error wire_trace.py --check`
از `solution/python`.

## قواعد را بدانید

این قواعد از
[مشخصات Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
می‌آیند، مگر آنکه جدول خلاف آن را بگوید. واژه‌های کلیدی دقیقاً مطابق مشخصات هستند.

| قاعده | واژهٔ کلیدی | نمونهٔ آن در آزمایشگاه | منبع |
| --- | --- | --- | --- |
| سرور برای `CreateTaskResult` کارخواهی که این درخواست افزونه را در آن نگنجانده است، | **نباید** | `intercept_tool_call` ابتدا افزونه‌های اعلام‌شده در درخواست را بررسی می‌کند. | [مذاکرهٔ قابلیت‌ها][spec-negotiation] |
| سرور بنا به صلاحدید خود و برای هر درخواست، `CreateTaskResult` برمی‌گرداند | **می‌تواند** | `word_count` همیشه فوراً پاسخ می‌دهد. `generate_report` یک وظیفه برمی‌گرداند. | [مذاکرهٔ قابلیت‌ها][spec-negotiation] |
| کارخواهی که افزونه را اعلام می‌کند، آمادهٔ مدیریت هر دو نوع `CallToolResult` یا `CreateTaskResult` | **باید** | `TasksClientExtension` است. `resultType: "task"`. | [مذاکرهٔ قابلیت‌ها][spec-negotiation] |
| سروری که نمی‌تواند بدون وظیفه به کارخواهی که افزونه را اعلام نکرده پاسخ دهد، `-32021` برمی‌گرداند و نام افزونه را ذکر می‌کند | **باید** | `require_approval` بدون فعال‌سازی اختیاری | [مذاکرهٔ قابلیت‌ها][spec-negotiation] |
| `resultType` روی `"task"` است `CreateTaskResult` و هرگز در هیچ نتیجهٔ دیگری نیست | **باید**, **نباید** | شناسه‌ها از `"task"`. `tasks/*` نتیجه‌ها از `"complete"`. | [نتایج چندریخت][spec-polymorphic] |
| سرور `CreateTaskResult` را فقط پس از ایجاد پایدار وظیفه برمی‌گرداند | **نباید** | تراکنش درج در SQLite پیش از برگرداندن شناسه ثبت می‌شود. | [ایجاد وظیفه][spec-creation] |
| کارخواه‌ها به `pollIntervalMs`احترام می‌گذارند؛ این مقدار ممکن است در طول اجرای وظیفه تغییر کند | **باید**, **می‌توانند** | `TaskClient.wait` از جدیدترین بازه استفاده می‌کند: ۲۵۰ میلی‌ثانیه هنگام کار و ۱۰۰۰ میلی‌ثانیه هنگام انتظار برای ورودی. | [نظرسنجی وظیفه][spec-polling] |
| کارخواه‌ها شناسه‌های وظیفه را ذخیره می‌کنند تا نظرسنجی پس از راه‌اندازی مجدد از سر گرفته شود | **باید** | `save_handle` و `load_handle` | [نظرسنجی وظیفه][spec-polling] |
| برای `input_required`, `inputRequests` شامل همهٔ درخواست‌های در انتظار است | **باید** | `tasks/get` برمی‌گرداند `approval-1` تا زمانی که به آن پاسخ داده شود. | [نظرسنجی وظیفه][spec-polling] |
| کارخواه‌ها هر ورودیِ `inputRequests` را مانند درخواست مستقل متناظر با آن مدیریت می‌کنند | **باید** | سیاست پیش‌فرض پاسخ، `decline_all`، هر چیزی را که شخصی بررسی نکرده باشد رد می‌کند. | [درخواست‌های به‌روزرسانی وظیفه][spec-update] |
| هر کلیدِ `inputRequests` در سراسر عمر وظیفه یکتا است | **باید** | `approval-1` یک بار صادر می‌شود. کارخواه هر کلید را یک بار پاسخ می‌دهد. | [درخواست‌های به‌روزرسانی وظیفه][spec-update] |
| سرور تأیید می‌کند `tasks/update` با نتیجه‌ای خالی، و کلیدهایی را که در انتظار پاسخ نیستند نادیده می‌گیرد | **باید**, **بهتر است** | کلیدهای ناشناخته و تکراری تأیید می‌شوند، اما اثری ندارند. | [درخواست‌های به‌روزرسانی وظیفه][spec-update] |
| لغو با `tasks/cancel`انجام می‌شود، نه با `notifications/cancelled` | **نباید** | `TaskClient.cancel` | [لغو وظیفه][spec-cancel] |
| پس از تأیید لغو، وضعیت می‌تواند همچنان `working` باشد و در وضعیتی غیر از `cancelled` | **می‌تواند** | یک وظیفهٔ در حال اجرا در گام بعدی متوقف می‌شود. وظیفهٔ تکمیل‌شده همان‌طور `completed`. | [لغو وظیفه][spec-cancel] |
| `failed` هرگز برای نتیجهٔ ابزار با `isError: true`استفاده نمی‌شود. یک وظیفهٔ ناموفق شامل `error`است و بهتر است شامل `statusMessage` | **نباید**, **باید**, **بهتر است** | یک تأیید ردشده برابر است با `completed` با `isError`. یک خطای رندر برابر است با `failed` با `-32603`. | [خطاهای اجرای وظیفه][spec-exec-errors] |
| در Streamable HTTP، کلاینت مقدار `Mcp-Name` را برای `params.taskId` درخواست‌های `tasks/get`, `tasks/update`تنظیم می‌کند و `tasks/cancel` | **باید** | مدل‌های درخواست مقدار `name_param = "taskId"`را تنظیم می‌کنند، بنابراین SDK سرآیند را پر می‌کند. | [سرآیندهای مسیریابی][spec-routing] |
| یک `taskId` نامعتبر یا ناشناخته، `-32602` | **باید** برای `tasks/get`, **بهتر است** برای به‌روزرسانی و لغو باشد | هر سه متد مقدار `-32602` «Failed to retrieve task: Task not found» را برمی‌گردانند. | [خطاهای پروتکل][spec-protocol-errors] |
| کلاینتی که افزونه را اعلام نکرده و `tasks/get`, `tasks/update`یا `tasks/cancel` را ارسال کند، `-32021` | **باید** | `_load` متد `require_client_extension`. | [خطاهای پروتکل][spec-protocol-errors] |
| شناسه‌های وظیفه آن‌قدر آنتروپی دارند که شخص ثالث نتواند آن‌ها را حدس بزند | **باید** | `secrets.token_urlsafe(32)` | [ملاحظات امنیتی][spec-security] |
| سرور هر درخواست وظیفه را احراز هویت و مجازسازی می‌کند | **باید** | هر وظیفه همراه با مالک آن ذخیره می‌شود و فقط برای همان مالک بارگیری می‌شود. | [ملاحظات امنیتی][spec-security] |
| پس از پایان TTL، سرور می‌تواند یک وظیفه را `failed` علامت‌گذاری و حذف کند | **می‌تواند** | آزمایشگاه یک وظیفهٔ منقضی‌شده را حذف می‌کند و مقدار `-32602` «Task has expired» را برمی‌گرداند. | [نظرسنجی وظیفه][spec-polling] |
| در HTTP، سرور یک `Mcp-Name` را که با بدنه مطابقت نداشته باشد رد می‌کند و HTTP 400 برمی‌گرداند؛ `-32020` | **باید** (اصلی) | `check_routing_header` | [اعتبارسنجی سرور Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### تمرین در این آزمایشگاه

این انتخاب‌ها الزام‌های مشخصات نیستند. این‌ها روش‌های مهندسی هستند که
آزمایشگاه را امن‌تر می‌کنند یا دنبال‌کردن آن را آسان‌تر می‌سازند.

- **خطای یکسان برای وظیفهٔ متعلق به کاربر دیگری.** مشخصات،
  بررسی مجوز را برای هر درخواست وظیفه الزامی می‌کند، اما خطایی را برای
  کاربر نامناسب تعیین نمی‌کند. آزمایشگاه همان خطای `-32602` «Task not found» را که برای
  وظیفهٔ ناموجود برمی‌گرداند، تا فراخواننده نتواند بفهمد آیا وظیفهٔ شخص دیگری
  وجود دارد یا نه.
- **فاصله‌گذاری با نوسان تصادفی.** وقتی سرور یک فاصلهٔ زمانی پیشنهاد می‌کند، کلاینت
  به‌اندازهٔ آن زمان به‌علاوهٔ حداکثر ۱۰٪ نوسان تصادفی صبر می‌کند؛ این کار باعث پراکندگی درخواست‌های کلاینت‌های متعدد می‌شود. اگر پیشنهادی وجود نداشته باشد، فاصله از ۱ ثانیه تا حداکثر ۳۰ ثانیه افزایش می‌یابد.
  ثانیه افزایش می‌دهد.
  ثانیه.
- **`Mcp-Name` اعتبارسنجی برای `tasks/*`.** جدول سرآیندهای اصلی،
  `Mcp-Name` را فقط برای `tools/call`, `resources/read`، و `prompts/get`، فهرست می‌کند
  و SDK فقط همین متدها را بررسی می‌کند. از آنجا که مشخصات Tasks کلاینت‌ها را ملزم می‌کند
  ارسال کنند `Mcp-Name` برای مسیریابی، آزمایشگاه قانون اعتبارسنجی سرور اصلی را
  برای `tasks/*` نیز اعمال می‌کند، تا مسیریاب و سرور هرگز دربارهٔ
  این‌که درخواست مربوط به کدام وظیفه است، اختلاف نظر نداشته باشند.
- **کارگر تنبل.** گزارش شبیه‌سازی‌شده هر بار که
  وظیفه بارگیری می‌شود، بر اساس ساعت یک گام جلو می‌رود. به این ترتیب، آزمون‌ها قطعی می‌مانند.
  یک سرور واقعی کار را در پس‌زمینه یا در صف اجرا می‌کند.
- **ذخیره‌سازی SQLite.** SQLite برای اثبات ماندگاری یک وظیفه پس از راه‌اندازی مجدد کافی است.
  استقراری با چند نمونهٔ سرور به ذخیره‌سازی مشترک نیاز دارد،
  یا مسیریابی بر اساس `Mcp-Name` به نمونه‌ای که وظیفه را نگه می‌دارد.
- **یک هویت محلی در stdio.** stdio احراز هویت ندارد، بنابراین هر
  وظیفهٔ stdio به کاربر محلی تعلق دارد. در HTTP، وظایف متعلق به
  فراخوانندهٔ احراز هویت‌شده هستند.
- **توکن‌های آزمایشی ثابت.** آزمون‌های HTTP، `alice-token` و
  `bob-token`را می‌پذیرند. یک سرور واقعی توکن‌هایی را اعتبارسنجی می‌کند که سرور مجوزدهی
  صادر می‌کند.

> [!WARNING]
> شناسهٔ وظیفه به‌تنهایی اثبات نمی‌کند که فراخواننده مجاز به دیدن وظیفه است. مشخصات
> به سرور اجازه می‌دهد با شناسه‌های وظیفه مانند توکن‌های حامل برای وضعیت ذخیره‌شدهٔ خودش رفتار کند، اما
> همچنان بررسی احراز هویت و مجوز را برای هر درخواست وظیفه
> الزام می‌کند. هر وظیفه را به فراخواننده‌ای که آن را ایجاد کرده پیوند دهید.

## آشنایی با سرور

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) یک کلاس افزونه را تعریف می‌کند.
`intercept_tool_call` پیش از پردازش عادی ابزار در SDK اجرا می‌شود، بنابراین می‌تواند
شکل نتیجه را انتخاب کند:

```python
if not client_declared_tasks(ctx):
    if arguments.require_approval:
        # Mid-flight approval needs a task, so reject with -32021.
        require_client_extension(ctx, TASKS_EXTENSION)
    # Graceful degradation: run synchronously and return a core result.
    return await call_next(ctx)
record = self._create(principal_of(ctx), arguments)
return {"resultType": "task", **self._task_view(record)}
```

`methods()` ثبت می‌کند `tasks/get`, `tasks/update`و `tasks/cancel` به‌صورت
`MethodBinding` اشیایی که SDK فقط در نسخهٔ پروتکل
2026-07-28 ارائه می‌کند. هر متد وظیفه، وظیفه را به همین ترتیب بارگیری می‌کند:

1. بررسی کنید که `Mcp-Name` با `params.taskId` در HTTP مطابقت داشته باشد.
2. بررسی کنید که این درخواست افزونه را اعلام کرده باشد.
3. وظیفه را فقط برای فراخوانندهٔ مالک آن بارگیری کنید.
4. اگر TTL آن گذشته است، وظیفه را حذف و خطا برگردانید.
5. کار شبیه‌سازی‌شده را تا زمان کنونی پیش ببرید.

`tasks/cancel` فقط قصد را ثبت می‌کند. یک وظیفهٔ در حال اجرا در مرز گام بعدی
متوقف می‌شود. وظیفه‌ای که منتظر ورودی است، کاری در حال اجرا ندارد، بنابراین
فوراً لغو می‌شود. وظیفه‌ای که پیش‌تر پایان یافته، وضعیت پایانی خود را حفظ می‌کند.

این آزمایشگاه پیاده‌سازی نمی‌کند `tasks/result` یا `tasks/list`. این‌ها به
رابط برنامه‌نویسی آزمایشی قدیمی‌تر وظایف تعلق دارند و در این افزونه وجود ندارند.

## آشنایی با کلاینت

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) دو روش برای استفاده از وظیفه در اختیارتان می‌گذارد.

- **شفاف.** `TasksClientExtension` افزونه را اعلام می‌کند و
  نتایج را با `resultType: "task"`. `Client.call_tool` دریافت می‌کند، سپس وظیفه را برای شما نظرسنجی می‌کند
  و نتیجهٔ نهایی را برمی‌گرداند `CallToolResult`، بنابراین کد شما مانند فراخوانی‌ای به نظر می‌رسد که هرگز از وظیفه استفاده نکرده است.
  همانند
- **صریح.** `session.call_tool(..., allow_claimed=True)` مقدار خام
  دسته را برمی‌گرداند. آن را ذخیره کنید و بعداً به `TaskClient.wait`بدهید؛ این متد نظرسنجی می‌کند، به
  هر درخواست ورودی یک‌بار پاسخ می‌دهد و وضعیت پایانی را برمی‌گرداند.

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` یک وظیفهٔ پایانی را به چیزی تبدیل می‌کند که `tools/call` برمی‌گرداند.
برای `MCPError` خطا می‌دهد `failed` و `TaskCancelledError` برای
`cancelled`.

> [!NOTE]
> نمونهٔ نمایشی، درخواست ورودی را خودکار تأیید می‌کند تا بدون نیاز به
> شما اجرا شود. در یک میزبان واقعی، درخواست اخذ ورودی را به شخصی نشان دهید، همان‌طور که
> یک درخواست `elicitation/create` مستقیم را نشان می‌دهید. وظیفه یک کانال با سطح اعتماد بالاتر نیست.

## بررسی رفتار

از [`solution/python`](solution/python/README.md)، ۲۱ آزمون موجود در
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

را اجرا کنید. بیشتر آزمون‌ها یک حالت منفی را هم بررسی می‌کنند، بنابراین اگر رفتار خراب شود، به دلیل درست شکست می‌خورند.
آزمون‌ها را اجرا کنید.

| آزمون | آنچه را که اثبات می‌کند |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | بدون رضایت قبلی، فراخوانی نتیجه‌ای کامل برمی‌گرداند و ذخیرهٔ وظایف خالی می‌ماند. همان فراخوانی با رضایت قبلی یک وظیفه ایجاد می‌کند. |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`، و `tasks/cancel` از کلاینتی که افزونه را اعلام نکرده باشد، `-32021` برمی‌گردانند و نام افزونه را مشخص می‌کنند. لغو ردشده اثری ندارد. |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | فراخوانی‌ای که بدون وظیفه قابل اجرا نباشد رد می‌شود و هیچ وظیفه‌ای ایجاد نمی‌شود. |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` افزونه را در 2026-07-28 اعلام می‌کند. شناسه‌ای که پیشوند ندارد رد می‌شود. |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | کلاینتی که رضایت داده باشد، فوراً از `word_count` نتیجه می‌گیرد و از `generate_report`یک وظیفه دریافت می‌کند. آرگومان‌های نامعتبر خطای ابزار برمی‌گردانند، نه وظیفه. |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` نتیجهٔ نهایی یک وظیفه را برمی‌گرداند. |
| `test_task_survives_client_and_server_restart` | یک سرور جدید و یک کلاینت جدید روی همان فایل SQLite، دستهٔ ذخیره‌شده را تا تکمیل ادامه می‌دهند. دستهٔ ذخیره‌شده هیچ مالکی ندارد. یک ذخیره‌گاه خالی، «Task not found» برمی‌گرداند. |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | با خاموش‌بودن نوسان تصادفی و ساعت ساختگی، کلاینت دقیقاً به‌اندازهٔ فاصله‌های زمانی پیشنهادی صبر می‌کند (۲۵۰ میلی‌ثانیه، سپس ۱۰۰۰ میلی‌ثانیه هنگام انتظار برای ورودی). هر `tasks/*` درخواست، شناسهٔ وظیفهٔ خود را در `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | روش تمرینی: نوسان تصادفی فقط زمان را افزایش می‌دهد و کمتر از ۱۰٪ می‌ماند. بدون پیشنهاد، فاصله تا ۳۰ ثانیه دو برابر می‌شود. |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | یک `Mcp-Name` نامعتبر یا مفقود، HTTP 400 برمی‌گرداند و `-32020`. مقدار درست، وظیفه را برمی‌گرداند. |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` پاسخ می‌دهد `approval-1`و وظیفه از سر گرفته می‌شود و به پایان می‌رسد. کلیدهای ناشناخته و تکراری نادیده گرفته می‌شوند. |
| `test_declined_input_completes_with_tool_error_not_failed` | یک تأیید ردشده با وضعیت `completed` و `isError: true`پایان می‌یابد، نه با `failed`. |
| `test_completed_task_carries_the_tool_result` | یک وظیفهٔ تکمیل‌شده نتیجهٔ ابزار را دارد. یک وظیفهٔ در حال اجرا هنوز نتیجه‌ای ندارد. |
| `test_failed_task_carries_the_json_rpc_error` | یک وظیفهٔ ناموفق شامل `-32603` و یک پیام وضعیت است. `final_result` آن را ایجاد می‌کند. |
| `test_cancel_is_intent_and_task_stops_at_next_step` | پس از تأیید لغو، وظیفه همچنان `working`است. فقط `cancelled` پس از گام بعدی آن انجام می‌شود. |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | لغو یک وظیفهٔ پایان‌یافته، آن را `completed`باقی می‌گذارد. وظیفه‌ای که منتظر ورودی است فوراً لغو می‌شود. |
| `test_different_principal_is_denied_the_handle` | فراخواننده‌ای دیگر با شناسهٔ وظیفهٔ درست، از هر سه متد وظیفه «Task not found» می‌گیرد. وظیفهٔ مالک همچنان تکمیل می‌شود. |
| `test_unknown_and_expired_task_ids_are_invalid_params` | شناسه‌های وظیفهٔ ناشناخته و منقضی‌شده، `-32602`برمی‌گردانند و وظیفهٔ منقضی‌شده حذف می‌شود. |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | ردیابی ثبت‌شده در هر درخواست 2026-07-28 را ارسال کرده است. نسخهٔ تنزل‌یافته یا نبودن `Mcp-Name` شناسایی می‌شود. |
| `test_fresh_capture_matches_the_committed_trace` | یک ثبت تازه با ردیابی ثبت‌شده مطابقت دارد. |
| `test_documented_client_resumes_in_new_processes` | `client.py` در زیرپردازه‌های واقعی اجرا می‌شود، گزارشی را که پیش‌تر نشان داده شد چاپ می‌کند و پوشهٔ وضعیتش را حذف می‌کند. |

## عیب‌یابی

| نشانه | علت و راه‌حل |
| --- | --- |
| `-32021` «کلاینت افزونهٔ لازم را اعلام نکرده است» | درخواست، `io.modelcontextprotocol/tasks`را اعلام نکرده است. مقدار `extensions=[TasksClientExtension()]` را به `Client`بدهید. اعلام افزونه برای هر درخواست جداگانه است، بنابراین هر درخواست وظیفه باید آن را شامل شود. |
| `-32602` «Failed to retrieve task: Task not found» | شناسه اشتباه است، وظیفه متعلق به فراخوانندهٔ دیگری است، یا سرور با `--db` فایل متفاوتی راه‌اندازی شده است. |
| `-32602` «Failed to retrieve task: Task has expired» | TTL پانزده‌دقیقه‌ای وظیفه سپری شده است. وظیفهٔ جدیدی شروع کنید. |
| HTTP 400 با `-32020` | `Mcp-Name` مطابقت ندارد `params.taskId`. مدل‌های درخواست وظیفه را از `client.py`ارسال کنید؛ این مدل‌ها سرآیند را برای شما تنظیم می‌کنند. |
| `UnexpectedClaimedResult` | را برای `session.call_tool` نتیجهٔ وظیفه، بدون `allow_claimed=True`فراخوانی کرده‌اید. از `Client.call_tool`استفاده کنید، یا `allow_claimed=True` را ارسال کنید و دسته را خودتان مدیریت کنید. |
| `test_fresh_capture_matches_the_committed_trace` پس از ارتقای SDK از کار می‌افتد | ردیابی، نام و نسخهٔ کلاینت SDK را ثبت می‌کند. آن را با `python -W error wire_trace.py` بازسازی کنید و تفاوت‌ها را بررسی کنید. |

## این موارد جایگزین چه چیزی می‌شوند

مشخصات 2025-11-25 یک
[ابزار tasks](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
آزمایشی در پروتکل اصلی داشت. این ابزار از یک `task` پارامتر در درخواست، یک
`tasks/result` متد مسدودکننده و `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) استفاده می‌کرد که
tasks را به این افزونه منتقل کرد و طراحی را تغییر داد:

- سرور برای هر درخواست تصمیم می‌گیرد که آیا یک task برگرداند یا نه. کلاینت فقط
  اعلام می‌کند که می‌تواند یکی را مدیریت کند.
- `tasks/get` نتیجهٔ نهایی را درون پاسخ برمی‌گرداند، بنابراین نیازی به `tasks/result`.
- وجود ندارد `tasks/list`؛ بنابراین یک فراخواننده نمی‌تواند taskهای فراخوانندهٔ دیگری را
  پیدا کند.
- ورودیِ حین اجرا از `inputRequests` و `tasks/update`استفاده می‌کند؛ با همان ساختارهایی
  که درخواست‌های چندمرحله‌ای دارند.

این افزونه با نسخهٔ آزمایشی از نظر پروتکل روی سیم سازگار نیست. نمونه‌های قدیمی را
کپی نکنید و `tasks/result` نمونه‌ها را وارد یک `tasks/list` پیاده‌سازی فعلی نکنید. سرور این آزمایشگاه به هر دو متد با پاسخ
Method `-32601` برمی‌گرداند؛ یعنی
یافت نشد.

این آزمایشگاه ادامهٔ عملیِ بند Tasks در
[ویژگی‌های پیشرفتهٔ پروتکل](../mcp-protocol-features/README.md#logging-and-extensions),
است که عمداً Tasks را معرفی نمی‌کند. برای افزونه‌های Beta دیگر، ببینید
[افزونه‌های Beta](../mcp-beta-extensions/README.md).

## محدودیت‌ها

این بخش‌ها آزمایش نشده‌اند. آن‌ها را **تأییدنشده**.

- زبان‌های دیگر. در اینجا فقط راه‌حل Python مستند شده است.
- OAuth واقعی، TLS و شنونده‌های شبکه. آزمون‌های HTTP از یک
  انتقال ASGI و توکن‌های نمایشی ثابت استفاده می‌کنند.
- `notifications/tasks` از طریق `subscriptions/listen`. سرور **می‌تواند** وضعیت task را ارسال کند
  به این روش، اما این آزمایشگاه فقط polling انجام می‌دهد.
- محدودسازی نرخ در سمت سرور برای کلاینت‌هایی که سریع‌تر از
  `pollIntervalMs`.
- مسیریابی بر اساس `Mcp-Name` در چند نمونهٔ سرور.
- پاسخ‌های `-32601` برای `tasks/result` و `tasks/list` بررسی شدند
  با یک درخواست دستی، نه با آزمون.

## منشأ منابع

- [مروری بر افزونهٔ Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
  و [مروری بر افزونه‌ها](https://modelcontextprotocol.io/extensions/overview),
  که مرحلهٔ Beta را مشخص می‌کند. مراحل در
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- مشخصات و شِمای Tasks، تثبیت‌شده روی `modelcontextprotocol/ext-tasks`
  کامیت `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  و
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: افزونهٔ Tasks](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  و [SEP-2133: افزونه‌ها](https://modelcontextprotocol.io/seps/2133-extensions).
- صفحه‌های Core مورخ 2026-07-28:
  [مذاکرهٔ افزونه](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [کدهای خطا](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  و [اعتبارسنجی سرور Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (بستهٔ wheel نصب‌شده): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` مدیریت),
  `mcp/server/request_state.py` (`authenticated_principal`)و
  `mcp_types/_types.py` (انواع task مختص 2025-11-25).

بازگشت به [مسیر یادگیری ماژول](../README.md#lessons-and-sample-projects).

[spec-negotiation]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#capability-negotiation
[spec-polymorphic]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#polymorphic-results
[spec-creation]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-creation
[spec-polling]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling
[spec-update]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-update-requests
[spec-cancel]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation
[spec-exec-errors]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-execution-errors
[spec-routing]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#streamable-http-routing-headers
[spec-protocol-errors]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors
[spec-security]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->