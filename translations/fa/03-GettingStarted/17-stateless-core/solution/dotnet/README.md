# هستهٔ بدون حالت با .NET

این درس بر اساس [مشخصات MCP مورخ ۲۰۲۶-۰۷-۲۸](https://modelcontextprotocol.io/specification/2026-07-28).

کشف واقعی، فرادادهٔ مختص هر درخواست، دسته‌های صریح و
مجوزدهی بین‌نمونه‌ای را بیاموزید. پیش از اجرای حالت HTTP، [درس و هشدار مربوط به هویتِ صرفاً محلی را بخوانید](../../README.md)
.

## پیش‌نیازها و راه‌اندازی

برای اجراگر آزمون کتابخانهٔ استاندارد از .NET SDK 10.0.404 و Python 3.13.17 استفاده کنید.
در این پوشه:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` و `ModelContextProtocol.AspNetCore` روی نسخهٔ
2.4.1 قفل شده‌اند و مقصدشان `net10.0`است. حداقل نسخهٔ پشتیبانی‌شدهٔ SDK برابر با 2.0.0 است؛ این نمونه از
مقصد جدیدتر مخزن استفاده می‌کند. هشدارها هنگام کامپایل خطا محسوب می‌شوند.

## اجرا کنید

```powershell
dotnet run --no-build -- --client
```

انتظار می‌رود `Discovered 2026-07-28`، هر دو نام ابزار و نتیجه‌ای که شامل `guide`.
کلاینت نسخه را ثابت نگه می‌دارد و بدون بازگشت به سازوکار قدیمی، کشف واقعی را انجام می‌دهد.

برای HTTP، این سرور را در حال اجرا نگه دارید:

```powershell
dotnet run --no-build -- --http
```

در یک ترمینال دیگر:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8017/mcp
```

انتظار می‌رود نتیجه‌ای از نوع JSON شامل `guide`باشد. آزمون‌ها تأیید می‌کنند که ایجاد و
ادامه از نمونه‌های متفاوتی استفاده می‌کنند. سرور را با Ctrl+C متوقف کنید.

## بررسی کنید

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket dotnet bin\Debug\net10.0\Stateless.dll
```

انتظار می‌رود پنج آزمون با موفقیت بگذرند و دو ابزار فهرست شوند. آزمون‌ها سرورهای
خودشان را راه‌اندازی و متوقف می‌کنند. منشأ API و محدودیت‌های شواهد در [درس](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->