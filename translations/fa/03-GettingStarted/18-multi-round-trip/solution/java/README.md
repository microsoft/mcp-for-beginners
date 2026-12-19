# کلاینت elicitation در حالت URL با Java

> این درس بر اساس [مشخصات MCP مورخ 2026-07-28 است](https://modelcontextprotocol.io/specification/2026-07-28).

این نسخهٔ Java از `url_client.py`، کلاینتِ درسِ
[آزمایشگاه حالت URL](../../README.md#run-the-url-mode-lab)است. این کلاینت فقط از
API (`io.modelcontextprotocol.modern`) نسخهٔ رسمیِ
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
استفاده می‌کند و با `url_server.py`صحبت می‌کند. برای این آزمایشگاه سرور Java وجود ندارد.

کلاینت نام سرور، URL کامل و میزبان مقصد را نمایش می‌دهد و سپس
پیش از باز کردن هر چیزی اجازه می‌گیرد. هیچ‌گاه درخواستی به خود URL نمی‌فرستد و
نتیجه را فقط با تلاش دوباره برای فراخوانی اصلی می‌فهمد `tools/call`.

## پیش‌نیازها

- Temurin JDK 25 (با نسخهٔ 25.0.5.1+2 بررسی شده) و Maven 3.9.x.
- محیط [راهکار Python](../python/README.md) که اجرا می‌کند
  `url_server.py` و بررسی برابری.

## ساخت و آزمایش

در `solution/java`:

```powershell
mvn -B -ntp verify
```

انتظار می‌رود `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` و
`BUILD SUCCESS`. خروجی ساخت در `target/url-client.jar`.

## اجرا

از طریق STDIO، کلاینت آغاز می‌کند `../python/url_server.py` با `python` از
خودِ `PATH`. محیط Python را فعال کنید، سپس در `solution/java`:

```powershell
java -jar target/url-client.jar
```

اضافه کنید `--python <path>` برای استفاده از مفسر دیگری، `--no-browser` برای نمایشِ
URL به‌جای باز کردن مرورگر، یا `--city` برای تغییر شهر.

تایپ کنید `open`. مرورگر پیش‌فرض شما صفحه را باز می‌کند. با نام کاربری `local-process`,
وارد شوید، یک کلید ساختگی مانند `demo-key-12345`را وارد کنید و **اتصال**. را انتخاب کنید. به
ترمینال برگردید و Enter را فشار دهید.

برای HTTP، سرور را در `solution/python` با محیط فعالش اجرا کنید:

```powershell
python -W error url_server.py --http
```

سپس، در ترمینال دیگری در `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

کلاینت ارسال می‌کند `Bearer local-alice`، بنابراین با نام کاربری `local-alice`.
وارد صفحه شوید. این اجرا از `--no-browser`استفاده کرد و پیش از پایان یافتن مرحلهٔ مرورگر، Enter یک بار فشرده شد
. پورت و شناسهٔ پیوند در هر اجرا متفاوت‌اند:

<!-- markdownlint-disable MD013 -->
```text
input_required: original request has ended
Server "Demo forecast" (http://127.0.0.1:8118/mcp) asks you to open a page in your browser.
Reason: Enter your demo forecast API key on this page. It goes only to the server.
Full URL: http://127.0.0.1:51035/connect/upDePQfO-eOTSLVNw0i6l0FduiDzpPrE
Destination: >>> 127.0.0.1:51035 <<<
Warning: Loopback HTTP is for local development only.
open / decline / cancel: open
Copy the full URL above into your browser.
Finish in the browser, then press Enter to retry (or type cancel):
input_required: original request has ended
The server says the browser step isn't finished yet.
Finish in the browser, then press Enter to retry (or type cancel):
complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.
```
<!-- markdownlint-enable MD013 -->

سرور را از نو راه‌اندازی کنید، کلاینت را دوباره اجرا کنید و تایپ کنید `decline` تا یک
نتیجهٔ ناموفق را به‌روشنی ببینید:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## برابری با کلاینت Python را بررسی کنید

با فعال بودن محیط Python، در `solution/java`، پس از ساخت:

```powershell
python -W error parity_check.py
```

انتظار می‌رود `Ran 6 tests` و `OK`. هر سناریو یک `url_server.py`,
تازه آغاز می‌کند، چون سرور کلید متصل‌شده را به خاطر می‌سپارد. اسکریپت پاسخ‌های
فرد را وارد می‌کند و نقش مرورگر را بر عهده می‌گیرد: صفحه را بارگیری می‌کند و سپس فرم را با
خودِ صفحه `Origin`ارسال می‌کند. هیچ مرورگر واقعی‌ای باز نمی‌شود. آزمون‌ها ثابت می‌کنند که:

- `test_http_open_connect_and_retry`: پس از پنهان‌سازی پورت‌ها و شناسه‌های پیوند، رونوشت‌های
  Java و Python یکسان‌اند. هر دو رضایت، یک تلاش مجدد زودهنگام، مرحلهٔ مرورگر و سپس
  را نشان می‌دهند `complete:`.
- `test_http_decline`: رونوشت‌های یکسانی که به `error: decline:`.
- `test_http_unrecognized_answer_cancels`ختم می‌شوند
  : رونوشت‌های یکسان؛ پاسخ ناشناخته عملیات را لغو می‌کند و هرگز مرورگر را باز نمی‌کند.
- `test_stdio_open_connect_and_retry`: رونوشت‌های یکسان از طریق STDIO، همراه با
  مرحلهٔ `local-process` ورود به سیستم.
- `test_unknown_result_type_is_invalid_not_complete`: یک پراکسی مقدار
  نهایی را به `resultType` تغییر می‌دهد `mystery`و کلاینت Java به‌جای نمایش نتیجه، ناموفق می‌شود.
  چاپ نتیجه.
- `test_known_gap_absent_result_type_is_accepted_as_complete`: یک پراکسی
  مقدار نهایی را حذف می‌کند `resultType`و کلاینت Java نتیجه را کامل می‌پذیرد.
  ببینید [Java SDK در اینجا چه کارهایی می‌کند و چه کارهایی نمی‌کند](#what-the-java-sdk-does-and-doesnt-do-here).

آزمون‌های JUnit در `UrlClientTest` بررسی URL، گریزدهی نویسه‌های کنترلی
و نویسه‌های مشابه، رضایت‌گیری و باز نکردن دوبارهٔ یک پیوند را پوشش می‌دهند.

## مراحل تمرین و شواهد

این‌ها شش مرحلهٔ تمرین برابری Java در این درس هستند.

1. **اعلام `elicitation.url` در هر درخواست.** کلاینت فقط ثبت می‌کند
   یک گردانندهٔ URL با `ToolSpec.urlElicitation`، و SDK قابلیت‌های کلاینت را برای هر درخواست بر اساس گرداننده‌های ثبت‌شده می‌سازد.
   درخواستی را بدون `url_server.py`
   رد می‌کند `elicitation.url` همراه با `-32021` پیش از ایجاد
   یک پیوند؛ بنابراین فراخوانی نخست و تلاش مجدد زودهنگام، هر دو این موضوع را ثابت می‌کنند.
2. **نمایش سرور، URL کامل و میزبان، سپس درخواست اجازه.** ببینید
   `UrlModeUser.consent`؛ رونوشت‌ها با رونوشت کلاینت Python مطابقت دارند.
3. **فقط پس از `open`.** فقط `open` فراخوانی می‌کند `java.awt.Desktop.browse` (یا
   URL را با `--no-browser`)نمایش می‌دهد. در کلاینت هیچ مسیر کدی وجود ندارد که
   درخواستی به URL ارسال کند. `onlyOpenStartsTheBrowser` قانون رضایت را بررسی می‌کند.
4. **تلاش دوباره برای فراخوانی اصلی.** هر `callOnce()` یک درخواست JSON-RPC جدید
   با شناسه‌ای جدید می‌فرستد. در تلاش مجدد، آرگومان‌ها، مقدار دقیقِ `requestState`,
   و `inputResponses.connect`همان می‌مانند. سرور وضعیت مهروموم‌شده را می‌پذیرد؛ وضعیتی که به فراخواننده و آرگومان‌ها مقید است و کار را تکمیل می‌کند.
   و کار را تکمیل می‌کند.
5. **رد کردن یک `resultType`.** ناشناخته. SDK این کار را انجام می‌دهد، همان‌طور که
   `test_unknown_result_type_is_invalid_not_complete` نشان می‌دهد. نبودِ
   `resultType` یک شکاف شناخته‌شده است که در ادامه شرح داده می‌شود.
6. **چاپ همان خطوطی که کلاینت Python چاپ می‌کند.** چهار آزمون رونوشت
   کل خروجی را مقایسه می‌کنند، از جمله خطوطِ `complete:` و `error: decline:` .

## Java SDK در اینجا چه کارهایی می‌کند و چه کارهایی نمی‌کند

- **انجام می‌دهد:** `ToolSpec.callOnce()` یا یک `CallToolResult` یا یک
  `InputRequiredResult`برمی‌گرداند؛ بنابراین کلاینت دورها را خودش اجرا می‌کند و هر خط را چاپ می‌کند
  `input_required` درست مانند کلاینت Python. `call()` دورها را برای شما اجرا می‌کند
  از طریق گردانندهٔ ثبت‌شده؛ ببینید
  [اجرای دورها به‌صورت دستی](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **انجام می‌دهد:** هر درخواست فقط حالت‌های elicitationای را اعلام می‌کند که برایشان یک گرداننده
  وجود دارد. این کلاینت فقط حالت URL را اعلام می‌کند. کلاینت Python حالت‌های form
  و URL را با هم اعلام می‌کند، چون SDK آن برای یک callback هر دو را اعلام می‌کند.
- **انجام نمی‌دهد:** مقدارِ `resultType`نبودِ یک مقدار را رد کند. از 2026-07-28 به بعد، یک نتیجه
  شاملِ `resultType`می‌شود و کلاینت نبودن این مقدار را فقط `complete` برای سرورهای نسخه‌های پیشین
  در نظر می‌گیرد. Java SDK 2.2.0 برای همهٔ سرورها مقدارِ
  `complete` را هنگام رمزگشایی به‌جای مقدار غایب می‌گذارد و رکوردهای رمزگشایی‌شده نشان نمی‌دهند که آیا این مقدار
  غایب بوده است؛ بنابراین این کلاینت نمی‌تواند این بررسی را اضافه کند. `url_client.py` آن را رد می‌کند.
- **تفاوتِ عمدی:** رسیدن به پایان ورودی در ترمینال به‌منزلهٔ `cancel`.
  است. کلاینت Python با یک `EOFError`.
- **متوقف می‌شود.:** تفاوتِ عمدی `java.net.URI`کلاینت URLها را با
  تجزیه می‌کند که از `urlsplit`در Python سخت‌گیرانه‌تر است. اگر نتوان URL را تجزیه کرد، کلاینت آن را لغو می‌کند. `URI` را لغو می‌کند.
  میزبان را از مرجع خام می‌خواند؛ بنابراین برای میزبان‌های غیر ASCII هم هشدارِ
  Punycode را می‌دهد.
- **تأییدنشده:** باز کردن یک مرورگر واقعی با `Desktop.browse`است. آزمون‌های خودکار از
  استفاده می‌کنند `--no-browser`، بنابراین هیچ مرورگری آغاز نمی‌شود.
- **پوشش داده نشده:** سرور حالت URL در Java، حالت form، Tasks و دیگر
  افزونه‌ها.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->