# صلاحیتوں کا جدول: ہر زبان کیا ثابت کرتی ہے

یہ سبق ہدف بناتا ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

یہ صفحہ دکھاتا ہے کہ کون سے MCP `2026-07-28` رویّے یہ کورس ہر
زبان میں اور کیسے ثابت کرتا ہے۔ ہر خانے میں ان میں سے ایک حیثیت ہے:

- **آزمایا گیا**: نمونہ CI میں ایک ٹیسٹ اس رویّے کو آزماتا ہے اور
  درست وجہ سے ناکام ہوتا ہے۔ خانے میں ٹیسٹ کا نام ہے۔
- **متوقع طور پر غیر معاون**: مقررہ SDK میں یہ خصوصیت دستیاب نہیں۔ یہ ایک
  معلوم حد ہے، ناکامی نہیں۔
- **تیار نہیں کیا گیا**: کورس میں اس جوڑے کے لیے کوئی نمونہ نہیں۔ خانے میں
  وجہ درج ہے۔
- **غیر مصدقہ**: نمونہ یا ٹکڑا موجود ہے، لیکن اس ذخیرۂ کوڈ میں کوئی ٹیسٹ
  اس رویّے کو چلاتا نہیں۔ خانے میں وجہ درج ہے۔

Go صرف حوالہ جاتی کالم ہے۔ کورس میں Go کا کوئی ٹریک نہیں، اس لیے Go کے کسی خانے کا
جائزہ نہیں لیا گیا۔ دیکھیں [Go اور Ruby کے حوالہ جاتی نوٹس](cards/reference-go-ruby.md).

آخری بار 2026-12-05 کو ان مقررہ ورژنز کے مطابق جانچا گیا جو [AGENTS.md](../../AGENTS.md):
میں درج ہیں: `mcp` 2.3.0، Node adapter 2.1.2 کے ساتھ TypeScript 2.4.0، C# 2.4.1، Java
2.2.0، اور Rust `rmcp` 3.12.1۔ تمام «آزمایا گیا» خانے مقامی نمونہ CI
کے 2026-12-04 اور 2026-12-05 کے اجرا میں کامیاب رہے۔

> [!IMPORTANT]
> یہ جدول ہر خانے کی ضمانت نہیں دیتا۔ Java 2.2.0 کے جدید API میں Tasks
> کی معاونت نہیں، دو hosted Foundry endpoints کسی wire revision کی توثیق نہیں کرتے، اور
> کورس میں Go ماڈیول نہیں ہے۔ اس صفحے کی بنیاد صرف کسی ٹیگ شدہ مستحکم
> MCP revision کے مطابق دوبارہ مقرر کریں۔

## بنیادی پروٹوکول

