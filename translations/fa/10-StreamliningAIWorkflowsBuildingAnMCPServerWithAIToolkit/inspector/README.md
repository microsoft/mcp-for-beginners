# بررسی سرورهای کارگاه

این درس با هدف [مشخصات MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

MCP Inspector یک کلاینت اختیاری برای فهرست‌کردن و فراخوانی
قابلیت‌های یک سرور است. از آن همراه با [آزمایشگاه‌های ۲ تا ۴](../README.md#learning-path) پس از
نصب محیط پایتون ماژول استفاده کنید. به Inspector نیاز دارید، **2.18.0**,
Node.js **26.14.0 LTS**, Git، و دسترسی به مخزن منبع و npm.
Inspector را جدا از وابستگی‌های زمان اجرای سرورهای پایتون نگه دارید.
این رویه از منبع رسمی در بازبینی تغییرناپذیر
`20660ba5501e9a2637f46301782fdb4c595cad7e`، با برچسب `2.18.0`.

این ساخت از منبع، از وابستگی به در دسترس بودن بستهٔ متناظر در مخزن جلوگیری می‌کند. اگر بررسی وابستگی یا نصب ناموفق شد، آن
مشکل را پیش از ادامه برطرف کنید و به‌جای آن از Inspector قدیمی‌تر استفاده نکنید.
مشکل را پیش از ادامه برطرف کنید و به‌جای آن از Inspector قدیمی‌تر استفاده نکنید.

## ساخت CLI رسمی

در PowerShell از پوشهٔ Module 10 اجرا کنید. اگر مسیر checkout ویندوز شما
به حد مجاز طول مسیر نزدیک می‌شود، به‌جای آن از مسیر کوتاه checkout استفاده کنید:

```powershell
node --version
git clone --branch 2.18.0 --depth 1 `
    https://github.com/modelcontextprotocol/inspector.git .inspector
$revision = git -C .inspector rev-parse HEAD
if ($revision -ne "20660ba5501e9a2637f46301782fdb4c595cad7e") {
    throw "Unexpected Inspector source revision"
}
Push-Location .inspector
$crossSpawn = "https://codeload.github.com/moxystudio/node-cross-spawn/tar.gz/f408280b07671b1c24d22c7282259016da80403a"
npm pkg set "overrides.cross-spawn=$crossSpawn" `
    overrides.shell-quote=1.8.4 overrides.minimatch=11.0.10
if ($LASTEXITCODE -ne 0) { throw "Inspector overrides failed" }
npm install --package-lock-only --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector lock update failed" }
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector root install failed" }
npm audit --audit-level=low
if ($LASTEXITCODE -ne 0) { throw "Inspector dependency review required" }
Push-Location .\clients\cli
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector CLI install failed" }
npm run build
if ($LASTEXITCODE -ne 0) { throw "Inspector CLI build failed" }
Pop-Location
Pop-Location
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
node $inspector --version
```

انتظار می‌رود `2.18.0`باشد. بازبینی منبع ثابت می‌ماند. جایگزینی‌های صریح وابستگی‌های محلی
پین منبع رسمی و تغییرناپذیر cross-spawn
7.1.1 کارگاه و پین shell-quote را حفظ می‌کنند و minimatch را به‌روزرسانی می‌کنند. به‌روزرسانی محدود
قفل، یکپارچگی artifactهای آن‌ها را پیش از `npm ci`؛ فایل
قفل محلی حاصل را نگه دارید. نصب‌ها اسکریپت‌های چرخهٔ عمر را سرکوب می‌کنند؛ ساخت
یک مرحلهٔ صریح و بازبینی‌شده است. اجرا نکنید `npm audit fix` یا بررسی‌های یکپارچگی را سست نکنید
تا راه‌اندازی موفق شود. شکست یا در دسترس نبودن ممیزی نیازمند بازبینی است، نه ادعای نتیجهٔ پاک. اگر مخزن رسمی در دسترس نیست، از یک مخزن npm تأییدشده
در دسترس نیست، از یک مخزن npm تأییدشده
استفاده کنید.

## کار با هر سه آزمایشگاه از طریق stdio

تنظیم کنید `$python` روی [محیط اعتبارسنجی ماژول](../README.md#install-and-test-the-complete-module).
از Module 10 اجرا کنید، نه از این `inspector` پوشهٔ مستندات:

```powershell
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
$browser = ".\lab2\code\browser_server.py"
$weather = ".\lab3\code\weather_mcp\src\__init__.py"
$github = ".\lab4\code\github_mcp_server\src\__init__.py"
node $inspector $python $browser stdio --method tools/list @modern
node $inspector $python $browser stdio --method tools/call `
    --tool-name inspect_lesson_page @modern
node $inspector $python $weather stdio --method tools/call `
    --tool-name get_weather --tool-arg location=Seattle @modern
node $inspector $python $weather stdio --method resources/list @modern
node $inspector $python $weather stdio --method resources/read `
    --uri weather://guide @modern
node $inspector $python $weather stdio --method prompts/list @modern
node $inspector $python $weather stdio --method prompts/get `
    --prompt-name weather_report --prompt-args location=Seattle @modern
node $inspector $python $github stdio --method tools/list @modern
```

عصر مدرن از `server/discover`استفاده می‌کند، نه از `initialize`انتظار می‌رود نتیجهٔ مرورگر
شامل `MCP browser lesson`باشد و نتیجهٔ آب‌وهوا
آب‌وهوای ساختگی برای سیاتل را مشخص کند. Inspector نتایج CLI را نرمال‌سازی می‌کند و ممکن است بخشِ پاکتِ سیمی را حذف کند
`resultType: "complete"`؛ آزمون‌های real-SDK آن فیلد خام را بررسی می‌کنند. نمونهٔ
Git/ویرایشگر
عمداً ابزارها را بدون اعطای اثرات جانبی فهرست می‌کند. آزمون‌های
[ایزولهٔ آن](../lab4/code/github_mcp_server/README.md#debug-and-test)
کلون‌کردن واقعی یک fixture موقت را انجام می‌دهند و اجرای ویرایشگر را ثبت می‌کنند.

## کار با Streamable HTTP

هر بار یک سرور را با استفاده از فرمان مستندشدهٔ آن `http` اجرا کنید. در یک
پایانهٔ دیگر، به Module 10 برگردید و تنظیم کنید `$inspector` و `$modern` دوباره، سپس
اجرا کنید:

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

این کار را برای سرورهای مرورگر، آب‌وهوا و ویرایشگر/Git تکرار کنید. هر شنونده را متوقف کنید
پیش از استفادهٔ دوباره از درگاهش. سرآیندهای مسیریابی و فراداده را در
[آزمون‌های HTTP با real-SDK](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py)بررسی کنید؛ پاسخ HTTP 200 به‌تنهایی
انطباق با پروتکل را اثبات نمی‌کند.

## رابط وب اختیاری و اشکال‌زدایی بصری

ساخت CLI-only بالا رابط وب یا launcher را شامل نمی‌شود. برای ساخت آن‌ها
از همان منبع تأییدشده، زیربرنامه‌هایشان را نصب کنید و اسکریپت‌های ساخت بالادستی را اجرا کنید:
اسکریپت‌های ساخت بالادستی را اجرا کنید:

```powershell
Push-Location .inspector
Push-Location .\clients\web
npm pkg set "overrides.cross-spawn=$crossSpawn" overrides.minimatch=11.0.10 `
    overrides.glob=14.0.7 overrides.ws=8.23.0
if ($LASTEXITCODE -ne 0) { throw "Inspector web overrides failed" }
npm install --package-lock-only --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector web lock update failed" }
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector web install failed" }
npm audit --audit-level=low
if ($LASTEXITCODE -ne 0) { throw "Inspector web dependency review required" }
Pop-Location
npm --prefix .\clients\launcher ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector launcher install failed" }
npm run build:web
if ($LASTEXITCODE -ne 0) { throw "Inspector web build failed" }
npm run build:launcher
if ($LASTEXITCODE -ne 0) { throw "Inspector launcher build failed" }
node .\clients\launcher\build\index.js --web --protocol-era modern `
    --transport http --server-url http://127.0.0.1:3001/mcp
Pop-Location
```

URL محلی کامل چاپ‌شده توسط Inspector را باز کنید، از جمله هر توکنی. توکن و پراکسی را خصوصی نگه دارید، به
نقطهٔ پایانی loopback وصل شوید، قابلیت‌ها را فهرست کنید و ابزار fixture را فراخوانی کنید. غیرفعال نکنید
احراز هویت Inspector را یا پراکسی را به‌صورت عمومی در معرض دسترس قرار دهید.
احراز هویت Inspector را یا پراکسی را به‌صورت عمومی در معرض دسترس قرار دهید.

overrideهای وب مستقل از overrideهای ریشه هستند، زیرا npm آن
پوشه را به‌عنوان پروژه‌ای جداگانه در نظر می‌گیرد. اگر رابط کاربری اختیاری در دسترس نبود،
از فرمان‌های CLI بالا استفاده کنید. پس از پایان، launcher و سرور را متوقف کنید.

## عیب‌یابی

- اگر بازبینی منبع متفاوت است، متوقف شوید و برچسب و منبع شبکه را بررسی کنید.
- اگر نصب یا ممیزی ناموفق شد، وابستگی گزارش‌شده یا خطای مخزن را
  بررسی کنید؛ بررسی‌ها را دور نزنید.
- اگر کلاینت نمی‌تواند از طریق HTTP متصل شود، مطمئن شوید سرور در
  URL نمایش‌داده‌شده اجراست و فرایند دیگری پورت را اشغال نکرده است.

بازگشت به [آزمایشگاه ۲](../lab2/README.md), [آزمایشگاه ۳](../lab3/README.md)، یا
[آزمایشگاه ۴](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->