# هستهٔ بدون‌حالت در Python

این درس بر اساس [مشخصات MCP نسخهٔ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

کشف، فرادادهٔ هر فراخوانی، handleهای صریح و مجوزدهی میان‌نسخه‌ای را بیاموزید.
راهنمای [درس و هشدار هویت مخصوص محیط محلی](../../README.md)
را پیش از اجرای حالت HTTP بخوانید.

## پیش‌نیازها و راه‌اندازی

از Python 3.13.17 استفاده کنید. در این پوشه، یک محیط مجازی بسازید و آن را فعال کنید،
سپس نسخه‌های دقیق را نصب کنید:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

در macOS/در Linux، با این دستور فعال کنید `source .venv/bin/activate` به‌جای آن.
نسخه‌های ثابت عبارت‌اند از MCP SDK 2.3.0، Uvicorn 0.54.0 و httpx2 2.17.0.
حداقل نسخهٔ پشتیبانی‌شدهٔ SDK، نسخهٔ 2.0.0 است؛ نسخهٔ هدف مخزن 2.3.0 است.

## اجرا کنید

```powershell
python -W error client.py
```

انتظار می‌رود که `2026-07-28`شناسایی شود و نسخهٔ عمداً پشتیبانی‌نشده
نسخه (`-32022`), `Cache hints: ttlMs=0, cacheScope=private`رد شود، و
`Documents: guide`نیز نمایش داده شود. هر دو فراخوانی STDIO، replica را گزارش می‌کنند `stdio`.

برای HTTP، این سرور را در حال اجرا نگه دارید:

```powershell
python -W error server.py --http
```

در ترمینال دیگری با همان محیط:

```powershell
python -W error client.py --url http://127.0.0.1:8017/mcp
```

انتظار می‌رود replicaهای متفاوتی برای ایجاد و ادامه دریافت کنید، به‌علاوهٔ `Documents: guide`.
سرور را با Ctrl+C متوقف کنید.

درگاه، تکه‌های پاسخ را فوراً ارسال می‌کند، از جمله تأییدهای
اشتراک. فقط `subscriptions/listen` مهلت انتظار برای خواندن ندارد؛ فراخوانی‌های معمولی
مهلت انتظار پنج‌ثانیه‌ای برای بالادست دارند. درگاه پاسخ بالادست را می‌بندد
وقتی جریان پایین‌دست پایان می‌یابد. ببینید [درس 3.19](../../../19-subscriptions/README.md)
برای رویدادهای تغییر و گوش‌دادن دوباره؛ فهرست این بسته تغییر نمی‌کند.
نسخهٔ صریح سرور، فرادادهٔ هویت پاسخِ توصیه‌شده را فراهم می‌کند
این هویت هرگز جایگزین اعتبارنامهٔ آموزشی نمی‌شود.

## راستی‌آزمایی

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket python server.py
```

انتظار می‌رود پنج آزمون موفق شوند و دو ابزار فهرست شوند. آزمون‌ها سرورهای خودشان را راه‌اندازی و متوقف می‌کنند.
منشأ API و محدودیت‌های شواهد در [درس آمده‌اند.](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->