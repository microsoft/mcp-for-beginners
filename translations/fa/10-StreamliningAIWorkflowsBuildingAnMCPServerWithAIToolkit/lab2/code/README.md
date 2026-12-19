# نمونهٔ عامل مرورگر

از CPython استفاده کنید **3.13.17**, کیت توسعهٔ نرم‌افزار MCP **2.3.0**, Playwright **1.65.2**,
کیت توسعهٔ نرم‌افزار OpenAI **3.59.0**, و debugpy اختیاری **1.8.22**.
این درس با هدف [مشخصات MCP نسخهٔ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
سرور مستقیماً Playwright را به کار می‌گیرد، به‌جای آنکه یک سرور خارجیِ بدون نسخهٔ ثابت
MCP را اجرا کند.

این نمونهٔ همراهِ قابل‌اجرا برای [آزمایشگاه ۲](../README.md)است. این نمونه یک سرور MCP
برای یک صفحهٔ همراه و یک کلاینت اجرا می‌کند که ابزار فقط‌خواندنی آن را فراخوانی می‌کند.
پیش از اجرای فرمان‌های زیر، Python 3.13.17 را نصب کنید.

## نصب و اجرا

از این پوشه در PowerShell:

```powershell
python -m venv "$env:TEMP\mcp10-browser"
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python .\agent.py
```

پیکربندی پیش‌فرضِ بدون نیاز به اعتبارنامه از stdio استفاده می‌کند. این پیکربندی سرور را به‌طور صریح شناسایی می‌کند،
اطلاعات پروتکل را چاپ می‌کند `2026-07-28`و خلاصه‌ای از صفحه شامل عنوان
`MCP browser lesson` و سه سرعنوان برمی‌گرداند. Chromium به نشانی موردنظر می‌رود
`https://lesson.invalid/`، اما Playwright آن درخواست را از
`lesson.html`پاسخ می‌دهد؛ همهٔ درخواست‌های شبکهٔ دیگر لغو می‌شوند.

برای uv، `UV_PROJECT_ENVIRONMENT` را پیش از همگام‌سازی روی مسیر کوتاه و اختصاصی تنظیم کنید
`$env:TEMP\mcp10-browser-uv` و این فرمان‌ها را اجرا کنید:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python agent.py
```

به
[یادداشت‌های راه‌اندازی و پلتفرم ماژول](../../README.md#install-and-test-the-complete-module).

## استفاده از HTTP جریانی

در یک پایانه، به پوشهٔ این نمونه برگردید و `$python` را روی
مفسر محیطی که ساخته‌اید تنظیم کنید. برای pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

برای uv، محیط پروژه را روی همان مسیری تنظیم کنید که برای `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

استفاده کردید. سرور را اجرا کنید:

```powershell
& $python .\browser_server.py http
```

در پایانهٔ دوم، به پوشهٔ این نمونه برگردید و `$python` را روی
مفسر محیطی که ساخته‌اید تنظیم کنید. برای pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

برای uv، محیط پروژه را روی همان مسیری تنظیم کنید که برای `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

استفاده کردید. سپس کلاینت را با هرکدام از محیط‌ها اجرا کنید:

```powershell
& $python .\agent.py --url http://127.0.0.1:3001/mcp
```

`PORT` هم شنونده و هم فهرست مجاز Host/و Origin را تغییر می‌دهد. نشانی کلاینت را نیز
به‌روزرسانی کنید. سرور فقط به رابط loopback متصل می‌شود؛ این سرور آموزشیِ بدون احراز هویت را
به‌صورت عمومی در دسترس قرار ندهید. پس از پایان کار، با Ctrl+C آن را متوقف کنید.

## استنتاج اختیاری با Microsoft Foundry

از یک استقرار موجود که از ابزار پشتیبانی می‌کند استفاده کنید. نقطهٔ پایانی باید نشانی پایهٔ HTTPS
منبع باشد، نه نشانی پروژه یا نشانی‌ای که به `/openai/v1/`.
ختم می‌شود. اعتبارنامه‌ها را در پایانه یا یک مدیر اسرارِ تأییدشده تنظیم کنید، نه در کد منبع
کنترل نسخه. برای نمونه:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com"
$env:AZURE_OPENAI_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
# Set AZURE_OPENAI_API_KEY through your approved secret-injection mechanism.
$question = "Inspect the lesson page and summarize its headings."
& $python .\agent.py --model --question $question
```

این کار استنتاجِ پولی را فعال می‌کند. کلاینت،
[رابط برنامه‌نویسی کاربردی تکمیل چت v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
را با نام استقرار شما، فراخوانی‌های ناهمگام، بدون تلاش مجدد خودکار برای استنتاج،
و یک حلقهٔ محدود ابزار فراخوانی می‌کند. از MCP Sampling یا یک نقطهٔ پایانی بازنشستهٔ GitHub Models
استفاده نمی‌کند. خطاهای ارائه‌دهنده را گزارش کنید؛ اعتبارنامه‌های گمشده
یا استقرارهای در دسترس‌نبودنی را با یک مدل کدنویسی‌شده جایگزین نکنید.

## بررسی، اشکال‌زدایی و آزمون

از [دستورالعمل‌های مشترک Inspector](../../inspector/README.md) برای
`browser_server.py stdio` یا نقطهٔ پایانی HTTP استفاده کنید. فراخوانی کنید `inspect_lesson_page`
با `{}`؛ نبودن Chromium باعث خطای ابزار می‌شود: فرمان نصب مرورگر را اجرا کنید
و فرض نکنید که یک مرورگر سیستمی سازگار است.

برای نقاط توقف Python، این محیط مجازی را در VS Code انتخاب کنید و
اسکریپت را از طریق Python Debugger اجرا کنید، یا این فرمان را اجرا کنید:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\browser_server.py http
```

اشکال‌زدا را به درگاه 5678 متصل کنید و کلاینت را جداگانه وصل کنید.
هیچ نمایهٔ اشکال‌زدایی Toolkit از پیش پیکربندی‌شده‌ای وجود ندارد.

برای همهٔ آزمون‌ها، محیط اعتبارسنجیِ [ریشهٔ ماژول](../../README.md#install-and-test-the-complete-module),
را ایجاد کنید، سپس از پوشهٔ ماژول اجرا کنید:

```powershell
& $python -m pytest -q tests
```

این کار اجرای واقعی مرورگر، شناسایی HTTP مدرن از طریق stdio،/فرادادهٔ HTTP و فرادادهٔ سیمی
، پیام‌های نوع‌دار ابزار ارائه‌دهنده و فراخوانی‌های نامعتبر ارائه‌دهنده را پوشش می‌دهد. استنتاج زندهٔ
Foundry و میزبان‌های بصری به اعتبارسنجی تعاملی جداگانه نیاز دارند.

## عیب‌یابی

- اگر ابزار مرورگر اعلام کرد که Chromium موجود نیست،
  `& $python -m playwright install chromium` را در همان محیط اجرا کنید.
- اگر اتصال HTTP برقرار نشد، ابتدا سرور را اجرا کنید، نشانی و درگاه را بررسی کنید،
  و هر سرور دیگری را که از آن درگاه استفاده می‌کند متوقف کنید.
- اگر `server/discover` به پایان مهلت می‌رسد، نسخهٔ انتخاب‌شدهٔ Python و محیط
  را بررسی کنید و به دنبال خطاهای سرور بگردید. پایان مهلت یعنی شناسایی کامل نشده است؛
  آن را اجرای موفق تلقی نکنید و بی‌سروصدا از یک پروتکل قدیمی‌تر
  استفاده نکنید. اگر stdio همچنان در دسترس نیست، مراحل محلیِ
  [HTTP جریانی](#use-streamable-http) را به‌جای آن امتحان کنید.
- اگر `--model` از گم‌بودن متغیرهای محیطی خبر می‌دهد، سه مقدار
  `AZURE_OPENAI_...` توصیف‌شده در بالا را تنظیم کنید. دسترسی به استقرار و
  جزئیات خطای ارائه‌دهنده را بررسی کنید و اعتبارنامه‌ها را در فایل‌های کد منبع قرار ندهید.

بازگشت به [آزمایشگاه ۲](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->