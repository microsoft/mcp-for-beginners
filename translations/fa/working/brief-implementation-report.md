# گزارش شکاف تولید: گزارش پیاده‌سازی

این درس، [مشخصات MCP مورخ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**تاریخ گزارش:** 2026-12-05.
**خلاصه:** «MCP برای مبتدیان: چرا دورهٔ فعلی برای تولید کافی نیست»،
ممیزی‌شده `063e064` بر اساس بازبینی پایدار 2026-07-28.
**مبنای شاخه:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**دامنه:** منابع انگلیسی در ماژول‌های 00–12، اسناد ریشه و CI. هیچ فایلی در
`translations/` یا `translated_images/` ویرایش نشد.

> [!NOTE]
> این گزارش جایگزین گزاره‌های شکافِ باز در
> [فهرست مهاجرت مورخ 2026-07-28](mcp-2026-07-28-migration.md) در مواردی که این دو
> با هم اختلاف دارند، می‌شود. آن فهرست بدون تغییر، به‌عنوان سابقهٔ ممیزی تاریخ‌دار نگه داشته شده است.

## نحوهٔ خواندن نتایج

**دروازهٔ کلاینت/سرور اکنون پیاده‌سازی شده است.** تطبیق برنامه
در 5 دسامبر نشان داد که دروازهٔ اصلی فقط سرورها را آزمایش می‌کرد. پیگیری
هر 32 سناریوی الزامی کلاینت بالادستی و یک کلاینت منفی را اضافه می‌کند، همراه با
شواهد نگه‌داری‌شده. 36 ردیف ماتریس طبق معیارهای/ثابت
زیر OK هستند، اما این گواهی آمادگی برای تولید نیست. پنج
شکست متعارف سرور برطرف شدند؛ **29 مورد صراحتاً به‌عنوان پیاده‌سازی‌نشده
در دامنهٔ درس مبناگذاری شده‌اند**.

- **آزمایش‌شده** یعنی یک آزمونِ ثبت‌شده در مخزن، رفتار را بررسی کرده و در
  محیط زیر موفق شده است.
- **آموزش‌داده‌شده** یعنی درس قاعده را توضیح می‌دهد، اما هیچ نمونه‌ای در دوره سطحی
  قابل‌اجرا برای آن ندارد. دلیل آن ذکر شده است.
- **تأییدنشده** یعنی بررسی‌ای که اجرا نشده و دلیل آن مشخص است.
- وضعیت OK در ماتریس شکاف یعنی اقدام پیشنهادی در خلاصه
  انجام شده و آزمون یا تست ثابت آن موفق بوده است. این وضعیت، همهٔ
  پیاده‌سازی‌های دوره را تأیید نمی‌کند.

## محیط

| ابزار | نسخهٔ استفاده‌شده | هدف مخزن |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (روی ماشین ساخت موجود نیست؛ روی وصلهٔ دقیق تأییدنشده) |
| `mcp` (SDK پایتون) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| SDK دات‌نت | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| هم‌خوانی بالادستی | `@modelcontextprotocol/conformance@0.2.0-alpha.12` در `c37eec8` | مشاهدهٔ [نسخهٔ ثابت هم‌خوانی](#open-decisions-and-defaults) |

همهٔ اجراهای محلی روی Windows 11 بودند. بازیابی بسته‌ها از یک آینهٔ داخلی انجام شد، بنابراین
بازیابی عمومی از npm یا PyPI تأییدنشده است.

محیط محلی بالا با
[اجراهای مشاهده‌شدهٔ GitHub Actions](#observed-github-actions)متفاوت است. اجراهای
[از راه دورِ تاریخ‌دار](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
از همان کلاینت پایتون استفاده کردند، بدون اعتبارنامه یا فراخوانی ابزار.

## بازتولید بخش 10

| فرمان | نتیجه |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | 5 آزمون موفق، از جمله پذیرش مبدأ localhost/127.0.0.1 و رد مبدأ خارجی |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 5 آزمون موفق |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8 مورد موفق |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18 مورد موفق |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6 مورد موفق |

هر پنج فرمان در 5 دسامبر، پس از تغییرات مشاهدهٔ از راه دور، دوباره اجرا شدند.
پس از تغییر مبدأ loopback، آزمون‌های پروتکل 3.17 و هر دو اجرای سرور بالادستی
دوباره اجرا شدند: سرور درس 29 بررسی شکستِ شناخته‌شده، 0 غیرمنتظره و 0 قدیمیِ مبنا دارد،
و نمونهٔ مرجع هر 37 سناریوی الزامی را بدون مبناگذاری با موفقیت می‌گذراند. مجموعهٔ مهاجرت
گسترش‌یافته نیز جداگانه موفق شد: **25 آزمون،
21 زیرآزمون؛**; پنج آزمون مشاهده‌ای آن فقط از loopback یا فریم‌های ثابت استفاده می‌کنند.

کاوشگر آمادگی HTTP در 3.18 دیگر در نخستین اجرای سرد به مهلت زمانی نمی‌رسد. اصلاح
در [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
هیچ ادعایی تضعیف نشده است.

### مجموعه‌های نمونهٔ CI و زبان‌ها

اجراکنندهٔ نمونه [`samples_ci.py`](../../../.github/scripts/samples_ci.py)است و با
راه‌اندازی می‌شود. آزمون‌های واحد خودش با موفقیت می‌گذرند [`samples.json`](../../../.github/samples.json)به‌وسیلهٔ (55 مورد موفق،
از جمله انتخاب مجموعهٔ مهاجرت آفلاین هنگام تغییر گرفتن ثبت از راه دور).
این نتایج مربوط به هر مجموعهٔ جداگانه‌اند، نه نرخ موفقیت کل دوره.

| زیست‌بوم | نتیجه | اجرا نشده، و دلیل آن |
| --- | --- | --- |
| npm (TypeScript) | موفق | هیچ‌کدام |
| pip (Python) | موفق | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` تأییدنشده (به میزبان AI Toolkit نیاز دارد). فرمان مجموعهٔ ماژول 05 موفق می‌شود (33 مورد موفق)، اما نصب CI تأییدنشده است، چون آینه عقب‌تر است `openai==3.61.0`از یک نسخهٔ قفل‌شدهٔ بالادستی Dependabot |
| NuGet (.NET) | موفق | هیچ‌کدام |
| Maven (Java) | موفق | هیچ‌کدام |
| Cargo (Rust) | موفق | `03-llm-client` و `06-http-streaming` سرور HTTP برای `ring`/`aws-lc-sys`به کامپایلر C نیاز دارد؛ روی این ماشین تأییدنشده است |
| هم‌خوانی بالادستی | اجراهای محلی پیگیری: هر 32 سناریوی الزامی کلاینت موفق می‌شوند (402 بررسی)؛ هر 37 سناریوی الزامی سرورِ نمونه موفق می‌شوند؛ هر دو کنترل منفی دقیقاً مطابق انتظار شکست می‌خورند؛ سرور متعارف 29 شکست شناخته‌شده، 0 غیرمنتظره و 0 قدیمی دارد | اجراهای پیشین GitHub Actions در `def2bac38` فقط سرورها و 34 شکست متعارف را پوشش دادند؛ اجرای پیگیری را تأیید نمی‌کنند |

یک `pytest` ساده در `05-AdvancedTopics` برای گردآوری پوشه‌های آزمایشگاه
به‌شکل بازگشتی استفاده می‌شد، جایی که نام‌های `client.py` و `server.py` با هم تداخل دارند.
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) اکنون آن را محدود می‌کند
به مجموعهٔ ماژول، مطابق با فرمان CI. آزمایشگاه‌ها فرمان‌های
`unittest` خودشان را دارند.

### GitHub Actions مشاهده‌شده

اجرای [هم‌خوانی](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
با موفقیت در **2026-12-05 ساعت 01:58:02 به وقت UTC** برای
`def2bac38bfe60a1c4e59e6d28f708eaef134846`به پایان رسید. گزارش‌های آن نشان می‌دهند:

- سرور متعارف: 34 شکست شناخته‌شدهٔ مبناگذاری‌شده، 0 غیرمنتظره، 0 قدیمی.
- سرور نمونه: هیچ بررسی الزامی ناموفقی نداشت.
- نمونهٔ منفی: کد خروج 1 برای دقیقاً سه بررسی نسخهٔ مورد انتظار.

اجرای [CI نمونه](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
برای همان بازبینی با موفقیت در **2026-12-05 ساعت 02:08:12 به وقت UTC**:
تمام **58 کار** موفق شدند (انتخاب به‌علاوهٔ 57 کار نمونه)را شامل می‌شود. این موارد شامل
آزمون‌های احراز هویت TypeScript، درایورهای wire،/قراردادهای Python و .NET و مجموعه‌های/Rust هستند.
گردش‌کار روی `ubuntu-24.04`اجرا شد؛ پنج کار زبانی درس 3.20، از جمله
آزمون‌های جدید مشاهدهٔ آفلاین از راه دور، موفق شدند. اینها نتایج کارهای
گردش‌کار هستند، نه نرخ موفقیت موارد آزمون در کل دوره.

این اجراها جایگزین شواهد پیشین در `da9ffd081`می‌شوند، از جمله
قید قبلی گزارش دربارهٔ انتظار برای تأیید لینوکس. این شواهد فقط بازبینی یادشده را تأیید می‌کنند؛
نه کاری که در صف است و نه موفقیت بازبینی قدیمی‌تر، کامیت جدیدتری را تأیید نمی‌کند.

### پیگیری هم‌خوانی، 5 دسامبر

دروازهٔ جدید [کلاینت](../.github/conformance/README.md#sdk-client-and-negative-client)
مبنای شکست ندارد. هر 32 سناریوی الزامی موفق می‌شوند، از جمله
موارد منفی صادرکننده، ارتقای scope، فراداده، بازتاب سرآیند و MRTR.
هفت سناریوی اطلاعاتی افزوده صراحتاً برای این درایور پشتیبانی‌نشده‌اند و
شکست‌های بالادستی آن‌ها جداگانه نگه داشته شده‌اند.

کلاینتِ دارای فرادادهٔ مفقود فقط در
`request-metadata:sep-2575-client-populates-meta`شکست می‌خورد. هفت آزمون اجراکننده، نتایج مفقود، موفقیت‌های غیرمنتظره و شکست‌های نادرست را پوشش می‌دهند.
دو آزمون دروازهٔ واقعی، جریان اشتراکِ اصلاح‌شده و فرادادهٔ هویت را پوشش می‌دهند. هر پنج فرمان §10
پس از تغییرات، شمارش موفقیت ثبت‌شدهٔ خود را حفظ می‌کنند.
تمام می‌کنند.

مبنای متعارف پس از اصلاح پاسخ‌های listen بافرشده، افزودن فرادادهٔ نسخهٔ replica و مجاز دانستن مبدأهای
فقط loopback در درگاه‌های زبانی HTTP نسخهٔ 3.17، از 34 به 29 کاهش یافت.
درگاه‌های زبانی HTTP نسخهٔ 3.17.
هر مورد باقی‌مانده با برچسب `not implemented in lesson scope`مشخص شده است؛
نمونهٔ سبد ابزار دوگانه این قابلیت‌های نمونهٔ بالادستی را ارائه نمی‌کند.
جداگانه، نمونهٔ مرجع کامل هر 37 سناریوی الزامی سرور را بدون مبناگذاری می‌گذراند.
نتیجهٔ نمونه، نمونهٔ درس را تأیید نمی‌کند.

نمونهٔ ساختگیِ ثابت‌شدهٔ `json-schema-ref-no-deref` کلاینت، به چرخهٔ عمر قدیمی‌تری نیاز دارد که صراحتاً
انتخاب شده باشد. موفقیت آن مدیریت ایمن را اثبات می‌کند، `$ref` نه پشتیبانی از پروتکل سیمی ژوئیه را.
درایور این استثنا را همراه با دیگر شواهد پروتکل سیمی ثبت می‌کند.

## ماتریس شکافِ به‌روزشده

هر ردیف، عبارت‌بندی خلاصه برای آن حوزه را حفظ می‌کند. شماره‌خط‌های خلاصه به
کامیتِ ممیزی‌شده اشاره دارند.

| حوزهٔ مشخصات | وضعیت پیشین | وضعیت فعلی | شواهد | مانده یا مانع |
| --- | --- | --- | --- | --- |
| پوشش درخواست مدرن و خطاهای نسخه | OK | OK | پوشش حاشیه‌نویسی‌شده در [نخستین سرور](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) بررسی‌ها `-32022` با `supported`/`requested` | هیچ‌کدام |
| آیا کلاینت باید ابتدا کشف کند؟ | نادرست | OK | [بازرس](../03-GettingStarted/13-mcp-inspector/README.md) اکنون می‌گوید «این کلاینت ابتدا کشف می‌کند» و دو درخواست معتبر نخست را نشان می‌دهد؛ [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) می‌فرستد `tools/list` به‌عنوان نخستین درخواست مدرن در پنج زبان | هیچ‌کدام |
| فیلدهای هویت در برابر احراز هویت | ناسازگار | OK | [امنیت](../02-Security/README.md) و [مفاهیم اصلی](../01-CoreConcepts/README.md) هم‌نظرند: هویت یک SHOULD و یک قرارداد نمونه است. [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | هیچ‌کدام |
| سازگاری stdio و جایگزینی | سطحی | OK | همتایان ثابت در [درس 3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (25 آزمون، از جمله حفاظ‌های مشاهدهٔ از راه دور) به‌علاوهٔ درگاه‌های TypeScript، C#، Rust و Java. خطاهای مجوز از جایگزینی جدا نگه داشته می‌شوند | مشاهده‌های از راه دور، پشتیبانی میزبانی‌شدهٔ ژوئیه را تأیید نمی‌کنند |
| بدون نشست؛ شناسه‌هایی که سرور صادر می‌کند | OK | OK | عبارت‌بندی «بلیت ادعا» در [3.17](../03-GettingStarted/17-stateless-core/README.md)؛ بلیت A برای فراخواننده به B رد می‌شود در [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | هیچ‌کدام |
| سرآیندهای ضروری HTTP و GET منسوخ‌شده | OK | OK | موارد منفی سرآیند که در [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py)از نو استفاده شده‌اند، از جمله `test_tools_list_without_mcp_name_passes` | هیچ‌کدام |
| بازتاب پارامتر سفارشی و سیاست دروازه | سطحی | OK | [آزمایشگاه دروازه](../05-AdvancedTopics/mcp-gateway-policy/README.md): حاشیه‌نویسی غیرمحرمانه `region`، معتبر/حاشیه‌نویسی‌های نامعتبر، ناسازگاری بدنه؛ Python (44 آزمون) و [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | سیاست اختیاری APIM روی دروازهٔ زنده اعمال نشده است (تأییدنشده؛ منبع پولی وجود ندارد) |
| پاسخ SSE حذف‌شده، تلاش‌های مجدد | سطحی | OK | آزمون‌های پاسخ حذف‌شدهٔ دروازه (شناسهٔ درخواست جدید، نوشتن را تکرار نمی‌کند); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [ردپاهای بی‌درنگ](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | ردپاهای بی‌درنگ از انتقال‌های درون‌حافظه‌ای استفاده می‌کنند |
| اشتراک‌ها در برابر اعلان‌های درخواست | سطحی | OK | [درس 3.19](../03-GettingStarted/19-subscriptions/README.md): تأیید، فیلتر، شناسهٔ اشتراک، قطع و گوش‌دادن دوباره، `test_graceful_close_then_relisten_and_refetch`; [ثبت‌کنندهٔ پروتکل سیمی](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | فقط Python |
| فیلدهای حافظهٔ نهان و ترتیب پایدار ابزارها | OK | OK | بررسی‌های 3.17؛ [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | هیچ‌کدام |
| حافظهٔ نهان خصوصی، صفحه‌بندی، اقتصاد حافظهٔ نهان prompt | سطحی | OK | [آزمایشگاه حافظهٔ نهان](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13: شمارش سرد/گرم/و منقضی‌شده، نشانگرهای متمایز، تغییر فراخواننده، یک `listChanged` ابطال، MRTR هرگز ذخیره نمی‌شود، پایداری پیشوند prompt جداگانه اندازه‌گیری می‌شود); [درگاه TypeScript](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | پایداری پیشوند prompt بر حسب بایت اندازه‌گیری می‌شود، نه برخورد با حافظهٔ نهان ارائه‌دهنده |
| خطاهای منابع و محدودهٔ رزروشده | OK | OK | مرجع سریع خطاها در [راهنمای 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) پوشش می‌دهد `-32021`، سرور قدیمی `-32002` و محدودهٔ رزروشده | هیچ‌کدام |
| روش‌های حذف‌شده و Logging منسوخ‌شده | OK | OK | یادداشت سطح گزارش در کارت مرجع؛ `ping` و `logging/setLevel` بازگشت `404` با `-32601` در [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | هیچ‌کدام |
| انتقال ردگیری در مسیر MCP | SHALLOW | OK | W3C `traceparent`/`tracestate`/`baggage` ادعاها در آزمون‌های دروازه؛ ردگیری‌های هم‌بسته در دو فرایند [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | هیچ بک‌اند صادرکننده‌ای اجرا نمی‌شود |
| MRTR و `resultType` | OK | OK | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) مقدار ناشناخته را رد می‌کند و «نبود یعنی کامل» را به همتایان قدیمی‌تر محدود می‌کند | هیچ‌کدام |
| دریافت اطلاعات در حالت URL | SHALLOW | OK | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22): مقصد دقیق، رضایت، بدون پیش‌واکشی، بدون راز در قاب‌ها، تلاش مجدد برای نتیجه، بدون `elicitation/complete`؛ هم‌ارزی Java [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | هیچ مرورگری راه‌اندازی نمی‌شود؛ مقصد یک نمونهٔ آزمایشی loopback است |
| ریشه‌ها/نمونه‌برداری به‌عنوان مفاهیم سازگاری | OK | OK | [3.14](../03-GettingStarted/14-sampling/README.md) URL و تغییرمسیر خود را حفظ می‌کند؛ [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) با آرگومان‌های صریح آغاز می‌شود؛ [5.6](../05-AdvancedTopics/mcp-sampling/README.md) «فراخوانی مستقیم یک مدل» است | هیچ‌کدام |
| مذاکرهٔ عمومی دربارهٔ افزونه‌ها | SHALLOW | OK | درخواست یکسان با افزونه و بدون آن در [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) و [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py)؛ مسیر جایگزینِ عدم پشتیبانی EMA | هیچ‌کدام |
| سیاست انتشار افزونه | OUTDATED | OK | Experimental، Beta و Stable، و پشتیبانی بسته در برابر سیم در برابر میزبان، در [راهنمای 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | هیچ‌کدام |
| وظایف ناهمگام | SHALLOW | OK | [آزمایشگاه Tasks](../05-AdvancedTopics/mcp-tasks/README.md): انتخابی، فوری در برابر وظیفه، راه‌اندازی مجدد، نظرسنجی با نوسان تصادفی، `tasks/update`، نتیجهٔ نهایی، لغو درخواست، فراخوانندهٔ نادرست؛ Python (۲۱ آزمون) و C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | مشخصات Tasks در نسخهٔ `ext-tasks@cc9aaac`پین‌شده است؛ آزمایشگاه Tasks برای TypeScript یا Rust وجود ندارد |
| MCP Apps | OK | OK | مقایسه با میزبانِ بدون رابط کاربری در [3.15](../03-GettingStarted/15-mcp-apps/README.md) | هیچ‌کدام |
| احراز هویت سازمانیِ مدیریت‌شده و افزونهٔ M2M | MISSING | OK | [گزینهٔ انتخابی سازمانی](../05-AdvancedTopics/mcp-enterprise-auth/README.md): هفت رونوشت HTTP، Python (۳۳ آزمون) و TypeScript (13)؛ سه مخاطب متمایز، رد مخاطب نادرست و مسیر جایگزینِ عدم پشتیبانی | فقط صادرکننده‌های محلی: Entra و Okta واقعی، ادعاهای SAML و `server/discover` نمونهٔ آزمایشی تأییدنشده هستند |
| مهارت‌ها، کارت‌های سرور، رویدادها | MISSING | OK | [صفحهٔ مقایسه](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) همراه با مرحله و تاریخ؛ یک گزینهٔ انتخابی محدود در [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (۱۷ آزمون)؛ بررسی‌های کارت و مهارت در [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | مهارت‌ها فقط در سمت میزبان آزموده می‌شوند |
| OAuth، فرادادهٔ منبع، CIMD/DCR | OK | OK | ترتیب ثبت‌نام در [امنیت](../02-Security/README.md)؛ آزمون مسیر جایگزین DCR حفظ شده است | هیچ‌کدام |
| بررسی‌های اختلاط RFC 9207 | OK | OK | درس به مورد `flow.test.ts` پیوند می‌دهد و سه صادرکننده را نام می‌برد | هیچ‌کدام |
| دامنه‌ها و ارتقای سطح دسترسی | SHALLOW | OK | مجموعهٔ دامنه‌ها، تلاش‌های مجدد محدود، رد درخواست دسترسی موجود را حفظ می‌کند: آزمون‌های ارتقای سطح دسترسی در دروازه | بدون جریان مرورگری PKCE (UNVERIFIED) |
| توکن‌های نوسازی و کشف صادرکننده بر پایهٔ مسیر | SHALLOW | OK | ترتیب کشف صادرکنندهٔ مسیر‌دار و توکن نوسازیِ ردشده در آزمون‌های سازمانی؛ هیچ‌کدام دسترسی را گسترش نمی‌دهند | هیچ‌کدام |
| عبوردهی توکن، نیابت، SSRF، سرقت شناسهٔ دسترسی | OK | OK | «ربایش شناسهٔ وضعیت» برای نقاط پایانی مدرن در [امنیت](../02-Security/README.md) | هیچ‌کدام |
| مسموم‌سازی ابزار، خروجی ابزارِ تزریق‌شده، زنجیرهٔ تأمین | SHALLOW | OK | دروازهٔ آفلاین در [کشف در برابر اعتماد](../06-CommunityContributions/discover-vs-trust/README.md): توضیح تغییریافته مستلزم تأیید تازه است، خروجی همچنان داده می‌ماند؛ بررسی‌های طراحی ابزار | هیچ‌کدام |
| رجیستری/کشف/انتشار | SHALLOW | OK | محلی `server.json` با طرح‌وارهٔ پین‌شده اعتبارسنجی شده؛ هویت بسته و فضای نام تطبیق داده شده‌اند؛ ارسالی عمومی انجام نمی‌شود | هیچ‌کدام |
| Inspector، قراردادها و بازگشت‌سنجی | SHALLOW | OK | [`conformance.yml`](../../../.github/workflows/conformance.yml) اکنون شامل ۳۲ سناریوی الزامیِ کلاینت SDK و ۳۷ سناریوی الزامیِ سرور نمونهٔ آزمایشی، رکوردهای حفظ‌شدهٔ سیم، و کنترل‌های منفیِ خطای دقیق برای هر دو نقش است؛ [نتایج پیگیری](#conformance-follow-up-december-5) | سرور معیار ۲۹ بررسیِ برچسب‌خورده را حفظ می‌کند `not implemented in lesson scope`؛ نتیجهٔ پاکِ نمونهٔ آزمایشی آن را تأیید نمی‌کند. یک شبیه‌ساز کلاینت بالادستی صراحتاً قدیمی است؛ این درایور از هفت سناریوی اطلاع‌رسانی پشتیبانی نمی‌کند. Inspector 2.17.0 همچنان تأییدنشده است |
| مقیاس‌افزایی، بدون‌سرور و هزینه/تأخیر | SHALLOW | OK | [آزمایشگاه دو نسخه‌ای](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md): فرایندهای جداگانه، مخزن مشترک، نسخهٔ بازیافت‌شده، تأخیر و ردگیری‌های هم‌بسته (۷ آزمون) | استقرار ACA گزینه‌ای انتخابی است و اجرا نشده (تأییدنشده؛ پولی) |
| طراحی ابزار و نتایج ساخت‌یافته | SHALLOW | OK | [طراحی ابزار](../08-BestPractices/tool-design/README.md) (۳۷ آزمون): خروجی‌های آرایه‌ای و اسکالر، شکست طرح‌واره، ترکیب محدود، فقط محلی `$ref` | انتخاب ابزار مدل از یک جای‌نگهدار قطعی استفاده می‌کند، نه از یک مدل زنده |
| مکان‌نمای صفحه‌بندی خالی | OK | OK | مکان‌نماهای خالی و حذف‌شده جداگانه آزموده شده‌اند در [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | هیچ‌کدام |
| مهاجرت میان زبان‌ها | INCONSISTENT | OK | یک [رونوشت مشترک سیم](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [کارت‌ها](../../../03-GettingStarted/20-migrate-legacy-peer/cards) برای هر زبان؛ [ماتریس قابلیت‌ها](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) با [تصاویر ثبت‌شدهٔ تاریخ‌دار از Learn](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) و یک کاوشگر مدرنِ بدون پشتیبانیِ مورد انتظار | Go و Ruby فقط یادداشت‌های مرجع هستند؛ بازبینی‌های میزبانی‌شدهٔ Foundry همچنان تأییدنشده‌اند |
| راهنمای مشارکت‌کنندگان و تازگی شواهد | OUTDATED | OK | [AGENTS.md](../AGENTS.md) از 00–12، ردیف C# 2.4.1 و یک قاعدهٔ صریحِ جایگزین‌سازی استفاده می‌کند | هیچ‌کدام |

## پوشش چک‌لیست هنجاری

| مورد چک‌لیست | درس | آزمون | نتیجه |
| --- | --- | --- | --- |
| M1 بدون نشست؛ شناسه‌های دسترسی مجوز نیستند | [3.17](../03-GettingStarted/17-stateless-core/README.md), [امنیت](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (فراخوانندهٔ B از شناسهٔ دسترسیِ فراخوانندهٔ A محروم شد); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | آزموده‌شده |
| M2 بدون initialize؛ در هر درخواست `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [نخستین سرور](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | آزموده‌شده |
| M3 `server/discover`؛ قواعد کاوشگر stdio | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) و درگاه‌ها | آزموده‌شده |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | آزموده‌شده (Python) |
| M5 بدون `ping`/`logging/setLevel`؛ در هر درخواست `logLevel` | [راهنمای 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | آزموده‌شده |
| M6 انتخابی بودن Tasks؛ دریافت/به‌روزرسانی/لغو | [آزمایشگاه Tasks](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | آزموده‌شده |
| M7 MRTR `input_required`، شناسهٔ تازه، وضعیتِ مقیدِ مبهم | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | آزموده‌شده |
| M8 `resultType`؛ ناشناخته رد می‌شود؛ نبود فقط برای همتایان قدیمی‌تر پذیرفته می‌شود | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | آزموده‌شده |
| M9 بدون ازسرگیری SSE؛ شناسهٔ جدید؛ ایمنی بازپخش در سطح برنامه | [آزمایشگاه دروازه](../05-AdvancedTopics/mcp-gateway-policy/README.md), [سایدکارها](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | آزموده‌شده |
| m1 مذاکرهٔ افزونه | [آزمایشگاه Tasks](../05-AdvancedTopics/mcp-tasks/README.md), [گزینهٔ انتخابی Beta](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | آزموده‌شده |
| m2 کلیدهای ردگیری W3C در `_meta` | [آزمایشگاه دروازه](../05-AdvancedTopics/mcp-gateway-policy/README.md), [دو نسخه](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | آزموده‌شده |
| m3 قطعی `tools/list` ترتیب | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | آزموده‌شده |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`؛ نه اطلاعات احراز هویت | [آزمایشگاه دروازه](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | آزموده‌شده |
| m5 `ttlMs`/`cacheScope`؛ حافظه‌های نهان خصوصی؛ TTL به‌معنای نظرسنجی نیست | [آزمایشگاه ذخیره‌سازی موقت](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | آزموده‌شده |
| m6 منبع گمشده `-32602`؛ قدیمی را بپذیرد `-32002` | [راهنمای 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` آزموده‌شده؛ پذیرفتن `-32002` آموزش داده می‌شود (نمونهٔ آزمایشی سرور منبع قدیمی وجود ندارد) |
| m7 RFC 9207 `iss` | [امنیت](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`؛ آزمون‌های سازمانی | آزموده‌شده |
| m8 DCR `application_type` | [امنیت](../02-Security/README.md), [رونوشت سازمانی 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` آزمون DCR؛ [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | آزموده‌شده |
| m9 اطلاعات احراز هویت بر اساس صادرکننده کلیدگذاری شده‌اند | [امنیت](../02-Security/README.md) | `flow.test.ts`؛ آزمون‌های سازمانی Python و TypeScript | آزموده‌شده |
| m10؛ JSON Schema 2020-12؛ هر مقدار JSON؛ بدون شبکه `$ref`؛ ترکیب محدودشده | [طراحی ابزار](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py)؛ آزمون‌های طرح‌وارهٔ خروجی 3.20 | آزمایش‌شده |
| m11؛ خیر `elicitation/complete`؛ حالت URL برای ورودی حساس | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | آزمایش‌شده |
| m12 تخصیص خطا | [راهنمای 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` درگاه، `-32021` Tasks، `-32022` 3.17 | آزمایش‌شده؛ آموزشِ «هرگز منتشر نکنید `-32002` یا `-32042`» |
| D1 ریشه‌ها، نمونه‌گیری، ثبت گزارش پروتکل | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | جایگزینی‌های آزمایش‌شده: رد صریح handle در `test_advanced.py`؛ به‌ازای هر درخواست `logLevel` در [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | جایگزینی‌های آزمایش‌شده؛ تاریخ احراز شرایط 2027-07-28 آموزش داده می‌شود، نه وعدهٔ حذف |
| D2 ‏HTTP+SSE قدیمی | [راهنمای 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | قدیمیِ بدون پوشش `404` در `05-AdvancedTopics/tests/conftest.py` | آزمایش‌شده |
| D3 نمونه‌گیری `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | هیچ‌کدام | آموزش داده می‌شود: نمونهٔ فعلی‌ای با Sampling ارسال نمی‌شود |
| D4 سازگاری صرفاً برای DCR | [امنیت](../02-Security/README.md) | آزمون جایگزین DCR حفظ شد | آزمایش‌شده |
| کران‌های عددی PR 2710 | [راهنمای 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | هیچ‌کدام | آموزش داده می‌شود: اصلاح مولد طرح‌واره، بدون سطح اجرایی |
| چرخهٔ عمر SEP-2596، فرایند SEP-1850 | [راهنمای 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | هیچ‌کدام | به‌عنوان فرایند آموزش داده می‌شود، نه RPCها |
| توکن‌های نوسازی SEP-2207 | [گزینهٔ انتخابی سازمانی](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | آزمون توکن نوسازیِ ردشده | آزمایش‌شده |
| انباشت محدودهٔ SEP-2350 | [آزمایشگاه درگاه](../05-AdvancedTopics/mcp-gateway-policy/README.md) | آزمون‌های ارتقای سطح | آزمایش‌شده |
| ترتیب فرادادهٔ AS در SEP-2351 | [گزینهٔ انتخابی سازمانی](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | آزمون صادرکنندهٔ دارای مسیر | آزمایش‌شده |
| PR 2463؛ فهرست = مجموعهٔ مجاز، ممکن است خالی باشد | [راهنمای 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md), [آزمایشگاه ذخیره‌سازی نهانی](../04-PracticalImplementation/caching/README.md) | تغییر فراخواننده در `test_caching.py` | آموزش داده می‌شود؛ فهرست‌های هر فراخواننده بررسی می‌شوند، اما فهرست مجاز خالی بررسی نمی‌شود |
| صفحه‌بندی: نشانگر خالی، یک محدوده، نوسان/وقفهٔ تصاعدی | [صفحه‌بندی](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | آزمایش‌شده |
| لغو و قاب‌بندی HTTP | [ویژگی‌های پروتکل](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` خالی) | آزمایش‌شده |
| پیام‌های زندهٔ SSE، `X-Accel-Buffering: no` | [ویژگی‌های پروتکل](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | آزمایش‌شده |
| طول عمر stdio، خاموش‌سازی، یکتایی شناسهٔ درخواست | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [بلادرنگ](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | آزمون‌های بسته‌شدن stdin؛ آزمون شناسهٔ درخواست در [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | آزمایش‌شده |
| بدون اسرار در فرم‌ها؛ Roots اجرا را محدود نمی‌کند؛ تکمیل‌ها حداکثر 100 مورد | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | آزمون‌های راز در قاب در `test_url_mode.py` | فرم‌ها آزمایش شده‌اند؛ سقف 100 آموزش داده می‌شود (هیچ نمونهٔ دوره‌ای تکمیل را پیاده‌سازی نمی‌کند) |
| SEP-2484 دروازهٔ SEP است | [README انطباق](../.github/conformance/README.md) | هیچ‌کدام | آموزش داده می‌شود |
| گسترش: Apps (پایدار) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | پروژهٔ میزبان موجود Apps | با مقایسهٔ میزبانِ بدون رابط کاربری آموزش داده می‌شود |
| گسترش: EMA، اعتبارنامه‌های کلاینت (پایدار) | [گزینهٔ انتخابی سازمانی](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | آزمایش‌شده (صادرکننده‌های محلی) |
| گسترش: Tasks (بتا) | [آزمایشگاه Tasks](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` شناسهٔ وظیفه است؛ لغو به‌معنای تکمیل نیست | آزمایش‌شده |
| گسترش: Skills، Server Cards، Events (بتا) | [صفحهٔ مقایسه](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | آزمایش‌شده (گزینه‌ای) |
| گسترش: آزمایشی | [صفحهٔ مقایسه](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | هیچ‌کدام | آموزش داده می‌شود: بازبینی‌ها را ثابت کنید؛ فقط گزینه‌ای |

## خلاصهٔ تغییرات

| بخش کوتاه | مورد | چه چیزی تغییر کرد | فایل‌ها | آزمون‌ها | نتیجه |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | شکاف 1: ذخیره‌سازی نهانی خصوصی | کلاینت حافظهٔ نهان با دو اصل؛ یک `listChanged` بی‌اعتبارسازی؛ MRTR هرگز ذخیرهٔ نهانی نمی‌شود | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | موفق |
| §1, §6.2 | شکاف 2: گوش‌دادن و بازیابی | درس 3.19 با دو جریان ضبط‌شده، گوش‌دادن دوباره و یک کلید عملیات | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | موفق |
| §1, §6.3 | شکاف 3: Tasks پایدار | آزمایشگاه Tasks در Python و C# (بستهٔ Tasks نسخهٔ 2.4.1) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | موفق |
| §1, §6.5 | شکاف 4: درگاه | `x-mcp-header` بازتاب‌دهی، سیاست احراز هویت‌شده، ارتقای سطح و ردگیری W3C | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44، TypeScript 27 | موفق |
| §1, §6.7 | شکاف 5: دروازهٔ مهاجرت | درس 3.20 با همتاهای ثابت‌شده در پنج زبان | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25؛ TypeScript 30؛ C# 7؛ Rust 13؛ Java 19 | موفق |
| §2 | کارت‌های مهاجرت SDK | کارت‌های TypeScript، Python، C#، Rust و Java؛ ‏Go/یادداشت مرجع Ruby؛ یادداشت‌های رده و ابزارها | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | مجموعه‌آزمون‌های درس 3.20 | موفق |
| §2, §4 | C# 2.4.1 | پس از اجرای رگرسیون، نسخه‌های ثابت از 2.4.0 جابه‌جا شدند؛ بستهٔ Tasks افزوده شد | `.csproj` فایل‌های زیر ماژول‌های 03–05 | مجموعه‌آزمون‌های NuGet | موفق |
| §3 | ردیف‌های ماتریس شکاف‌ها | هر 36 ردیف اکنون OK هستند، همراه با یادداشت‌های باقی‌مانده | ببینید [ماتریس شکاف‌ها](#updated-gap-matrix) | طبق فهرست | موفق |
| §4 | کاوشگر آمادگی 3.18 | کاوشگر منتظر پاسخ واقعی می‌ماند؛ هیچ شرطی تضعیف نشده است | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | اجرای §10 | موفق |
| §4 | هم‌ترازی Java و Rust | Java 3.17 فقط با قابلیت‌های هسته/داده‌های آزمایشی 3.18 و انتقال Java 3.20 برای همتای قدیمی؛ Rust 3.17 با گزینش Discover | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | مجموعه‌آزمون‌های Maven و Cargo | موفق |
| §4 | ملاحظات میزبانی‌شده | صفحه‌های Foundry تصریح می‌کنند که بازبینی نقطهٔ پایانی میزبانی‌شده تأیید نشده است | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | هیچ‌کدام (متن) | انجام‌شده |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | برچسب‌های ناوبری قدیمی بازنشسته شدند، نشانی‌های URL حفظ شدند؛ جمله‌های چرخهٔ عمر بازنویسی شدند | READMEهای درس | هیچ‌کدام (متن) | انجام‌شده |
| §5 | بلادرنگ و sidecarها | «بعداً دوباره بپرس»، «وقتی تغییر کرد به من بگو»، «بگو اوضاع چطور پیش می‌رود» در کنار هم؛ برای هرکدام یک ردِ خطا | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | موفق |
| §6.4 | رضایت برای حالت URL | حالت فرم در برابر URL، مقصد دقیق، رضایت، بدون پیش‌واکشی، تلاش مجدد برای دریافت نتیجه | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | موفق |
| §6.6 | Discover به‌معنای اعتماد نیست | Registry، Server Cards، `server/discover` و `tools/list` مقایسه‌شده؛ محلی `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | موفق |
| §6.8 | گزینهٔ انتخابی سازمانی | واگذاری کاربر، M2M، ‏EMA ID-JAG، سه مخاطب، جایگزین | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33، TypeScript 13 | موفق |
| §6.9 | دو نسخهٔ تکراری | فرایندهای جداگانه، مخزن مشترک، نسخهٔ تکراریِ بازیافت‌شده، تأخیر و ردگیری‌ها | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | موفق؛ ACA تأییدنشده |
| §3 | طراحی ابزار | نتایج ساخت‌یافته و ایمنی طرح‌واره | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | موفق |
| §3 | گسترش‌های بتا | مقایسه با برچسب مرحله و یک گزینهٔ انتخابی Events | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | موفق |
| §3, §7 | دروازهٔ انطباق | مجموعه‌آزمون‌های کلاینت و سرورِ ثابت‌شده؛ کنترل‌های منفی؛ جریان‌دهی/هویت/ترمیم مبدأ در سرور معیار | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [درگاه](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | 32 سناریوی کلاینت، 37 سناریوی سرورِ دادهٔ آزمایشی، هر دو کنترل منفی و آزمون‌های رگرسیون درگاه | آزمون دادهٔ آزمایشی بی‌اشکال می‌گذرد؛ نمونهٔ درس 29 بررسی پایهٔ صریحاً محدودشده را حفظ می‌کند |
| §7 بعداً | مشاهدات راه‌دورِ تاریخ‌دار | کاوشگر کشفِ ردشده در ژوئیه و اتصال قدیمیِ مستقلاً انتخاب‌شده‌ای را ثبت کرد که با 2025-06-18 مذاکره کرد؛ بدون اعتبارنامه یا فراخوانی ابزار | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | پنج `RemoteObservationTests` در مجموعه‌آزمون مهاجرت 25‌تایی؛ فقط همتاهای محلی و قاب‌های نگه‌داشته‌شده | موفق؛ ادعایی دربارهٔ پشتیبانی راه‌دور در ژوئیه مطرح نمی‌شود |
| §8 | پوشش | هر مورد فهرست بررسی نگاشت شده است | ببینید [پوشش](#coverage-of-the-normative-checklist) | طبق فهرست | انجام‌شده |
| §0.7 | راهنمای مشارکت‌کنندگان | دامنهٔ 00–12، جدول SDK تاریخ‌دار، قاعدهٔ جایگزینی | [AGENTS.md](../AGENTS.md), [گزارش تغییرات](../changelog.md) | هیچ‌کدام (متن) | انجام‌شده |
| §10 | اصلاح مجموعه | بدون پوشش `pytest` در ماژول 05 فقط مجموعهٔ ماژول را اجرا می‌کند | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33 مورد موفق | موفق |

## تعریف‌های نقشهٔ راه برای اتمام

| مرحله | تعریف اتمام | وضعیت |
| --- | --- | --- |
| اکنون | در مسیر یادگیرنده هیچ ادعایی دربارهٔ دست‌دهی همگانی یا فراخوانی نخست وجود ندارد | برآورده شد: درس‌های Inspector و کلاینت بازنویسی شدند؛ رونوشت مشترک ارسال می‌کند `tools/list` نخستین |
| اکنون | آزمون حافظهٔ نهان در صورت عبور کلیدها از میان اصل‌ها شکست می‌خورد | برآورده شد: `test_caching.py` آزمون‌های جداسازی و تغییر فراخواننده |
| اکنون | CI نسخه، بازبینی و سناریوی دقیق بالادستی را مشخص می‌کند؛ یک نمونهٔ منفی باعث شکست کار می‌شود | برآورده شد: `conformance.yml` نسخه، بازبینی و مجموعهٔ نیازمندی‌ها را ثابت می‌کند؛ `broken_server.py` شکست می‌خورد `sep-2575`. [شواهد GitHub Actions](#observed-github-actions) در بازبینیِ ذکرشده |
| اکنون | ارزیابی وصلهٔ ‎.NET‎ | انجام شد: نسخهٔ 2.4.1 بررسی شد و نسخه‌های ثابت‌شده به‌روزرسانی شدند |
| بعدی | دو جریان جداگانه ثبت شدند | انجام شد: ضبط‌کنندهٔ سیم‌کشی 3.19 |
| بعدی | یک وظیفه پس از راه‌اندازی مجدد کلاینت باقی می‌ماند؛ وظایف بدون فعال‌سازی صریح استفاده نمی‌شوند | انجام شد: `test_tasks.py` |
| بعدی | سربرگ/سازگاری بدنه و هویت تأیید شد | انجام شد: آزمون‌های درگاه |
| بعدی | هیچ آزمونی به اعتبارنامه‌های محیط عملیاتی نیاز ندارد | فقط صادرکننده‌های محلی، همتایان loopback و داده‌های ثابت |
| بعداً | ماتریس قابلیت‌ها همراه با شواهد یا دلیلی برای UNVERIFIED بودن هر خانه | انجام شد: [ماتریس قابلیت‌ها](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| بعداً | مشاهدات راه دورِ تاریخ‌دار | برای نقطهٔ پایانی عمومی Learn انجام شد: [ثبت‌های دارای تاریخ UTC و بازتولید](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) کاوش مورد انتظارِ پشتیبانی‌نشده در ژوئیه را از کاتالوگ 2025-06-18 جدا می‌کنند. Foundry و میزبان‌های تعاملی همچنان UNVERIFIED هستند |
| بعداً | پس از انتشار، افزونه‌های Beta و هدف مارس 2027 را دوباره بررسی کنید | تا زمان انتشار یک بازبینی پایدارِ برچسب‌خورده به تعویق افتاد؛ همان‌طور که شرح کار الزامی می‌کند |

### تطبیق پذیرش پیاده‌سازی

دروازهٔ آزمون دودِ سرور در مرحلهٔ Now تمام توصیهٔ §3 نبود. پیگیری،
کلاینت SDK آگاه از سناریو، هر 32 سناریوی الزامی کلاینت،
یک کار CI جداگانه برای کلاینت و نتایج نگه‌داری‌شده را فراهم می‌کند. محدودیت‌های
[انطباق](../.github/conformance/README.md#read-the-results-with-care)
همچنان پوشش کامل fixture را از سرور سبد معیار جدا می‌کنند و
سناریوهای اطلاع‌رسانیِ پشتیبانی‌نشده را از خطاهای الزامی جدا نگه می‌دارند.

موارد پیاده‌سازی که پیش‌تر باز بودند، با commitها و شواهد اجرا تطبیق داده شدند.
به درخواست کاربر، پیگیری ترجمه کنار گذاشته شده است،
زیرا ترجمه‌ها به‌طور خودکار تولید می‌شوند.

## تصمیم‌ها و پیش‌فرض‌های باز

نگه‌دارندگان باید این پیش‌فرض‌ها را تأیید کنند.

1. **دروازهٔ الزامی تعامل‌پذیری:** Python به‌همراه TypeScript. هدف معیار
   انطباق، سرور Python درس 3.17 است.
2. **افزونه‌های تضمین‌شده:** Apps (پایدار) و Tasks (بتا). همهٔ موارد دیگر
   اختیاری هستند.
3. **استقرار ابری پولی:** انتخابیِ اختیاری است، نه نتیجه‌ای که ارزیابی شود.
4. **هیچ تضمینی برای هر خانه وجود ندارد:** محدودیت‌های افزونهٔ Java، دو ملاحظهٔ مربوط به میزبانی
   و ماژول Goِ مفقود در ماتریس قابلیت‌ها ذکر شده‌اند.
5. **نسخهٔ ثابت‌شدهٔ انطباق:** در شرح کار نسخهٔ v0.1.16 ذکر شده بود که پیش از مجموعهٔ الزامات ژوئیه منتشر شده است. دروازه،
   نسخهٔ `0.2.0-alpha.12` را `c37eec8` با
   `--requirements 2026-07-28`ثابت می‌کند. آن را با نخستین نسخهٔ پایدار که
   مجموعهٔ ژوئیه را در بر دارد جایگزین کنید.

### یادداشت‌های نگه‌دارنده

- TypeScript، C# و Rust `Auto` به `initialize` برمی‌گردند؛ پس از یک stdio
  `-32010`این آزمایشگاه‌ها جلوی این پس‌رفت را می‌گیرند؛ این محافظ یک تمرین است، نه قاعده‌ای در مشخصات. هنوز هیچ مسئله‌ای در بالادست ثبت نشده است.
  هنوز هیچ مسئله‌ای در بالادست ثبت نشده است.
- پروکسی داخلی npm در URLهای برخی فایل‌های lock ظاهر می‌شود. `resolved` URLها.
- نمونه‌های Aspire و Foundry همچنان بسته‌های قدیمی‌تر MCP را به‌صورت انتقالی دریافت می‌کنند.
- `openai==3.61.0` (یک نسخهٔ ثابت‌شدهٔ بالادستی در Dependabot) در آینهٔ مخزنِ ماشین ساخت وجود نداشت؛ نصب CI ماژول 05
  را نمی‌شد به‌صورت محلی بازتولید کرد.
- markdownlint (قواعد پیش‌فرض) در مقایسه با commit پایه، هیچ مورد تازه‌ای از نقض قواعد نشان نمی‌دهد، جز طول خط
  MD013، خط مبنای موجود، (و یک MD034 در) . این نشانی ایمیلِ تنها عمداً حفظ شده است:
  `08-BestPractices/tool-design/README.md`بررسی می‌کند که README
  `test_lesson_readme_lists_every_fixture_request` هر درخواست fixture را عیناً دربر داشته باشد.
  هر درخواست fixture را عیناً دربر داشته باشد.

## موارد UNVERIFIED

| مورد | دلیل |
| --- | --- |
| اجراهای محلی Windows با Python 3.13.17 | فقط نسخهٔ 3.13.14 به‌صورت محلی در دسترس بود؛ گردش‌کار مشاهده‌شدهٔ Linux برای 3.13.17 پیکربندی شده است |
| بازیابی از npm و PyPI عمومی | بازیابی‌ها از یک آینهٔ داخلی انجام شدند |
| سناریوهای اطلاع‌رسانی در دروازهٔ کلاینت | هفت مورد افزونهٔ پیاده‌سازی‌نشده/پس از انتشار به‌عنوان پشتیبانی‌نشده نگه داشته می‌شوند و برای ژوئیه امتیازدهی نمی‌شوند. سناریوهای الزامی اجرا می‌شوند |
| Inspector 2.17.0 | به نشست مرورگر تعاملی نیاز دارد |
| سیاست APIM | اعمال نشد؛ به یک درگاه پولی نیاز داشت |
| استقرار دو-نمونه‌ای ACA | انتخابیِ پولی و اختیاری |
| Entra یا Okta واقعی، SAML، جریان مرورگر PKCE | طبق طراحی، فقط صادرکننده‌های محلی |
| نمونه‌های محلی Rust در Windows که به کامپایلر C نیاز دارند | در ماشین محلی کامپایلری وجود نداشت؛ کارهای CI نمونه‌ها در Linux و در بازبینیِ ذکرشده با موفقیت اجرا شدند |
| یکپارچه‌سازی میزبان AI Toolkit در ماژول 10 | کار CI آفلاین نمونه موفق بود؛ اما این کار میزبان واقعی AI Toolkit را آزمایش نمی‌کند |
| بازبینی‌های میزبانی‌شدهٔ Foundry و تعامل‌پذیری با میزبان تعاملی | مشاهدهٔ راه دورِ تاریخ‌دار فقط نقطهٔ پایانی عمومی Learn و کلاینت Python SDK را پوشش می‌دهد؛ از هیچ نقطهٔ پایانیِ tenant، اعتبارنامهٔ واقعی، Inspector یا VS Code استفاده نشد |
| Java 3.20: Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` از یک همتای واقعی | مجموعهٔ آزمون مستقیماً از SDK استفاده می‌کند؛ هیچ همتای ثابتی این خطاها را نمی‌فرستد، بنابراین یک انتقال‌دهندهٔ ساختگی آن‌ها را پوشش می‌دهد |
| مشخصات Tasks فراتر از `ext-tasks@cc9aaac` | ممکن است افزونهٔ Beta تغییر کند |
| Tasks در TypeScript یا Rust؛ Rust 3.18؛ اشتراک‌های غیر-Python | خارج از زبان‌های الزامیِ شرح کار |

## پیگیری ترجمه

به درخواست کاربر کنار گذاشته شده است: ترجمه‌ها به‌طور خودکار تولید می‌شوند.
هیچ فایل ترجمه یا پیکربندی ترجمه‌ای تغییر نکرده است.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->