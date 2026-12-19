# تمرین همتای قدیمی در Java

> این درس نسخهٔ [مشخصات MCP مورخ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

این نسخهٔ Java از تمرین همتای قدیمیِ/همتای مدرن است. شما
نسخهٔ رسمی
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
را به همان همتاهای ثابت‌شده‌ای وصل می‌کنید که [راهکار Python](../python/README.md) از آن‌ها استفاده می‌کند،
سپس با بررسی داده‌های روی سیم اثبات می‌کنید کدام بازبینی پروتکل اجرا شده است. این درس فقط ویژگی‌های اصلی را پوشش می‌دهد؛
برای Java تمرین افزونه‌ای وجود ندارد.

Java SDK 2.2.0 بازگشت خودکار ندارد. کلاینت مدرن آن
(`io.modelcontextprotocol.modern.client`) فقط با 2026-07-28 ارتباط برقرار می‌کند و هرگز
ارسال نمی‌کند `initialize`. کلاینت قدیمی آن (`io.modelcontextprotocol.client`)
با بازبینی‌های 2025 ارتباط برقرار می‌کند و همیشه با `initialize`شروع می‌کند. هیچ‌کدام از آن‌ها
به دیگری تغییر نمی‌کنند. بنابراین این راهکار تنزل نسخه را به انتخابی صریح و
اختیاری تبدیل می‌کند و آزمون‌ها نشان می‌دهند کلاینتی که به 2026-07-28 نیاز دارد،
در برابر همتای قدیمی با خطایی آشکار متوقف می‌شود، نه اینکه بی‌سروصدا 2025-11-25 را اجرا کند.

ابتدا [درس](../../README.md) و
[کارت مهاجرت Java](../../cards/java.md) را بخوانید. آن‌ها قواعدی را توضیح می‌دهند که این
مجموعه‌آزمون بررسی می‌کند.

## پیش‌نیازها

- Temurin JDK 25 (با نسخهٔ 25.0.5.1+2 بررسی شده) و Maven 3.9.x (با نسخهٔ
  3.9.11).
- Python 3.10 یا بالاتر روی دستگاه شما `PATH` به‌عنوان `python`؛ همتاها فقط از کتابخانهٔ استاندارد
  Python استفاده می‌کنند، بنابراین برای آن‌ها نیازی به نصب چیزی نیست. اگر نام مفسر شما متفاوت است، متغیر محیطی
  را تنظیم کنید؛ `PYTHON` برای
  مثال `$env:PYTHON = "python3"`.

این پروژه نسخهٔ `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
2.0.20 را برای گزارش‌ها و JUnit 6.1.3 را مشخص کرده است.

## اجرای آزمون‌ها

از این پوشه اجرا کنید:

```powershell
mvn -B -ntp verify
```

انتظار داشته باشید `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` و
`BUILD SUCCESS` حدود ۲۰ ثانیه طول بکشند. هر آزمون فرایند همتای خودش را راه‌اندازی می‌کند
و در پایان آزمون آن را متوقف می‌کند. برای اجرای یک کلاس، این را اضافه کنید:
`-Dtest=SilentDowngradeTest`.

این اجرا عمداً چند خط گزارش SDK را هم چاپ می‌کند. این موارد قابل‌انتظارند:

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`: همتای قدیمی به کاوشگر با `{}`.
- `Ignoring a malformed message from the server` و
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  همتای خراب، ابتدا از دید انتقال مدرن و سپس انتقال قدیمی.
- `Tool call result validation failed`: کلاینت قدیمی که
  `--bad-output`.
- `MCP server process failed with code 1`: ویندوز هنگام توقف همتا توسط کلاینت قدیمی، این کد خروج را گزارش می‌کند
  ؛

## نحوهٔ کار مجموعه‌آزمون

این مجموعه‌آزمون شامل سرور MCP نیست. آزمون‌ها همتاهای Python را از
راه‌اندازی می‌کنند `../python` با `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| همتا | چیستی آن |
| --- | --- |
| `auth_error_peer.py` | سرور stdio سخت‌گیرانهٔ 2026-07-28. `get_forecast` به `WEATHER_TOKEN=let-me-in`نیاز دارد؛ در غیر این صورت، `-32010`برمی‌گرداند. پاسخ‌های آن `initialize` با `-32022`است. همراه با توکن، این همان همتای مدرن است. |
| `legacy_peer.py` | سرور stdio ثابت‌شدهٔ 2025-11-25. `--discover-error` نحوهٔ پاسخ‌گویی خود را بر اساس `server/discover`: `-32601`, `-32602`, `-32000`, `{}`انتخاب می‌کند، یا سکوت می‌کند. |
| `broken_peer.py` | همتای مرده‌ای که ساکت می‌ماند یا دادهٔ خراب می‌نویسد. |
| `http_peer.py` | سرور HTTP جریانیِ ثابت‌شدهٔ 2025-11-25 که با `server/discover` کد 400، 401 یا 403 پاسخ می‌دهد. |
<!-- markdownlint-enable MD013 -->

کلاس‌های موجود در `src/main/java/com/microsoft/mcp/sample/migration` کارهای
آزمایشگاه را انجام می‌دهند:

- `Negotiator` سیاست اتصال است. با کلاینت مدرن، با `server/discover`
  کاوش می‌کند و دوره را از پاسخ تشخیص می‌دهد. فقط در صورتی به کلاینت قدیمی
  بازمی‌گردد که `Options.allowLegacy()` درست باشد.
  `Options.strict()` هرگز به نسخهٔ قدیمی بازنمی‌گردد.
- `RecordingTransport` و `RecordingLegacyTransport` انتقال‌های خود SDK را پوشش می‌دهند و هر پیام JSON-RPC را در یک
  ثبت می‌کنند `WireTrace`.
- `RevisionProof.prove()` فقط از روی ردپا تشخیص می‌دهد کدام بازبینی اجرا شده است.
  `requireModern()` خطا می‌دهد `SilentDowngrade` مگر اینکه ردپا یک
  موفق `server/discover` و تمام درخواست‌های بعدی را همراه با `2026-07-28`
  نشان دهد `_meta`. از آن به‌عنوان محافظ CI استفاده کنید.
- `Exercise.tryTool()` و `tryResources()` یک `Outcome`:
  `unsupported` برمی‌گردانند، وقتی همتا قابلیتی را اعلام نکند یا ابزاری را فهرست نکند
  (هیچ درخواستی ارسال نمی‌شود), `failed` وقتی درخواستی ارسال شده و با خطا روبه‌رو شده باشد، یا `ok`.
- `NegotiationException` برای هر نتیجهٔ سیاست، یک زیرکلاس دارد:
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`، و `SilentDowngrade`. آزمون‌ها نوع را بررسی می‌کنند، نه فقط
  اینکه چیزی با خطا مواجه شده باشد.

### نحوهٔ ثبت داده‌های روی سیم

هر دو کلاینت SDK از انتقالی استفاده می‌کنند که خودتان می‌سازید و به آن‌ها می‌دهید. کلاینت مدرن
`McpClientTransport` یک متد دارد، `exchange()`بنابراین `RecordingTransport`
هر درخواست را پیش از تحویل آن به انتقال واقعی ثبت می‌کند و
هر پیام برگشتی را ثبت می‌کند. `RecordingLegacyTransport` همین کار را
برای متدهای `sendMessage()` و `connect()` کلاینت قدیمی انجام می‌دهد.

هر پیامی که کلاینت می‌فرستد از پوشش‌دهنده عبور می‌کند، بنابراین فهرست متدهای ارسالی کامل است. وقتی آزمونی تأیید می‌کند که کلاینت دقیقاً
، و
`server/discover`, `tools/list`، `tools/call`ارسال کرده است، ثابت می‌شود که هیچ
`initialize` درخواستی ارسال نشده است. لازم نیست همتا همکاری کند.

## آنچه هر آزمون اثبات می‌کند

نام آزمون‌ها به‌شکل `Class.method`نمایش داده می‌شوند. هر کلاس، کلاس Python متناظر خود را
در [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) دنبال می‌کند که نامش به
`Tests` به‌جای `Test`ختم می‌شود. برای نمونه، `StdioCompatibilityTest` همتای
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| آزمون | آنچه اثبات می‌کند | قاعده |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | در برابر همتای مدرن، یک کلاینت سخت‌گیرانه با `2026-07-28`مذاکره می‌کند. کلاینت دقیقاً `server/discover`, `tools/list`, `tools/call`را ارسال می‌کند؛ بنابراین هیچ `initialize`. `structuredContent` درخواستی وجود ندارد، و `outputSchema`با `requireModern()` مطابقت دارد. | یک کلاینت سازگار با هر دو دوره "**SHOULD** پیش از ارسال هر درخواست دیگری، با `server/discover` کاوش کند ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | پاسخی `-32022` که `2026-07-28` را فهرست می‌کند، باعث می‌شود SDK درخواست را یک‌بار دیگر امتحان کند. نتیجه مدرن است و بازگشتی به نسخهٔ قدیمی رخ نمی‌دهد، حتی اگر نسخهٔ قدیمی مجاز باشد. از انتقال ساختگی استفاده می‌کند. `server/discover` «کلاینت | باید **یک نسخهٔ دارای پشتیبانی مشترک را از** فهرست انتخاب کند و درخواست را دوباره امتحان کند» `supported` نسخه‌بندی ([پاسخی](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | که `-32022` فقط `2099-01-01` را فهرست می‌کند، `NoMutualVersion`خطا می‌دهد، حتی اگر نسخهٔ قدیمی مجاز باشد. از انتقال ساختگی استفاده می‌کند. | نسخه‌بندی: «یا اگر نسخهٔ سازگاری وجود ندارد، خطا را به کاربر نشان دهد»؛ stdio: « **به** بازنگردد» `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` و `-32021` خطا می‌دهد `ModernPeer`. از انتقال ساختگی استفاده می‌کند. | «یک خطای JSON-RPC مدرنِ شناخته‌شده ... سرور مدرن را مشخص می‌کند» ([نسخه‌بندی](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`، و `{}` همه در صورت مجاز بودن نسخهٔ قدیمی، به `initialize` در `2025-11-25` بازمی‌گردند. ردپا `server/discover`, `initialize`, `notifications/initialized`, `tools/list`است، و `requireModern()` آن را به‌عنوان `legacy`. | رد می‌کند. **بازگشت به نسخهٔ قدیمی** نباید بر اساس یک کد خطای خاص تعیین شود» (stdio) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | اگر در مهلت کاوش یک‌ثانیه‌ای پاسخی نرسد، در صورت مجاز بودن، به نسخهٔ قدیمی بازمی‌گردد. کلاینت سخت‌گیرانه با `DowngradeRefused` («پاسخی برای کاوش سرور در مدت ۱ ثانیه دریافت نشد»/خطا می‌دهد) .» | «در مهلتی معقول پاسخی دریافت نمی‌کند: سرور قدیمی است» (stdio) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | همتای ساکت یا خراب در `PeerUnavailable` کمتر از ۷ ثانیه خطا می‌دهد، حتی پس از بازگشت به نسخهٔ قدیمی. ردپا همچنان `unproven`. | است. روش پیشنهادی: برای هر انتظار، محدودیت زمانی بگذارید |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | یک کلاینت سخت‌گیرانه در برابر `legacy_peer` (`-32601` و `-32000`) با پیام `DowngradeRefused` «کاوش سرور با خطای/-32601 (متد پیدا نشد)متوقف می‌شود. همتا ممکن است سرور 2025-11-25 باشد، اما این کلاینت به 2026-07-28 نیاز دارد و برای مقداردهی اولیه به نسخهٔ قدیمی برنمی‌گردد.» فقط `server/discover` ارسال شد. | کلاینت مدرن در برابر سرور قدیمی: «در stdio، کلاینت‌ها **باید** ابتدا `server/discover` را بفرستند تا شکست به‌طور قطعی رخ دهد؛ سپس کلاینت خطایی کاربردی به کاربر نشان می‌دهد» ([نسخه‌بندی](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | یک کلاینت مدرن ساده، بدون کاوشگر، `tools/call` را به `legacy_peer`می‌فرستد. همتا آن را بر اساس قواعد 2025 اجرا می‌کند و SDK پیش‌بینی هوا را بدون خطا برمی‌گرداند. فقط `requireModern()` متوجه می‌شود: «ردپا اثبات‌نشده را نشان می‌دهد: به درخواست‌ها پاسخ داده شده، اما هیچ دست‌دهی یا کاوشی موفق نبوده است.» | «کاوش همچنان **توصیه می‌شود**: ؛ بعضی سرورهای قدیمی ... متدی را با معنای مبهم میان دوره‌ها (مانند `tools/call`) بر اساس قواعد قدیمی پردازش می‌کنند» (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | کلاینت قدیمی SDK، `initialize` و `notifications/initialized` را می‌فرستد و `2025-11-25`دریافت می‌کند. فقط با انتخاب آن بسته، نسخهٔ 2025 را دریافت می‌کنید. `requireModern()` همچنان ردپا را به‌عنوان `legacy`. | رد می‌کند. روش پیشنهادی: تنزل نسخه را به انتخابی آشکار تبدیل کنید |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | ردپایی که در آن هر دو `server/discover` و `initialize` موفق بوده‌اند، `conflict`را اثبات می‌کند و `requireModern()` آن را رد می‌کند. | روش پیشنهادی: محافظ ردپای آزمایشگاه |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` در کاوشگر (`--guard-discover`) خطا می‌دهد `PermissionDenied`حتی اگر نسخهٔ قدیمی مجاز باشد. | انحراف عمدی آزمایشگاه از متن صریح مشخصات؛ به [تصمیم‌گیری دربارهٔ زمان بازگشت به نسخهٔ قدیمی](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | بدون توکن، دوره همچنان مدرن می‌ماند و `get_forecast` با `failed` خطای «JSON-RPC -32010: اجازه رد شد: تنظیم کنید WEATHER_TOKEN". `requireModern()` همچنان قبول می‌شود. | روش پیشنهادی: اعتبارنامه‌ها را اصلاح کنید، نه اینکه به نسخهٔ قدیمی برگردید |
| `PermissionTest.http401And403NeverTriggerDowngrade` | کاوشگر در HTTP 401 و 403 خطا می‌دهد `PermissionDenied`و فقط `server/discover` ارسال شده است. SDK `McpHttpStatusException` چالش `WWW-Authenticate` را حفظ می‌کند (`resource_metadata=` یا `insufficient_scope`). | روش پیشنهادی: 401 و 403 از [مجوزدهی](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)می‌آیند، نه از نسخه‌بندی |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | یک پاسخ ۴۰۰ خالی باعث می‌شود کلاینت سخت‌گیر خطا پرتاب کند `DowngradeRefused`کلاینت HTTP قدیمی در همان URL به نسخهٔ قدیمی برمی‌گردد و `get_forecast` حتی بدون هیچ اعتبارنامه‌ای کار می‌کند. به همین دلیل بازگشت به نسخهٔ قدیمی اختیاری است. | «در `400 Bad Request`، کلاینت **باید** پیش از بازگشت به نسخهٔ قدیمی، بدنهٔ پاسخ را بررسی کند»؛ «اگر بدنه خالی باشد یا خطای JSON-RPC مدرنِ شناخته‌شده‌ای نباشد، به `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | معتبر `structuredContent` است `ok` در هر دو دوره. | «سرورها **باید** نتایج ساخت‌یافته‌ای ارائه کنند که با این طرح‌واره مطابقت داشته باشند» ([ابزارها](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | با `--bad-output`، کلاینت مدرن محتوای نامعتبر را بدون بررسی برمی‌گرداند، بنابراین `Exercise` آن را اعتبارسنجی می‌کند و گزارش می‌دهد `failed` («محتوای ساخت‌یافتهٔ نامعتبر: ...»). کلاینت قدیمی خودش آن را رد می‌کند («اعتبارسنجی نتیجهٔ فراخوانی ابزار ناموفق بود»). محتوای نامعتبر روی سیم منتقل می‌شود، پس ابزار واقعاً اجرا شده است. | «کلاینت‌ها **باید** نتایج ساخت‌یافته را با این طرح‌واره اعتبارسنجی کنند» (ابزارها) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | در هر دو دوره، `resources` و `get_alerts` ابزار `unsupported`هستند. پس از اتصال، تنها درخواستی که ارسال می‌شود `tools/list`است؛ نه `resources/list` و نه `tools/call` ارسال نمی‌شود. | نکتهٔ کاربردی: برای «پشتیبانی‌نشده» و «ناموفق» باید راه‌حل‌های متفاوتی در نظر گرفت؛ ببینید [پشتیبانی‌نشده با ناموفق فرق دارد](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | محافظ ردگیری Java با Python دربارهٔ رونوشت‌های موجود در `../python/traces`: `before` است `legacy` در `2025-11-25`, `after` موفق می‌شود `requireModern()` بدون `initialize`، و `fallback` است `legacy` پس از یک `-32601` پاسخ کاوش. | نکتهٔ کاربردی: هر زبان را با یک رونوشت بررسی کنید |
<!-- markdownlint-enable MD013 -->

## رفتار مشاهده‌شدهٔ SDK

این نتایج از اجرای آزمون‌ها در 2026-12-05 با Java SDK 2.2.0، JDK
25.0.5.1+2، Maven 3.9.11 و Python 3.13.14 روی Windows به دست آمده‌اند.

- **بازگشت خودکار وجود ندارد.** کلاینت مدرن هرگز ارسال نمی‌کند `initialize`، و
  نمی‌توانید فهرست نسخه‌های آن را تغییر دهید: متد `protocolVersions()` سازنده
  خصوصیِ بسته (`McpClient.java` L165)است و مقدار پیش‌فرض فهرست
  `[2026-07-28]` (L91)است. کلاینت قدیمی همیشه ارسال می‌کند `initialize`. برای
  پشتیبانی از هر دو دوره، کد شما کلاینت را انتخاب می‌کند، همان‌طور که `Negotiator` هم این کار را می‌کند.
- **کاوش خودکار وجود ندارد.** کلاینت مدرن فراخوانی می‌کند `server/discover` تنها زمانی که
  شما فراخوانی کنید `discover()`. بدون آن، فراخوانی به همتای قدیمی می‌تواند
  بی‌سروصدا موفق شود، همان‌طور که `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` نشان می‌دهد.
- **نبودن یک `resultType` محسوب می‌شود `complete`.** پاسخ سال 2025 فاقد
  `resultType`است و کلاینت مدرن آن را می‌پذیرد. مورد
  [README جاوای درس 18](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  همین شکاف را شرح می‌دهد.
- **یک `{}` پاسخ به‌صورت یک `DiscoverResult`.** درمی‌آید. SDK مقادیر پیش‌فرض را پر می‌کند
  و یک هشدار ثبت می‌کند. `Negotiator` پاسخ خام را برای
  `supportedVersions`بررسی می‌کند، بنابراین `{}` قدیمی محسوب می‌شود.
- **کلاینت مدرن بررسی نمی‌کند `outputSchema`.** `Exercise` اعتبارسنجی می‌کند
  `structuredContent` با استفاده از `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **کلاینت قدیمی بررسی می‌کند `outputSchema`** وقتی فعال کنید
  `enableCallToolSchemaCaching(true)`. سپس خطای
  `IllegalArgumentException` («اعتبارسنجی نتیجهٔ فراخوانی ابزار ناموفق بود»)را پرتاب می‌کند. با
  فعال بودن ذخیره‌سازی در حافظهٔ پنهان، همچنین ارسال می‌کند `tools/list` درون `initialize()`، به همین دلیل
  ردگیری بازگشت به نسخهٔ قدیمی با `tools/list`.
- **`-32022` یک بار دیگر تلاش می‌شود** با نخستین نسخهٔ کلاینت که
  فهرست خطا `supported` شامل آن است. در غیر این صورت کلاینت خطای
  `McpException`. `-32021` را به‌صورت `McpMissingClientCapabilityException`,
  یک زیرکلاس از `McpException`.
- **خطاهای HTTP جزئیاتشان را حفظ می‌کنند.** `McpHttpStatusException` دارای
  `statusCode()`, `headers()`، و `body()`است؛ بنابراین می‌توانید
  `WWW-Authenticate` چالش را بخوانید و جریان احراز هویت را آغاز کنید.
- **انتقال stdio مدرن خط‌هایی را که JSON-RPC نیستند حذف می‌کند**, بنابراین یک همتای
  آشفته شبیه همتایی خاموش به نظر می‌رسد: کاوش با
  `McpTimeoutException`.
- **پایان می‌یابد. بازگشت stdio به نسخهٔ قدیمی، همتا را از نو راه‌اندازی می‌کند.** این دو کلاینت یک
  انتقال مشترک ندارند، بنابراین کلاینت قدیمی فرایند تازه‌ای را آغاز می‌کند. در HTTP،
  از همان URL استفادهٔ دوباره می‌کند.

## موارد پشتیبانی‌نشدهٔ مورد انتظار

این‌ها قابلیت‌هایی هستند که Java SDK 2.2.0 ارائه نمی‌دهد. آزمون‌ها آن‌ها را
مورد انتظار می‌دانند، نه شکست‌خورده:

- **حالت خودکار سازگار با هر دو دوره.** مورد `mode="auto"` و مورد TypeScript
  `versionNegotiation: { mode: 'auto' }` معادل Java ندارند؛ شواهد
  در [رفتار مشاهده‌شدهٔ SDK](#observed-sdk-behavior)است. بنابراین
  مورد `test_sdk_auto_mode_downgrades_on_a_bare_401` معادل Java
  ندارد: حالت خودکاری برای تنزل نسخه وجود ندارد.
- **انتخاب نسخهٔ پروتکل در کلاینت مدرن.**
- **اعتبارسنجی طرح‌وارهٔ خروجی در کلاینت مدرن.** `Exercise` این کار را انجام می‌دهد.
- **رد کردنِ نبودنِ `resultType`.** نتیجهٔ رمزگشایی‌شده مشخص نمی‌کند
  که این فیلد وجود نداشته است؛ بنابراین محافظ ردگیری تنها راه بررسی است.
- **افزونه‌ها، از جمله Tasks.** ببینید
  [کارت](../../cards/java.md#tier-and-extensions).

## SDK رسمی، نه LangChain4j

این مجموعه از `io.modelcontextprotocol.sdk:mcp`، SDK رسمی Java روی
فهرست [SDK](https://modelcontextprotocol.io/docs/sdk)استفاده می‌کند. LangChain4j
SDK رسمی MCP نیست و نمونهٔ LangChain4j انطباق با 2026-07-28 را نشان نمی‌دهد.
Spring AI 2.1.0 بر پایهٔ SDK رسمی ساخته شده است، اما همچنان از پروتکل
قدیمی استفاده می‌کند، مگر اینکه تنظیم کنید `protocol: MODERN`؛ ببینید
[کارت](../../cards/java.md#choose-the-library).

## تأییدنشده

- **CI نمونه.** این پوشه در `.github/samples.json`ثبت شده است و
  `python .github/scripts/samples_ci.py --run` به‌صورت محلی موفق شد (۱۹ آزمون).
  هنوز در GitHub Actions اجرا نشده است. کار Maven برای راه‌اندازی همتاها به Python روی
  runner نیاز دارد.
- **macOS و Linux.** فقط روی Windows اجرا شده است. همتاها و مهلت‌های زمانی
  به سیستم‌عامل وابسته نیستند، اما خط‌های گزارش ممکن است متفاوت باشند.
- **Spring AI `protocol: MODERN`.** این مجموعه مستقیماً از SDK استفاده می‌کند.
- **`-32022`, `-32020`و `-32021` از یک همتای واقعی.** هیچ همتای ثابتی آن‌ها را ارسال نمی‌کند
  ، بنابراین این آزمون‌ها از یک انتقال ساختگی استفاده می‌کنند.
- **خطاهای HTTP 5xx، 405، 3xx و مهلت‌های زمانی HTTP.** `Negotiator` آن‌ها را به‌عنوان یک
  اختلال (`PeerUnavailable`)در نظر می‌گیرد، اما هیچ همتای ثابتی آن‌ها را ارسال نمی‌کند؛ بنابراین هیچ آزمونی
  آن‌ها را پوشش نمی‌دهد.
- **خط نامفهوم در ردگیری.** انتقال stdio مدرن آن را حذف می‌کند
  پیش از آنکه `RecordingTransport` آن را ببیند؛ بنابراین ردگیری نمی‌تواند آن را نشان دهد.
- **`modern_peer.py`.** به SDK پایتون نیاز دارد. این مجموعه از
  کتابخانهٔ استاندارد `auth_error_peer.py` به‌همراه توکن به‌عنوان همتای مدرن استفاده می‌کند، بنابراین
  برای Python نیازی به نصب هیچ چیزی ندارید.
- **بررسی‌های دیگر Python.** `RegistrationTests` ثبت همتای یک سرور Python را
  `x-mcp-header` بررسی می‌کند و
  `test_fresh_captures_match_the_committed_traces` رونوشت‌ها را دوباره با SDK پایتون
  ضبط می‌کند. این مجموعه فقط کلاینت را بررسی می‌کند و هیچ‌یک از این دو را ندارد.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->