# اشتراک‌ها در پایتون

این درس برای [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

به تغییرات برد گوش دهید، با هر رویداد دوباره واکشی کنید و پس از آن‌که سرور
جریان را می‌بندد. ابتدا [نمای کلی درس](../../README.md) را بخوانید.

## پیش‌نیازها و راه‌اندازی

از Python 3.13.17 استفاده کنید. در این پوشه:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

در macOS و/Linux، با دستور `source .venv/bin/activate` در عوض.
تنها نسخهٔ ثابت‌شده MCP SDK 2.3.0 است.

## اجرا کنید

```powershell
python -W error client.py
```

کلاینت آغاز به کار می‌کند `server.py` از طریق stdio، یک چرخهٔ عمر اشتراک را طی می‌کند
و گزارشی JSON چاپ می‌کند. آن را با
[خروجی مورد انتظار](../../README.md#run-the-lab).

## بررسی کنید

```powershell
python -W error -m unittest -v test_subscriptions
```

انتظار می‌رود ۱۴ آزمون موفق داشته باشید. بیشتر آزمون‌ها مستقیماً به یک سرور درون‌فرایندی متصل می‌شوند.
آزمون ازدست‌رفتن انتقال، در عوض توزیع‌کنندهٔ JSON-RPC در SDK را روی جریان‌های حافظه اجرا می‌کند، خروجی سرور را بدون نتیجهٔ تکمیل می‌بندد و یک
اتصال جدید باز می‌کند.
این مورد بررسی می‌کند `SubscriptionLost`، ازسرگیریِ گوش‌دادن، یک تصویر لحظه‌ای تازه
پس از تغییری ازدست‌رفته، بازپخش‌نشدن رویدادها و تحویل رویدادهای جدید را.
آزمون‌های تلاشِ مجدد، سرور را از طریقِ `recording_relay` از
`wire_recorder.py`، پاسخِ نخستِ `add_task` را حذف می‌کنند و با و بدون
یک `operation_key`. آزمون کلاینتِ مستندشده، کلاینت stdio را به‌صورت یک
زیرپردازه با `--record`اجرا می‌کند و سپس ردِ ثبت‌شده را بررسی می‌کند.

## ثبت ردِ سیمی

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

برای ثبت ردِ هر سرور stdio، به هر زبانی، ضبط‌کننده را جلوی
دستور آن قرار دهید: `python wire_recorder.py --out trace.jsonl -- <server command>`.
ببینید [جریانِ listen را از جریانِ call تشخیص دهید](../../README.md#tell-the-listen-stream-from-the-call-stream).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->