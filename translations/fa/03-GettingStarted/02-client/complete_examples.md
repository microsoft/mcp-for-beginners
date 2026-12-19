# نمونه‌های مستقلِ کلاینت MCP

این درس بر اساس [مشخصات MCP نسخهٔ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

این نمونه‌های مستقل مکملِ [آموزش کلاینت](./README.md).
یک زبان را انتخاب کنید تا ببینید کلاینت چگونه سرور را شناسایی می‌کند و ابزارهای آن را فراخوانی می‌کند.
همهٔ نمونه‌ها عملیات یکسانی را ارائه نمی‌کنند.

## آنچه خواهید آموخت

انتقال را شناسایی کنید، کلاینت را اجرا کنید و نتایج ابزارهای آن را بررسی کنید.

## پیش‌نیازها

درس‌های [نخستین سرور](../01-first-server/README.md) و
[نخستین کلاینت](./README.md) را کامل کنید. محیط اجرای زبان و
وابستگی‌های فهرست‌شده برای نمونهٔ انتخابی‌تان را نصب کنید. Java به سروری که از قبل
در حال اجراست متصل می‌شود؛ نمونه‌های دیگر سرورشان را از طریق ورودی و
خروجی استاندارد (stdio).

## کلاینت‌های موجود

### ۱. کلاینت Java (`client_example_java.java`)

- **انتقال**: HTTP جریانی
- **سرور مقصد**: `http://127.0.0.1:8080/mcp`
- **قابلیت‌ها**:
  - شناسایی مدرن و قابلیت‌های سرور
  - فهرست ابزارها
  - عملیات ماشین‌حساب (جمع، تفریق، ضرب، تقسیم، راهنما)
  - نتایج ابزار را چاپ می‌کند

**برای اجرا:**

فایل تعریف می‌کند `SDKClient` و از SDK رسمی و مدرن Java نسخهٔ 2.2.0 استفاده می‌کند.
ابتدا سرور Java را اجرا کنید، سپس این نسخهٔ مستقل را با Java 25
و Maven 3.9.16 از این پوشه کامپایل کنید. این نمونهٔ PowerShell از یک پوشهٔ
خروجی موقت استفاده می‌کند و فایل منبع راه‌حل را جایگزین نمی‌کند:

```powershell
mvn -B -ntp -f solution/java/pom.xml dependency:build-classpath "-Dmdep.outputFile=target/classpath.txt"
$classpath = Get-Content solution/java/target/classpath.txt -Raw
$output = Join-Path ([System.IO.Path]::GetTempPath()) ([Guid]::NewGuid().ToString())
New-Item $output -ItemType Directory | Out-Null
Copy-Item client_example_java.java "$output/SDKClient.java"
javac -cp $classpath -d $output "$output/SDKClient.java"
java -cp "$output$([System.IO.Path]::PathSeparator)$classpath" com.microsoft.mcp.sample.client.SDKClient
```

پس از پایان کار، آن پوشهٔ موقتِ مشخص را حذف کنید.
خروجی شامل ابزارهای موجود و نتایج مربوط به عملیات
ماشین‌حساب و ابزار راهنماست.

### ۲. C# کلاینت (`client_example_csharp.cs`)

- **انتقال**: stdio (ورودی استاندارد/خروجی)
- **سرور مقصد**: سرور کامپایل‌شدهٔ ‎.NET، با اجرای `dotnet`
- **قابلیت‌ها**:
  - اجرای خودکار سرور از طریق انتقال stdio
  - فهرست ابزارها
  - ابزار `add` ابزار (در C# SDK این متد را منتشر می‌کند `Add` به‌صورت `add`)
  - استخراج نتیجهٔ متنی از `CallToolResult`

**برای اجرا:** از .NET SDK 10.0.404 استفاده کنید. از این پوشه، سرور را بسازید،
سپس در کنار نمونه یک پروژهٔ کنسول ایجاد کنید:

```bash
dotnet build ../01-first-server/solution/dotnet/dotnet.csproj --configuration Debug
dotnet new console -f net10.0 -o csharp-example
cd csharp-example
dotnet add package ModelContextProtocol --version 2.4.1
cp ../client_example_csharp.cs Program.cs
dotnet run
```

فهرست ابزارها و `Add 5 + 3 = Sum 8` در خروجی ظاهر می‌شوند.
یک `csharp-example` پوشهٔ جدید انتخاب کنید تا فایل‌های موجود را بازنویسی نکنید.

### ۳. کلاینت TypeScript (`client_example_typescript.ts`)

- **انتقال**: stdio (ورودی استاندارد/خروجی)
- **سرور مقصد**: سرور TypeScript از `01-first-server/solution/typescript`
- **قابلیت‌ها**:
  - فهرست ابزارها و `add` ابزار
  - فهرست‌کردن و خواندن الگوی منبع `greeting://World`
  - فهرست اعلان‌ها و `review-code` اعلان
  - اتصال را می‌بندد تا فرایند خارج شود

**برای اجرا:** با Node.js 26.14.0، کلاینت سرور را با
`node build/index.js`اجرا می‌کند؛ بنابراین آن را از پروژهٔ TypeScript مربوط به first-server اجرا کنید.
بررسی کنید که `src/client_example_typescript.ts` پیش از کپی‌کردن وجود نداشته باشد:

```bash
cd ../01-first-server/solution/typescript
npm ci
cp ../../../02-client/client_example_typescript.ts src/
npm run build
node build/client_example_typescript.js
```

خروجی شامل `Add 5 + 3 = 8`، یک منبع خوشامدگویی و اعلان بازبینی است.
نسخهٔ کپی‌شده در پوشهٔ `src` پروژهٔ first-server باقی می‌ماند.

### ۴. کلاینت Python (`client_example_python.py`)

- **انتقال**: stdio (ورودی استاندارد/خروجی)  
- **سرور مقصد**: سرور Python از `01-first-server/solution/python`
- **قابلیت‌ها**:
  - الگوی ناهمگام/await برای عملیات
  - شناسایی ابزارها و ابزارهای `add` و `subtract` ابزارها
  - فهرست‌کردن و خواندن الگوی منبع `greeting://World`

**برای اجرا:** از این پوشه، از CPython 3.13.17 و یک محیط مجازی
با نصب SDK پایتون MCP استفاده کنید. به
[راهنمای نخستین سرور Python](../01-first-server/solution/python/README.md).

```bash
python -m pip install "mcp==2.3.0"
python client_example_python.py
```

خروجی ابزارها، نتایج جمع و تفریق و یک پیام خوشامدگویی را فهرست می‌کند.
نمایش دقیق نتایج ساخت‌یافته به SDK بستگی دارد.

## تفاوت‌های کلیدی میان پیاده‌سازی‌ها

| زبان | انتقال | راه‌اندازی سرور | اجرا | SDK |
| --- | --- | --- | --- | --- |
| Java | HTTP جریانی | بیرونی | همگام | SDK مربوط به Java MCP |
| C# | stdio | خودکار | ناهمگام/await | SDK مربوط به .NET MCP |
| TypeScript | stdio | خودکار | ناهمگام/await | SDK مربوط به Node MCP |
| Python | stdio | خودکار | AsyncIO | SDK مربوط به Python MCP |

## آموخته‌های خود را بسنجید

کدام نمونه به سروری نیاز دارد که جداگانه اجرا شود؟ کلاینت Java؛ کلاینت‌های stdio
سرورهایشان را اجرا می‌کنند.

## خلاصه

این کلاینت‌ها شناسایی و فراخوانی ابزارها را با استفاده از HTTP یا stdio نشان می‌دهند.

## گام بعدی

به درس [کلاینت LLM](../03-llm-client/README.md).

## ادامه دهید.

### مشکلات رایج

1. **رد شدن اتصال**: برای Java، سرور و نقطهٔ پایانی را بررسی کنید.
2. **ماژول پیدا نشد**: SDK مربوط به MCP را برای زبان خود نصب کنید
3. **دسترسی مجاز نیست**: مجوزهای فایل را برای انتقال stdio بررسی کنید
4. **ابزار پیدا نشد**: بررسی کنید که سرور ابزارهای مورد انتظار را پیاده‌سازی کرده باشد

### نکته‌های اشکال‌زدایی

1. **گزارش‌گیری با جزئیات بیشتر را فعال کنید** در SDK مربوط به MCP خود
2. **گزارش‌های سرور را بررسی کنید** تا پیام‌های خطا را بیابید
3. **بررسی کنید که نام‌ها و امضاهای ابزار** در کلاینت و سرور مطابقت داشته باشند
4. **ابتدا با MCP Inspector آزمایش کنید** تا عملکرد سرور را اعتبارسنجی کنید

## مستندات مرتبط

- [آموزش اصلی کلاینت](./README.md)
- [نمونه‌های سرور MCP](../01-first-server/README.md)
- [MCP با یکپارچه‌سازی LLM](../03-llm-client/README.md)
- [مستندات رسمی MCP](https://modelcontextprotocol.io/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->