# هستهٔ بدون حالت با Java

> این درس مبتنی است بر [مشخصات MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

کشف، فرادادهٔ هر درخواست، handleهای صریح و
احراز هویت بین replicaها با SDK رسمی MCP برای Java. بخوانید
[درس و هشدار هویت صرفاً محلی](../../README.md) پیش از اجرای حالت HTTP
.

این انتقال فقط از API مدرن SDK استفاده می‌کند، `io.modelcontextprotocol.modern`. این
از بستهٔ قدیمی `io.modelcontextprotocol.server` و
`io.modelcontextprotocol.client` استفاده نمی‌کند و Spring هم به‌کار نمی‌برد. مانند راهکارهای Python،
TypeScript و C# است و همان آزمون‌های مستقل از زبان را با موفقیت می‌گذراند.

## پیش‌نیازها و راه‌اندازی

از Eclipse Temurin JDK 25.0.5.1+2، Apache Maven 3.9.x و Python 3.13.17 برای
اجراکننده‌های آزمون کتابخانهٔ استاندارد استفاده کنید. در این پوشه:

```powershell
mvn -B -ntp clean verify
```

این کد با `--release 25`کامپایل می‌شود، سه آزمون JUnit را اجرا می‌کند و دو فایل jar قابل اجرا می‌سازد:
فایل‌های jar قابل اجرا: `target\server.jar` و `target\client.jar`. در کامپایل،
هشدارها به‌عنوان خطا در نظر گرفته می‌شوند.

نسخه‌های ثابت‌شده عبارت‌اند از:

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` به‌علاوهٔ نگاشت‌گر JSON از Jackson 3
  نگاشت‌گر).
- `tomcat-embed-core` 11.0.29، محفظهٔ servlet که SDK را اجرا می‌کند
  `HttpServletMcpTransport`.
- `slf4j-simple` 2.0.20 که گزارش‌ها را در stderr می‌نویسد تا STDIO پاک بماند.
- JUnit 6.1.3.

خود SDK وابستگی `reactor-core` 3.9.0-RC1 را می‌آورد؛ این همان نسخه‌ای است که
`mcp-core` 2.2.0 اعلام می‌کند. این نمونه آن را بازنویسی نمی‌کند.

فایل‌های منبع در `src\main\java\com\microsoft\mcp\sample\stateless\`:

- `BasketTools.java` قرار دارند و شامل دو ابزار و مخزن مشترک سبد هستند:
  handleهایی که سرور صادر می‌کند و به فراخواننده مقید هستند، انقضای ۳۰۰ثانیه‌ای و
  محدودیت ۱۰۰ سبد.
- `StatelessServer.java` یک SDK را اجرا می‌کند `McpServer` روی STDIO؛ یا با `--http`
  دو replica از Tomcat را پشت یک gateway اجرا می‌کند.
- `LocalBoundary.java` یک فیلتر servlet با بررسی‌های Origin، Host و
  توکن آموزشی است. این فیلتر فراخواننده را از طریق زمینهٔ انتقال
  به SDK می‌رساند.
- `Gateway.java` یک gateway چرخشی HTTP است که یک سرآیند `X-Replica` را
  به هر پاسخ اضافه می‌کند.
- `StatelessClient.java` کلاینت SDK است: کشف، یک
  بررسی نسخهٔ پشتیبانی‌نشده، راهنمای کش و handleای که روی replica دیگری ادامه می‌یابد.

## اجرا

```powershell
java -jar target\client.jar
```

کلاینت `target\server.jar` را از طریق STDIO اجرا می‌کند و این را چاپ می‌کند:

```text
Discovered 2026-07-28: complete
Unsupported version rejected: -32022
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

کلاینت نسخهٔ بازنگری را ثابت می‌کند و کشف واقعی انجام می‌دهد، بدون استفاده از
مسیر جایگزین قدیمی.

برای HTTP، این سرور را در حال اجرا نگه دارید:

```powershell
java -jar target\server.jar --http
```

این را چاپ می‌کند `{"url":"http://127.0.0.1:8017/mcp"}`. از `--port 0` برای انتخاب یک
درگاه آزاد استفاده کنید. در ترمینال دیگری:

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

انتظار می‌رود `Created on A; continued on B` (یا `B` و سپس `A`) و
`Documents: guide`. سرور را با Ctrl+C متوقف کنید.

## تأیید

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
$inspector = "@modelcontextprotocol/inspector@2.18.0"
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/list java -jar target\server.jar
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/call --tool-name create_basket java -jar target\server.jar
```

انتظار می‌رود:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **آزمون پروتکل:** پنج آزمون موفق.
- **آزمون رونوشت:** یک آزمون موفق که هر ۹ گام
  رونوشت مشترک روی سیم را بازپخش می‌کند.
- **بازرس:** دو ابزار را به‌ترتیب فهرست می‌کند: `create_basket` و سپس
  `add_document`.

آزمون‌ها سرورهای خودشان را راه‌اندازی و متوقف می‌کنند. منشأ API و محدودیت‌های
شواهد در [درس](../../README.md#inspector-and-source-provenance).

## SDK جاوا در اینجا چه می‌کند و چه نمی‌کند

SDK هستهٔ پروتکل را مدیریت می‌کند. این نمونه برای موارد زیر به آن متکی است:

- `server/discover` و پاکت `_meta` هر درخواست. درخواستی که
  `_meta` نداشته باشد، خطای Invalid Params می‌گیرد (`-32602`). نسخه‌ای که پشتیبانی نمی‌شود، خطای
  `-32022`می‌گیرد و نسخه‌های پشتیبانی‌شده در آن فهرست شده‌اند `data.supported`.
- راهنمای کش. `ToolsFeature.ofSync` به‌طور پیش‌فرض `tools/list` روی `ttlMs=0` و
  `cacheScope=private`قرار می‌گیرند. مخزن ابزارها را به‌ترتیب ثابتی برمی‌گرداند.
- بررسی اینکه سرآیندهای `Mcp-Method` و `Mcp-Name` با بدنه مطابقت داشته باشند؛ در صورت
  `-32020` ناهمخوانی، خطا می‌دهد.
- اعتبارسنجی آرگومان‌های ابزار و نتایج ساختاریافته در برابر طرح‌واره‌های ورودی
  و خروجی هر ابزار.
- بررسی سرآیند Host از طریق `DefaultServerTransportSecurityValidator`.
- در HTTP، سرآیند نشست وجود ندارد. هر درخواست جداگانه پردازش می‌شود، بنابراین
  gateway می‌تواند آن را به هر یک از replicaها بفرستد.

نمونه خودش چند مورد را اضافه می‌کند و برخی بخش‌ها پیاده‌سازی نشده‌اند:

- **اعتبارسنجی Origin.** این درس فقط `http` Originهای مربوط به
  `localhost` یا `127.0.0.1`را می‌پذیرد؛ Originهای خالی و غیرمحلی پاسخ 403 می‌گیرند.
- **هویت فراخواننده.** نگاشت توکن bearer به فراخواننده، کد نمونه است و
  فقط دو توکن آموزشی محلیِ مستندشده را می‌پذیرد. SDK یک
  `contextExtractor` hook فراهم می‌کند که فراخواننده را به ابزارها می‌رساند. در STDIO،
  سرآیندی وجود ندارد؛ بنابراین فراخواننده `local-process`.
- **بررسی نسخهٔ پشتیبانی‌نشده.** کلاینت SDK همیشه نسخهٔ پروتکل خودش را
  ارسال می‌کند. کلاینت پاکت درخواست `1900-01-01` را دستی می‌سازد و
  آن را از طریق متد `exchange` انتقال SDK می‌فرستد.
- **Replicaها و gateway.** هر دو replica در یک JVM اجرا می‌شوند و مخزن سبد
  و کلیدی را که وضعیت درخواست چندمرحله‌ای را رمزگذاری می‌کند، به اشتراک می‌گذارند. مجموعه‌ای از
  فرایندهای جداگانه به پایگاه داده و کلید مشترکِ پیکربندی‌شده نیاز دارد. این
  gateway کد نمونه است و بخشی از SDK نیست.
- **آزمایش نشده.** درخواست‌های چندمرحله‌ای (`input_required`),
  `subscriptions/listen`و منابع توسط SDK پشتیبانی می‌شوند، اما در این درس استفاده نشده‌اند
  و بنابراین آزمون‌ها آن‌ها را بررسی نمی‌کنند.
- **پشتیبانی نمی‌شود.** افزونهٔ Tasks در Java SDK 2.2.0 پشتیبانی نمی‌شود
  ([سرور](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported),
  [کلاینت](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  این نمونه ادعایی دربارهٔ پشتیبانی از افزونه‌ها ندارد.
- **پایداری API.** ممکن است API مدرن تا نسخهٔ 3.0 در نسخه‌های فرعی تغییر کند.
- **پوشه‌های موقت.** Tomcat پوشه‌های موقت خالی‌ای در زیر
  `%TEMP%\mcp-for-beginners-17-java`ایجاد می‌کند. پس از اجرا می‌توانید آن‌ها را حذف کنید.

## تغییرات در مهاجرت

این‌ها تغییرات نسبت به سرور جاوایی هستند که برای بازنگری 2025-11-25 نوشته شده است.
منابع:
[یادداشت‌های انتشار Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0),
[تغییرات](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md),
[سرور MCP (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md),
[کلاینت MCP (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md),
و [تغییرات مشخصات](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
برای تغییرات API در شاخهٔ 2.x، ببینید
[MIGRATION-2.0.md](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **انتخاب API.** سروری از دورهٔ 2025-11-25 از API قدیمیِ
  `io.modelcontextprotocol.server.McpServer`استفاده می‌کند. این سرور از
  `io.modelcontextprotocol.modern.server.McpServer`استفاده می‌کند. پروتکل را با
  انتخاب بسته برمی‌گزینید؛ چیزی به‌طور خودکار تغییر نمی‌کند.
- **دست‌دهی.** مبادلهٔ `initialize` و `notifications/initialized` حذف شده است. سرور مدرن
  را با خطای نسخهٔ پشتیبانی‌نشده رد می‌کند `initialize` . کلاینت‌ها فراخوانی می‌کنند
  ، یا مستقیماً درخواستی می‌فرستند. `server/discover`قابلیت‌ها و نسخه
- **این موارد یک‌بار برای هر اتصال مذاکره می‌شدند. اکنون.** هر درخواست آن‌ها را در
  خود دارد `_meta`
  (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities`و
  `clientInfo`).
