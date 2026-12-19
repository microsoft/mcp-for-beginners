# پردازش داده‌های بلادرنگ از طریق MCP

> این درس مبتنی است بر [مشخصات MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

نمونه‌های قابل اجرا از Python استفاده می‌کنند **3.13.17** و `mcp` **2.3.0** از
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**مرحلهٔ ۵ · پیشرفته · زمان تخمینی ۶۰ تا ۱۲۰ دقیقه**, بدون احتساب راه‌اندازی، دانلودها،
و آماده‌سازی سرویس‌های ابری. ابتدا [ماژول 09](../../09-CaseStudy/README.md)
را کامل کنید و [محیط آزمایش محلی](../README.md#run-and-validate).
کارگزار سرویسی است که رویدادها را بین برنامه‌ها دریافت و توزیع می‌کند.
اشتراک Pulsar تعیین می‌کند مصرف‌کنندگان چگونه پیام‌ها را به‌اشتراک بگذارند و تأیید کنند.
رویدادهای ارسالی از سوی سرور (SSE) روشی برای فرستادن رویدادها از سرور به‌وسیلهٔ HTTP هستند.

## اهداف یادگیری

- جریان دادهٔ کارگزار را از جریان پاسخ MCP متمایز کنید.
- یک دستهٔ محدود از رویدادها را همراه با گزارش پیشرفتِ مختص درخواست پردازش کنید.
- سیاست‌های فشار معکوس، لغو، ترتیب و بازپخش را به‌کار بگیرید.
- بین یک شناسهٔ وظیفه، یک اشتراک و پیشرفت درخواست انتخاب کنید و
  از خطای هرکدام بازیابی کنید.
- یکپارچه‌سازی Kafka/و Pulsar را پشت یک نقطهٔ پایانی MCP سازگار طراحی کنید.

## اجرای نمونه

با `stream_observations` در
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py)شروع کنید. این برنامه ۱ تا ۱۰ مشاهدهٔ
مصنوعی را پردازش می‌کند، پس از هرکدام پیشرفت را گزارش می‌دهد و یک نتیجهٔ
ساختاریافتهٔ نهایی برمی‌گرداند. مقادیر مصنوعی، داده‌های آزمایشی صریح هستند، نه
راهکار جایگزین در محیط عملیاتی هنگام ازکارافتادن کارگزار.

از `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

آزمون با SDK رسمی فراخوانی می‌کند، ترتیب مشاهده‌ها و سه به‌روزرسانی پیشرفت را
تأیید می‌کند و نتیجهٔ نهایی `resultType: "complete"`.
در خروجی کلاینت، دنبال نتیجه‌ای با سه مشاهده باشید که مقادیر دنبالهٔ آن‌ها
برابر با `0`, `1`و `2`است. اگر واردکردن Python با خطا مواجه شد،
محیط را از [راه‌اندازی ماژول](../README.md#run-and-validate).
آداپتور [صف](../../../../05-AdvancedTopics/samples/queue_transport.py) صف‌های تک‌پیامی محدود و پاک‌سازی قطعی انتقال را نشان می‌دهد.
را فعال کنید.

## سه جریان متفاوت

| جریان | کاربرد | طول عمر |
| --- | --- | --- |
| موضوع کارگزار | رویدادها و نقاط وارسی پایدار | مستقل از MCP |
| پاسخ ابزار/پیشرفت | گزارش کار برای یک عملیات | همان درخواست |
| `subscriptions/listen` | اعلان‌های تغییرِ انتخاب‌شده | یک جریان POST |

داده‌های تله‌متری دلخواه را به‌عنوان اعلان‌های تغییر منبع MCP ارسال نکنید و
درخواست ابزار را هم به‌عنوان اشتراک عمومی کارگزار تا ابد باز نگه ندارید. نقاط پایانی
پرس‌وجوی محدود، نماهای لحظه‌ای یا شناسه‌های مکان‌نمای صادرشده از سوی سرور را که مناسب
برنامه هستند در دسترس بگذارید. شناسه‌ها باید منقضی‌شونده و قابل ابطال باشند و در هر بار استفاده مجوزدهی شوند.

MCP هیچ مقداردهی اولیهٔ سراسری برای اتصال یا نشست پروتکل ندارد. اگر جریان
پاسخ قطع شود، درخواست در حال اجرا از دست می‌رود؛ HTTP جریانی فعلی از طریق شناسه‌های رویداد SSE یا
ازسرگیری نمی‌شود `Last-Event-ID`. مکان‌نمای برنامه می‌تواند
بازپخش عمدی را پشتیبانی کند، اما این به‌معنای ازسرگیری انتقال نیست.

## بعداً دوباره بپرس، بگو وقتی تغییر کرد به من اطلاع بده یا بگو اوضاع چطور پیش می‌رود

وقتی کلاینت نمی‌تواند صرفاً منتظر پاسخ بماند، یکی از سه
پرسش را مطرح می‌کند. MCP 2026-07-28 برای هرکدام سازوکاری جداگانه دارد و هرکدام
به‌شکلی متفاوت از کار می‌افتد. بر اساس پرسشی که مطرح می‌کنید انتخاب کنید، نه بر اساس واژهٔ
«جریان»:

| الگو | سازوکار MCP | جریانی که استفاده می‌کند | آغازکننده | آنچه هنگام خطا رخ می‌دهد | اقدام بعدی کلاینت | آزمایشگاه |
| --- | --- | --- | --- | --- | --- | --- |
| **بعداً دوباره بپرس** | افزونهٔ Tasks، `io.modelcontextprotocol/tasks`. این یک افزونهٔ بتاست که باید آن را انتخاب و فعال کنید، نه بخشی از پروتکل اصلی. یک فراخوانی شناسهٔ وظیفه برمی‌گرداند؛ سپس از `tasks/get`, `tasks/update`و `tasks/cancel`. | هیچ‌کدام باز نگه داشته نمی‌شود. هر نظرسنجی، درخواستی کوتاه با پاسخ مستقل خودش است. | کلاینت افزونه را اعلام می‌کند. سرور برای هر درخواست جداگانه تصمیم می‌گیرد که شناسه برگرداند یا نه. | درخواستِ فراخوانندهٔ دیگری `tasks/get` می‌شود `-32602`. یک `tasks/cancel` وقتی وظیفه هنوز `working`. | است، تأیید می‌شود. `pollIntervalMs` شناسهٔ وظیفه را در فضای ذخیره‌سازی پایدار نگه دارید و با فاصلهٔ زمانی | [نظرسنجی کنید تا وظیفه به وضعیت پایانی برسد.](../mcp-tasks/README.md#run-the-lab) |
| **آزمایشگاه Tasks** | وقتی فهرست منابع تغییر کرد به من اطلاع بده `subscriptions/listen`هستهٔ اصلی، `toolsListChanged` همراه با فیلترهایی مانند `resourceSubscriptions`یا | ، یک درخواست شنود، تأیید و اعلان‌هایی با برچسب شناسهٔ اشتراک. | جریان پاسخِ بلندمدتِ همان درخواست شنود. | کلاینت، با مشخص‌کردن انواع اعلان‌های موردنظرش. `subscriptions/listen` جریان بدون یک نتیجهٔ | پایان می‌یابد. تغییری که هنگام قطع جریان رخ داده باشد بازپخش نمی‌شود. | [دوباره با یک شناسهٔ درخواست جدید شنود کنید، منتظر تأیید جدید بمانید و سپس آنچه به آن وابسته‌اید دوباره بخوانید.](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **آزمایشگاه اشتراک‌ها** | بگو این درخواست چطور پیش می‌رود `notifications/progress`هستهٔ اصلی، `progressToken` که با `_meta`. | مطابقت دارد و درخواست آن را در | فرستاده است. `progressToken`جریان پاسخِ همان درخواست. | کلاینت، با فرستادن یک | . سرور تصمیم می‌گیرد که گزارشی ارائه کند یا نه. | [پاسخ پس از رسیدن پیشرفت به ۲ از ۲ از دست می‌رود. هیچ سازوکاری جریان را ازسر نمی‌گیرد یا پاسخ را دوباره تحویل نمی‌دهد.](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

برای دانستن نتیجه دوباره بخوانید، یا درخواست تازه‌ای با شناسهٔ درخواست جدید بفرستید. هنگام نوشتن، یک کلید عملیات بفرستید.
آزمایشگاه اشتراک‌ها، جریان فراخوانی
می‌توانید آن‌ها را با هم به‌کار ببرید. آزمایشگاه اشتراک‌ها جریان شنود را باز نگه می‌دارد `subscriptionId` و هم‌زمان ابزاری را فراخوانی می‌کند که پیشرفت را گزارش می‌دهد؛ کلاینت این دو را با `progressToken`.

### و

از هم متمایز می‌کند.
ثبت و بررسی ردگیری‌ها [capture_tracesهر ردگیری خطای زیر از اجرای واقعی کد سرور خود آزمایشگاه‌ها به‌دست آمده است،](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) نه از نمونه‌ای دست‌نویس.
.py
هر سناریو را در یک فرایند جداگانهٔ Python اجرا می‌کند، همهٔ پیام‌ها را ثبت می‌کند و `05-AdvancedTopics/mcp-realtimestreaming/traces`یک خطا را تزریق می‌کند. از

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` اجرا کنید:
هر دو آزمایشگاه را دوباره اجرا می‌کند و یک ثبت تازه را با `Checked 3 fixtures: a fresh capture of each lab matches.`
داده‌های آزمایشی ذخیره‌شده مقایسه می‌کند. این برنامه `--check` چاپ می‌کند.
[test_tracesاین اسکریپت را بدون](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) اجرا کنید تا پس از تغییر یک آزمایشگاه، داده‌های آزمایشی بازنویسی شوند.
.py `Ran 19 tests` فقط داده‌های آزمایشی ذخیره‌شده را می‌خواند، بنابراین `OK`به شبکه نیاز ندارد. در پایان
و
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

را گزارش می‌کند و نام هر آزمون نشان‌دهندهٔ ادعایی است که بررسی می‌کند، مانند

- `->` هر گزیده برای هر پیام به یک خط خلاصه شده است: `<-` پیام از کلاینت به سرور است، `XX` از سرور به کلاینت است و
  پیامی از سرور است
- `#` که رلهٔ آزمون آن را حذف کرده است.
- خطوط نشان می‌دهند برنامهٔ کلاینت چه چیزی دیده، یا آزمایشگاه چه مرحله‌ای را اجرا کرده است. `jsonrpc`از گزیده‌ها حذف شده‌اند `_meta` (، نسخهٔ پروتکل مختص هر درخواست،
  اطلاعات کلاینت و قابلیت‌ها)، نکته‌های حافظهٔ نهان، زمان انقضا، زمان‌مهرهای وظیفه،
  `isError: false`، محتوا `type`، و `uri` یک منبع `mimeType` و
  در نتایج خواندن حذف شده‌اند. همچنین مبادلات `server/discover` و `tools/list`
  حذف شده‌اند. اما `progressToken` و شناسهٔ اشتراک حفظ شده‌اند. داده‌های آزمایشی
  شامل همهٔ پیام‌ها هستند و `test_readme_excerpts_come_from_the_fixtures`
  هر خط از گزیده را با آن‌ها تطبیق می‌دهد.

### ردگیری خطا: بعداً دوباره بپرس

منبع: [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
ثبت‌شده از [آزمایشگاه Tasks در Python](../mcp-tasks/solution/python/README.md)
روی HTTP جریانی درون‌حافظه‌ای. هر جفت `->` و `<-` یک POST و پاسخ
HTTP مربوط به آن است. Alice و Bob کلاینت‌های جداگانه‌ای با توکن‌های حامل خودشان هستند،
پس هرکدام با شناسهٔ درخواست ۱ آغاز می‌کنند و `server/discover`. `<taskId>`
شناسهٔ تصادفی وظیفه را جایگزین می‌کند؛ دادهٔ آزمایشی هرگز سربرگ `Authorization`
را ثبت نمی‌کند.

```text
alice -> {"id":2,"method":"tools/call","params":{"name":"generate_report","arguments":{"topic":"quarterly incidents"}}}
alice <- {"id":2,"result":{"resultType":"task","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
bob   -> {"id":2,"method":"tasks/get","params":{"taskId":"<taskId>"}}
bob   <- {"id":2,"error":{"code":-32602,"message":"Failed to retrieve task: Task not found"}}
bob   #  HTTP 400
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
lab   #  advance the fake clock 1000 ms: the worker reaches its next step and sees the cancel
alice -> {"id":5,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":5,"result":{"resultType":"complete","taskId":"<taskId>","status":"cancelled","statusMessage":"Cancelled at the client's request."}}
```

**آنچه نشان می‌دهد:** شناسهٔ وظیفه یک اعتبارنامه نیست و تأیید
لغو به‌معنای پایان کار نیست. درخواست Bob رد می‌شود و وظیفهٔ Alice
در وضعیت `working` می‌ماند تا نظرسنجی بعدی وضعیت `cancelled`.

را نشان دهد. `tasks/get` در پاسخ `resultType: "complete"` ،
خود پاسخ را توصیف می‌کند، `status` و
[وظیفه را توصیف می‌کند. این قواعد از](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [مشخصات Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  می‌آیند. **لغو وظیفه** «در صورت موفقیت، سرور
  باید "**درخواست را با یک نتیجهٔ خالی تأیید کند.» وضعیت قابل مشاهدهٔ وظیفه** ممکن است `working` («پس از تأیید،
  یا وضعیت غیرپایانی دیگری باشد.» «لغو) تعاونی است.
  **درخواست قصد را اعلام می‌کند و سرور تصمیم می‌گیرد که**: آیا
  و چه زمانی به آن ترتیب اثر بدهد.»
- [ملاحظات امنیتی](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  «سرورها **باید** در هر درخواست مرتبط با وظیفه، احراز هویت و بررسی مجوز را
  انجام دهند تا اطمینان حاصل شود کلاینت اجازهٔ دسترسی به یک
  وظیفه را دارد.»
- [نظرسنجی وظیفه](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  «کلاینت‌ها **باید** شناسه‌های وظیفه را در فضای ذخیره‌سازی پایدار نگه دارند تا نظرسنجی بتواند
  پس از خرابی یا راه‌اندازی دوباره از سر گرفته شود.»

برای یک «نامعتبر یا ناموجود `taskId`»،
[خطاهای پروتکل](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
مشخصات می‌گویند: «سرورها **باید** این خطا را برای `tasks/get`برگردانند»، یعنی `-32602`. مشخصات
خطایی برای وظیفهٔ متعلق به فراخواننده‌ای دیگر تعریف نمی‌کند. برگرداندن همان
`-32602` رویکرد
[آزمایشگاه است](../mcp-tasks/README.md#practice-in-this-lab)تا فراخواننده نتواند
پی ببرد که آیا وظیفهٔ شخص دیگری وجود دارد یا نه. همچنین مشخصات به کلاینت اجازه می‌دهد پس از فراخوانی
نظرسنجی را متوقف کند. اگر دانستن نتیجه برایتان مهم است، `tasks/cancel`نظرسنجی را ادامه دهید: کار همچنان می‌تواند به پایان برسد و
باشد. `completed`.

### ردگیری خطا: وقتی فهرست منابع تغییر کرد به من اطلاع بده

منبع:
[subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
ثبت‌شده از [آزمایشگاه اشتراک‌ها](../../03-GettingStarted/19-subscriptions/README.md)
روی جریان‌های درون‌حافظه‌ای SDK رسمی که همان پیام‌های
stdio را منتقل می‌کنند. `A`, `writer`، و `B` سه اتصال کلاینت به یک سرور و یک تخته هستند. شناسه‌های درخواست همان شناسه‌هایی هستند که SDK ایجاد کرده و چیزی از آن‌ها پوشانده نشده است.
آنچه نشان می‌دهد

```text
A      -> {"id":"listen-1","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
A      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 0, \"tasks\": []}"}],"resultType":"complete"}}
A      #  server-to-client stream closed before any subscriptions/listen result
A      #  app sees SubscriptionLost: subscription 'listen-1' ended without the server's graceful close; re-listen and refetch
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
writer <- {"id":1,"result":{"content":[{"text":"Added task 1: Missed during disconnect"}],"resultType":"complete"}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      -> {"id":2,"method":"tools/call","params":{"name":"drain_subscriptions","arguments":{}}}
B      <- {"id":2,"result":{"content":[{"text":"Asked every open subscription stream to close gracefully"}],"resultType":"complete"}}
B      <- {"id":"listen-2","result":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**جریان شنود جدید شناسه و تأیید تازه‌ای می‌گیرد، اما تغییری را که از دست داده است دریافت نمی‌کند. کلاینت از:** فقط با خواندن دوبارهٔ تخته باخبر می‌شود؛ شمارهٔ بازبینی آن از
به
`Missed during disconnect` تغییر کرده است.
این قواعد از صفحهٔ

Subscriptions
[می‌آیند:](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
تأیید

- [«سرور](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  باید **ارسال کند** را به‌عنوان `notifications/subscriptions/acknowledged` اولین پیام دارای شناسهٔ اشتراک در
  و در دستهٔ `_meta` بستن محترمانه
  `io.modelcontextprotocol/subscriptionId`".
- [انتقالی که بدون نتیجهٔ تکمیل بسته شود، «نشان‌دهندهٔ قطع ارتباط غیرمنتظره است؛ کلاینت](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  ممکن است
  آن را محرکی برای **اتصال مجدد بداند.» در stdio، «کلاینت** باید
  دوباره بفرستد **تا اشتراک‌های خود را** از سر بگیرد؛ سرور هیچ وضعیت اشتراکی را `subscriptions/listen` در اتصال‌های مجدد حفظ نمی‌کند.»
  جریان جدید تغییر ازدست‌رفته را دوباره تحویل نمی‌دهد؛ بنابراین کلاینت با خواندن دوباره پس از تأیید جدید، تغییرات را جبران می‌کند. آزمایشگاه مشترک یک منبع را دنبال می‌کند.
  به‌روزرسانی‌های آن منبع را دنبال می‌کند. فیلترهای

و
از همان جریان شنود، تأیید و
سازوکار بازیابی استفاده می‌کنند، اما این ردگیری آن‌ها را آزمایش نمی‌کند. `toolsListChanged`, `promptsListChanged`ردگیری خطا: بگو این درخواست چطور پیش می‌رود
`resourcesListChanged` منبع:
progress-request-status.json

### ثبت‌شده از ابزارهای

و [آزمایشگاه اشتراک‌ها از طریق همان جریان‌های درون‌حافظه‌ای. اتصال](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
جریان شنود `import_tasks` را از قبل باز نگه داشته است. رله دو پاسخ را حذف می‌کند: `add_task` نتیجه پس از
هر دو اعلان پیشرفت و پاسخ یک `C` کلیددار. مهلت یک‌ثانیه‌ای
`listen-1` SDK سپس `import_tasks` را گزارش می‌کند.
آنچه نشان می‌دهد `add_task`پیشرفت به ۲ از ۲ رسید، اما پاسخ هرگز دریافت نشد؛ بنابراین
و پاسخ گم شده است، پس `-32001`.

```text
C -> {"id":1,"method":"tools/call","params":{"name":"import_tasks","arguments":{"titles":["Plan","Build"]},"_meta":{"progressToken":1}}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":1,"total":2,"message":"Imported Plan"}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":2,"total":2,"message":"Imported Build"}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":1,"result":{"content":[{"text":"Imported 2 tasks"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":1,"reason":"timed out after 1s"}}
C -> {"id":2,"method":"resources/read","params":{"uri":"board://tasks"}}
C <- {"id":2,"result":{"contents":[{"text":"{\"revision\": 2, \"tasks\": [\"Plan\", \"Build\"]}"}],"resultType":"complete"}}
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**وضعیت نهایی دریافت نشد.:** پاسخ هرگز نرسید، با اینکه پیشرفت به ۲ از ۲ رسیده بود؛ بنابراین
پیشرفت به کلاینت می‌گفت که کار در حال انجام است، نه اینکه چگونه پایان یافته است. کلاینت
با خواندن، از نتیجهٔ درون‌ریزی مطلع می‌شود و نوشتن را به‌عنوان درخواستی جدید با شناسهٔ
(ID 4، نه 3) درخواست یکسان دوباره تلاش می‌کند؛ سرور آن را
دو بار اعمال نمی‌کند.

این قواعد از مشخصات می‌آیند:

- [تغییرنامه، تغییر عمدهٔ 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  «اعلان‌های وابسته به درخواست، مانند `notifications/progress` و
  `notifications/message` همچنان روی جریان پاسخِ
  درخواستی که به آن مربوط‌اند جریان می‌یابند، نه روی `subscriptions/listen` جریان»
- [تغییرنامه، تغییر عمدهٔ 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  «قطع‌شدن جریان پاسخ باعث ازدست‌رفتن درخواستِ در حال اجرا می‌شود؛ کلاینت‌ها **MUST**
  آن را به‌عنوان درخواستی جدید با شناسهٔ درخواست جدید دوباره ارسال کنند.»
- [پیشرفت](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  «اعلان‌های پیشرفت **MUST** پس از تکمیل متوقف شوند.»
- [لغو](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  در stdio، «کلاینت **MUST** یک اعلان `notifications/cancelled`
  با ارجاع به شناسهٔ درخواست ارسال کند.» در Streamable HTTP، «بستن جریان پاسخ
  SSE سیگنال لغو است.»

در این جریان‌های درون‌حافظه‌ای، درست مانند stdio، به‌روزرسانی شنونده و پیشرفت
یک کانال مشترک دارند؛ `subscriptionId` و `progressToken` آن‌ها را از هم جدا نگه می‌دارند. در
Streamable HTTP، پیشرفت از طریق جریان `tools/call` SSE مربوط به خود POST
منتقل می‌شد. `-32001` کد مهلت‌زمانی SDK پایتون
است، نه خطای مشخصات: تغییرنامه تعیین `-32000` را به `-32019` پیاده‌سازی واگذار می‌کند. این
`operation_key` استدلال، رویهٔ مهندسی آزمایشگاه است، نه قابلیتی از پروتکل؛ به
مراجعه کنید به [افزونه‌های جانبی قابلیت اطمینان](../../08-BestPractices/reliability-sidecars/README.md).

## اتصال Kafka یا Pulsar به یک ابزار

سرور استاندارد MCP را به‌عنوان رابط عمومی حفظ کنید و در پشت آن از یک کارگزار
موضوع/و مجوزدهی پارتیشن، مالکیت گروه مصرف‌کننده، ثبت آفست و مدیریت موارد تکراری را در داخل تعریف کنید. برای Pulsar،
نوع اشتراک، تأیید دریافت، تأییدهای منفی و
سیاست تحویل مجدد را تعریف کنید. از موضوع یا اشتراکی که مدل ارائه می‌دهد برای دور زدن
فهرست مجاز استفاده نکنید.
از فهرست مجاز استفاده نکنید.

صف‌های داخلی را محدود کنید و به‌جای حافظهٔ نامحدود از کنترل فشار استفاده کنید.
مهلت‌ها و لغو را منتقل کنید و مصرف‌کننده‌ها را هنگام
پاک‌سازی چرخهٔ عمر ببندید. تأیید دریافت را از پردازش موفق جدا کنید.
تنها پس از برآورده‌شدن ناورداهای برنامهٔ خود، یک نقطهٔ وارسی امن ثبت کنید.
نه MCP و نه کارگزار، به‌طور خودکار اثر جانبی را دقیقاً یک‌بار اجرا نمی‌کنند.

برای اینترنت اشیا، از زمان رویداد استفاده کنید و خوانش‌های دیررس را بپذیرید. برای تصمیم‌های مالی یا عملیاتی،
تأخیر کم را معادل درستی ندانید؛ سیاست‌های دادهٔ کهنه و
نامرتب را تعریف کنید. برای تحلیل داده، بارهای کاری بازپخش/و تکمیلِ داده‌های گذشته را از
درخواست‌های تعاملی جدا کنید و از سهمیه‌های مشترک محافظت کنید.

## آزمایش محدودیت‌ها و گردآوری شواهد

تولیدکنندهٔ مشاهدهٔ ساختگی را با کارگزاری که خودتان کنترل می‌کنید جایگزین کنید و
رابط ابزار محدودشده را حفظ کنید. رویدادهای تکراری و نامرتب، ازکارافتادن مصرف‌کننده،
منقضی‌شدن مکان‌نما، لغو و پرشدن صف داخلی را آزمایش کنید. افزون بر تأخیر درخواست،
عمر رویداد را از ابتدا تا انتها اندازه‌گیری کنید.

مثال محلی مرز MCP را آزمایش می‌کند؛ اما اتصال زندهٔ
Kafka/یا Pulsar، بازپخش پایدار، استقرار ابری، توان عملیاتی یا یک
سکوی کامل پردازش رویداد را اثبات نمی‌کند. این موارد را با کارگزارهای فراهم‌شده آزمایش کنید.

ردگیری‌های خطا از انتقال‌های درون‌حافظه‌ای و ساعت ساختگی استفاده می‌کنند. آن‌ها
قطع واقعی شبکه، نیمه‌کاره ماندن جریان پاسخ Streamable HTTP
هنگام پیشرفت، یا آزمایشگاه# C Tasks را نشان نمی‌دهند.

## بررسی و مرور

آیا جریان پیشرفتِ یک فراخوانی ابزار، اشتراک پایدار کارگزار است؟
خیر. این جریان به همان درخواست تعلق دارد؛ بازپخش پایدار و نقاط وارسی، دغدغه‌های جداگانهٔ
برنامه و کارگزار هستند. مثال محلی یک دستهٔ ساختگی محدودشده را پردازش می‌کند،
نه رویدادهای زنده را.

یک سرور درخواست شما را تأیید کرد `tasks/cancel`. آیا کار متوقف شده است؟ نه
لزوماً. لغو مشارکتی است، پس اگر نتیجه اهمیت دارد، به نظرسنجی ادامه دهید. و اگر جریان شنونده‌تان قطع شد، دوباره شنونده را برقرار کنید و دوباره بخوانید: جریان جدید
آنچه را از دست داده‌اید بازپخش نمی‌کند.
آنچه را از دست داده‌اید بازپخش نمی‌کند.

## گام بعدی

**قبلی:** [جست‌وجوی وب](../web-search-mcp/README.md) ·
**بعدی:** [جست‌وجوی وب بلادرنگ](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->