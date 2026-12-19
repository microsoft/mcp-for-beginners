# ساخت یک عامل میزبانی‌شده با Foundry Toolbox

**اختیاری — نیازمند فضای ابری.** این درس خارج از مسیر رایگان مبتدیان است.

**مرحلهٔ ۵ · پیشرفته · اختیاری.** **برآورد زمان:** ۶۰ تا ۹۰ دقیقه،
بدون احتساب آماده‌سازی فضای ابری. **پیش‌نیاز:**
[Foundry Toolbox چیست؟](../../03-GettingStarted/16-foundry-toolbox/README.md)
(درس ۳.۱۶) و
[ادغام MCP با عامل‌های Foundry](../mcp-foundry-agent-integration/README.md)
(درس ۵.۱۳).

> [!WARNING]
> **نیازمند منابع پولی (در Azure).** به اشتراک Azure، یک پروژهٔ
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> دارای یک toolbox و یک مدل مستقرشده نیاز دارید. این منابع تا زمانی که وجود دارند ممکن است هزینه داشته باشند
> اگر مسیر رایگان مبتدیان را دنبال می‌کنید، از این درس بگذرید؛ هیچ‌یک از درس‌های بعدی دوره به آن وابسته نیستند. پس از پایان،
> دستورهای پاک‌سازی پس از پایان کار را دنبال کنید
> [پاک‌سازی پس از پایان کار](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> این درس بر اساس [مشخصات MCP نسخهٔ ۲۰۲۶-۰۷-۲۸ است](https://modelcontextprotocol.io/specification/2026-07-28).

**نکته دربارهٔ نقطهٔ پایانی میزبانی‌شده:** این هدف برای کد محلی و ابزارهای
این دوره است، نه سرویس میزبانی‌شدهٔ مایکروسافت. این درس مشخص نمی‌کند نقطهٔ پایانی Foundry Toolbox میزبانی‌شده از کدام
نسخهٔ MCP استفاده می‌کند و دوره آن نقطهٔ پایانی را با
آزمایش نکرده است `2026-07-28`،. نمونه‌های اینجا toolbox را
از طریق کتابخانه‌های عامل مایکروسافت فراخوانی می‌کنند، بنابراین نسخهٔ پروتکل را نمایش نمی‌دهند.
پیش از اتکا به هرگونه `2026-07-28` رفتاری، بررسی کنید
[مستندات Foundry Toolbox را](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
و اسکریپت فهرست‌گیری
[درس ۳.۱۶ را اجرا کنید](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
که نسخه‌ای را که toolbox شما مذاکره می‌کند نمایش می‌دهد. پیشرفت خود را در
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## آنچه خواهید آموخت

در پایان این درس می‌توانید:

- یک عامل میزبانی‌شده را در Python یا .NET اجرا کنید که ابزارهایش را از یک Foundry
  toolbox دریافت می‌کند.
- نشان دهید که `require_approval=always` به‌تنهایی مانع فراخوانی ابزار نمی‌شود، و
  بررسی تأیید را در سمت فراخواننده اضافه کنید تا ابتدا از کاربر سؤال کند.
- عامل را به یک نسخهٔ مشخص از toolbox متصل کنید و توضیح دهید ارتقا چگونه کار می‌کند.
- توضیح دهید چه زمانی جست‌وجوی ابزار را برای یک toolbox بزرگ فعال کنید.
- شرح دهید که toolbox چگونه به نمایندگی از کاربر به یک ابزار پایین‌دستی وارد می‌شود.

## Toolkit، Toolbox و پل سه چیز متفاوت‌اند

**Foundry Toolkit** یک افزونهٔ VS Code است که می‌تواند کد آغازین یک
toolbox را تولید کند. **Foundry Toolbox** نقطهٔ پایانی MCP مدیریت‌شده‌ای است که این درس از آن استفاده می‌کند. «
**پل MCP** » در [درس ۵.۱۳](../mcp-foundry-agent-integration/README.md) یک
الگوی دوره است که در آن کد خودتان ابزارهای MCP را به یک عامل می‌دهد. به
[جدول مقایسه](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
و مدخل‌های واژه‌نامهٔ
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) و
[پل MCP](../../00-Introduction/glossary.md#mcp-bridge).

## نمونه چگونه کار می‌کند

هر نمونه دو برنامه دارد:

- یک **عامل میزبانی‌شده** که پروتکل Responses را در
  `http://localhost:8088`ارائه می‌کند. این عامل از طریق MCP به toolbox شما متصل می‌شود و با یک
  توکن Microsoft Entra به مدل اجازه می‌دهد ابزارها را انتخاب کند.
- یک **فراخوانندهٔ کوچک** که پرسشی را به عامل می‌فرستد. وقتی عامل می‌خواهد
  ابزاری را اجرا کند که نیازمند تأیید است، فراخواننده نام ابزار و
  آرگومان‌ها را نشان می‌دهد و پیش از اجرای هر چیزی از شما می‌پرسد. `y/N` پیش از اجرا

```mermaid
sequenceDiagram
    participant U as You
    participant C as Caller
    participant A as Hosted agent
    participant T as Foundry toolbox
    U->>C: Question
    C->>A: POST /responses
    A->>T: tools/list (Entra token)
    A-->>C: mcp_approval_request (tool name, arguments)
    C->>U: Approve this MCP tool call? (y/N)
    U-->>C: y or anything else
    C->>A: mcp_approval_response (approve true/false)
    A->>T: tools/call (only if approved)
    A-->>C: Final answer
```

*شرح متنی:* شما پرسشی از فراخواننده می‌پرسید و فراخواننده آن را به
عامل میزبانی‌شده می‌فرستد. عامل ابزارهای toolbox را فهرست می‌کند. وقتی مدل ابزاری را انتخاب می‌کند که نیازمند تأیید است،
عامل به‌جای فراخوانی ابزار، درخواست تأیید برمی‌گرداند. فراخواننده نام ابزار و آرگومان‌ها را به شما نشان می‌دهد و برای
اجرای آن از شما اجازه می‌خواهد. `y`.
پاسخ شما را در همان گفتگو می‌فرستد. عامل فقط در صورت تأیید شما ابزار را فراخوانی می‌کند؛ در غیر این صورت بدون ابزار پاسخ می‌دهد.
در غیر این صورت، بدون ابزار پاسخ می‌دهد.

| زبان | عامل میزبانی‌شده | فراخواننده | بررسی تأیید |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

مراحل راه‌اندازی و اجرا در [README مربوط به Python](python/README.md) و
[README مربوط به .NET](dotnet/README.md).

## تأیید بر عهدهٔ کد شماست

در یک toolbox، می‌توانید یک ابزار را `require_approval=always`
([پیکربندی کنید require_approval برای یک ابزار](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
این تنظیم **فراداده است**. نقطهٔ پایانی MCP مربوط به toolbox **مسدود نمی‌کند**
`tools/call` فراخوانی آن ابزار را؛ بنابراین یک عامل همچنان می‌تواند آن را بدون اینکه از کسی
پرسیده شود فراخوانی کند. جمله‌ای در اعلان سیستم، مانند «همیشه اول اجازه بگیر»، این کار را
هم تضمین نمی‌کند. کدی که عامل را اجرا می‌کند باید مکث کند، از
کاربر اجازه بگیرد و فقط پس از پاسخ مثبت ادامه دهد. ببینید:
[اعمال تأیید ابزار](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

چارچوب‌های عامل کمک می‌کنند، اما خودشان بررسی را انجام نمی‌دهند:

- در Python، `FoundryToolbox` فرادادهٔ ابزار را می‌خواند `require_approval` فراداده
  وقتی شما `approval_mode`را تنظیم نمی‌کنید، و فراخوانی آن ابزار را به یک
  `mcp_approval_request`.
- در .NET، `AddFoundryToolboxes` ابزارها را درون پوشش قرار می‌دهد `always` تا یک
  درخواست تأیید تولید کنند، به‌جای آنکه اجرا شوند.

هر دو فقط **ایجاد** درخواست را انجام می‌دهند. هنوز هم باید کسی آن را به فردی نشان دهد
و پاسخ را برگرداند. در این نمونه‌ها این کار بر عهدهٔ فراخواننده است و تصمیم
را یک تابع کوچک و قابل‌آزمایش می‌گیرد:

- فقط وقتی تأیید می‌کند که شما عبارت `y` یا `yes`.
- را وارد کنید. هر چیز دیگری را **رد می‌کند** از جمله یک خط خالی.
- در صورت نبودن کسی برای پرسیدن، **رد می‌کند** برای مثال، ورودی از یک لوله فرستاده شود یا (برنامه در CI اجرا شود
  باشد.).
- درخواست را **رد می‌کند** اگر دریافت نکرده باشد، یا نام ابزار در آن وجود نداشته باشد یا
  آرگومان‌های آن یک شیء JSON نباشند.
- پاسخ را به‌صورت یک `mcp_approval_response` با همان
  `approval_request_id`در همان گفتگو می‌فرستد (`previous_response_id`).

Python (`approval.py`، به‌اختصار؛ نسخهٔ کامل دلیل رد درخواست را هم نمایش می‌دهد):

```python
def decide(pending, request_id, *, ask, interactive, show=print):
    request = pending.get(request_id)
    if request is None:
        return False  # not a request the agent sent: deny
    if not request.name:
        return False  # no tool name: deny
    if _parse_arguments(request.arguments) is None:
        return False  # arguments aren't a JSON object: deny
    if not interactive:
        return False  # nobody to ask: deny
    show(describe(request))
    try:
        answer = ask(PROMPT)
    except (EOFError, KeyboardInterrupt):
        return False
    return answer.strip().lower() in {"y", "yes"}
```

.NET (`ApprovalGate.cs`) در `ApprovalGate.Decide`.

> [!IMPORTANT]
> **ذخیره‌سازی پاسخ را خاموش نکنید.** عامل میزبانی‌شده هر درخواست تأیید معلق را نگه می‌دارد
> تا بتواند پاسختان را با آن تطبیق دهد. اگر فراخواننده
> `"store": false`را بفرستد، میزبان Python آن وضعیت را ذخیره نمی‌کند و
> `mcp_approval_response` شما قابل تطبیق نخواهد بود. نمونه‌ها هرگز `store`.

را تنظیم نمی‌کنند. Learn توصیه می‌کند از `require_approval: never` استفاده کنید، مگر اینکه محیط اجرایتان بتواند مکث کند،
پاسخی دریافت کند و ادامه دهد. نمونه‌های این درس چنین قابلیتی دارند، به همین دلیل
`always`را نگه می‌دارند. این مورد را با مطالب دیگر دوره دربارهٔ تأیید مقایسه کنید:

- راهنمای تأیید در [افزودن یک LLM به کلاینت](../../03-GettingStarted/03-llm-client/README.md).
- تأیید نوع‌دار در`yes` درس [۵.۱۳](../mcp-foundry-agent-integration/README.md).
- [تأیید بر عهدهٔ عامل شماست](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  در درس ۳.۱۶.
- ماژول [امنیت](../../02-Security/README.md).

## اتصال به نسخه‌ای از toolbox

هر تغییری در toolbox نسخه‌ای جدید و تغییرناپذیر ایجاد می‌کند: **نسخه**
([مدیریت نسخه‌های toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
نخستین نسخه به نسخهٔ `default_version`پیش‌فرض toolbox تبدیل می‌شود. نسخه‌های بعدی تا زمانی که یکی را
ارتقا ندهید به عامل‌ها
[به‌عنوان پیش‌فرض ارتقا دهید](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

یک toolbox دو نقطهٔ پایانی دارد
([دریافت نقطهٔ پایانی MCP مربوط به toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| نقش | نقطهٔ پایانی | رفتار |
| --- | --- | --- |
| مصرف‌کننده | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | همیشه نسخهٔ فعلی را ارائه می‌دهد `default_version` |
| توسعه‌دهنده | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | دقیقاً همان نسخه را ارائه می‌دهد |

گزینهٔ مناسب را انتخاب کنید
([نقطهٔ پایانی toolbox را انتخاب کنید](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- **از نسخهٔ پیش‌فرض پیروی کنید** (نقطهٔ پایانی مصرف‌کننده). ارتقای یک نسخهٔ جدید،
  ابزارهای عامل شما را بدون استقرار مجدد تغییر می‌دهد. هر دو نمونه به‌طور پیش‌فرض این کار را انجام می‌دهند.
- **یک نسخه را ثابت کنید** (نقطهٔ پایانی توسعه‌دهنده). عامل شما همان ابزارها را حفظ می‌کند
  تا زمانی که پیکربندی آن را تغییر دهید. از این روش برای آزمایش یک نسخه پیش از
  ارتقای آن یا انتشار تغییرات برای هر عامل به‌صورت جداگانه استفاده کنید.

در نمونهٔ Python، با تنظیم `TOOLBOX_ENDPOINT` روی نقطهٔ پایانی
توسعه‌دهنده، یک نسخه را ثابت کنید؛ این گزینه بر `TOOLBOX_NAME`اولویت دارد. نمونهٔ .NET
از `AddFoundryToolboxes` با نام toolbox استفاده می‌کند که به نقطهٔ پایانی مصرف‌کننده
متصل می‌شود و از نسخهٔ پیش‌فرض پیروی می‌کند.

## یافتن ابزارها در یک toolbox بزرگ

وقتی یک toolbox ابزارهای زیادی دارد، فرستادن توضیحات همهٔ آن‌ها به مدل
زمینه را هدر می‌دهد و احتمال انتخاب‌های نادرست را افزایش می‌دهد.
[جست‌وجوی ابزار](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
این مشکل را حل می‌کند. آن را `{"type": "toolbox_search"}` به toolbox اضافه کنید یا گزینهٔ **جست‌وجوی
ابزار** را در Foundry Toolkit انتخاب کنید. سپس `tools/list` ابزارهای toolbox را پنهان می‌کند و
به‌جای آن دو ابزار کمکی برمی‌گرداند
([نحوهٔ کار جست‌وجوی ابزار](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` یک عبارت به زبان طبیعی `query` و یک مقدار اختیاری `limit`
  (پیش‌فرض ۵، حداکثر ۱۰) می‌گیرد و بهترین تعریف‌های ابزارِ منطبق را برمی‌گرداند،
  که با BM25 رتبه‌بندی شده‌اند.
- `call_tool` یک ابزار کشف‌شده را با نام اجرا می‌کند.

Learn وقتی یک toolbox بیش از ۱۰ تا ۱۵ ابزار دارد، جست‌وجوی ابزار را پیشنهاد می‌کند. برای اینکه
یافتن ابزارهای مهم آسان باشد، `pin` یا `additional_search_text` را برای یک ابزار تنظیم کنید
([تنظیم دقیق کشف ابزار](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

تأیید همچنان اعمال می‌شود: بررسی فراخواننده **نام واقعی** ابزار و
آرگومان‌ها را در درخواست تأیید می‌بیند؛ پس پیش از تأیید، آن‌ها را با دقت بخوانید. نمونه‌ها برای استفاده از جست‌وجوی ابزار به هیچ تغییری در کد نیاز ندارند.
`call_tool` یک درخواست را تأیید کنید.

## به نمایندگی از کاربر وارد شوید

عامل شما همیشه با هویت Entra خودش به toolbox وارد می‌شود (اعتبارنامهٔ
توسعه‌دهندهٔ شما هنگام اجرای محلی). برخی ابزارهای پایین‌دستی نیز باید
بدانند **کدام کاربر** درخواست را فرستاده است؛ برای مثال، تا فقط ایمیل یا
فایل‌های همان کاربر را بخوانند. این تنظیم را در **اتصال پروژهٔ ابزار**, انجام می‌دهید، نه در کد
عامل ([پیکربندی واگذاری کاربر Microsoft Entra](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

یک نوع احراز هویت برای اتصال انتخاب کنید
([انتخاب نوع احراز هویت](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| نوع احراز هویت | عامل اجراکننده | یادداشت‌ها |
| --- | --- | --- |
| `UserEntraToken` | Foundry یا هویت عامل، به نمایندگی از کاربر | از زمینهٔ کاربر در درخواست ورودی عامل استفاده می‌کند |
| `AgentOnBehalfOfUser` (**پیش‌نمایش**) | هویت عامل، به نمایندگی از کاربر | به `AgentBlueprint` طرح نقطهٔ پایانی نیاز دارد |
| `OAuth2` | کاربر هنگام گفتگو به ابزار وارد می‌شود | کاربر رضایت OAuth جداگانه‌ای را تکمیل می‌کند |

```mermaid
sequenceDiagram
    participant U as User
    participant C as Client app
    participant A as Hosted agent
    participant T as Foundry toolbox
    participant D as Downstream tool
    U->>C: Sign in with Microsoft Entra ID
    C->>A: Request with the user's context
    A->>T: tools/call (agent token + call ID)
    T->>T: Look up the connection's authentication type
    T->>D: Call with a delegated token for that user
    D-->>T: Result the user is allowed to see
    T-->>A: Tool result
    A-->>C: Answer
```

*شرح متنی:* کاربر وارد برنامهٔ کلاینت می‌شود و برنامه درخواست را
به عامل میزبانی‌شده می‌فرستد. عامل با توکن خودش و شناسهٔ فراخوانی درخواست، toolbox را فراخوانی می‌کند. toolbox اتصال ابزار را پیدا می‌کند،
یک توکن واگذارشده برای آن کاربر می‌گیرد و ابزار پایین‌دستی را فراخوانی می‌کند. ابزار
فقط داده‌هایی را برمی‌گرداند که آن کاربر مجاز به دیدنشان است.
وارد برنامهٔ کلاینت می‌شود.

این قواعد را به خاطر بسپارید:

- یکپارچه‌سازی‌های عامل میزبانی‌شده، شناسهٔ فراخوانی درخواست را از طرف
  شما (به همراه `x-agent-foundry-call-id` سربرگ)به toolbox می‌فرستند. هرگز آن را به‌صورت ثابت در کد قرار ندهید یا از درخواست دیگری
  دوباره استفاده نکنید.
- [ابزارهای OpenAPI از انتقال هویت OAuth پشتیبانی نمی‌کنند](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  حتی در یک toolbox. برای آن‌ها از احراز هویت ناشناس، مبتنی بر کلید یا با هویت مدیریت‌شده استفاده کنید.
  برای آن‌ها.
- با دو کاربر متفاوت آزمایش کنید و مطمئن شوید هر کدام فقط داده‌های خودشان را می‌بینند.
  توکن‌ها یا پیوندهای رضایت را ثبت نکنید.

برای آشنایی با مفاهیم، ببینید:
[گزینه‌های واگذاری کاربر](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
و
[اتصال عامل به toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## ویژگی‌های پیش‌نمایش

این ویژگی‌های toolbox در وضعیت **پیش‌نمایش**. هستند. ممکن است تغییر کنند و شاید
در همهٔ مناطق در دسترس نباشند:

- **مهارت‌ها** (**پیش‌نمایش**):
  [مهارت‌ها](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **اتصال‌دهنده‌های مدیریت‌شده** (**پیش‌نمایش**): سرورهای MCP مدیریت‌شده که با
  [فضاهای نام اتصال‌دهنده](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- **وظایف بلندمدت** (**پیش‌نمایش**):
  [عملیات بلندمدت](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  Learn این قابلیت را به مشخصات MCP پیوند می‌دهد `2025-11-25`. این دوره
  آن را در برابر `2026-07-28`آزمایش نکرده است؛ ببینید
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** احراز هویت (**پیش‌نمایش**): ببینید
  [از طرف کاربر وارد شوید](#sign-in-on-the-users-behalf).

نمونه‌ها به هیچ قابلیت پیش‌نمایشی وابسته نیستند.

## اجرای نمونه‌ها

1. یک جعبه‌ابزار با دست‌کم یک ابزار ایجاد کنید یا از جعبه‌ابزاری موجود استفاده کنید. برای اینکه بررسی تأیید
   کار کند، یک ابزار را `require_approval=always`علامت‌گذاری کنید. از
   [گرفتن نقطه پایانی جعبه‌ابزار](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   در درس ۳.۱۶ پیروی کنید.
2. برای راه‌اندازی [README پایتون](python/README.md) یا
   [README دات‌نت](dotnet/README.md) پیروی کنید تا `.env`راه‌اندازی شود، عامل را اجرا کنید و
   فراخواننده را اجرا کنید.
3. سؤالی بپرسید که به ابزار تأیید نیاز دارد. به آن پاسخ دهید `n` ابتدا و تأیید کنید که
   ابزار اجرا نشود. سپس دوباره سؤال کنید و پاسخ دهید `y`.
4. آزمون‌های آفلاین را اجرا کنید. این آزمون‌ها قوانین تأیید را بدون Azure بررسی می‌کنند.

## زبان‌های دیگر

مایکروسافت یکپارچه‌سازی‌های جعبه‌ابزار را فقط برای **پایتون و دات‌نت** نگه‌داری می‌کند، بنابراین این
درس شامل نمونه‌هایی برای TypeScript، Java یا Rust نیست. برای استفاده از زبان دیگری
به یک کارخواه ساده MCP Streamable HTTP، ورود Entra مخصوص خودش برای
`https://ai.azure.com/.default`و پیاده‌سازی جداگانه‌ای از قرارداد زمان اجرای عامل میزبانی‌شده نیاز است
قرارداد زمان اجرای عامل میزبانی‌شده
([استفاده از جعبه‌ابزار با عامل میزبانی‌شده](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
نمونه‌هایی برای زبان‌های دیگر در دست برنامه‌ریزی هستند. انتشارشان به آزمایش در برابر
مشخصات MCP `2026-07-28`وابسته است؛ پیشرفت کار را در
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## پس از پایان کار پاک‌سازی کنید

مواردی را که ایجاد کرده‌اید حذف کنید تا هزینه‌ای برایشان نپردازید. از
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` نسخهٔ ۱٫۲۵ یا جدیدتر به‌همراه `microsoft.foundry` افزونه):

1. عامل محلی را متوقف کنید (Ctrl+C) و فایل `.env`
   را حذف کنید. اگر میزبان پایتون را اجرا کرده‌اید، می‌توانید پوشهٔ وضعیت محلی آن را هم حذف کنید
   (`~/.agentserver/state_stores`یا پوشهٔ موجود در `AGENTSERVER_STATE_ROOT`).
2. جعبه‌ابزار را حذف کنید. پس از آن، نقطهٔ پایانی‌اش دیگر کار نخواهد کرد:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   اگر جعبه‌ابزار در `azure.yaml`, `azd deploy --all`
   شما تعریف شده باشد، دوباره آن را ایجاد می‌کند؛ آن را از `azure.yaml` هم حذف کنید.
3. اتصال‌هایی را که فقط برای این درس ایجاد کرده‌اید حذف کنید:

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. اگر `azd` پروژهٔ Foundry را برای این درس ایجاد کرده‌اید، از `azd down` اجرا کنید
   در آن پوشه. این کار گروه منابع پروژه و همه‌چیز داخل آن را برای همیشه حذف می‌کند؛ پس آن را روی پروژه‌ای مشترک اجرا نکنید. اگر
   را انتخاب کرده‌اید
   پروژهٔ **موجود** را انتخاب کرده باشید، `azd down` پروژه و گروه منابعش را به‌همراه
   عامل میزبانی‌شده‌ای را که مستقر کرده‌اید، دست‌نخورده باقی می‌گذارد؛ مواردی را که دیگر نیاز ندارید جداگانه حذف کنید
   به‌صورت جداگانه (برای مثال، در پرتال Foundry).
5. اگر گروه منابعی را فقط برای این درس ایجاد کرده‌اید، می‌توانید آن را در
   پرتال Azure حذف کنید.

برای اطلاعات بیشتر، ببینید [پاک‌سازی منابع](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## عیب‌یابی

| نشانه | مواردی که باید بررسی شوند |
| --- | --- |
| عامل با خطای تنظیماتِ مفقود متوقف می‌شود | مقدار `.env.example` را در `.env` کپی کنید و همهٔ مقادیر را وارد کنید. |
| پاسخ HTTP 401 یا 403 از جعبه‌ابزار | دوباره با `az login`وارد شوید و نقش خود را در پروژه بررسی کنید. ببینید [احراز هویت عامل برای جعبه‌ابزار](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| عامل شروع به کار می‌کند، اما هیچ ابزاری ندارد | را بررسی کنید `TOOLBOX_NAME` و مطمئن شوید نسخهٔ پیش‌فرض دارای ابزار است. ببینید [عیب‌یابی اتصال](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| درخواست تأیید نمایش داده نمی‌شود | ابزار در نسخه‌ای که عامل استفاده می‌کند، به‌عنوان `require_approval=always` علامت‌گذاری نشده است. نسخه را بررسی کنید یا آن را ثابت نگه دارید. |
| پاسخ تأیید رد می‌شود | فراخواننده پاسخ را در گفت‌وگویی جدید فرستاده یا فضای ذخیره‌سازی غیرفعال بوده است. پاسخ را همراه با `previous_response_id` بفرستید و `store` را روی `false`. |
| تنظیم نکنید | فراخواننده بدون پرسیدن، درخواست را رد می‌کند (ورودی تعاملی نیست)از ورودی لوله‌شده یا CI |
| استفاده می‌شود. فراخواننده را در یک ترمینال اجرا کنید. | موارد دیگر [ببینید](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) عیب‌یابی درس ۳.۱۶ [و](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot)عیب‌یابی |

## . هرگز توکن‌ها را در درخواست‌های پشتیبانی قرار ندهید.

1. درک خود را بررسی کنید `require_approval=always`یک ابزار علامت‌گذاری شده است
   *. چه چیزی مانع فراخوانیِ تأییدنشده می‌شود؟
   کد شما: فراخواننده از کاربر می‌پرسد و فقط پاسخ مثبتِ صریح را تأیید می‌کند..*
2. نقطهٔ پایانی جعبه‌ابزار جلوی فراخوانی را نمی‌گیرد
   *فراخواننده‌تان در CI و بدون ترمینال اجرا می‌شود. بررسی تأیید چه کاری باید انجام دهد؟.*
3. فراخوانی را رد کند
   *نسخهٔ ۳ به‌عنوان پیش‌فرض ارتقا نیافته است. آن را ارتقا دهید یا عامل‌ها را به
   نقطهٔ پایانی توسعه‌دهندهٔ نسخهٔ ۳.*
4. ثابت کنید *چه زمانی باید جست‌وجوی ابزار را فعال کنید؟ (وقتی جعبه‌ابزار ابزارهای زیادی دارد
   بخش Learn).*

## بیش از ۱۰ تا ۱۵ مورد را پیشنهاد می‌کند

خلاصه و گام بعدی
عامل میزبانی‌شده‌ای را اجرا کردید که ابزارهایش را از جعبه‌ابزار Foundry می‌گیرد و چون جعبه‌ابزار اجرای تأیید را اجباری نمی‌کند، بررسی تأیید را در کد خودتان
`require_approval`افزودید. همچنین نحوهٔ ثابت نگه‌داشتن نسخه‌ها، جست‌وجو در جعبه‌ابزارهای بزرگ
و ورود از طرف کاربر را دیدید. یادتان باشد [پاک‌سازی کنید](#clean-up-when-you-finish),
و سپس به نمای کلی [مباحث پیشرفته](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->