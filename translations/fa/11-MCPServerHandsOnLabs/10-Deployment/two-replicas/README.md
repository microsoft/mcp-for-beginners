# همان فراخوانی را روی دو نمونهٔ واقعی اجرا کنید

> این درس بر اساس [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

این بخش اختیاری، [آزمایشگاه ۱۰، راهبردهای استقرار](../README.md)را گسترش می‌دهد. شما
دو سرور MCP را به‌صورت فرایندهای جداگانهٔ سیستم‌عامل اجرا می‌کنید، یک پراکسی چرخشی
در مقابل آن‌ها قرار می‌دهید و یک مخزن مشترک در اختیارشان می‌گذارید. سپس عمداً یکی از آن‌ها را
از کار می‌اندازید و بررسی می‌کنید که فراخواننده متوجه نشود.

یک رخت‌کن با دو متصدی و یک رگال را تصور کنید. شمارهٔ بلیت شما
روی رگال است، نه در حافظهٔ یکی از متصدی‌ها؛ بنابراین هرکدام از آن‌ها می‌تواند
لباس شما را پیدا کند. با این حال، متصدی بررسی می‌کند که بلیت متعلق به شماست. اگر یکی از متصدی‌ها
برای استراحت برود، دیگری همچنان از همان رگال کارش را ادامه می‌دهد.

برای بخش محلی ۴۵ تا ۶۰ دقیقه وقت بگذارید. بخش Azure اختیاری است.

## آنچه یاد می‌گیرید

- چرا سرور 2026-07-28 به چسبندگی نشست نیاز ندارد و چه چیزی جای آن را می‌گیرد.
- چگونه یک شناسهٔ صادرشده از سوی سرور، در
  هر نمونه به فراخواننده‌ای که آن را ایجاد کرده است وابسته می‌ماند.
- چگونه پس از ثبت تغییرات توسط یک نمونهٔ ازکارافتاده، با ایمنی تلاش مجدد کنید: یک درخواست JSON-RPC
  `id`جدید، همان کلید عملیات برنامه و بدون اثر جانبی تکراری.
- چگونه یک `traceparent` در `_meta` W3C امکان پیوند دادن بازه‌ها را از
  نمونه‌های مختلف فراهم می‌کند.
- چگونه تأخیر سرد و گرم، تعداد فراخوانی‌ها به‌ازای هر نمونه و عملیات مخزن را اندازه‌گیری کنید و سپس این شمارش‌ها را به
  تخمین هزینه تبدیل کنید *تقریبی*.
- چرا یک جریان `subscriptions/listen` طولانی و محدودیت‌های زمانی بدون‌سرور در
  دو جهت متفاوت عمل می‌کنند.

## پیش‌نیازها

- درس [درخواست‌های بدون حالت و شناسه‌های صریح](../../../03-GettingStarted/17-stateless-core/README.md).
  را کامل کنید. در این آزمایشگاه، نمونه‌های درون‌فرایندی را به فرایندهای واقعی منتقل می‌کنید.
- درس [اشتراک‌ها و رویدادهای تغییر](../../../03-GettingStarted/19-subscriptions/README.md)
  را برای دیدن جدول مقایسه‌ای در بخش بعدی این آزمایشگاه بخوانید.
- CPython 3.13.17 (هدف دوره است) و `mcp==2.3.0`. اجراهای ثبت‌شدهٔ
  زیر از CPython 3.13.14 در Windows استفاده کردند.
- برای بخش محلی به Docker، حساب ابری، API مدل یا اطلاعات ورود نیاز ندارید.

## اجزای این نمونه چگونه کنار هم قرار می‌گیرند

```mermaid
flowchart LR
    alice["client.py<br/>alice and bob"] -->|"POST /mcp<br/>Bearer token"| lb["balancer.py<br/>round robin, no affinity"]
    lb --> a["server.py replica A<br/>OS process"]
    lb --> b["server.py replica B<br/>OS process"]
    a --> store[("baskets.sqlite3<br/>shared store")]
    b --> store
    fleet["fleet.py<br/>start, kill, restart"] -.-> a
    fleet -.-> b
```

| فایل | نقش |
| --- | --- |
| `server.py` | یک نمونه. HTTP جریان‌پذیر بدون حالت `MCPServer` با پاسخ‌های JSON. ابزارهای `create_basket`, `add_item`، و `view_basket`. یک توکن bearer را به یک هویت نگاشت می‌کند، `x-replica` و `x-replica-pid` سرآیندهای پاسخ را اضافه می‌کند و در اختیار می‌گذارد `/healthz`. |
| `balancer.py` | یک پراکسی معکوس کوچک با توزیع چرخشی. هرگز فراخواننده را به یک نمونه خاص محدود نمی‌کند. اگر نتواند وصل شود، نمونهٔ بعدی را امتحان می‌کند. اگر نمونه‌ای پس از ارسال درخواست از کار بیفتد، `502` را همراه با `x-upstream-error: after-send`برمی‌گرداند، چون نمی‌تواند بفهمد ابزار تغییرات را ثبت کرده است یا نه. |
| `fleet.py` | هر دو نمونه و متوازن‌کننده را روی درگاه‌های موقتی loopback راه‌اندازی می‌کند، منتظر `/healthz` می‌ماند و نمونه‌ای را متوقف یا دوباره راه‌اندازی می‌کند. |
| `client.py` | سناریو را اجرا می‌کند، ثبت می‌کند که هر درخواست را کدام نمونه پاسخ داده، با ایمنی تلاش مجدد می‌کند و اندازه‌گیری‌ها را چاپ می‌کند. |
| `cost_estimate.py` | شمارش‌های اندازه‌گیری‌شده را به تخمین هزینه‌ای با برچسب تبدیل می‌کند. |
| `test_two_replicas.py` | هفت آزمون که ناورداها را اثبات می‌کنند. |
| `Dockerfile`, `../infra/` | استقرار اختیاری در Azure Container Apps. نویسندگان دوره آن را اجرا نکرده‌اند. |

متوازن‌کننده به‌جای توزیع چرخشی سمت کلاینت، فرایندی جداگانه است. یک
حلقهٔ سمت کلاینت می‌تواند خودش نمونه‌ها را انتخاب کند، اما در آن صورت کلاینت شما از
نمونه‌ها باخبر می‌شود؛ درست همان چیزی که متوازن‌کنندهٔ بار واقعی پنهان می‌کند. با پراکسی،
کلاینت یک URL می‌بیند، درست مانند آنچه در Azure خواهد دید.

## اجرا

از ریشهٔ مخزن:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

در macOS یا Linux، از `python3` استفاده کنید اگر `python` در مسیر اجرایی‌تان نیست.

### خروجی مورد انتظار

شناسه‌های فرایند، درگاه‌ها، شناسه‌های ردگیری و زمان‌ها در هر اجرا متفاوت‌اند. ترتیب نمونه‌ها
ممکن است با `B`شروع شود. این خروجی مربوط به یک اجرای ثبت‌شده است:

```text
Started replicas A (pid 26416) and B (pid 175632) sharing baskets.sqlite3; balancer at http://127.0.0.1:61606/mcp
alice create_basket                ok          [A#3:200] items=[]
alice add apple                    ok          [B#4:200] items=['apple']
bob view alice's basket            denied      [A#3:200] Error executing tool view_basket: Basket unavailable
bob view alice's basket            denied      [B#4:200] Error executing tool view_basket: Basket unavailable
Recycled A: killed pid 26416 (exit 1)
alice add bread while A is down    ok          [B#5:200] items=['apple', 'bread']
alice add milk while A is down     ok          [B#6:200] items=['apple', 'bread', 'milk']
Restarted A as pid 216096 on a new port
alice view after restart           ok          [A#7:200] items=['apple', 'bread', 'milk']
alice view after restart           ok          [B#8:200] items=['apple', 'bread', 'milk']
alice add cheese (crash, retry)    ok replayed [A#9:502 -> B#10:200] items=['apple', 'bread', 'milk', 'cheese']
Replica A exited with code 70 after committing; the retry was replayed by B
Trace ba68082fee58d280957fa593d06a6a0d in replica logs: [('A', '9', '9b1919ba2d5d9396', 'ok'), ('B', '10', 'bd3d586b22bc2e4e', 'replayed')]
Final items: ['apple', 'bread', 'milk', 'cheese']

Per replica process (local loopback measurement, not a cloud latency):
replica      pid requests startup ms  cold ms warm p50 ms  cold request
A          26416        4       5800     42.5        27.4  server/discover
B         175632       18       5232      5.8         6.9  tools/list
A         216096        1       3707      7.2           -  tools/call
A         211564       11       2864     93.0         6.5  tools/call
MCP requests per replica (both callers): {'A': 16, 'B': 18}
Store operations per replica: {'A': {'tool_calls': 15, 'read_tx': 13, 'write_tx': 2, 'statements': 40}, 'B': {'tool_calls': 16, 'read_tx': 12, 'write_tx': 4, 'statements': 52}}

COST ESTIMATE (x1 of the measured run; not a bill)
meter                                        quantity   unit price         cost
Container Apps vCPU-seconds                   9.15944      not set            -
Container Apps GiB-seconds                    18.3189      not set            -
Container Apps requests (millions)            3.5e-05      not set            -
Store transactions (SQL)                           31      not set            -
Log ingestion (GB)                          1.252e-05      not set            -
total: prices not supplied for Container Apps vCPU-seconds, ...
```

هر `[A#9:502 -> B#10:200]` رد، نمونه، `id`JSON-RPC و
وضعیت HTTP هر تلاش را فهرست می‌کند. کد خروج Windows برای فرایندی که متوقف شده
`1`است. کد خروج `70` از قلاب آزمونی می‌آید که نمونه را پس از
ثبت تغییرات از کار می‌اندازد.

## چرا به چسبندگی نشست نیازی نیست

مشخصات، MCP را پروتکلی بدون حالت تعریف می‌کند. در
[بدون‌حالتی](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
سرورها **نباید** الزام کنند که کلاینت از همان اتصال یا
فرایند دوباره استفاده کند؛ و حالتی که میان درخواست‌ها ادامه دارد **باید** با یک
شناسهٔ صریح ارجاع داده شود که کلاینت در هر درخواست ارسال می‌کند. انتقال
[HTTP جریان‌پذیر](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
نشست‌های سطح پروتکل را حذف کرده است؛ بنابراین چیزی به نام `Mcp-Session-Id` برای مسیریابی وجود ندارد.

در نتیجه، کد شما دو وظیفه دارد:

1. **وضعیت را بیرون از فرایند نگه دارید.** هر دو نمونه همان فایل SQLite را باز می‌کنند.
   هر فراخوانی ابزار، تراکنش کوتاه خودش را باز می‌کند و نوشتن‌ها از
   `BEGIN IMMEDIATE`استفاده می‌کنند؛ بنابراین دو فرایند هرگز بخش‌هایی از یک نوشتن را درهم‌نمی‌آمیزند.
2. **هر بار استفاده از یک شناسه را مجازسنجی کنید.** `create_basket` یک
   غیرقابل‌پیش‌بینی `basket_id`برمی‌گرداند و مخزن، هویت مالک آن را ثبت می‌کند
   را. `view_basket` و `add_item` سبد را پیدا می‌کنند *و* مالک را. پاسخ
   برای سبد شخص دیگری `Basket unavailable` همان پاسخی است که برای یک
   سبد ناموجود می‌گیرد؛ بنابراین خطا تأیید نمی‌کند که شناسه
   واقعی است.

چون هر دو وظیفه در کد و داده قرار دارند، تنظیم Azure Container Apps برای
[چسبندگی نشست](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
روی مقدار پیش‌فرضش باقی می‌ماند، `none`.

## یک نمونه را بازیابی کنید و وضعیت را حفظ کنید

`fleet.kill("A")` فرایند نمونهٔ A را پایان می‌دهد. تلاش اتصال متوازن‌کننده
ناموفق می‌شود؛ پس درخواست را به B می‌فرستد و B سبد را از مخزن می‌خواند.
`fleet.restart("A")` یک فرایند جدید با شناسهٔ فرایند جدید و
درگاه جدیدی راه‌اندازی می‌کند و نشانی تازه به متوازن‌کننده داده می‌شود. سپس A راه‌اندازی‌شده، سبدی را ارائه می‌کند که هرگز ایجادشدنش را ندیده بود. این همان ویژگی مقیاس‌پذیری افقی است: هیچ نمونه‌ای
مالک چیزی نیست.
به هیچ‌چیز مالکیت ندارد.

## تلاش مجدد بدون اثر جانبی تکراری

شکست خطرناک زمانی رخ می‌دهد که نمونه‌ای تغییرات را ثبت کند و سپس پیش از آن‌که
پاسخ دهد از کار بیفتد. قلاب آزمون دقیقاً همین کار را برای فراخوانی `cheese` انجام می‌دهد:

```mermaid
sequenceDiagram
    participant C as client.py
    participant L as balancer.py
    participant A as replica A
    participant B as replica B
    participant S as shared store
    C->>L: tools/call add_item (id 9, key K)
    L->>A: forward
    A->>S: insert item, remember key K
    A--xL: process exits before replying
    L-->>C: 502, x-upstream-error: after-send
    C->>L: tools/call add_item (id 10, same key K)
    L->>B: forward
    B->>S: key K already used for this request
    B-->>C: stored result, replayed: true
```

دو قاعده، تلاش مجدد را ایمن می‌کنند:

- **یک درخواست JSON-RPC `id` جدید برای هر تلاش.** شناسهٔ `id` فقط یک پاسخ را
  با درخواست متناظر آن جفت می‌کند. مشخصات الزام می‌کند که با هر درخواستی که فرستنده هنوز منتظر پاسخ آن است متفاوت باشد و چیزی دربارهٔ این‌که کار
  از قبل انجام شده است یا نه نمی‌گوید. SDK برای هر تلاش یک
  تازه تخصیص می‌دهد؛ پس برای تشخیص موارد تکراری از `id` استفاده نکنید.
  از `id` برای تشخیص موارد تکراری استفاده نکنید.
- **برای یک قصد یکسان، از همان کلید عملیات استفاده کنید.** `add_item` و
  `create_basket` وجود یک `operation_key`را الزامی کنید. مخزن هر کلید را به‌ازای هر هویت، همراه با اثرانگشتی از آرگومان‌ها و نتیجه، در همان
  تراکنش تغییر ذخیره می‌کند. تکرار با همان آرگومان‌ها،
  نتیجهٔ ذخیره‌شده را همراه با
  برمی‌گرداند. `replayed: true`تکرار با *آرگومان‌های متفاوت* با
  رد می‌شود. `Operation key already used for a different request`.

`client.py` فقط تلاش مجدد ابزارهای فقط‌خواندنی یا فراخوانی‌هایی را انجام می‌دهد که کلید عملیات دارند.
کلیدها و سبدها منقضی می‌شوند؛ بنابراین اندازهٔ مخزن محدود می‌ماند.

## ردگیری‌ها را میان نمونه‌ها هم‌بسته کنید

مشخصات، `traceparent`, `tracestate`و `baggage` کلیدهای
را در [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
برای W3C Trace Context رزرو می‌کند. `client.py` برای کل عملیات یک شناسهٔ ردگیری و برای هر تلاش یک شناسهٔ بازهٔ جدید می‌فرستد: `cheese`
شناسهٔ ردگیری را ثبت می‌کند که متوازن‌کننده آن را منتقل کرده است و هر نمونه یک خط

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

گزارش JSON می‌نویسد
`tool_call` با `trace_id`, `parent_span_id`, `jsonrpc_id`و
`operation_key`. در خروجی مورد انتظار، نمونهٔ A تلاش ثبت‌شده را ثبت کرد
و نمونهٔ B بازپخش را؛ هر دو زیر شناسهٔ ردگیری
`ba68082fee58d280957fa593d06a6a0d`. آن شناسه را جست‌وجو کنید تا هر دو بازه را ببینید.
یک `traceparent` بدشکل نادیده گرفته می‌شود و نمونه، ردگیری تازه‌ای آغاز می‌کند.

این آزمایشگاه به‌جای صادر کردن بازه‌های OpenTelemetry، خط‌های گزارش می‌نویسد تا
بتوانید آن‌ها را بدون گردآورنده بخوانید. نام فیلدها با آنچه یک
صادرکننده می‌فرستد هم‌خوان است.

## تأخیر، فراخوانی‌ها و عملیات مخزن را اندازه‌گیری کنید

جدول تأخیر برای هر فرایند نمونه، یک ردیف دارد *فرایند*, تا نمونه‌ای که دوباره راه‌اندازی شده است
ردیف تازه‌ای داشته باشد:

- **زمان راه‌اندازی، بر حسب میلی‌ثانیه**: از ایجاد فرایند تا آماده‌شدن یک `/healthz`.
- **زمان سرد، بر حسب میلی‌ثانیه**: اولین درخواست MCP که آن فرایند ارائه کرده است.
- **میانهٔ زمان گرم، بر حسب میلی‌ثانیه**: میانهٔ بقیهٔ موارد.
- **درخواست‌ها** و **عملیات مخزن**: که کلاینت، هر نمونه،
  مسیر آن و خط‌های گزارش شمارش می‌کنند. آزمون‌ها بررسی می‌کنند که `/stats` این
  سه مورد با هم سازگار باشند.

این‌ها اندازه‌گیری‌های loopback روی یک دستگاه‌اند. آن‌ها نشان می‌دهند زمان کجا صرف می‌شود،
مثلاً هنگام راه‌اندازی مفسر؛ اما تأخیر ابری نیستند. آزمون‌ها آستانه‌های زمانی را بررسی نمی‌کنند،
بلکه ناورداها را می‌سنجند: هر دو نمونه پاسخ داده‌اند و وضعیت حفظ شده است.

## هزینه را بر اساس اندازه‌گیری‌های خود تخمین بزنید

`cost_estimate.py` یک **تخمین**, است که به‌عنوان رویهٔ مهندسی برچسب‌گذاری شده است. این
صورت‌حساب، فهرست قیمت یا الزام پروتکل نیست:

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

دوره قیمت‌ها را ارائه نمی‌کند، چون قیمت‌ها تغییر می‌کنند و به منطقه و
واحد پول بستگی دارند. فایل `prices.example.json` را در `prices.json`کپی کنید، قیمت واحدها را
از صفحه‌های قیمت‌گذاری Azure پیوندشده وارد کنید و این فرمان را اجرا کنید:

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

این تخمین از اندازه‌های vCPU و حافظه‌ای استفاده می‌کند که با `infra/main.bicep`مطابقت دارند. این
کمک‌هزینهٔ رایگان ماهانه را کم نمی‌کند، چون آن کمک‌هزینه میان همهٔ
برنامه‌های اشتراک شما مشترک است. مقیاس‌گذاری خطی، توان محاسباتی برنامه‌ای پرترافیک را بیش‌برآورد می‌کند و
وقتی `minReplicas` نمونه‌های بیکار را روشن نگه می‌دارد، آن را کم‌برآورد می‌کند؛ پس اگر مستقرش کردید، آن را با
اعداد واقعی مقایسه کنید.

## جریان‌های بلندمدت در برابر محدودیت‌های میزبانی

فراخوانی‌های کوتاه ابزار تقریباً با هر میزبانی سازگارند. یک `subscriptions/listen` جریان
متفاوت است: درخواستی است که پاسخ آن باز می‌ماند.

| پرسش | `subscriptions/listen` (پروتکل) | Azure Container Apps | Azure Functions، محرک HTTP |
| --- | --- | --- | --- |
| یک درخواست تا چه مدت می‌تواند ادامه داشته باشد؟ | حداکثر پروتکلی ندارد. جریان تا زمانی باز می‌ماند که کلاینت آن را لغو کند، سرور پایانش دهد یا انتقال بسته شود. | ورودی [مهلت زمانی درخواست ۲۴۰ ثانیه است](https://learn.microsoft.com/azure/container-apps/ingress-overview). ورودی Premium که روی نمایهٔ بارکاری اختصاصیِ مشمول هزینه اجرا می‌شود، مهلت زمانی [درخواست بیکار را به ۴ تا ۳۰ دقیقه افزایش می‌دهد](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (پیش‌فرض ۴ دقیقه است). | یک تابع با محرک HTTP باید ظرف [۲۳۰ ثانیه](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) در هر طرح پاسخ دهد. پس از آن، فراخواننده `502` را دریافت می‌کند، در حالی که تابع همچنان اجرا می‌شود. |
| محدودیت اجرای جداگانه | وجود ندارد. | برای هر درخواست، افزون بر ورودی، محدودیتی نیست. نمونه‌ها تا زمان کاهش مقیاس اجرا می‌شوند. | مهلت زمانی تابع: در طرح Consumption، پیش‌فرض ۵ دقیقه و حداکثر ۱۰ دقیقه است. در Flex Consumption، Premium و Dedicated، پیش‌فرض ۳۰ دقیقه است. |
| اگر جریان به‌طور غیرمنتظره پایان یابد چه اتفاقی می‌افتد؟ | انتقال [بدون نتیجهٔ تکمیل بسته می‌شود](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation). کلاینت ممکن است دوباره وصل شود، باید `subscriptions/listen` را دوباره بفرستد و وضعیت فعلی را دریافت کند، چون اعلان‌های ازدست‌رفته بازپخش نمی‌شوند. | همان قواعد پروتکل برقرارند. کاهش مقیاس یا نسخهٔ جدید هم می‌تواند جریان‌های باز را پایان دهد. | همان قواعد پروتکل برقرارند، اما این اتفاق بسیار بیشتر رخ می‌دهد. |
| تناسب با این آزمایشگاه | استفاده نمی‌شود. ابزارهای این آزمایشگاه فراخوانی‌های کوتاه‌اند. | برای فراخوانی‌های کوتاه مناسب است. جریان‌های طولانی به کلاینتی نیاز دارند که دوباره وصل شود و داده‌ها را دوباره دریافت کند. | برای فراخوانی‌های کوتاه مناسب است. جریان شنود طولانی‌مدت با محدودیت HTTP سازگار نیست. |

محدودیت‌های میزبانی، واقعیت‌های پلتفرم‌اند. این‌که آیا پذیرفتن اتصال‌های مکرر
دوباره تصمیم درستی است یا نه، رویهٔ مهندسی است، نه الزام پروتکل. این‌که محدودیت ۲۴۰ ثانیه‌ای
Container Apps جریانی را که پیوسته رویداد می‌فرستد قطع می‌کند یا نه، در اینجا بررسی
نشده است. پیش از اتکا به آن، روی استقرار خودتان آزمایش کنید.

## اختیاری: با بودجهٔ محدود در Azure Container Apps مستقر کنید

> [!IMPORTANT]
> **استقرارِ تأییدنشده.** نویسندگان دوره آن را با Bicep CLI 0.49.2 کامپایل و lint کرده‌اند، اما تصویر را نس
> `infra/main.bicep` اخته‌اند یا
> یک مخزن کانتینری Basic
> یک حساب ذخیره‌سازی، یک فضای کاری Log Analytics و یک
> برنامه کانتینری. بودجه هشدار می‌فرستد اما جلوی هزینه‌کرد را نمی‌گیرد، و داده‌های هزینه
> ممکن است با ۸ تا ۲۴ ساعت تأخیر برسند. پس از پایان کار، همه‌چیز را حذف کنید.

`infra/main.bicep` موارد زیر استقرار را کوچک نگه می‌دارند:

- `minReplicas: 0` به‌طور پیش‌فرض، بنابراین برنامه [به صفر مقیاس می‌گیرد](https://learn.microsoft.com/azure/container-apps/scale-app)
  و در حالت بی‌کاری هیچ هزینه‌ای بابت مصرف ندارد.
- `maxReplicas: 2`، بیشترین مقداری که قالب اجازه می‌دهد.
- چسبندگی نشست `none`، حالت تک‌نسخه‌ای و ۰٫۲۵ vCPU با ۰٫۵ GiB به‌ازای هر
  نمونه.
- سقف دریافت روزانه Log Analytics و نگه‌داری ۳۰روزه.
- بودجه‌ای ماهانه با هشدارهایی در ۵۰٪ و ۹۰٪ هزینه واقعی و در ۱۰۰٪ هزینه
  پیش‌بینی‌شده.
- تصویری که با هویت مدیریت‌شده دریافت می‌شود، و توکن‌های حامل تصادفی که به‌عنوان
  یک راز ارسال می‌شوند. سرور در خارج از loopback و با توکن‌های
  نمونهٔ عمومی از راه‌اندازی خودداری می‌کند.

> [!WARNING]
> قالب، فایل SQLite را از یک اشتراک Azure Files متصل می‌کند. این کار
> این تمرین را به یک جزء متغیر محدود می‌کند، اما استفاده از SQLite روی یک سیستم فایل شبکه‌ای
> فقط برای هم‌زمانی کم ایمن است؛ به
> [راهنمای خود SQLite مراجعه کنید](https://www.sqlite.org/useovernet.html)برای ترافیک واقعی،
> همان قرارداد ذخیره‌سازی را در یک پایگاه دادهٔ مدیریت‌شده قرار دهید.

با PowerShell 7 و Azure CLI مستقر کنید. `az acr build` تصویر را در
Azure می‌سازد، بنابراین به Docker نیاز ندارید:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

اسکریپت نشانی MCP را چاپ می‌کند و این موارد را تنظیم می‌کند `TWO_REPLICAS_TOKEN` و
`TWO_REPLICAS_BOB_TOKEN` را در نشست PowerShell شما، بدون چاپ‌کردن آن‌ها.

برای اندازه‌گیری دو نمونهٔ آماده، فقط هنگام اندازه‌گیری حداقل تعداد را افزایش دهید:

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

برای اندازه‌گیری راه‌اندازی سرد، صبر کنید تا برنامه به صفر مقیاس بگیرد. کاهش مقیاس
پس از پایان دورهٔ خنک‌شدن انجام می‌شود، پس با
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
بررسی کنید. سپس کلاینت را دوباره اجرا کنید. نخستین درخواست آن شامل راه‌اندازی نمونه است.

نام نمونه‌ها از متغیر محیطی `CONTAINER_APP_REPLICA_NAME` می‌آیند.
عملیات ذخیره‌سازی و هم‌بستگی ردگیری از
[گزارش‌های کنسول در Log Analytics می‌آیند](https://learn.microsoft.com/azure/container-apps/log-monitoring):

```kusto
ContainerAppConsoleLogs_CL
| where ContainerAppName_s == "two-replicas"
| extend e = parse_json(Log_s)
| where tostring(e.event) == "tool_call"
| summarize calls = count(), read_tx = sum(toint(e.store_read_tx)),
    write_tx = sum(toint(e.store_write_tx)) by replica = tostring(e.replica)
```

```kusto
ContainerAppConsoleLogs_CL
| extend e = parse_json(Log_s)
| where tostring(e.trace_id) == "<trace-id>"
| project TimeGenerated, replica = tostring(e.replica), jsonrpc_id = tostring(e.jsonrpc_id),
    parent_span_id = tostring(e.parent_span_id), outcome = tostring(e.outcome)
```

هزینهٔ واقعی را در پورتال Azure اندازه بگیرید: بخش **مدیریت هزینه** > **تحلیل
هزینه را باز کنید، دامنه را روی گروه منابع خود تنظیم کنید، بر اساس**, معیار **گروه‌بندی کنید**, و از
دانه‌بندی روزانه استفاده کنید. آن را با خروجی `cost_estimate.py` مقایسه کنید و
فرض‌های خود را تنظیم کنید. برای رسیدن داده‌ها یک روز زمان در نظر بگیرید.

همه‌چیز را حذف کنید:

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

دستور دوم پس از پایان حذف، `false` را چاپ می‌کند.

## راستی‌آزمایی

آزمون‌ها را از `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

نتیجهٔ مورد انتظار: `7 passed`است. هر آزمون جفت نمونه‌های خودش را راه‌اندازی می‌کند، بنابراین
مجموعهٔ آزمون یکی دو دقیقه طول می‌کشد. برای دیدن جدول تأخیر، `-s` را اضافه کنید.

| معیار | آزمون |
| --- | --- |
| فراخوانی‌ها به‌نوبت بین دو فرایند جابه‌جا می‌شوند و یک شناسه از یک نمونه در نمونهٔ دیگر بدون سربرگ نشست کار می‌کند | `test_calls_alternate_and_handle_works_on_both_replicas` |
| یک اصل امنیتی دیگر در هر دو نمونه رد می‌شود و درخواست بدون توکن با خطای `401` | `test_other_principal_is_denied_on_either_replica` |
| مواجه می‌شود. نمونه‌ای را که شناسه‌ای ساخته از کار بیندازید، روی نمونهٔ دیگر به کار ادامه دهید، آن را دوباره راه‌اندازی کنید و همان وضعیت را در هر دو بخوانید؛ دسترسی bob همچنان رد می‌شود | `test_recycling_a_replica_preserves_authorized_state` |
| ازکارافتادن پس از ثبت تراکنش با یک JSON-RPC جدید دوباره تلاش می‌شود `id` و همان کلید عملیات، بدون مورد تکراری؛ استفادهٔ دوباره از کلید با آرگومان‌های متفاوت رد می‌شود | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| یک شناسهٔ ردگیری، متعادل‌کننده و هر دو نمونه را به هم پیوند می‌دهد؛ یک `traceparent` درخواست نامعتبر، ردگیری تازه‌ای آغاز می‌کند | `test_traceparent_correlates_spans_across_replicas` |
| تأخیر سرد و گرم، درخواست‌ها به‌ازای هر نمونه و عملیات ذخیره‌سازی اندازه‌گیری می‌شوند، به سه روش شمارش می‌شوند و برای برآوردی برچسب‌دار به کار می‌روند | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| نمونه‌ای که به نشانی‌ای فراتر از loopback مقید شده باشد، توکن‌های نمونهٔ عمومی را رد می‌کند | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

خودتان را بیازمایید:

- چرا متعادل‌کننده می‌تواند هنگام خطای اتصال به نمونهٔ دیگری منتقل شود، اما پس از آن نمی‌تواند این کار را انجام دهد که
  درخواست را ارسال کرده است؟
- اگر تلاش مجدد از کلید عملیات استفاده می‌کرد اما مورد را تغییر می‌داد، چه مشکلی پیش می‌آمد؟
  کدام اعداد جدول در Azure تغییر می‌کنند و کدام‌ها همان‌طور باقی می‌مانند؟
- کدام اعداد جدول در Azure تغییر می‌کنند و کدام‌ها همان‌طور باقی می‌مانند؟
  کدام اعداد جدول در Azure تغییر می‌کنند و کدام‌ها همان‌طور باقی می‌مانند؟

## منشأ منابع

مشخصات (2026-07-28):

- [بدون‌حالت‌بودن](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  و [`_meta` زمینهٔ ردگیری](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [انتقال HTTP جریانی](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [اشتراک‌ها و لغو](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

SDK پایتون `mcp==2.3.0`
([انتشار](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`، و `streamable_http_app()` با
  `stateless_http=True` و `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` اطلاعات ارسالی کلاینت را حمل می‌کند `_meta`، از جمله
  `traceparent`: `src/mcp/server/mcpserver/context.py` و
  `src/mcp/server/context.py`.
- یک JSON-RPC جدید `id` برای هر درخواست: `src/mcp/shared/jsonrpc_dispatcher.py`.
- یک `502` از متعادل‌کننده به‌صورت `MCPError` با کد `-32603`:
  `src/mcp/client/streamable_http.py`.

Azure، در Microsoft Learn:

- [مروری بر ورودی](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [چسبندگی نشست](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  و [تنظیمات ورودی محیط](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [قواعد مقیاس‌گذاری و محدودیت‌های نمونه](https://learn.microsoft.com/azure/container-apps/scale-app),
  [کاوشگرهای سلامت](https://learn.microsoft.com/azure/container-apps/health-probes),
  و [اتصال‌های ذخیره‌سازی Azure Files](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [صورتحساب و اعتبار رایگان](https://learn.microsoft.com/azure/container-apps/billing)
  و [متغیرهای محیطی داخلی](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [مهلت‌های زمانی Azure Functions](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  و [محدودیت‌های راه‌انداز HTTP](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [ایجاد بودجه](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  و [سقف روزانهٔ Log Analytics](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- قیمت‌ها: [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/)و
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

نویسندگان دوره این موارد را کامپایل و lint کردند: `infra/main.bicep` (Bicep CLI 0.49.2،
بدون هشدار) و تجزیه کردند `infra/deploy.ps1` بدون خطا. مواردی که راستی‌آزمایی نشدند:
استقرار قالب، ساخت تصویر، اجرای اسکریپت استقرار،
قفل‌گذاری SQLite در Azure Files، حذف بودجه، پرس‌وجوهای KQL، هزینهٔ واقعی،
و نحوهٔ برخورد Container Apps یا Functions با یک جریان `subscriptions/listen`
طولانی.

## گام بعدی

بازگشت به [آزمایشگاه ۱۰، راهبردهای استقرار](../README.md)، یا مطالعهٔ
[مقیاس‌گذاری یک برنامهٔ MCP بدون حالت](../../../05-AdvancedTopics/mcp-scaling/README.md)
برای الگوهای محیط عملیاتی.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->