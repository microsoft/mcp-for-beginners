# .NET نمونه: عامل میزبانی‌شده با Foundry Toolbox

**اختیاری — نیازمند ابر.** این نمونه بخشی از
[درس ۵٫۱۸](../README.md)است که خارج از مسیر رایگان مقدماتی قرار دارد.

> [!WARNING]
> **نیازمند Azure (منابع پولی).** به اشتراک Azure، یک
> پروژه Microsoft Foundry همراه با یک جعبه‌ابزار و یک مدل مستقرشده نیاز دارید. این
> منابع ممکن است تا زمانی که وجود دارند هزینه داشته باشند. پس از پایان کار،
> [پاک‌سازی](#clean-up) را انجام دهید.

<!-- Separate callouts. -->

> این درس از [مشخصات MCP نسخهٔ ۲۰۲۶-۰۷-۲۸](https://modelcontextprotocol.io/specification/2026-07-28).

**نکته دربارهٔ نقطهٔ پایانی میزبانی‌شده:** این هدف برای کد محلی این دوره
و ابزارهای آن صدق می‌کند، نه برای نقطهٔ پایانی میزبانی‌شدهٔ Foundry Toolbox. این نمونه
تأیید نمی‌کند که آن نقطهٔ پایانی از کدام بازبینی MCP استفاده می‌کند. پیش از اتکا به هر رفتاری، نکتهٔ مربوط را در
[درس ۵٫۱۸](../README.md) بخوانید و پیش از اتکا به هر `2026-07-28` رفتاری،
پیشرفت خود را در [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## محتویات اینجا

| پروژه | کاربرد |
| --- | --- |
| [`HostedAgent`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | عامل میزبانی‌شده روی `http://localhost:8088`قرار دارد. ابزارهایش را از یک جعبه‌ابزار دارای `AddFoundryToolboxes`. |
| [`Caller`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | پرسشی برای عامل می‌فرستد و پیش از اجرای هر ابزاری که به تأیید نیاز دارد، از شما اجازه می‌گیرد. |
| [`Caller/ApprovalGate.cs`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) | بررسی تأیید. وابستگی بسته‌ای ندارد، بنابراین آزمایش آن آسان است. |
| [`tests`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/tests/Program.cs) | آزمون‌های اولیهٔ آفلاین برای بررسی تأیید. نیازی به Azure نیست. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/.env.example) | الگوی تنظیمات شما. آن را در `.env`کپی کنید؛ هرگز آن را ثبت نکنید `.env`. |

`HostedAgent` از `Microsoft.Agents.AI.Foundry` و
`Microsoft.Agents.AI.Foundry.Hosting` `1.28.0-preview.261106.1`استفاده می‌کند که
بسته‌های پیش‌انتشار هستند.

## پیش‌نیازها

- [کیت توسعهٔ نرم‌افزار .NET 10](https://dotnet.microsoft.com/download/dotnet/10.0).
- اشتراک Azure، پروژهٔ Foundry، مدل چت مستقرشده و یک
  جعبه‌ابزار. برای نمایش تأیید، یکی از ابزارهای جعبه‌ابزار را
  `require_approval=always`علامت‌گذاری کنید. به
  [دریافت نقطهٔ پایانی جعبه‌ابزار](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- با [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  وارد حساب شوید `az login`و به پروژه دسترسی داشته باشید.

## راه‌اندازی

این فرمان‌ها را از این `dotnet` پوشه اجرا کنید:

```bash
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

ویرایش کنید `.env` و این موارد را تنظیم کنید:

- `FOUNDRY_PROJECT_ENDPOINT`: نقطهٔ پایانی پروژهٔ شما،
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `FOUNDRY_MODEL`: نام استقرار مدل شما.
- `TOOLBOX_NAME`: نام جعبه‌ابزار شما.

اگر هر یک از این موارد وجود نداشته باشد، عامل با خطا متوقف می‌شود. `AddFoundryToolboxes`
به نقطهٔ پایانی مصرف‌کنندهٔ جعبه‌ابزار وصل می‌شود؛ بنابراین این نمونه همیشه از
نسخهٔ پیش‌فرض جعبه‌ابزار پیروی می‌کند. برای استفاده از نسخهٔ جدید، آن را ارتقا دهید؛ به
[سنجاق‌کردن نسخهٔ جعبه‌ابزار](../README.md#pin-a-toolbox-version).

## اجرای آزمون‌های آفلاین

```bash
dotnet run --project tests
```

اجرای برنامه برای هر بررسی `PASS` را چاپ می‌کند و اگر هر
بررسی‌ای شکست بخورد، با کدی غیرصفر خارج می‌شود.

## اجرای عامل و فراخواننده

1. عامل میزبانی‌شده را در یک ترمینال شروع کنید:

   ```bash
   dotnet run --project HostedAgent
   ```

2. در ترمینال دوم، پرسشی بپرسید که به ابزار تأیید شما نیاز دارد:

   ```bash
   dotnet run --project Caller -- "Use the toolbox to answer: what's on my calendar today?"
   ```

3. وقتی عامل بخواهد از ابزاری استفاده کند که به تأیید نیاز دارد، فراخواننده نام ابزار
   و آرگومان‌ها را نشان می‌دهد و می‌پرسد `Approve this MCP tool call? (y/N):`. تایپ کنید `n`
   (یا کلید Enter را بزنید) و تأیید کنید که ابزار اجرا نمی‌شود. فراخواننده را
   دوباره اجرا کنید و برای اجازهٔ اجرا، `y` را تایپ کنید.

اگر ورودی را به فراخواننده تغییرمسیر دهید، همهٔ درخواست‌های تأیید را
بدون پرسیدن رد می‌کند. فراخواننده هرگز `"store": false`را ارسال نمی‌کند، چون میزبان به
وضعیت ذخیره‌شده نیاز دارد تا پاسخ شما را با درخواستش تطبیق دهد. به
[تأییدکردن وظیفهٔ کد شماست](../README.md#approval-is-your-codes-job).

## پاک‌سازی

1. عامل را با Ctrl+C متوقف کنید و `.env`.
2. را حذف کنید. جعبه‌ابزار و هر منبع دیگری را که ایجاد کرده‌اید حذف کنید. پس از پایان کار،
   [پاک‌سازی را انجام دهید](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->