| رویہ | Python | TypeScript | C# | Java | Rust | Go (حوالہ) |
| --- | --- | --- | --- | --- | --- | --- |
| مشترکہ نو مرحلہ wire transcript: دریافت، `_meta`, `-32022`, `tools/list` بطور پہلی جدید درخواست، شناخت اختیاری | آزمایا گیا: [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py) کے مطابق `solution/python` | آزمایا گیا: `npm test` چلتا ہے `test_transcript.py` کے مطابق `solution/typescript` | آزمایا گیا: `test_transcript.py` کے مطابق `solution/dotnet` | آزمایا گیا: `test_transcript.py` کے مطابق `solution/java` | آزمایا گیا: `test_transcript.py` کے مطابق `solution/rust` | صرف حوالہ |
| ریپلیکا کے درمیان کال کرنے والے سے منسلک بے حالت ہینڈلز (M1) | آزمایا گیا: [`17 test_protocol.py`](../../../../03-GettingStarted/17-stateless-core/test_protocol.py) `test_http_two_replicas_and_boundaries` | آزمایا گیا: اسی اسکرپٹ کے ذریعے `npm test` | آزمایا گیا: اسی اسکرپٹ کے ذریعے `solution/dotnet` | آزمایا گیا: `StatelessServerTest.handleIsBoundToTheCallerAcrossReplicas` | آزمایا گیا: `tests/wire.rs` `http_gateway_spreads_calls_and_binds_handles_to_callers` | صرف حوالہ |
| stdio پر ہر درخواست کے لیے ورژن کی جانچ (M2) | آزمایا گیا: `17 test_protocol.py` | آزمایا گیا، درج شدہ عارضی حل کے ساتھ: SDK 2.4.0 `serveStdio` صرف پہلی درخواست کی جانچ کرتا ہے۔ دیکھیں [TypeScript کارڈ](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening). | آزمایا گیا: `17 test_protocol.py` | آزمایا گیا: `17 test_protocol.py` | آزمایا گیا: `17 test_protocol.py` | صرف حوالہ |
| SDK کلائنٹ revision مقرر کرتا ہے (`ProtocolVersion`, nullable ساختہ آؤٹ پٹ، تشریح شدہ مواد) | آزمایا گیا: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | آزمایا گیا: [`protocol.test.mjs`](../../../../03-GettingStarted/tests/javascript/protocol.test.mjs) | آزمایا گیا: [`SdkContractSmoke.cs`](../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) `ProtocolVersionPinAsync`, `NullableStructuredOutputAsync`, `AnnotatedContentAsync` | غیر مصدقہ: Java کارڈ جدید کلائنٹ دکھاتا ہے، لیکن صرف سرور اور URL کلائنٹ کے ٹیسٹ ہیں | آزمایا گیا: `tests/wire.rs` `stdio_client_discovers_and_completes_the_flow` | صرف حوالہ |
| پرانے peer پر fallback، خاموشی سے downgrade ہونے سے تحفظ، غیر معاون بمقابلہ ناکام (سبق 3.20) | آزمایا گیا: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py)، تاریخ والے ریموٹ شواہد کی جانچ سمیت 25 ٹیسٹ | آزمایا گیا: [`solution/typescript`](solution/typescript/README.md), 30 `node --test` کیسز، جن میں اجازت کی ایسی خرابی بھی شامل ہے جس پر کبھی downgrade نہیں ہوتا، اور خراب `structuredContent` | آزمایا گیا: [`solution/csharp`](solution/csharp/README.md) `SelfTest.cs`، 7 جانچیں؛ SDK، stdio پر `-32010` probe کی خرابی پر fallback کرتا ہے، اس لیے لیب wrapper اسے مسترد کرتا ہے | آزمایا گیا: [`solution/java`](solution/java/README.md)، SDK 2.2.0 کے جدید API پر 19 JUnit ٹیسٹ؛ خودکار fallback نہیں، اس لیے downgrade واضح opt-in ہے اور سخت گیر کلائنٹ واضح طور پر ناکام ہوتا ہے | آزمایا گیا: [`solution/rust`](solution/rust/README.md), 13 `cargo test` کیسز؛ `Discover` مسترد کرتا ہے `-32010`, `Auto` fallback کرتا ہے | صرف حوالہ |
| اپ اسٹریم مطابقت، `0.2.0-alpha.12` پر `c37eec8` | آزمایا گیا: دونوں کرداروں کے لیے 32 لازمی SDK کلائنٹ منظرنامے اور منفی کنٹرول [`conformance.yml`](../../../../.github/workflows/conformance.yml)۔ حوالہ جاتی fixture، 37/بغیر کسی baseline کے سرور کے 37 لازمی منظرنامے پاس کرتا ہے؛ اس سے canonical basket server کی توثیق نہیں ہوتی، جس میں 29 جانچیں برقرار ہیں جن پر یہ لیبل ہے `not implemented in lesson scope`. [ایک کلائنٹ harness mock واضح طور پر پرانا ہے](../../.github/conformance/README.md#sdk-client-and-negative-client) | تیار نہیں کیا گیا: ارادے کے مطابق صرف ایک canonical زبان | تیار نہیں کیا گیا: ارادے کے مطابق صرف ایک canonical زبان | تیار نہیں کیا گیا: ارادے کے مطابق صرف ایک canonical زبان | تیار نہیں کیا گیا: ارادے کے مطابق صرف ایک canonical زبان | صرف حوالہ |

## تعامل کے نمونے

| رویہ | Python | TypeScript | C# | Java | Rust | Go (حوالہ) |
| --- | --- | --- | --- | --- | --- | --- |
| MRTR `input_required`, نیا request ID، مبہم منسلک حالت (M7) | آزمایا گیا: [`18 test_protocol.py`](../../../../03-GettingStarted/18-multi-round-trip/test_protocol.py) | آزمایا گیا: `npm test` چلتا ہے `18 test_protocol.py` | آزمایا گیا: `18 test_protocol.py` کے مطابق `solution/dotnet` | تیار نہیں کیا گیا: Java 3.18 کا نمونہ صرف URL-mode کلائنٹ ہے | تیار نہیں کیا گیا: Rust 3.18 کا کوئی نمونہ نہیں؛ [Rust کارڈ](cards/rust.md) MRTR سے آگاہ response اقسام کے نام دیتا ہے | صرف حوالہ |
| نامعلوم `resultType` مسترد کیا جاتا ہے؛ عدم موجودگی کا مطلب صرف پہلے peers کے لیے مکمل ہے (M8) | آزمایا گیا: [`test_result_type.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | تیار نہیں کیا گیا | تیار نہیں کیا گیا | آزمایا گیا: [`parity_check.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/java/parity_check.py) ایک کو دوبارہ لکھتا ہے `resultType` | تیار نہیں کیا گیا | صرف حوالہ |
| URL-mode استفسار: عین منزل، رضامندی، پیشگی fetch نہیں، نتیجے کے لیے دوبارہ کوشش (m11) | آزمایا گیا: [`test_url_mode.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | تیار نہیں کیا گیا | تیار نہیں کیا گیا | آزمایا گیا (کلائنٹ کی برابری): `UrlClientTest` اور `parity_check.py` | تیار نہیں کیا گیا | صرف حوالہ |
| `subscriptions/listen`: ack، فلٹر، دوبارہ سننا، replay نہیں؛ کال stream پر پیش رفت (M4، M9) | آزمایا گیا: [`test_subscriptions.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | تیار نہیں کیا گیا: مختصر ہدایات میں TS یا Python مانگا گیا ہے | تیار نہیں کیا گیا | تیار نہیں کیا گیا | تیار نہیں کیا گیا | صرف حوالہ |
| تصدیق کے سیاق و سباق کے درمیان نجی cache؛ `listChanged` صرف ایک بار غیر مؤثر کرتا ہے (m5) | آزمایا گیا: [`test_caching.py`](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) | آزمایا گیا: [`cache.test.ts`](../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | تیار نہیں کیا گیا | تیار نہیں کیا گیا | تیار نہیں کیا گیا | صرف حوالہ |

## توسیعات

| رویہ | Python | TypeScript | C# | Java | Rust | Go (حوالہ) |
| --- | --- | --- | --- | --- | --- | --- |
| MCP Apps (مستحکم) متنی متبادل کے ساتھ | تیار نہیں کیا گیا | آزمایا گیا: [`server.test.mjs`](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) | تیار نہیں کیا گیا | تیار نہیں کیا گیا | تیار نہیں کیا گیا | صرف حوالہ |
| Tasks (بیٹا): opt-in، poll، `tasks/update`, منسوخ، caller binding، دوبارہ آغاز (M6) | آزمایا گیا: [`test_tasks.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) | تیار نہیں کیا گیا | آزمایا گیا: [`SelfTest.cs`](../../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) کے ساتھ `ModelContextProtocol.Extensions.Tasks` | متوقع طور پر غیر معاون: Java SDK 2.2.0 کے جدید API میں Tasks | تیار نہیں کیا گیا | صرف حوالہ |
| توسیع کے ساتھ اور اس کے بغیر توسیع کی گفت و شنید (m1) | آزمایا گیا: `test_tasks.py` `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task`; [`test_events.py`](../../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) `test_core_is_unchanged_when_the_extension_is_not_offered` | تیار نہیں کیا گیا | آزمایا گیا: `SelfTest.cs` | متوقع طور پر غیر معاون: Java کی کوئی توسیع آزمائش نہیں کرتی | تیار نہیں کیا گیا | صرف حوالہ |
| Events (بیٹا) اختیاری | آزمایا گیا: `test_events.py` | تیار نہیں کیا گیا | تیار نہیں کیا گیا | تیار نہیں کیا گیا | تیار نہیں کیا گیا | صرف حوالہ |
| انٹرپرائز کے زیر انتظام اجازت اور کلائنٹ اسناد (مستحکم) | آزمایا گیا: [`test_enterprise_auth.py`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | آزمایا گیا: [`enterprise-auth.test.ts`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/test/enterprise-auth.test.ts), صرف بنیادی معاہدہ | تیار نہیں کیا گیا | تیار نہیں کیا گیا | تیار نہیں کیا گیا | صرف حوالہ |

## ٹرانسپورٹ، گیٹ وے، اور اجازت

| رویہ | Python | TypeScript | C# | Java | Rust | Go (حوالہ) |
| --- | --- | --- | --- | --- | --- | --- |
| `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*` باڈی سے مطابقت رکھیں؛ `400` کے ساتھ `-32020` (m4) | آزمایا گیا: [`test_gateway.py`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) | آزمایا گیا: [`gateway.test.ts`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | تیار نہیں کیا گیا | تیار نہیں کیا گیا | تیار نہیں کیا گیا | صرف حوالہ |
| منتقل شدہ headers کبھی اجازت نہیں دیتے؛ scope کی ممانعت اور اضافی تصدیق | آزمایا گیا: `test_gateway.py` | آزمایا گیا: `gateway.test.ts` | تیار نہیں کیا گیا | تیار نہیں کیا گیا | تیار نہیں کیا گیا | صرف حوالہ |
| hop کے پار W3C trace context (m2) | آزمایا گیا: `test_gateway.py`; [`test_two_replicas.py`](../../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | آزمایا گیا: `gateway.test.ts` | تیار نہیں کیا گیا | تیار نہیں کیا گیا | تیار نہیں کیا گیا | صرف حوالہ |
| RFC 9207 `iss` token request سے پہلے جانچ (m7) | آزمایا گیا: `test_gateway.py` اضافی تصدیق کے ٹیسٹ؛ `test_enterprise_auth.py` | آزمایا گیا: [`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts); `enterprise-auth.test.ts` `rejects an iss mismatch before any token request` | تیار نہیں کیا گیا | تیار نہیں کیا گیا | تیار نہیں کیا گیا | صرف حوالہ |
| پہلے CIMD، مطابقت کے لیے متبادل DCR (D4، m8) | آزمایا گیا: `test_enterprise_auth.py` رجسٹریشن کے ٹیسٹ | آزمایا گیا: [`registration.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/registration.test.ts), [`dcr.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/dcr.test.ts) | تیار نہیں کیا گیا | تیار نہیں کیا گیا | تیار نہیں کیا گیا | صرف حوالہ |

## ریموٹ مشاہدات

مورخہ **2026-12-05، 01:47 UTC پر**, Python نے `mcp==2.3.0` عوامی Microsoft
Learn endpoint کا مشاہدہ کیا۔ [تاریخ شدہ ریکارڈ اور دوبارہ پیش کرنے کے طریقے](remote-observations/README.md)
جدید probe کی ناکامی کو واضح طور پر منتخب کردہ legacy کنکشن سے الگ کرتے ہیں۔

| ریموٹ رویہ | شواہد اور حیثیت |
| --- | --- |
| جولائی `server/discover` | مشاہدے میں غیر معاون: HTTP 200 کے ساتھ `-32601`تھا۔ سخت گیر کلائنٹ نے downgrade مسترد کر دیا؛ جولائی کی معاونت ثابت نہیں ہوئی۔ |
| Legacy initialization اور catalog listing | مشاہدہ کیا گیا: ایک الگ کنکشن نے **2025-06-18** کے ساتھ مذاکرات کیے اور تین عوامی ٹولز کی فہرست بنائی۔ کوئی ٹول نہیں چلایا گیا۔ |
| اجازت، subscriptions، توسیعات اور ٹول کا اجرا | غیر مصدقہ: صرف metadata؛ مشتہر کردہ صلاحیتوں کو آزمایا نہیں گیا۔ |
| Foundry Toolbox کے hosted endpoints | غیر مصدقہ: کوئی project endpoint یا اسناد استعمال نہیں ہوئیں۔ [3.16](../16-foundry-toolbox/README.md) اور [5.x Foundry toolbox](../../05-AdvancedTopics/mcp-foundry-toolbox/README.md) اپنی وضاحتیں برقرار رکھتے ہیں؛ CI میں ان کے کلائنٹس مقامی fixtures استعمال کرتے ہیں۔ |
| Inspector، VS Code اور دیگر interactive hosts | اس مشاہدے سے غیر مصدقہ: اس میں Python SDK کلائنٹ استعمال ہوا، ان hosts کا نہیں۔ |

مقامی `RemoteObservationTests` یہ captures بیرونی رابطے کے بغیر جانچتا ہے
Microsoft Learn، جس میں جولائی کو ثابت نہ کرنے والا منفی دعویٰ بھی شامل ہے
تائید۔ ہوسٹ کیا گیا اینڈپوائنٹ اپنے SDK یا ان
اسنیپ شاٹس سے آزادانہ طور پر بدل سکتا ہے؛ کسی مشاہدے کو پروٹوکول کی ضمانت نہ سمجھیں۔

## اس صفحے کو کیسے اپ ڈیٹ کریں

1. کسی سیل کو صرف اسی وقت شامل یا تبدیل کریں جب اس کے لیے ایسا ٹیسٹ ہو جو نمونے کا CI چلاتا ہو، یا کوئی واضح
   غیرتصدیق شدہ وجہ درج ہو۔
2. چیک کرنے کی تاریخ اور SDK کے پن شدہ ورژنز درج کریں۔
3. اگر کوئی SDK ایسی خصوصیت شامل کرے جو **غیر معاون ہونا متوقع ہے**, تو سیل تبدیل کریں
   صرف ٹیسٹ کامیاب ہونے کے بعد۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->