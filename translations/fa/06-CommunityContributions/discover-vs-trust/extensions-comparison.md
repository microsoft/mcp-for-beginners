# مقایسهٔ مهارت‌ها، کارت‌های سرور و رویدادها

> این درس بر [مشخصات MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

مهارت‌ها، کارت‌های سرور و رویدادها افزونه‌های رسمی MCP هستند. هر سه در وضعیت
مرحلهٔ **بتا**: "استفادهٔ واقعی مورد استقبال است. تغییرات ناسازگار مستند می‌شوند.» ممکن است هر
یک را با چیزی که نیست اشتباه بگیرید، و هیچ‌کدام مجوز
انجام هیچ کاری نیستند. این صفحه توضیح می‌دهد هرکدام چه چیزی را استاندارد می‌کنند، جریانشان
چگونه کار می‌کند و چه چیزی را اثبات نمی‌کند.

هتل را تصور کنید. مهارت، رویه‌ای چاپ‌شده است که پذیرش در اختیارتان
می‌گذارد و مُهرِ پذیرشی را دارد که آن را به شما داده است. کارت سرور، تابلوی بیرون
هتل است. رویداد، تماس پذیرش با اتاق شما هنگام رسیدن بسته است. پیش از پیروی از رویه، آن را
می‌خوانید، تابلو را با شخص پشت
میز پذیرش بررسی می‌کنید و باز هم خودتان تصمیم می‌گیرید که برای گرفتن بسته پایین بروید یا نه.

افزونه‌ها به‌طور پیش‌فرض غیرفعال‌اند. یک سرور افزونه را در
`server/discover`اعلام می‌کند و کلاینت فقط پس از فعال‌کردن آن و مشاهدهٔ
تبلیغش از آن استفاده می‌کند. SDK پایتونی که این آزمایشگاه نسخه‌اش را ثابت کرده است، `mcp==2.3.0`، پشتیبانی داخلی
از هیچ‌یک از این سه مورد ندارد: جست‌وجو در کد منبع آن هیچ `skills/list`,
`skills/get`, `events/list`, `events/poll`، یا `server-card`پیدا نمی‌کند. به همین دلیل
تنها بخش قابل اجرا در این صفحه، بخش انتخابی کارت سرور است که آزمایشگاه
آن را به‌صورت دستی پیاده‌سازی می‌کند.

## نگاهی کلی

| | مهارت‌ها | کارت‌های سرور | رویدادها |
| --- | --- | --- | --- |
| **افزونه** | `io.modelcontextprotocol/skills` | کارت سرور MCP، نوع رسانه `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| **مرحله** | بتا، مقصد هنوز اعلام نشده | بتا، مقصد هنوز اعلام نشده | بتا، مقصد هنوز اعلام نشده |
| **برچسب بتا در نمای کلی افزونه‌ها از تاریخ** | 2026-10-29 (که مشخصات نیز به `specification/beta/` منتقل شدند) | 2026-10-29 | 2026-11-20 (مشخصات در 2026-11-19 به وضعیت بتا افزوده شد) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640)، نهایی. آغازشده در 2026-04-23، ادغام‌شده در 2026-09-13. | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127)، نهایی. آغازشده در 2026-01-21، ادغام‌شده در 2026-10-06. | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415)، نهایی. آغازشده در 2026-10-05، ادغام‌شده در 2026-11-19. |
| **آنچه استاندارد می‌کند** | ارائهٔ مهارت‌های عامل از طریق MCP: `skills/list`, `skills/get`، اختیاری `resources/directory/read`، و ورودی مهارتی شامل فرادادهٔ آغازین به‌علاوهٔ بیانیه‌ای از چکیده‌های فایل. فایل‌ها با `resources/read`. | سند JSON که هویت و جزئیات اتصال یک سرور را پیش از اتصال توصیف می‌کند و از طریق کاتالوگ هوش مصنوعی در `/.well-known/ai-catalog.json` | اشتراک در رویدادهای بالادستی با آرگومان‌ها: `events/list`، سپس نظرسنجی (`events/poll`)، ارسال مستقیم (`events/stream`)، یا وب‌هوک (`events/subscribe`) با مکان‌نمای قابل ادامه |
| **ارائه‌دهنده** | یک سرور MCP متصل، از طریق اتصال MCP شما | اپراتور سرور، در یک مبدأ HTTP. کاتالوگ می‌تواند به کارت‌هایی در دامنه‌های دیگر اشاره کند. | یک سرور MCP متصل که به سامانه‌ای بالادستی، مانند ایمیل یا رخدادها، پل می‌زند |
| **زمان خواندن آن** | پس از آنکه `server/discover` افزونه را اعلام می‌کند، هنگام ساخت فهرست مهارت‌های میزبان یا انتخاب یک مهارت به‌دست مدل یا کاربر | پیش از اتصال به یک سرور HTTP راه‌دور، برای نمونه هنگام پیکربندی اتصال | پس از آنکه `server/discover` افزونه را اعلام می‌کند، هنگام اشتراک و هر بار که رویدادی می‌رسد |
| **آنچه اثبات نمی‌کند** | اینکه مهارت ایمن است یا به‌دست کسی نوشته شده که تصور می‌کنید. چکیده‌ها ثابت می‌کنند فایل با ورودی مطابقت دارد، نه اینکه هیچ‌یک قابل اعتماد است. نام مهارت نشان‌دهندهٔ نویسندگی یا تأیید نیست. | هیچ چیز معتبری. کلاینت‌ها نباید محتوای کارت را در تصمیم‌های امنیتی یا کنترل دسترسی معتبر تلقی کنند. پشتیبانی از افزونه ممکن است برای هر کاربر متفاوت باشد. کارت هیچ ابزاری را فهرست نمی‌کند. | درست یا ایمن بودن محموله. محموله‌ها غیرقابل‌اعتمادند، درست مانند نتایج ابزارها. دریافت رویداد هرگز به عامل اجازهٔ اقدام نمی‌دهد. |
| **با این موارد یکی نیست** | مهارت‌های فروشنده، مانند [مهارت‌ها در عامل‌های Microsoft Foundry (پیش‌نمایش)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills)، که درون آن محصول می‌نویسید و نسخه‌بندی می‌کنید. مهارت‌های سیستم فایل محلی که میزبان‌ها نباید بگذارند مهارت ارائه‌شده از طریق MCP از آن‌ها تقلید کند. ابزار، که روی سرور اجرا می‌شود نه اینکه به مدل دستور بدهد. | یک رجیستری `server.json`، که ناشر آن را با فضای نام احراز هویت‌شده به رجیستری MCP ارسال می‌کند. `server/discover`، که زنده و مختص هر اتصال است. کاتالوگی مختص هر کاربر از ابزارهایی که مجاز به فراخوانی آن‌ها هستید. | `notifications/tools/list_changed` و بقیهٔ خانوادهٔ `list_changed` ، که فقط می‌گویند فهرستی تغییر کرده است و هیچ آرگومان، محموله یا مکان‌نمایی ندارند. `notifications/resources/updated`. وظایف، که عملیاتی را دنبال می‌کنند که خود کلاینت آغاز کرده است. |
| **پشتیبانی در `mcp==2.3.0`** | هیچ‌کدام | هیچ‌کدام. این آزمایشگاه با کد خودش کارت‌ها را دریافت و اعتبارسنجی می‌کند. | هیچ‌کدام |
| **در این آزمایشگاه** | اینجا مقایسه می‌شود، اجرا نمی‌شود | بخش [انتخابی بتا](README.md#elective-check-a-server-card-against-serverdiscover) | اینجا مقایسه می‌شود، اجرا نمی‌شود |

برای مشاهدهٔ فهرست رجیستری، کارت سرور، `server/discover`و `tools/list`
در کنار هم، ببینید
[چهار روش برای آشنایی با یک سرور](README.md#four-ways-to-learn-about-a-server).

## کشف مهارت‌های وابسته به مبدأ

هویت یک مهارت از جفتِ برچسب میزبان برای سروری که آن را ارائه کرده
و URI مهارت تشکیل می‌شود. دو سرور می‌توانند هر دو
`skill://refunds/SKILL.md`را ارائه کنند و این‌ها دو مهارت نامرتبط‌اند.

```mermaid
sequenceDiagram
    participant User
    participant Host
    participant Server as Server labeled docs-server
    Host->>Server: server/discover
    Server-->>Host: capabilities: resources + io.modelcontextprotocol/skills
    Host->>Server: skills/list
    Server-->>Host: entries: uri, frontmatter, resources[uri, digest, size]
    Host->>User: Show skill, its origin, and its content on request
    User-->>Host: Approve this skill (bound to every uri and digest)
    Host->>Server: resources/read skill://pdf-processing/SKILL.md
    Server-->>Host: SKILL.md bytes
    Host->>Host: Verify size, digest, and frontmatter, then tag with origin
    Note over Host,Server: Later, skills/list or skills/get shows a different resources set
    Host->>User: Prior approval is revoked. Ask again before loading.
```

1. سرور اعلام می‌کند `resources` و `io.modelcontextprotocol/skills` در
   `server/discover`کلاینت‌ها فراخوانی می‌کنند `skills/list` و `skills/get` فقط پس از آنکه
   آن اعلام را ببینند.
2. `skills/list` فرادادهٔ آغازین هر مهارت و فهرست کامل
   فایل‌هایش را به‌همراه چکیده‌های SHA-256 و اندازه‌ها برمی‌گرداند. وقتی میزبان فقط یک URI دارد،
   `skills/get` همان ورودی را برمی‌گرداند. URI ناشناخته، `-32602`.
3. هنگامی که میزبان فایلی را از فهرست می‌خواند، باید اندازه و چکیده را تأیید کند و
   نباید از محتوایی که مطابقت ندارد استفاده کند. همچنین باید
   `SKILL.md` فرادادهٔ آغازین را با ورودی مقایسه کند.
4. میزبان‌ها باید محتوای مهارت را در نقطهٔ ورود آن به بافت مدل، با سرور مبدأ آن
   برچسب‌گذاری کنند و سرورها را با برچسبی که میزبان تعیین کرده است شناسایی کنند،
   نه با `serverInfo.name`.
5. اگر میزبانی تأییدی را ذخیره می‌کند، باید آن را به تمام موارد `uri` و
   `digest` در ورودی مقید کند. مجموعه‌ای متفاوت یعنی تأیید لغو شده است و
   میزبان باید پیش از بارگذاری یا اجرا، دوباره درخواست تأیید کند.

کشف به‌معنای اجازه نیست. میزبان‌ها باید محتوای مهارت را ورودی غیرقابل‌اعتماد تلقی کنند
و نباید آن را دارای اختیاری بالاتر از بافت‌های دیگر بدانند. اجرای کد سمت میزبان
و فیلد `allowed-tools` نیازمند تأیید صریح برای هر مهارت‌اند. مشخصات
به میزبان‌ها اجازه می‌دهد بارگذاری را نیز تا زمان تأیید مسدود کنند؛ رویهٔ این آزمایشگاه آن است که
چنین کند و هر بار که مانیفست تغییر کرد دوباره درخواست تأیید کند.

بخش [انتخابی مهارت‌ها](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
هر مرحلهٔ شماره‌گذاری‌شده را با تصویرهای لحظه‌ای ثبت‌شده می‌آزماید
`SkillsElectiveTests` در
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
در این آزمایشگاه سرور `skills/list` زنده‌ای وجود ندارد.

## بازیابی عمومی کارت سرور

```mermaid
sequenceDiagram
    participant Client
    participant Origin as Operator origin
    participant Server as MCP server
    Client->>Origin: GET /.well-known/ai-catalog.json
    Origin-->>Client: AI Catalog (application/ai-catalog+json)
    Client->>Client: Pick entries of type application/mcp-server-card+json
    Client->>Origin: GET card url, Accept: application/mcp-server-card+json
    Origin-->>Client: Server Card
    Client->>Client: Validate against the pinned card schema
    Client->>Server: Connect, then server/discover
    Server-->>Client: serverInfo, supportedVersions, capabilities
    Client->>Client: Compare. Where they disagree, prefer server/discover.
    Note over Client,Server: The card grants nothing. Tools still go through host approval.
```

1. کلاینت‌هایی که کشف در سطح دامنه را انجام می‌دهند، بهتر است تلاش کنند
   `/.well-known/ai-catalog.json`.
2. ورودی کارت سرور دارای یک `identifier`، یک `type` از
   `application/mcp-server-card+json`و دقیقاً یکی از `url` یا `data`.
3. کلاینت بهتر است ارسال کند `Accept: application/mcp-server-card+json` هنگامی که
   کارت را دریافت می‌کند. سرور می‌تواند کارت خود را در
   `<streamable-http-url>/server-card`.
4. میزبانی کند. کارت‌های میزبانی‌شده در محیط عملیاتی باید از HTTPS استفاده کنند. HTTP فقط برای توسعهٔ محلی است
   و به همین دلیل بخش انتخابی روی `127.0.0.1`.
5. می‌ماند. کلاینت‌ها بهتر است ادعاهای کارت را با اتصال زنده بررسی کنند و
   هنگام ناسازگاری، مقادیر زمان اجرا را ترجیح دهند. کلاینت‌ها نباید محتوای کارت را
   در تصمیم‌های امنیتی یا کنترل دسترسی معتبر تلقی کنند.

کشف به‌معنای اجازه نیست. کارت توصیفی عمومی و پیشاپیش است. این کارت
ابزارها را فهرست نمی‌کند، مختص هر کاربر نیست و پشتیبانی از افزونه
در `server/discover`.

## تحویل رویدادهای بالادستی

این توالی، تحویل از طریق نظرسنجی را نشان می‌دهد. ارسال مستقیم و وب‌هوک نیز همان
شکل وقوع رویداد را تحویل می‌دهند.

```mermaid
sequenceDiagram
    participant Agent as Agent runtime
    participant Client
    participant Server
    Client->>Server: server/discover
    Server-->>Client: capabilities: io.modelcontextprotocol/events
    Client->>Server: events/list
    Server-->>Client: name, inputSchema, payloadSchema, delivery
    Client->>Server: events/poll {name, arguments, cursor: null}
    Server-->>Client: {events: [], cursor, nextPollMs}
    Client->>Server: events/poll {name, arguments, cursor}
    Server-->>Client: {events: [eventId, name, timestamp, data, cursor], cursor}
    Client->>Client: Persist cursor, deduplicate by eventId
    Client->>Agent: Hand over the payload as untrusted data
    Note over Agent,Server: Any follow-up tool call goes through normal authorization
    Client->>Server: After a restart, events/poll with the stored cursor
    Server-->>Client: If it can't resume there, {events: [], cursor: fresh, truncated: true}
```

1. کلاینت نباید درخواست‌های `events/*` را به سروری بفرستد که افزونه را
   اعلام نکرده است.
2. `events/list` هر نوع رویداد را توصیف می‌کند. کلاینت با یک نام
   و آرگومان‌ها اشتراک می‌گیرد و یک `null` مکان‌نما به‌معنای «از همین لحظه شروع کن» است.
3. هر وقوع رویداد `{eventId, name, timestamp, data, cursor}`است. کلاینت
   مکان‌نما را ذخیره می‌کند و از همان‌جا ادامه می‌دهد.
4. `truncated: true` به این معناست که ممکن است رویدادهایی جا افتاده باشند. کلاینت‌ها بهتر است
   آن را شکافی در نظر بگیرند و مکان‌نمای تازه را ذخیره کنند.
5. محموله‌ها باید با همان احتیاطی بررسی شوند که نتایج ابزارها، و
   کلاینت‌ها بهتر است پیش از رسیدن آن‌ها به مدل، پاک‌سازی یا در محیط ایزوله اجراشان کنند.

کشف به‌معنای اجازه نیست. دریافت رویداد به عامل اجازهٔ
اقدام نمی‌دهد. فراخوانی‌های ابزار بعدی آن از مجوزدهی معمول MCP پیروی می‌کنند و در
میزبانی مانند این آزمایشگاه، از همان دروازهٔ تأیید ابزار می‌گذرند.

> [!NOTE]
> این سه جریان در وضعیت بتا و اختیاری‌اند. برای تکمیل
> آزمایشگاه نیازی به آن‌ها ندارید. پیش از ساختن چیزی بر پایهٔ هرکدام، [نمای کلی افزونه‌ها](https://modelcontextprotocol.io/extensions/overview)
> را برای مشاهدهٔ مرحلهٔ فعلی بررسی کنید.

## منشأ منابع

مرحله‌ها و تاریخ‌های آن‌ها:

- [نمای کلی افزونه‌ها](https://modelcontextprotocol.io/extensions/overview),
  منبع هر برچسب مرحله و توضیح بتا. تاریخچهٔ آن در
  `modelcontextprotocol/modelcontextprotocol` تاریخ برچسب‌ها را مشخص می‌کند:
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29، مهارت‌ها و کارت‌های سرور
  و) ، و `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20، رویدادها).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  «انتقال مشخصات مهارت‌ها به مرحلهٔ بتای مشخصات/»/ (SEP-3392)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  «افزودن مشخصات افزونهٔ رویدادها در وضعیت بتا»، 2026-11-19.
- تاریخ‌های درخواست‌های ادغام SEP از GitHub گرفته شده‌اند:
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  و [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

جریان‌ها و قواعد:

- مهارت‌ها:
  [نمای کلی](https://modelcontextprotocol.io/extensions/skills/overview) و
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (مذاکرهٔ قابلیت‌ها L35-67، URIهای مهارت L196-205، یکپارچگی L476-512،
  ملاحظات امنیتی L921-958).
- کارت‌های سرور:
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) و
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (URI شناخته‌شده L20-31، ورودی‌های کاتالوگ L33-43، جریان کلاینت L102-126،
  سازگاری L146-179، محل میزبانی L181-200، امنیت انتقال
  L287-290).
- رویدادها:
  [نمای کلی](https://modelcontextprotocol.io/extensions/events/overview) و
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (مقدمه L11-17، جایگزین L78، مکان‌نمای نظرسنجی L281، شکاف‌ها L689،
  محموله‌های غیرقابل‌اعتماد L823-831، مجوزدهی L837-843).
- مهارت‌های فروشنده:
  [استفاده از مهارت‌ها با عامل‌های Microsoft Foundry (پیش‌نمایش)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  اینکه آیا آن قابلیت می‌تواند از مهارت‌های ارائه‌شده از طریق MCP استفاده کند، تأیید نشده است.
- پشتیبانی SDK: جست‌وجو در بستهٔ `mcp==2.3.0` نصب‌شده برای نام متدهای
  بالا و شناسه‌های افزونه، هیچ نتیجه‌ای نداشت.

بازگشت به [آزمایشگاه](README.md) یا به [مشارکت‌های جامعه](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->