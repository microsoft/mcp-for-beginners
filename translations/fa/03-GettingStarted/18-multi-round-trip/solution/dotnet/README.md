# ورودی رفت‌وبرگشتی چندمرحله‌ای با .NET

این درس بر اساس [مشخصات MCP مورخ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

یاد بگیرید `InputRequiredException`، وضعیت محافظت‌شده با محدودیت زمانی و یک SDK
واگردانی که تصمیم واقعی کاربر را درخواست می‌کند. مرزهای
[هویت و بازپخش](../../README.md#protect-continuation-state).

## پیش‌نیازها و راه‌اندازی

برای اجراکنندهٔ آزمون کتابخانهٔ استاندارد، از .NET SDK 10.0.404 و Python 3.13.17 استفاده کنید.
در این شاخه:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` و `ModelContextProtocol.AspNetCore` روی نسخهٔ
2.4.1، با هدف `net10.0`. حداقل نسخهٔ پشتیبانی‌شدهٔ SDK برابر با 2.0.0 است؛ این نمونه از
هدف جدیدتر مخزن استفاده می‌کند. هشدارها هنگام کامپایل به‌عنوان خطا در نظر گرفته می‌شوند.

## اجرا کنید

```powershell
dotnet run --no-build -- --client
```

انتظار داشته باشید `input_required: original request has ended`. وقتی `brief` هنگامی که
از شما خواسته شد، وارد کنید؛ سپس انتظار داشته باشید `complete: brief note about MCP`با `decline`
یا `cancel`تکرار کنید؛ انتظار می‌رود هیچ یادداشتی نمایش داده نشود. SDK وضعیت را بازتاب می‌دهد و فقط پس از آن دوباره تلاش می‌کند که
واگردان تصمیم کاربر را برگرداند.

برای HTTP، این سرور را روشن نگه دارید:

```powershell
dotnet run --no-build -- --http
```

در پایانه‌ای دیگر:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8018/mcp
```

تعامل مشابه است. سرور را با Ctrl+C متوقف کنید.

## بررسی کنید

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

انتظار داشته باشید پنج آزمون با موفقیت بگذرند و ابزار `preview_note` را. آزمون‌ها سرورهای خودشان را راه‌اندازی و متوقف می‌کنند.
سرورهای خودشان را. Inspector کشف را بررسی می‌کند؛ آزمون‌های کلاینت SDK
رفت‌وبرگشت کامل را اجرا می‌کنند. ببینید [منابع API و شواهد](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->