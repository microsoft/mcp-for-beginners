# ماتریس قابلیت‌ها: هر زبان چه چیزی را اثبات می‌کند

این درس بر اساس [مشخصات MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

این صفحه نشان می‌دهد کدام `2026-07-28` رفتارهای MCP را این دوره در هر
زبان و چگونه اثبات می‌کند. هر خانه یکی از این وضعیت‌ها را دارد:

- **آزموده‌شده**: یک آزمون در CI نمونه، رفتار را بررسی می‌کند و به دلیل
  درست شکست می‌خورد. نام آزمون در خانه آمده است.
- **پشتیبانی‌نشدن مورد انتظار**: SDK نسخهٔ تثبیت‌شده این قابلیت را ارائه نمی‌کند. این یک
  محدودیت شناخته‌شده است، نه شکست.
- **پیاده‌سازی‌نشده**: این دوره برای این جفت، نمونه‌ای ندارد. دلیل آن در خانه
  آمده است.
- **تأییدنشده**: نمونه یا قطعه‌کدی وجود دارد، اما هیچ آزمونی در این مخزن
  این رفتار را اجرا نمی‌کند. دلیل آن در خانه آمده است.

Go فقط ستون مرجع است. این دوره مسیر آموزشی Go ندارد، بنابراین هیچ خانهٔ Go
ارزیابی نشده است. یادداشت‌های مرجع [Go و Ruby](cards/reference-go-ruby.md).

آخرین بررسی در 2026-12-05 بر اساس نسخه‌های تثبیت‌شده در [AGENTS.md](../../AGENTS.md):
Python `mcp` 2.3.0، TypeScript 2.4.0 با آداپتور Node 2.1.2، C# 2.4.1، Java
2.2.0 و Rust `rmcp` 3.12.1. همهٔ خانه‌های «آزموده‌شده» در اجرای CI نمونهٔ محلی
در 2026-12-04 و 2026-12-05 قبول شدند.

> [!IMPORTANT]
> این ماتریس تضمینی برای همهٔ خانه‌ها نمی‌دهد. API مدرن Java 2.2.0 از Tasks
> پشتیبانی نمی‌کند، دو نقطهٔ پایانی میزبانی‌شدهٔ Foundry نسخهٔ سیم را تأیید نمی‌کنند و
> این دوره ماژول Go ندارد. این صفحه را فقط بر اساس یک نسخهٔ پایدار برچسب‌خوردهٔ
> MCP دوباره مبناگذاری کنید.

## پروتکل اصلی

| رفتار | Python | TypeScript | C# | Java | Rust | Go (مرجع) |
| --- | --- | --- | --- | --- | --- | --- |
| رونوشت سیم مشترکِ نه‌مرحله‌ای: شناسایی، `_meta`, `-32022`, `tools/list` به‌عنوان نخستین درخواست مدرن، هویت اختیاری | آزموده‌شده: [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py) بر اساس `solution/python` | آزموده‌شده: `npm test` اجرا می‌شود `test_transcript.py` بر اساس `solution/typescript` | آزموده‌شده: `test_transcript.py` بر اساس `solution/dotnet` | آزموده‌شده: `test_transcript.py` بر اساس `solution/java` | آزموده‌شده: `test_transcript.py` بر اساس `solution/rust` | فقط مرجع |
| دسته‌های بدون حالت که در میان نسخه‌های تکثیرشده به فراخواننده مقید هستند (M1) | آزموده‌شده: [`17 test_protocol.py`](../../../../03-GettingStarted/17-stateless-core/test_protocol.py) `test_http_two_replicas_and_boundaries` | آزموده‌شده: همان اسکریپت از طریق `npm test` | آزموده‌شده: همان اسکریپت بر اساس `solution/dotnet` | آزموده‌شده: `StatelessServerTest.handleIsBoundToTheCallerAcrossReplicas` | آزموده‌شده: `tests/wire.rs` `http_gateway_spreads_calls_and_binds_handles_to_callers` | فقط مرجع |
| بررسی نسخه برای هر درخواست روی stdio (M2) | آزموده‌شده: `17 test_protocol.py` | آزموده‌شده، با راه‌حل جایگزینِ برچسب‌خورده: SDK 2.4.0 `serveStdio` فقط نخستین درخواست را بررسی می‌کند. ببینید [کارت TypeScript](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening). | آزموده‌شده: `17 test_protocol.py` | آزموده‌شده: `17 test_protocol.py` | آزموده‌شده: `17 test_protocol.py` | فقط مرجع |
| کلاینت SDK نسخه را تثبیت می‌کند (`ProtocolVersion`، خروجی ساخت‌یافتهٔ تهی‌پذیر، محتوای حاشیه‌نویسی‌شده) | آزموده‌شده: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | آزموده‌شده: [`protocol.test.mjs`](../../../../03-GettingStarted/tests/javascript/protocol.test.mjs) | آزموده‌شده: [`SdkContractSmoke.cs`](../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) `ProtocolVersionPinAsync`, `NullableStructuredOutputAsync`, `AnnotatedContentAsync` | تأییدنشده: کارت Java کلاینت مدرن را نشان می‌دهد، اما فقط سرور و کلاینت URL آزمون دارند | آزموده‌شده: `tests/wire.rs` `stdio_client_discovers_and_completes_the_flow` | فقط مرجع |
| بازگشت به همتای قدیمی، محافظت در برابر تنزل خاموش، پشتیبانی‌نشدن در برابر شکست (درس 3.20) | آزموده‌شده: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py)، ۲۵ آزمون، از جمله بررسی‌های شواهد راه دورِ تاریخ‌دار | آزموده‌شده: [`solution/typescript`](solution/typescript/README.md), 30 `node --test` مورد، از جمله خطای مجوزی که هرگز باعث تنزل نمی‌شود و یک مورد معیوب `structuredContent` | آزموده‌شده: [`solution/csharp`](solution/csharp/README.md) `SelfTest.cs`، ۷ بررسی؛ SDK در صورت خطای کاوش stdio بازگشت انجام می‌دهد، `-32010` بنابراین پوشش آزمایشگاهی آن را رد می‌کند | آزموده‌شده: [`solution/java`](solution/java/README.md)، ۱۹ آزمون JUnit روی API مدرن SDK 2.2.0؛ بازگشت خودکار وجود ندارد، بنابراین تنزل صریحاً با انتخاب کاربر انجام می‌شود و کلاینت سخت‌گیر با خطا متوقف می‌شود | آزموده‌شده: [`solution/rust`](solution/rust/README.md), 13 `cargo test` مورد؛ `Discover` رد می‌کند `-32010`, `Auto` بازگشت انجام می‌دهد | فقط مرجع |
| انطباق بالادستی، `0.2.0-alpha.12` در `c37eec8` | آزموده‌شده: ۳۲ سناریوی الزامی کلاینت SDK و کنترل‌های منفی برای هر دو نقش در [`conformance.yml`](../../../../.github/workflows/conformance.yml). نمونهٔ مرجع ۳۷ مورد را می‌گذراند/۳۷ سناریوی الزامی سرور بدون خط مبنا؛ این گواهی برای سرور سبد مرجع محسوب نمی‌شود، زیرا همچنان ۲۹ بررسی با برچسب `not implemented in lesson scope`. [یک شبیه‌ساز در آزمون کلاینت صراحتاً قدیمی است](../../.github/conformance/README.md#sdk-client-and-negative-client) | پیاده‌سازی‌نشده: بنا به طراحی، یک زبان مرجع | پیاده‌سازی‌نشده: بنا به طراحی، یک زبان مرجع | پیاده‌سازی‌نشده: بنا به طراحی، یک زبان مرجع | پیاده‌سازی‌نشده: بنا به طراحی، یک زبان مرجع | فقط مرجع |

## الگوهای تعاملی

| رفتار | Python | TypeScript | C# | Java | Rust | Go (مرجع) |
| --- | --- | --- | --- | --- | --- | --- |
| MRTR `input_required`، شناسهٔ درخواست تازه، حالت مقیدِ مبهم (M7) | آزموده‌شده: [`18 test_protocol.py`](../../../../03-GettingStarted/18-multi-round-trip/test_protocol.py) | آزموده‌شده: `npm test` اجرا می‌شود `18 test_protocol.py` | آزموده‌شده: `18 test_protocol.py` بر اساس `solution/dotnet` | پیاده‌سازی‌نشده: نمونهٔ Java 3.18 فقط کلاینتِ حالت URL است | پیاده‌سازی‌نشده: نمونهٔ Rust 3.18 وجود ندارد؛ [کارت Rust](cards/rust.md) نوع‌های پاسخ آگاه از MRTR را نام می‌برد | فقط مرجع |
| نامشخص `resultType` رد می‌شود؛ نبودن آن فقط برای همتاهای قدیمی‌تر به‌معنای کامل‌بودن است (M8) | آزموده‌شده: [`test_result_type.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | پیاده‌سازی‌نشده | پیاده‌سازی‌نشده | آزموده‌شده: [`parity_check.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/java/parity_check.py) یکی را بازنویسی می‌کند `resultType` | پیاده‌سازی‌نشده | فقط مرجع |
| درخواست اطلاعات در حالت URL: مقصد دقیق، رضایت، بدون پیش‌واکشی، تلاش مجدد برای تعیین نتیجه (m11) | آزموده‌شده: [`test_url_mode.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | پیاده‌سازی‌نشده | پیاده‌سازی‌نشده | آزموده‌شده (هم‌ارزی کلاینت): `UrlClientTest` و `parity_check.py` | پیاده‌سازی‌نشده | فقط مرجع |
| `subscriptions/listen`: تأیید، فیلتر، گوش‌دادن دوباره، بدون بازپخش؛ پیشرفت در جریان فراخوانی (M4، M9) | آزموده‌شده: [`test_subscriptions.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | پیاده‌سازی‌نشده: شرح تکلیف TS یا Python را می‌خواهد | پیاده‌سازی‌نشده | پیاده‌سازی‌نشده | پیاده‌سازی‌نشده | فقط مرجع |
| حافظهٔ نهان خصوصی در میان زمینه‌های مجوزدهی؛ `listChanged` یک‌بار نامعتبر می‌شود (m5) | آزموده‌شده: [`test_caching.py`](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) | آزموده‌شده: [`cache.test.ts`](../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | پیاده‌سازی‌نشده | پیاده‌سازی‌نشده | پیاده‌سازی‌نشده | فقط مرجع |

## افزونه‌ها

| رفتار | Python | TypeScript | C# | Java | Rust | Go (مرجع) |
| --- | --- | --- | --- | --- | --- | --- |
| MCP Apps (پایدار) با جایگزین متنی | پیاده‌سازی‌نشده | آزموده‌شده: [`server.test.mjs`](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) | پیاده‌سازی‌نشده | پیاده‌سازی‌نشده | پیاده‌سازی‌نشده | فقط مرجع |
| Tasks (بتا): انتخابی، نظرسنجی، `tasks/update`، لغو، اتصال به فراخواننده، راه‌اندازی مجدد (M6) | آزموده‌شده: [`test_tasks.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) | پیاده‌سازی‌نشده | آزموده‌شده: [`SelfTest.cs`](../../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) با `ModelContextProtocol.Extensions.Tasks` | پشتیبانی‌نشدن مورد انتظار: API مدرن Java SDK 2.2.0 از Tasks پشتیبانی نمی‌کند | پیاده‌سازی‌نشده | فقط مرجع |
| مذاکره دربارهٔ افزونه، با افزونه و بدون آن (m1) | آزموده‌شده: `test_tasks.py` `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task`; [`test_events.py`](../../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) `test_core_is_unchanged_when_the_extension_is_not_offered` | پیاده‌سازی‌نشده | آزموده‌شده: `SelfTest.cs` | پشتیبانی‌نشدن مورد انتظار: هیچ افزونه‌ای در Java آزمایش نمی‌شود | پیاده‌سازی‌نشده | فقط مرجع |
| رویدادها (بتا) اختیاری | آزموده‌شده: `test_events.py` | پیاده‌سازی‌نشده | پیاده‌سازی‌نشده | پیاده‌سازی‌نشده | پیاده‌سازی‌نشده | فقط مرجع |
| مجوزدهی مدیریت‌شدهٔ سازمانی و اعتبارنامه‌های کلاینت (پایدار) | آزموده‌شده: [`test_enterprise_auth.py`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | آزموده‌شده: [`enterprise-auth.test.ts`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/test/enterprise-auth.test.ts)، فقط قرارداد اصلی | پیاده‌سازی‌نشده | پیاده‌سازی‌نشده | پیاده‌سازی‌نشده | فقط مرجع |

## انتقال، درگاه و مجوزدهی

| رفتار | Python | TypeScript | C# | Java | Rust | Go (مرجع) |
| --- | --- | --- | --- | --- | --- | --- |
| `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*` با بدنه مطابقت داشته باشند؛ `400` با `-32020` (m4) | آزموده‌شده: [`test_gateway.py`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) | آزموده‌شده: [`gateway.test.ts`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | پیاده‌سازی‌نشده | پیاده‌سازی‌نشده | پیاده‌سازی‌نشده | فقط مرجع |
| سرآیندهای پیش‌نگری‌شده هرگز مجوز نمی‌دهند؛ رد دامنه و ارتقای سطح | آزموده‌شده: `test_gateway.py` | آزموده‌شده: `gateway.test.ts` | پیاده‌سازی‌نشده | پیاده‌سازی‌نشده | پیاده‌سازی‌نشده | فقط مرجع |
| زمینهٔ ردیابی W3C در سراسر مسیر (m2) | آزموده‌شده: `test_gateway.py`; [`test_two_replicas.py`](../../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | آزموده‌شده: `gateway.test.ts` | پیاده‌سازی‌نشده | پیاده‌سازی‌نشده | پیاده‌سازی‌نشده | فقط مرجع |
| RFC 9207 `iss` بررسی پیش از درخواست توکن (m7) | آزموده‌شده: `test_gateway.py` آزمون‌های ارتقای سطح؛ `test_enterprise_auth.py` | آزموده‌شده: [`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts); `enterprise-auth.test.ts` `rejects an iss mismatch before any token request` | پیاده‌سازی‌نشده | پیاده‌سازی‌نشده | پیاده‌سازی‌نشده | فقط مرجع |
| ابتدا CIMD، و DCR به‌عنوان راه‌حل جایگزین برای سازگاری (D4، m8) | آزموده‌شده: `test_enterprise_auth.py` آزمون‌های ثبت | آزموده‌شده: [`registration.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/registration.test.ts), [`dcr.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/dcr.test.ts) | پیاده‌سازی‌نشده | پیاده‌سازی‌نشده | پیاده‌سازی‌نشده | فقط مرجع |

## مشاهدات راه دور

در **2026-12-05 ساعت 01:47 به وقت UTC**, Python `mcp==2.3.0` نقطهٔ پایانی عمومی Microsoft
Learn را مشاهده کرد. [گرفتن‌های ثبت‌شده و بازتولید](remote-observations/README.md)
کاوشگر مدرن ناموفق را از اتصال قدیمی‌ای که صراحتاً انتخاب شده جدا می‌کنند.

| رفتار راه دور | شواهد و وضعیت |
| --- | --- |
| ژوئیه `server/discover` | پشتیبانی‌نشدن مشاهده‌شده: HTTP 200 حاوی `-32601`. کلاینت سخت‌گیر از تنزل امتناع کرد؛ پشتیبانی ژوئیه اثبات نشد. |
| راه‌اندازی اولیه و فهرست‌کردن کاتالوگ قدیمی | مشاهده‌شده: اتصال جداگانه‌ای با موفقیت مذاکره کرد **2025-06-18** و سه ابزار عمومی را فهرست کرد. هیچ ابزاری فراخوانی نشد. |
| مجوزدهی، اشتراک‌ها، افزونه‌ها و اجرای ابزار | تأییدنشده: فقط فراداده؛ قابلیت‌های اعلام‌شده آزمایش نشدند. |
| نقطه‌های پایانی میزبانی‌شدهٔ Foundry Toolbox | تأییدنشده: از نقطهٔ پایانی پروژه یا اعتبارنامه استفاده نشد. [3.16](../16-foundry-toolbox/README.md) و [جعبه‌ابزار Foundry نسخهٔ 5.x](../../05-AdvancedTopics/mcp-foundry-toolbox/README.md) ملاحظات خود را حفظ می‌کنند؛ کلاینت‌هایشان در CI از نمونه‌های محلی استفاده می‌کنند. |
| Inspector، VS Code و دیگر میزبان‌های تعاملی | با این مشاهده تأیید نشد: این مشاهده از کلاینت SDK پایتون استفاده می‌کند، نه آن میزبان‌ها. |

محلی `RemoteObservationTests` این بررسی‌ها این ضبط‌ها را بدون اتصال به
Microsoft Learn، از جمله یک گزارهٔ منفی که پشتیبانی در ژوئیه را ثابت نمی‌کند
پشتیبانی&#46; یک endpoint میزبانی‌شده می‌تواند مستقل از SDK خود یا این اسنپ‌شات‌ها تغییر کند؛ یک مشاهده را به تضمین پروتکل تبدیل نکنید&#46;
&#35;&#35;

## نحوهٔ به‌روزرسانی این صفحه

1. یک سلول را فقط با آزمونی اضافه یا تغییر دهید که CI نمونه اجرا می‌کند، یا با ذکر یک دلیلِ
   UNVERIFIED&#46;
2. تاریخ و نسخه‌های ثابت SDKهایی را که بررسی کرده‌اید ثبت کنید&#46;
3. اگر یک SDK قابلیتی اضافه کند که **انتظار می‌رفت پشتیبانی‌نشده باشد**, سلول را تغییر دهید
   فقط پس از موفقیت‌آمیز بودن یک آزمون&#46;

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->