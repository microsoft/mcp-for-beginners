# کارت مهاجرت جاوا

> این درس برای [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

از این کارت برای انتقال همتای MCP جاوا از بازنگری 2025-11-25 به
2026-07-28 استفاده کنید. این کارت فقط هم‌ارزی قابلیت‌های اصلی را پوشش می‌دهد و تمرین‌های افزونه‌ای ندارد.

## انتخاب کتابخانه

- **SDK رسمی.** از MCP Java SDK 2.2.0 استفاده کنید (`io.modelcontextprotocol.sdk:mcp`).
  API مربوط به 2026-07-28 در `io.modelcontextprotocol.modern.server` (مدخل
  نقطه `McpServer`) و `io.modelcontextprotocol.modern.client` (نقطهٔ ورودی
  `McpClient`)است. بسته‌های قدیمی `io.modelcontextprotocol.server` و
  `io.modelcontextprotocol.client` بدون تغییر مانده‌اند و همچنان با
  بازنگری‌های قدیمی‌تر کار می‌کنند. نسخهٔ پروتکل را با انتخاب بسته تعیین می‌کنید. به
  [یادداشت‌های انتشار نسخهٔ 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  و
  [راهنمای سرور مدرن](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** پروتکل مدرن را صریحاً انتخاب کنید. بدون تنظیم
  ، سرور یا اتصال همچنان از پروتکل قدیمی استفاده می‌کند:
  - سرور: `spring.ai.mcp.server.protocol=MODERN`ببینید
    [MCP 2026-07-28 («مدرن») سرورها](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - کلاینت: تنظیم کنید `protocol: MODERN` در هر
    `spring.ai.mcp.client.streamable-http.connections.<name>` مدخل. ببینید
    [MCP 2026-07-28 («مدرن») اتصال‌ها](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** SDK رسمی MCP نیست. فهرست
  [SDKها](https://modelcontextprotocol.io/docs/sdk) موارد
  `modelcontextprotocol/java-sdk` جاوا را نام می‌برد. نمونهٔ LangChain4j نشان‌دهندهٔ انطباق با
  2026-07-28 نیست.

## stateless قدیمی با stateless جولای یکی نیست

سرور بی‌حالت قدیمی SDK (`McpStatelessSyncServer` با
`HttpServletStatelessServerTransport`) پروتکل 2025-11-25 و بازنگری‌های پیش از آن را پشتیبانی می‌کند
اجرای آن بدون نشست، آن را به سرور 2026-07-28 تبدیل نمی‌کند.
یادداشت‌های انتشار نسخهٔ 2.2.0 می‌گویند پروتکل جدید در بستهٔ جداگانه‌ای قرار گرفته است «تا
این پروتکل «مدرنِ بی‌حالت» از پیاده‌سازی «قدیمیِ بی‌حالت»
متمایز شود».

## چه چیزی تغییر می‌کند

- دیگر نیازی به دست‌دهی نیست. سرور مدرن درخواستِ `initialize` را با خطای نسخهٔ پشتیبانی‌نشده رد می‌کند. کلاینت‌ها `initialize`
  را فراخوانی می‌کنند، یا `server/discover`درخواستی را مستقیماً ارسال می‌کنند.
  هر درخواست نسخهٔ پروتکل، قابلیت‌های کلاینت و اطلاعات کلاینت را
- در
  می‌فرستد. نبود پوشش درخواست باعث خطای Invalid Params می‌شود `_meta`، و نسخهٔ (`-32602`)پشتیبانی‌نشده باعث خطای
  می‌شود. `-32022`.
- دیگر `Mcp-Session-Id` سربرگی وجود ندارد. وضعیت در شناسه‌هایی نگهداری می‌شود که سرور صادر می‌کند
  و به فراخواننده وابسته‌اند.
- کلاینت‌های HTTP این موارد را ارسال می‌کنند: `Mcp-Method` و `Mcp-Name`؛ سرور هم آن‌ها را بررسی می‌کند
  در برابر بدنهٔ درخواست (`-32020` و در صورت مغایرت).
- درخواست‌های آغازشده از سوی سرور با درخواست‌های چندمرحله‌ای جایگزین می‌شوند: سرور نتیجه‌ای را همراه با
  برمی‌گرداند. ریشه‌ها، `resultType: "input_required"`نمونه‌برداری و ثبت گزارش
  منسوخ شده‌اند
  [به](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  تغییرنگار
  [مراجعه کنید](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## رده و افزونه‌ها

جاوا در ردهٔ ۲ در [فهرست SDKها](https://modelcontextprotocol.io/docs/sdk).
صفحهٔ [رده‌بندی SDKها](https://modelcontextprotocol.io/community/sdk-tiers) می‌گوید
SDKهای ردهٔ ۲ «به‌طور فعال نگهداری می‌شوند و برای پشتیبانی کامل از مشخصات تلاش می‌کنند».
هیچ رده‌ای پشتیبانی از افزونه‌ها را تضمین نمی‌کند: همان صفحه می‌گوید
افزونه‌های پروتکل مانند Tasks «برای هیچ‌یک از رده‌ها الزامی نیستند». Java SDK
2.2.0، Tasks را در بخش «هنوز پشتیبانی نمی‌شود» برای
[سرور](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
ذکر می‌کند و عبارت «افزونه‌ها، از جمله Tasks» را برای
[کلاینت](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
آورده است. بر اساس این کارت، پشتیبانی Java از افزونه‌ها را ادعا نکنید.

## اجرای بررسی هم‌ارزی

درگاه جاوای درس اصلیِ
[هستهٔ بی‌حالت](../../17-stateless-core/solution/java/README.md) همان آزمون‌های مستقل از زبان را اجرا می‌کند که در راهکارهای پایتون، تایپ‌اسکریپت و C اجرا می‌شوند.
راهکارها.# از Temurin JDK 25.0.5.1+2، Maven 3.9.x و Python 3.13.17 استفاده کنید. از
انتظار می‌رود:
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

Maven:

- **آزمون پروتکل:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **و:** `Ran 5 tests` آزمون رونوشت `OK`.
- **و:** `Ran 1 test` را اجرا کنید. آزمون هر ۹ مرحله را `OK`از رونوشت سیمی مشترک بازپخش می‌کند.
  این بررسی‌ها کشف، پوشش درخواست و خطاهای نسخه در هر درخواست،

راهنمایی‌های حافظهٔ نهان با ترتیب ثابت ابزارها و شناسه‌ای وابسته به فراخواننده را در دو نسخهٔ تکراری پوشش می‌دهند. این آزمون‌ها درخواست‌های چندمرحله‌ای،
منابع یا هیچ افزونه‌ای را پوشش نمی‌دهند.
، منابع یا هیچ افزونه‌ای را پوشش نمی‌دهند.
`subscriptions/listen`اجرای تمرین همتای قدیمی

## نسخهٔ

تمرین همتای قدیمی جاوا [کلاینت‌های مدرن و قدیمی SDK 2.2.0 را به همان همتاهای ثابت پایتونیِ راهکار پایتون](../solution/java/README.md) متصل می‌کند و سیم را بررسی می‌کند. از همان JDK و Maven و Python 3.10 یا
نسخه‌های جدیدتر استفاده کنید، همان‌طور که در
آمده است. از
انتظار می‌رود `python`: آزمون‌ها
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

این موارد را دربارهٔ SDK 2.2.0 مشاهده کردند: `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`بازگشت خودکار وجود ندارد
کلاینت مدرن هرگز

- **را نمی‌فرستد و کلاینت قدیمی همیشه آن را می‌فرستد. انتخاب بسته یعنی.** انتخاب دوره؛ بنابراین راهکار فقط در صورت انتخاب شما به نسخهٔ قدیمی برمی‌گردد.
  `initialize`کلاینت مدرن به‌تنهایی کاوش نمی‌کند
  ابتدا
- **را فراخوانی کنید..** بدون آن، یک `discover()` به همتای 2025-11-25 بدون هیچ خطایی موفق می‌شود،
  چون کلاینت نبودِ `tools/call` را کامل تلقی می‌کند. فقط یک
  ردیابی این مورد را تشخیص می‌دهد. `resultType` کلاینت مدرن اعتبارسنجی نمی‌کند
  در برابر
- **. راهکار با استفاده از `structuredContent`** متعلق به SDK اعتبارسنجی می‌کند. کلاینت قدیمی فقط وقتی اعتبارسنجی می‌کند که فراخوانی کنید
  `outputSchema`خطاهای HTTP 401 و 403 به‌صورت
  `JsonSchemaValidator`همراه با وضعیت،
  `enableCallToolSchemaCaching(true)`.
- **سربرگ‌ها و بدنه دریافت می‌شوند، بنابراین چالش حفظ می‌شود. راهکار `McpHttpStatusException`** پس از آن‌ها هرگز
  ارسال نمی‌کند. `WWW-Authenticate` این
  پس از آن‌ها `initialize` را نمی‌فرستد.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->