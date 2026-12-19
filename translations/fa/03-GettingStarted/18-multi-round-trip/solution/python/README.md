# ورودی چندمرحله‌ای رفت‌وبرگشتی در Python

این درس بر اساس [مشخصات MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

یاد بگیرید چگونه بازگردانید `input_required`، از وضعیت محافظت کنید، تصمیم کاربر را بگیرید و
با بازتاب دقیق وضعیت، دوباره تلاش کنید. بخوانید
[مرزهای هویت و بازپخش درس](../../README.md#protect-continuation-state).

## پیش‌نیازها و راه‌اندازی

از Python 3.13.17 استفاده کنید. در این پوشه:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

در macOS/و Linux، با این دستور فعال کنید `source .venv/bin/activate` در عوض.
نسخه‌های پین‌شده عبارت‌اند از MCP SDK 2.3.0، Uvicorn 0.54.0 و httpx2 2.17.0.
حداقل نسخه پشتیبانی‌شده SDK برابر با 2.0.0 است؛ این نمونه از هدف جدیدتر مخزن استفاده می‌کند.

## اجرا کنید

```powershell
python -W error client.py
```

انتظار داشته باشید `input_required: original request has ended`. تایپ کنید `brief` وقتی
از شما خواسته شد، سپس انتظار داشته باشید `complete: brief note about MCP`دوباره با `decline`
یا `cancel`؛ انتظار می‌رود یادداشتی نمایش داده نشود. کلاینت هرگز رضایت را به‌طور خودکار ارائه نمی‌کند.

برای HTTP، این سرور را در حال اجرا نگه دارید:

```powershell
python -W error server.py --http
```

در ترمینال دیگری با همان محیط:

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

تعامل یکسان است. سرور را با Ctrl+C متوقف کنید.

## آزمایشگاه حالت URL را اجرا کنید

`url_server.py` ارائه می‌کند `demo_forecast`، که یک کلید API ساختگی را در
صفحه loopback مخصوص خودش جمع‌آوری می‌کند. `url_client.py` نشانی دقیق را نشان می‌دهد، پیش از آنکه
مرورگر را باز کند؛ هرگز خودش نشانی را دریافت نمی‌کند و برای دریافت نتیجه، فراخوانی اصلی را دوباره تلاش می‌کند
را برای دریافت نتیجه. ابتدا
[راهنمای درس](../../README.md#ask-in-the-browser-without-exposing-credentials)
را بخوانید.

```powershell
python -W error url_client.py
```

تایپ کنید `open`، در صفحه با نام `local-process`، کلیدی مانند
`demo-key-12345`را وارد کنید، سپس در ترمینال Enter را فشار دهید. انتظار داشته باشید
`complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.`
تایپ کنید `decline` در عوض تا ببینید
`error: decline: the demo service isn't connected, so no forecast was fetched`.
اضافه کنید `--no-browser` تا نشانی URL به‌جای بازکردن مرورگر چاپ شود.

برای HTTP، `python -W error url_server.py --http` را در حال اجرا نگه دارید، سپس اجرا کنید:

```powershell
python -W error url_client.py --url http://127.0.0.1:8118/mcp
```

در صفحه با نام `local-alice`، هویتی که این کلاینت ارسال می‌کند.

هر دو کلاینت یک `resultType` را که نمی‌شناسند رد می‌کنند، به‌جای آنکه آن را
کامل تلقی کنند؛ ببینید
[پیش از اقدام، resultType را بررسی کنید](../../README.md#check-resulttype-before-you-act).

## بررسی کنید

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
python -W error -m unittest -v test_url_mode test_result_type
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

انتظار می‌رود پنج آزمون پروتکل با موفقیت بگذرند، `Ran 27 tests` با `OK` برای حالت URL
و `resultType` آزمون‌ها، و ابزارِ `preview_note` ابزار. آزمون‌ها سرورهای خود را راه‌اندازی و متوقف می‌کنند
و پیش از شروع، منتظر می‌مانند تا هر سرور HTTP پاسخ دهد.
Inspector فرایند کشف را بررسی می‌کند؛ آزمون‌های کلاینت SDK کل رفت‌وبرگشت را می‌آزمایند.
مشاهده کنید [منابع API و شواهد](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->