- **نشست‌ها.** دیگر سرآیند `Mcp-Session-Id` وضعیت وابسته به هر نشست وجود ندارد.
  سرور هیچ سرآیند نشستی نمی‌فرستد. وضعیت در handleهایی ذخیره می‌شود که سرور صادر می‌کند
  و به فراخواننده مقید هستند.
- **سرآیندهای HTTP.** کلاینت‌ها `Mcp-Method` و `Mcp-Name`را می‌فرستند و سرور
  آن‌ها را با بدنه تطبیق می‌دهد.
- **فهرست‌ها.** مشخصاتی که روی سرور ثبت می‌شدند، با
  مخزن‌هایی که خودتان پیاده‌سازی می‌کنید، مانند `McpSyncToolRepository`جایگزین شده‌اند؛ این مخزن‌ها راهنمای
  کش دارند.
- **درخواست‌های سرور به کلاینت.** نمونه‌گیری، درخواست اطلاعات، ریشه‌ها و ping با
  جایگزین شده‌اند `input_required` نتایج. ریشه‌ها، نمونه‌گیری و ثبت گزارش منسوخ شده‌اند.
  منسوخ شده‌اند.

گزینهٔ بدون حالت قدیمی (`McpStatelessSyncServer` با
`HttpServletStatelessServerTransport`) پروتکل 2026-07-28 نیست. این گزینه همچنان
با 2025-11-25 و بازنگری‌های پیشین صحبت می‌کند. یادداشت‌های انتشار 2.2.0 می‌گویند بستهٔ مدرن
وجود دارد «تا این پروتکل «مدرن و بدون حالت» را از پیاده‌سازی
«قدیمی و بدون حالت» متمایز کند». اگر از Spring AI 2.1.0 استفاده می‌کنید، حالت
`MODERN` را صریحاً انتخاب کنید؛ پیش‌فرض قدیمی باعث انطباق سرور نمی‌شود
2026-07-28.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->