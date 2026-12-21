# نمونهٔ پایتون: عامل میزبانی‌شده با Foundry Toolbox

**اختیاری — به فضای ابری نیاز دارد.** این نمونه بخشی از
[درس ۵.۱۸](../README.md)است که خارج از مسیر رایگان مبتدیان قرار دارد.

> [!WARNING]
> **نیازمند (منابع پولی Azure).** به یک اشتراک Azure، یک
> پروژهٔ Microsoft Foundry با جعبه‌ابزار و یک مدل مستقرشده نیاز دارید. این
> منابع تا زمانی که وجود دارند ممکن است هزینه داشته باشند. پس از اتمام کار،
> [پاک‌سازی](#clean-up) را انجام دهید.

<!-- Separate callouts. -->

> این درس از [مشخصات MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**نکته دربارهٔ نقطهٔ پایانی میزبانی‌شده:** این هدف برای کد محلی و ابزارهای این دوره است،
نه برای نقطهٔ پایانی Foundry Toolbox میزبانی‌شده. این نمونه تأیید نمی‌کند
که آن نقطهٔ پایانی از کدام نسخهٔ MCP پشتیبانی می‌کند. پیش از اتکا به هرگونه رفتار، نکتهٔ درس
[۵.۱۸](../README.md) را بخوانید و `2026-07-28` پیشرفت را در
پیگیری کنید [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## محتویات این بخش

| فایل | کاربرد |
| --- | --- |
| [`main.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | عامل میزبانی‌شده روی `http://localhost:8088`. ابزارهایش را از جعبه‌ابزاری می‌گیرد که `FoundryToolbox`. |
| [`caller.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | پرسشی برای عامل می‌فرستد و پیش از اجرای هر ابزاری که به تأیید نیاز دارد، از شما اجازه می‌گیرد. |
| [`approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) | بررسی تأیید: فقط از کتابخانهٔ استاندارد استفاده می‌کند، بنابراین آزمایش آن آسان است. |
| [`tests/test_approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/tests/test_approval.py) | آزمایش‌های آفلاین بررسی تأیید. نیازی به Azure نیست. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/.env.example) | الگویی برای تنظیمات شما. آن را در `.env`کپی کنید؛ هرگز آن را کامیت نکنید `.env`. |

## پیش‌نیازها

- Python 3.13 یا نسخهٔ جدیدتر.
- یک اشتراک Azure، یک پروژهٔ Foundry، یک مدل گفت‌وگوی مستقرشده و یک
  جعبه‌ابزار. برای نمایش تأیید، یکی از ابزارهای جعبه‌ابزار را علامت‌گذاری کنید
  `require_approval=always`. به این صفحه مراجعه کنید
  [دریافت نقطهٔ پایانی جعبه‌ابزار](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- ابزار [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  که با `az login`وارد حساب شده است و به پروژه دسترسی دارد.

## راه‌اندازی

این فرمان‌ها را از این `python` پوشه اجرا کنید:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

ویرایش کنید `.env` و این موارد را تنظیم کنید:

- `FOUNDRY_PROJECT_ENDPOINT`: نقطهٔ پایانی پروژهٔ شما،
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `AZURE_AI_MODEL_DEPLOYMENT_NAME`: نام استقرار مدل شما.
- `TOOLBOX_NAME`: نام جعبه‌ابزار شما. عامل از نسخهٔ پیش‌فرض جعبه‌ابزار استفاده می‌کند
  نسخه.
- اختیاری `TOOLBOX_ENDPOINT`: آن را روی یک نقطهٔ پایانی نسخه‌دار تنظیم کنید
  (`.../toolboxes/<name>/versions/<version>/mcp?api-version=v1`) تا یک نسخه را مشخص کنید.
  نسخه. این مقدار بر `TOOLBOX_NAME`.

## اجرای آزمایش‌های آفلاین

این آزمایش‌ها قواعد تأیید را بدون Azure بررسی می‌کنند:

```bash
python -m pytest -q
```

## اجرای عامل و برنامهٔ فراخواننده

1. عامل میزبانی‌شده را در یک پایانه اجرا کنید:

   ```bash
   python main.py
   ```

2. در پایانهٔ دوم (درحالی‌که همان محیط مجازی فعال است)، یک
   پرسشی بپرسید که به ابزار تأیید شما نیاز دارد:

   ```bash
   python caller.py "Use the toolbox to answer: what's on my calendar today?"
   ```

3. وقتی عامل بخواهد از ابزاری استفاده کند که به تأیید نیاز دارد، برنامهٔ فراخواننده نام ابزار
   و آرگومان‌ها را نشان می‌دهد و می‌پرسد `Approve this MCP tool call? (y/N):`. تایپ کنید `n`
   (یا Enter را فشار دهید) و تأیید کنید که ابزار اجرا نمی‌شود. برنامهٔ فراخواننده را دوباره اجرا کنید
   و تایپ کنید `y` تا اجازه دهید اجرا شود.

اگر ورودی را به برنامهٔ فراخواننده لوله‌کشی کنید یا آن را بدون پایانه اجرا کنید، همهٔ درخواست‌های
تأیید را بدون پرسیدن رد می‌کند. برنامهٔ فراخواننده هرگز `"store": false`,
را نمی‌فرستد، چون میزبان برای تطبیق پاسخ شما با درخواستش به وضعیت ذخیره‌شده نیاز دارد. به این صفحه مراجعه کنید
[تأیید بر عهدهٔ کد شماست](../README.md#approval-is-your-codes-job).

## پاک‌سازی

1. عامل را با Ctrl+C متوقف کنید، `.env`را حذف کنید و
   را غیرفعال و حذف کنید `.venv` اگر دیگر به آن نیاز ندارید.
2. جعبه‌ابزار و هر منبع دیگری را که ایجاد کرده‌اید حذف کنید. پس از اتمام کار،
   [پاک‌سازی را انجام دهید](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->