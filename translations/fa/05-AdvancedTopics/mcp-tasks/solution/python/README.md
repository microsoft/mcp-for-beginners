# وظایف در پایتون

این درس بر اساس [مشخصات MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

برای استفاده از `io.modelcontextprotocol/tasks` افزونه، یک شناسهٔ کار ذخیره کنید،
راه‌اندازی مجدد کنید و همان شناسه را تا دریافت نتیجه بررسی کنید. ابتدا
[مرور کلی درس را](../../README.md) بخوانید.

## پیش‌نیازها و راه‌اندازی

از Python 3.13.17 استفاده کنید. در این شاخه:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

در macOS/در Linux، با این دستور فعال کنید `source .venv/bin/activate` در عوض.
تنها نسخهٔ تثبیت‌شده، MCP SDK 2.3.0 است. SQLite همراه Python ارائه می‌شود.

## فایل‌ها

| فایل | کاربرد |
| --- | --- |
| `server.py` | سرور گزارش. `TasksExtension` قرارداد Tasks روی wire را پیاده‌سازی می‌کند و کارها را در SQLite ذخیره می‌کند. |
| `client.py` | مدل‌های Tasks، `TaskClient`, `TasksClientExtension`، و یک دموی stdio که در میانهٔ کار راه‌اندازی مجدد می‌شود. |
| `wire_trace.py` | سرور را روی Streamable HTTP درون‌حافظه‌ای اجرا می‌کند، دو فراخوانندهٔ آزمایشی دارد و داده‌های wire را ثبت می‌کند. |
| `fixtures/wire-trace-2026-07-28.json` | ردیابی wire ثبت‌شده. |
| `test_tasks.py` | ۲۱ آزمون، یکی برای هر رفتار در [درس](../../README.md#verify-the-behavior). |

## اجرا

```powershell
python -W error client.py
```

کلاینت `server.py` را سه بار از طریق stdio راه‌اندازی می‌کند. هر فرایند سرور
یک فایل SQLite را به‌اشتراک می‌گذارد، بنابراین فرایند سوم می‌تواند کاری را که فرایند دوم
ایجاد کرده بود از سر بگیرد. کلاینت یک گزارش JSON چاپ می‌کند. آن را با
[خروجی مورد انتظار](../../README.md#run-the-lab).

کلاینت پوشهٔ وضعیت خود را حذف می‌کند (`.task-state`) هنگام خروج. برای نگه‌داشتن
`tasks.db` و `handle.json` تا بتوانید آن‌ها را بررسی کنید، اجرا کنید
`python -W error client.py --keep-state`.

## بررسی ردیابی wire

```powershell
python -W error wire_trace.py --check
```

انتظار می‌رود خطی ببینید که با `Checked 8 exchanges` شروع می‌شود و با
`every request sent 2026-07-28.` این بررسی همچنین تأیید می‌کند که هر
`tasks/*` درخواست، شناسهٔ کار خود را در `Mcp-Name` سرآیند حمل می‌کرد.

دادهٔ آزمون نام و نسخهٔ کلاینت خود SDK را ثبت می‌کند. پس از ارتقای
SDK، آن را با این دستور بازتولید کنید `python -W error wire_trace.py` و
پیش از ثبت آن، تفاوت‌ها را بررسی کنید.

## تأیید

```powershell
python -W error -m unittest -v test_tasks
```

انتظار می‌رود ۲۱ آزمون با موفقیت بگذرند. بیشتر آن‌ها با یک سرور Streamable HTTP درون‌حافظه‌ای
و ساعت ساختگی اجرا می‌شوند؛ بنابراین نه مکثی رخ می‌دهد و نه پورتی در حال شنود است. آزمون
راه‌اندازی مجدد، یک سرور و کلاینت را می‌بندد و سپس سرور و کلاینت تازه‌ای را
روی همان فایل SQLite اجرا می‌کند. آزمون کلاینت مستندسازی‌شده، `client.py` را به‌عنوان یک
زیر‌فرایند اجرا می‌کند.

همچنین می‌توانید همین آزمون‌ها را با pytest اجرا کنید:

```powershell
python -m pytest -q -p no:cacheprovider
```

انتظار می‌رود `21 passed, 6 subtests passed`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->