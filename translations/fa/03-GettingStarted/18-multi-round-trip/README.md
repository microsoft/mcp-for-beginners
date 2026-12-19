# ورودی کاربر با رفت‌وبرگشت چندمرحله‌ای

این درس بر اساس [مشخصات MCP نسخهٔ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

از کاربر بخواهید سبک یادداشت را انتخاب کند، بی‌آنکه درخواست اصلی ابزار را باز نگه دارید
باز. سرور برمی‌گرداند `input_required`؛ کلاینت تصمیم را دریافت می‌کند و
با شناسهٔ درخواست تازه‌ای دوباره تلاش می‌کند. این ابزار فقط متن را پیش‌نمایش می‌کند: نه
مدلی فراخوانی می‌کند، نه فایلی ذخیره می‌کند و نه اقدامی در دنیای واقعی انجام می‌دهد.

## اهداف یادگیری

- در قابلیت‌های کلاینتِ هر درخواست، پشتیبانی از دریافت اطلاعات از طریق فرم را اعلام کنید.
- موارد زیر را تشخیص دهید: `input_required`, `inputRequests`و `requestState`.
- وضعیت را بدون تغییر بازتاب دهید؛ همراه با `inputResponses` و یک شناسهٔ JSON-RPC تازه.
- پذیرفتن، ردکردن، لغوکردن، پاسخ‌های بدساخت و وضعیت منقضی‌شده را مدیریت کنید.
- ادامهٔ کار را به فراخواننده و آرگومان‌هایش گره بزنید، بی‌آنکه ادعای جلوگیری از
  بازپخش داشته باشید یا ورودی کاربر را مجوز تلقی کنید.
- یک `resultType` که کلاینت شما نمی‌شناسد رد کنید، نه اینکه آن را
  کامل تلقی کنید.
- با دریافت اطلاعات در حالت URL، یک مقدار محرمانه بگیرید: مقصد دقیق را نشان دهید، رضایت
  بگیرید، هرگز پیش‌واکشی نکنید و برای دریافت نتیجه، درخواست اصلی را دوباره بفرستید.

## پیش‌نیازها

درس [کلاینت](../02-client/README.md) و
[درخواست‌های بدون حالت](../17-stateless-core/README.md)را کامل کنید. یک پیاده‌سازی انتخاب کنید:

| زبان | محیط اجرا | نسخهٔ ثابت SDK | دستورالعمل‌ها |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [راهکار Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | بسته‌های ماژولار 2.4.0؛ آداپتور Node نسخهٔ 2.1.2 | [راهکار TypeScript](solution/typescript/README.md) |
| C# | ‏.NET SDK 10.0.404، `net10.0` | `ModelContextProtocol` و یکپارچه‌سازی ASP.NET Core نسخهٔ 2.4.1 | [راهکار# C](solution/dotnet/README.md) |

به منابع ابری یا اعتبارنامه‌های مدل نیازی نیست. این نسخه‌ها، نسخه‌های هدف
مخزن هستند، نه قدیمی‌ترین نسخه‌های پشتیبانی‌کننده؛ به
[جدول حداقل نسخه‌های پشتیبانی‌شده](../../working/mcp-2026-07-28-migration.md#sdk-support).
توجه کنید. Java فقط کلاینت حالت URL دارد؛ بخش
[تمرین هم‌ترازی (Java)](#parity-exercise-java)را ببینید. Rust در اینجا پیاده‌سازی نشده است؛
نبودنش نشان‌دهندهٔ محدودیت قابلیت‌های SDK نیست.

## مبادله را اجرا و مشاهده کنید

از README زبان خود پیروی کنید. به‌طور پیش‌فرض، کلاینت یک سرور واقعی STDIO را اجرا می‌کند.
برای HTTP، سرور را با `--http`راه‌اندازی کنید و سپس
`--url http://127.0.0.1:8018/mcp` را به کلاینت بدهید.

| مرحله | رفتار واقعی |
| --- | --- |
| پیش از دریافت ورودی | کلاینت فراخوانی می‌کند `preview_note` با `topic: "MCP"` و فرادادهٔ قابلیت دریافت اطلاعات از طریق فرم. |
| نیازمند ورودی | سرور همان درخواست را با `resultType: "input_required"`کامل می‌کند؛ یک `style` درخواست ورودی که متد آن `elicitation/create`است، و وضعیت ادامهٔ محافظت‌شده. |
| تصمیم کاربر | کلاینت درخواست می‌کند `brief`, `detailed`, `decline`یا `cancel`. ورودی ناشناخته به‌معنای تأیید نیست. هیچ درخواستی از سرور به کلاینت ارسال نمی‌شود. |
| تلاش مجدد | کلاینت همان ابزار را با همان آرگومان‌ها، یک شناسهٔ JSON-RPC تازه، همان `requestState`دقیق و `inputResponses.style`فراخوانی می‌کند. همهٔ فراداده‌های لازم دوباره ارسال می‌شوند. |
| تکمیل | سرور وضعیت و پاسخ را اعتبارسنجی می‌کند و سپس برمی‌گرداند `resultType: "complete"`. پذیرفتن `brief` باعث تولید `brief note about MCP`می‌شود؛ ردکردن/یا لغوکردن، نتیجه‌ای خطادار و بدون یادداشت ایجاد می‌کند. |

Python و TypeScript دو فراخوانی را صریحاً نشان می‌دهند. در C،# از
مدیریت‌گر دریافت اطلاعات و تلاش مجدد خودکار SDK استفاده می‌شود؛ آزمون‌های سیمی، شناسهٔ تازه،
وضعیت تغییرنکرده، آرگومان‌ها و پاسخ ورودی را بررسی می‌کنند، نه اینکه آن‌ها را مفروض بگیرند.

درخواست ورودی از طریق فرم بدون آن قابلیت، `-32021`را برمی‌گرداند. Python و C#
این مورد را در هر فراخوانی ابزار صریحاً بررسی می‌کنند. دستیار دریافت اطلاعات TypeScript
این قابلیت را هنگام برگرداندن درخواست ورودی بررسی می‌کند، از جمله هنگام درخواست دوباره پس از نبود پاسخ.
این دستیار برای برگرداندن پیش‌نمایشی که از قبل کامل است، دریافت اطلاعات را الزامی نمی‌کند. هر سه
کلاینت SDK در تلاش‌های مجدد نیز قابلیت فرم را اعلام می‌کنند.

### پیش از اقدام، `resultType` بررسی کنید

در [پروتکل پایه](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses)
سه قاعده برای نتیجه‌ها تعیین شده است:

- نتیجه **باید** شامل `resultType`باشد. سروری با نسخهٔ بازنگری 2026-07-28
  که آن را حذف کند، نتیجه‌ای نامعتبر ارسال کرده است.
- مقدار `resultType` که کلاینت نمی‌شناسد **باید** نامعتبر در نظر گرفته شود. مجموعهٔ مقادیر پشتیبانی‌شده شامل مقادیر اصلی،
  و `complete` و نیز مقادیری از افزونه‌هایی است که از طریق
  `input_required`قابلیت‌ها اعلام شده‌اند. این کلاینت هیچ‌کدام را اعلام نمی‌کند.
  —
- کلاینت‌ها **باید** مقدار غایب `resultType` را `complete` فقط برای
  سازگاری معکوس با سرورهای نسخه‌های پیشین پروتکل بپذیرند؛ سرورهایی که
  این فیلد را ارسال نمی‌کنند.

SDK مربوط به Python نتیجهٔ ابزاری را که فاقد `resultType` باشد، در اتصال با نسخهٔ 2026-07-28 رد می‌کند،
اما رشته‌ای ناشناخته مثل `"mystery"`را می‌پذیرد. کلاینت‌های Python
این شکاف را با یک بررسی `known()` کوچک برطرف می‌کنند که به‌جای چاپ نتیجه، خطا ایجاد می‌کند.
این بررسی `test_result_type.py` هر دو حالت را در برابر
سرور واقعی می‌آزماید.

## از وضعیت ادامه محافظت کنید

> [!WARNING]
> حالت HTTP از هویت‌های آموزشی عمومی `Bearer local-alice` و
> `Bearer local-bob`استفاده می‌کند. این‌ها روش‌های احراز هویت تولیدی نیستند: کاربر محلی دیگری
> می‌تواند خود را جای هرکدام جا بزند. شنونده‌ها به رابط loopback متصل می‌شوند، Host را محدود می‌کنند
> و سرآیندهای Origin مرورگر را رد می‌کنند. آن‌ها را در معرض شبکه قرار ندهید یا تونل نکنید.

سرور هویت را در همین مرز محلی استخراج می‌کند، نه از `clientInfo`
یا آرگومان ابزار. در STDIO، مرز فرایند استفاده می‌شود و `local-process`.
استقرارهای تولیدی به اعتبارنامه‌های مستقلاً اعتبارسنجی‌شده و مجوزدهی برای هر فراخوانی
نیاز دارند.

| پیاده‌سازی | محافظت از وضعیت |
| --- | --- |
| Python | `RequestStateSecurity` با کلیدی تصادفی و محلی برای فرایند، انقضا، پیوند درخواست SDK و تابعی برای پیوند فراخواننده. |
| TypeScript | `createRequestStateCodec` با کلیدی تصادفی و انقضا؛ پیوند فراخواننده به متد با امضا،/به‌علاوهٔ مقادیر موضوعِ ابزارِ محافظت‌شده که هنگام تلاش مجدد بررسی می‌شوند. توکن امضا می‌شود،/نه **رمزگذاری**. |
| C# | محافظت از دادهٔ موقت و زمان‌محدود ASP.NET Core؛ فراخواننده، متد، ابزار و موضوعِ محافظت‌شده هنگام تلاش مجدد بررسی می‌شوند. هیچ کلیدی در نمایهٔ کاربر نوشته نمی‌شود. |

وضعیت پس از ده دقیقه منقضی می‌شود. آزمون‌ها مقدار `SAMPLE_STATE_TTL_SECONDS=1` را روی
تنظیم می‌کنند تا انقضا بدون انتظار طولانی آزمایش شود. همهٔ پیاده‌سازی‌ها با
راه‌اندازی مجدد، کلیدهایشان را از دست می‌دهند. استقرار واقعیِ چندنمونه‌ای به کلیدهای مشترکِ امن و
مرز هویتی سازگار نیاز دارد.

توکن‌ها را برای کلاینت‌ها مبهم نگه دارید و اسرار را در آن‌ها قرار ندهید. یکپارچگی و
انقضا، توکن را یک‌بارمصرف نمی‌کنند. آزمون عمداً یک ادامهٔ معتبر را
بازپخش می‌کند و همان پیش‌نمایش بی‌ضرر را دریافت می‌کند. یک ابزار تغییردهنده
به توانایی تکرارپذیریِ پایدار و پیوندخورده به فراخواننده، یا مصرف تراکنشی nonce نیاز دارد.
اعتبارسنجی ورودی و رضایت کاربر جایگزین مجوزدهی نیستند.

## رفتار را بررسی کنید

هر زبان پنج آزمون یکسان را در برابر سرور SDK واقعی خود اجرا می‌کند. این آزمون‌ها
هر دو انتقال، کلاینت‌های واقعی SDK، قابلیت‌های اعلام‌شده، پذیرش/ردکردن/
لغوکردن، سبک‌های نامعتبر، پاسخ‌های مفقود، دست‌کاری، تغییر فراخواننده/و موضوع،
انقضا و بازپخش امن را پوشش می‌دهند. یک ثبت‌کنندهٔ واسط HTTP، شناسهٔ تازهٔ تلاش مجدد کلاینت SDK و بازتاب دقیق وضعیت را بررسی می‌کند. آزمون‌ها پاسخ‌های قطعی را فقط
در اختیار کلاینتی می‌گذارند که برای آزمون اجرا شده است؛ کلاینت عادی منتظر انتخاب کاربر می‌ماند.
—

از Inspector 2.18.0 در حالت مدرن برای شناسایی هر سرور و فهرست‌کردن `preview_note`.
استفاده کنید. بررسی ثبت‌شدهٔ Inspector 2.17.0، **شناسایی ابزار**, را پوشش می‌داد، نه تکمیل تعاملی MRTR؛
برای تبادل کامل ورودی از کلاینت SDK یا آزمون‌ها استفاده کنید.

آزمون‌های HTTP فقط پس از پاسخ سرور به یک `server/discover`
درخواست واقعی آغاز می‌شوند. دستیار مشترک `readiness.py` با فاصلهٔ افزایشی، تا 20
ثانیه تلاش مجدد می‌کند و سپس با آخرین خطا شکست می‌خورد؛ بنابراین دستگاه کند باعث
شکست کاذب نمی‌شود. سرورها پیش از چاپ نشانی URL خود نیز شروع به شنود می‌کنند.

## در مرورگر درخواست کنید، بی‌آنکه اعتبارنامه‌ها را افشا کنید

فرم مثل آن است که پاسخ پرسش پذیرشگر را با صدای بلند بدهید: پذیرشگر
پاسخ شما را می‌شنود و آن را منتقل می‌کند. حالت URL مثل آن است که پذیرشگر شما را
به اتاقک خصوصی متعلق به بانک راهنمایی کند. شما رمز PIN خود را در آن
اتاقک وارد می‌کنید و پذیرشگر هرگز آن را نمی‌شنود. وقتی برمی‌گردید، پذیرشگر
دوباره از بانک می‌پرسد و بانک می‌گوید که کار را تمام کرده‌اید یا نه.

در این آزمایشگاه، پذیرشگر همان کلاینت MCP است، اتاقک صفحهٔ کوچکی است که
سرور روی `127.0.0.1`میزبانی می‌کند، و دوباره پرسیدن به‌معنای تلاش مجدد برای فراخوانی ابزار اصلی
است. این `demo_forecast` ابزار پیش از برگرداندن یک پیش‌بینی ساختگی به یک کلید API ساختگی
نیاز دارد. کلید هرگز به کلاینت، گزارش‌های آن یا مدل نمی‌رسد.
این بخش فقط در Python پیاده‌سازی شده است.

### حالت فرم یا حالت URL را انتخاب کنید

| | حالت فرم (`preview_note`) | حالت URL (`demo_forecast`) |
| --- | --- | --- |
| سرور می‌فرستد | `mode: "form"`, `message`و `requestedSchema` | `mode: "url"`, `message`و `url`؛ بدون فیلد |
| فرد پاسخ می‌دهد | در رابط کاربری خود کلاینت | در صفحهٔ سرور، داخل مرورگر |
| کلاینت برمی‌گرداند | `accept` با `content`, `decline`یا `cancel` | `accept` (فقط رضایت), `decline`یا `cancel`؛ بدون محتوا |
| چه کسی پاسخ را می‌بیند | کلاینت و سپس سرور | فقط سرور |
| برای چه چیزی استفاده شود | انتخاب‌های غیرحساس، مانند سبک یادداشت | گذرواژه‌ها، کلیدهای API، توکن‌های دسترسی و اعتبارنامه‌های پرداخت |
| فعال‌سازی از سوی کلاینت | `elicitation.form` (یک شیء `elicitation` خالی نیز به‌معنای فرم است) | `elicitation.url` |

> [!IMPORTANT]
> سرورها **نباید** برای درخواست گذرواژه‌ها، کلیدهای API، توکن‌های دسترسی
> یا اعتبارنامه‌های پرداخت از حالت فرم استفاده کنند و **باید** برای آن‌ها از حالت URL استفاده کنند
> ([دریافت اطلاعات: الگوی تعامل کاربر](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#user-interaction-model)).
> حتی برای یک نمونهٔ نمایشی هم فیلد گذرواژه به فرم اضافه نکنید.

### تبادل را دنبال کنید

```mermaid
sequenceDiagram
    participant Person
    participant Browser
    participant Client as MCP client (url_client.py)
    participant Server as MCP server (url_server.py)
    participant Page as Connect page on 127.0.0.1

    Client->>Server: tools/call demo_forecast, id 1, opts in to elicitation.url
    Server-->>Client: input_required: connect (mode url, url), requestState
    Note over Client: Request id 1 has ended
    Client->>Person: Show server, reason, full URL, highlighted host
    Person-->>Client: open
    Client->>Browser: Open the URL (the client never fetches it)
    Browser->>Page: GET /connect/random-link-id
    Person->>Page: Sign in and enter the API key
    Page->>Server: Store the key for this user (out of band)
    Person-->>Client: Press Enter to retry
    Client->>Server: tools/call demo_forecast, new id 2, same arguments and requestState, connect: accept
    Server-->>Client: complete: forecast text (no key)
```

1. **فعال‌سازی اختیاری.** کلاینت در
   `{"elicitation": {"form": {}, "url": {}}}` قابلیت‌های هر درخواست،
   `_meta["io.modelcontextprotocol/clientCapabilities"]`را اعلام می‌کند. سرورها **نباید**
   حالتی را ارسال کنند که کلاینت پشتیبانی نمی‌کند
   ([قابلیت‌ها](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#capabilities)).
   بدون `url`، سرور خطای `-32021` با
   `data.requiredCapabilities` برمی‌گرداند و هیچ پیوندی نمی‌سازد. جایگزینی با فرم وجود ندارد،
   زیرا برای یک مقدار محرمانه نمی‌توان از حالت فرم استفاده کرد. SDK مربوط به Python هرگاه هر نوع
   را به آن بدهید، هر دو حالت را اعلام می‌کند؛ بنابراین `elicitation_callback`، `url_client.py` درخواست‌های فرم را که نمایش نمی‌دهد لغو می‌کند.
   —
2. **به‌شکلی مبهم هم‌بسته‌سازی کنید.** انتهای پیوند یک شناسهٔ تصادفی ۳۲ نویسه‌ای دارد. این شناسه
   هیچ نام کاربری، شهری یا کلیدی را در خود ندارد. سرور مالک و زمان انقضا را در حافظهٔ
   خود نگه می‌دارد و همان شناسه را در `requestState`قرار می‌دهد؛ این کار `MCPServer` آن را مهروموم می‌کند تا
   کلاینت نتواند آن را بخواند یا تغییر دهد.
3. **رضایت بگیرید.** کلاینت نشان می‌دهد کدام سرور درخواست را فرستاده و دلیل آن چیست،
   همراه با URL کامل و میزبان برجسته‌شده، و هشدارهایی دربارهٔ Punycode، متن
   پیش از `@`و صفحه‌های غیر HTTPS. فقط `open` مرورگر را باز می‌کند؛ هر
   پاسخ دیگری لغو محسوب می‌شود. کلاینت هرگز URL یا فرادادهٔ آن را واکشی نمی‌کند.
4. **کار را خارج از باند به پایان برسانید.** صفحه کلید را فقط از همان فردی می‌پذیرد
   که درخواست را آغاز کرده، فقط از مبدأ خودش و فقط یک‌بار.
5. **برای دریافت نتیجه دوباره تلاش کنید.** `accept` به‌معنای «رضایت دادم» است، نه «کار را تمام کردم».
   کلاینت درخواست اصلی `tools/call` را با شناسهٔ JSON-RPC تازه،
   همان آرگومان‌ها، همان `requestState`دقیق و `inputResponses.connect`.
   دوباره ارسال می‌کند. سرور مخزن خودش را بررسی می‌کند. اگر کار صفحه تمام نشده باشد، سرور
   درخواست `input_required` دیگری را با همان پیوند برمی‌گرداند و کلاینت
   دوباره رضایت نمی‌خواهد
   ([درخواست‌های حالت URL](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-requests)).

نسخهٔ بازنگری 2026-07-28، `notifications/elicitation/complete` و فیلد
`elicitationId` را حذف کرد. کلاینت با تلاش مجدد برای همان
درخواست، از نتیجه باخبر می‌شود و سرورهایی که نیاز دارند تلاش‌های مجدد را هم‌بسته‌سازی کنند، شناسهٔ خود را در
`requestState` ([مورد 11 گزارش تغییرات](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
قرار می‌دهند. منتظر اعلان تکمیل نمانید.

### اجرای آزمایشگاه حالت URL

در `solution/python`، با محیطِ
[راهکار پایتون](solution/python/README.md) فعال:

```powershell
python -W error url_client.py
```

تایپ کنید `open`. مرورگر پیش‌فرض شما صفحه را باز می‌کند. به‌عنوان `local-process`,
وارد شوید و کلیدی ساختگی مانند `demo-key-12345` (۸ تا ۶۴ حرف، رقم، خط تیره یا
زیرخط)وارد کنید و **اتصال**. را انتخاب کنید. به ترمینال برگردید و Enter را فشار دهید.
در هر اجرا، درگاه و شناسهٔ پیوند متفاوت است:

```text
input_required: original request has ended
Server "Demo forecast" (STDIO: url_server.py) asks you to open a page in your browser.
Reason: Enter your demo forecast API key on this page. It goes only to the server.
Full URL: http://127.0.0.1:51035/connect/upDePQfO-eOTSLVNw0i6l0FduiDzpPrE
Destination: >>> 127.0.0.1:51035 <<<
Warning: Loopback HTTP is for local development only.
open / decline / cancel: open
Finish in the browser, then press Enter to retry (or type cancel):
complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.
```

اگر پیش از پایان کار Enter را فشار دهید، یک
`input_required` خط دیگر را می‌بینید و `The server says the browser step isn't finished yet.`
دوباره اجرا کنید و تایپ کنید `decline` تا نتیجه‌ای ناموفق و روشن ببینید:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

از `--no-browser` استفاده کنید تا URL به‌جای باز کردن مرورگر چاپ شود. برای HTTP،
اجرا کنید `python -W error url_server.py --http` در یک ترمینال و
`python -W error url_client.py --url http://127.0.0.1:8118/mcp` در ترمینال دیگر.
کلاینت می‌فرستد `Bearer local-alice`، پس در صفحه به‌عنوان `local-alice`.
آن ورودهای آزمایشی عمومی هستند؛ یک صفحهٔ واقعی از روش ورود خودش استفاده می‌کند، مانند
یک نشست OpenID Connect.

### نحوهٔ انطباق آزمایشگاه با قواعد امنیتی

همهٔ قواعد از صفحهٔ
[استخراج الزام‌ها](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
هستند، مگر آن‌که خلافش ذکر شده باشد.

| قاعده | سطح الزام | در این آزمایشگاه |
| --- | --- | --- |
| مشخص کنید کدام سرور درخواست اطلاعات دارد | کلاینت **MUST** | اعلان، سرور و روش انتقال آن را نام می‌برد. |
| گزینه‌های روشن برای رد و لغو ارائه کنید | کلاینت **MUST** | `decline` و `cancel` در اعلان؛ `cancel` هنگام انتظار. |
| URL یا فرادادهٔ آن را پیشاپیش واکشی نکنید | کلاینت **MUST NOT** | کلاینت هرگز به صفحه وصل نمی‌شود؛ آزمون‌ها همهٔ درخواست‌های صفحه را می‌شمارند. |
| URL را بدون رضایت صریح باز نکنید | کلاینت **MUST NOT** | فقط `open` مرورگر را باز می‌کند. |
| پیش از رضایت، URL کامل را نمایش دهید | کلاینت **MUST** | `Full URL:` خط، با نویسه‌های غیر ASCII گریزگذاری‌شده. |
| دامنه را برجسته کنید؛ دربارهٔ Punycode هشدار دهید | کلاینت **SHOULD** | `Destination: >>> host <<<` و هشدارها. |
| URL را طوری باز کنید که کلاینت و مدل نتوانند محتوا یا ورودی را ببینند | کلاینت **MUST** | مرورگر سیستم آن را باز می‌کند؛ کلاینت هرگز صفحه را نمی‌خواند. |
| داده‌های کاربر نهایی یا دسترسیِ ازپیش‌احراز‌شده در URL نباشد | سرور **MUST NOT** | پیوند فقط یک شناسهٔ تصادفی دارد؛ صفحه همچنان به ورود نیاز دارد. |
| کاربری که مرحله را تکمیل می‌کند، همان کاربری است که آن را آغاز کرده | سرور **MUST** | ورود به صفحه باید با فراخواننده‌ای که پیوند را ایجاد کرده مطابقت داشته باشد. |
| درخواست اطلاعات را به هویت کلاینت و کاربر مقید کنید | سرور **MUST** | پیوند و `requestState` مهروموم‌شده به فراخواننده مقید هستند. |
| اعتبارنامه‌ها از کلاینت عبور نمی‌کنند؛ سرور آن‌ها را برای کلاینت نمی‌فرستد | **MUST** ([بخش جریان‌های OAuth](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-for-oauth-flows)) | نتیجهٔ ابزار فقط می‌گوید که کلید در سرور باقی مانده است. |
| رد و لغو را مدیریت کنید | سرور **MUST** | سرور پیوند را دور می‌اندازد و نتیجهٔ خطا برمی‌گرداند. |
| خارج از محیط توسعه از HTTPS استفاده کنید | سرور **SHOULD** | HTTP حلقه‌بازگشت فقط برای این آزمایشگاه است. |

این انتخاب‌ها تمرینی هستند، نه قواعد پروتکل: هر پیوند فقط یک بار کار می‌کند و
پس از ده دقیقه همراه با وضعیت درخواست منقضی می‌شود، و صفحه بررسی می‌کند `Host`
و `Origin` و می‌فرستد `no-store` و یک سیاست امنیت محتوای محدودکننده.
حالت URL به یک سرویس شخص ثالث وصل می‌شود؛ این، ورود به سرور MCP نیست.
سرورها **MUST NOT** برای مجوزدهی کاربران به خودشان به حالت URL تکیه کنند.

### تأیید حالت URL

در `solution/python`:

```powershell
python -W error -m unittest -v test_url_mode test_result_type
```

انتظار می‌رود `Ran 27 tests` و `OK`. آزمون‌ها از طریق
پاسخ‌های تزریق‌شده به‌جای شخص داده می‌شوند و با یک کلاینت HTTP محلی نقش مرورگر را ایفا می‌کنند، بنابراین مرورگر واقعی
باز نمی‌شود.

| آنچه اثبات شده | آزمون‌ها در `test_url_mode.py` مگر آن‌که خلافش ذکر شده باشد |
| --- | --- |
| انتخاب صریح محلی | `test_a_client_without_url_opt_in_is_refused_before_any_link_exists`, `test_a_server_sends_url_mode_only_after_opt_in`, `test_a_client_opts_in_to_url_mode_on_every_request` |
| مقصد دقیق و رضایت | `test_b_consent_sees_exact_url_and_host_before_browser_opens`, `test_b_decline_cancel_and_unrecognized_answers_never_open_the_browser`, `test_b_inspect_url_highlights_the_real_destination`, `test_b_cli_shows_the_exact_server_url_and_destination_before_opening` |
| بدون پیش‌واکشی | `test_c_no_request_reaches_the_page_until_the_person_loads_it`, `test_c_cancel_after_opening_leaves_the_page_untouched`, `test_c_cli_sent_nothing_new_while_the_person_used_the_page` |
| هم‌بستگی مبهم | `test_d_link_and_state_are_random_and_carry_no_user_data` |
| راز از کلاینت دور می‌ماند | `test_e_secret_stays_out_of_client_output_and_callbacks`, `test_e_secret_absent_from_every_client_visible_frame`, `test_page_never_echoes_the_key_and_each_link_works_once` |
| تلاش مجدد برای نتیجه؛ بدون `elicitation/complete` | `test_f_outcome_comes_only_from_retrying_the_original_request`, `test_f_accept_before_finishing_reprompts_same_url_without_new_consent`, `test_f_later_calls_use_the_stored_key_without_prompting`, `test_f_cli_retries_original_request_and_never_sends_elicitation_complete` |
| فرم در برابر URL | `test_form_vs_url_form_asks_only_for_a_choice_and_url_mode_sends_no_fields` |
| رد کردن، نتیجهٔ ناموفق روشنی دارد | `test_decline_discards_the_link_and_a_replay_starts_over` |
| همان کاربر آغاز می‌کند و به پایان می‌رساند | `test_link_and_state_stay_bound_to_the_user_who_started`, `test_page_rejects_wrong_user_cross_site_posts_bad_host_and_unknown_links` |
| ناشناخته `resultType` نامعتبر است | `test_result_type.py`: `test_m8_unknown_result_type_is_invalid_not_complete`, `test_m8_url_client_rejects_unknown_result_type`, `test_absent_result_type_from_a_2026_07_28_server_is_invalid`, `test_absent_means_complete_only_for_earlier_revision_peers` |

### تمرین هم‌ترازی (جاوا)

کلاینت حالت URL را به API مدرن SDK جاوا منتقل کنید
(`io.modelcontextprotocol.modern`). پاسخ نمونه در
[کلاینت حالت URL جاوا](solution/java/README.md)است. این فقط یک کلاینت است؛ با
پایتون `url_server.py`.

1. اعلام کنید `elicitation.url` در قابلیت‌های کلاینت هر درخواست.
2. وقتی ابزاری برمی‌گرداند `input_required` همراه با درخواست حالت URL، چاپ کنید
   نام سرور، URL کامل و میزبان را؛ سپس بخوانید `open`, `decline`، یا
   `cancel`.
3. URL را فقط پس از `open`، با `java.awt.Desktop.browse` یا با
   چاپ کردن آن باز کنید. از کلاینت هیچ درخواست HTTPای به آن نفرستید.
4. درخواست اصلی را دوباره امتحان کنید `tools/call` با شناسهٔ درخواست تازه، همان
   آرگومان‌ها، دقیقاً همان `requestState`، و `inputResponses.connect`.
5. هر `resultType` چیزی غیر از `complete` یا `input_required`.
6. آن را نشانه‌روی کنید `url_server.py --http` و بررسی کنید که همان
   `complete:` و `error: decline:` خط‌های کلاینت پایتون را چاپ کند.

پاسخ نمونه ۴ آزمون JUnit دارد و `parity_check.py` ۶ سناریو را اجرا می‌کند
که رونوشت‌های جاوا و پایتون را خط‌به‌خط مقایسه می‌کنند. یک شکاف باقی است:
Java SDK 2.2.0 نتیجه‌ای را بدون `resultType` به‌عنوان `complete`، حتی از یک سرور
2026-07-28، می‌پذیرد و آزمون هم‌ترازی این را ثبت می‌کند. باز کردن مرورگر واقعی
**تأییدنشده است**; بررسی‌های خودکار از `--no-browser`.

## آنچه این جایگزین می‌کند

درخواست اطلاعات از الگوی فعلی
[MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).
استفاده می‌کند. این کار payloadهای منسوخ Sampling یا Roots را به APIهای پیشنهادی تبدیل نمی‌کند.
برای تولید مدل، از کلاینت‌های موجودِ
[ارائه‌دهندهٔ مستقیم](../03-llm-client/README.md) یا
[مستقیماً با یک مدل تماس بگیرید (5.6)](../../05-AdvancedTopics/mcp-sampling/README.md).
برای زمینه، از [آرگومان‌های سندِ مجازفهرست‌شده](../17-stateless-core/README.md).
ببینید [درس 3.14 به کجا منتقل کرد](../14-sampling/README.md) و
[رجیستری منسوخ‌شده](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).

## منشأ منابع

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/request_state.py`
  و `src/mcp/server/mcpserver/tools/base.py`;
  [راهنمای MRTR](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/).
- `modelcontextprotocol/typescript-sdk@v2.4.0:examples/mrtr/server.ts`
  و `packages/server/src/server/requestStateCodec.ts`
  ([منبع](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/mrtr)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/mrtr/mrtr.md`
  و `src/ModelContextProtocol.Core/MissingRequiredClientCapabilityException.cs`
  ([منبع](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/mrtr/mrtr.md)).
- حالت URL از `mcp==2.3.0` نوع‌های نصب‌شده `ElicitRequestURLParams` و
  `InputRequiredResult` (`mcp_types/_types.py`)استفاده می‌کند. قابلیت کلاینت از
  می‌آید `ClientSession` (`mcp/client/session.py`)، که حالت‌های فرم و URL را با هم اعلام می‌کند هر زمان که یک
  تنظیم شده باشد. `elicitation_callback` پیکربندی
- مشخصات: [درخواست اطلاعات](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation),
  [درخواست‌های چندمرحله‌ای رفت‌وبرگشتی (SEP-2322)](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr),
  [`resultType` قواعد](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses),
  و [گزارش تغییرات](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

اجراهای ثبت‌شده و محدودیت‌ها در [گزارش مهاجرت](../../working/mcp-2026-07-28-migration.md).
بازگشت به [مسیر یادگیری ماژول](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->