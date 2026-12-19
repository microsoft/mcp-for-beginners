# مصفوفة القدرات: ما الذي تثبته كل لغة

يستهدف هذا الدرس [مواصفة MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

تعرض هذه الصفحة سلوكيات MCP التي `2026-07-28` تثبتها هذه الدورة في كل
لغة، وكيفية ذلك. كل خلية واحدة مما يلي:

- **تم اختباره**: اختبار في عينة CI يمارس السلوك ويفشل للسبب
  الصحيح. وتذكر الخلية اسم الاختبار.
- **غير مدعوم كما هو متوقع**: لا يوفّر SDK المثبّت الميزة. وهذا
  قيد معروف، وليس إخفاقًا.
- **لم يُبنَ**: لا تتضمن الدورة عينة لهذا الزوج. وتذكر الخلية
  السبب.
- **لم يتم التحقق**: توجد عينة أو مقتطف، لكن لا يوجد اختبار في هذا المستودع
  ينفّذ السلوك. وتذكر الخلية السبب.

Go عمود مرجعي فقط. لا تتضمن الدورة مسارًا لـ Go، لذا لا تخضع أي خلية فيها لـ
التقييم. راجع ملاحظات [Go وRuby المرجعية](cards/reference-go-ruby.md).

آخر تحقق في 2026-12-05 مقابل الإصدارات المحددة في [AGENTS.md](../../AGENTS.md):
Python `mcp` 2.3.0، وTypeScript 2.4.0 مع محوّل Node 2.1.2، وC# 2.4.1، وJava
2.2.0، وRust `rmcp` 3.12.1. اجتازت جميع الخلايا الموسومة «تم اختباره»
تشغيلًا محليًا لعينة CI في 2026-12-04 و2026-12-05.

> [!IMPORTANT]
> لا تضمن هذه المصفوفة تغطية كل الخلايا. لا يتضمن API الحديث في Java 2.2.0 دعمًا لـ Tasks
> ولا تصادق نقطتا نهاية Foundry المستضافتان على إصدار wire، كما أن
> الدورة لا تتضمن وحدة Go. أعد تحديد خط الأساس لهذه الصفحة فقط استنادًا إلى
> إصدار MCP مستقر ذي وسم.

## البروتوكول الأساسي

| السلوك | Python | TypeScript | C# | Java | Rust | Go (مرجع) |
| --- | --- | --- | --- | --- | --- | --- |
| نص مشترك من تسع خطوات عبر wire: الاكتشاف، `_meta`, `-32022`, `tools/list` بوصفه أول طلب حديث، والهوية اختيارية | تم اختباره: [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py) مقابل `solution/python` | تم اختباره: `npm test` يعمل `test_transcript.py` مقابل `solution/typescript` | تم اختباره: `test_transcript.py` مقابل `solution/dotnet` | تم اختباره: `test_transcript.py` مقابل `solution/java` | تم اختباره: `test_transcript.py` مقابل `solution/rust` | للمرجع فقط |
| مقابض عديمة الحالة مرتبطة بالمتصل عبر النسخ المتماثلة (M1) | تم اختباره: [`17 test_protocol.py`](../../../../03-GettingStarted/17-stateless-core/test_protocol.py) `test_http_two_replicas_and_boundaries` | تم اختباره: السكربت نفسه عبر `npm test` | تم اختباره: السكربت نفسه مقابل `solution/dotnet` | تم اختباره: `StatelessServerTest.handleIsBoundToTheCallerAcrossReplicas` | تم اختباره: `tests/wire.rs` `http_gateway_spreads_calls_and_binds_handles_to_callers` | للمرجع فقط |
| التحقق من الإصدار لكل طلب عبر stdio (M2) | تم اختباره: `17 test_protocol.py` | تم اختباره، مع حل بديل موضّح: لا يتحقق SDK 2.4.0 `serveStdio` إلا من الطلب الأول. راجع [بطاقة TypeScript](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening). | تم اختباره: `17 test_protocol.py` | تم اختباره: `17 test_protocol.py` | تم اختباره: `17 test_protocol.py` | للمرجع فقط |
| يثبّت عميل SDK الإصدار (`ProtocolVersion`، ومخرجات منظّمة تقبل null، ومحتوى مشروح) | تم اختباره: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | تم اختباره: [`protocol.test.mjs`](../../../../03-GettingStarted/tests/javascript/protocol.test.mjs) | تم اختباره: [`SdkContractSmoke.cs`](../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) `ProtocolVersionPinAsync`, `NullableStructuredOutputAsync`, `AnnotatedContentAsync` | لم يتم التحقق: تعرض بطاقة Java العميل الحديث، لكن الاختبارات تشمل الخادم وعميل URL فقط | تم اختباره: `tests/wire.rs` `stdio_client_discovers_and_completes_the_flow` | للمرجع فقط |
| الرجوع إلى إصدار أقدم عند الاتصال بنظير قديم، والحماية من الخفض الصامت، والتمييز بين غير المدعوم والفشل (الدرس 3.20) | تم اختباره: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py)، 25 اختبارًا، بما فيها عمليات تحقق من أدلة بعيدة مؤرخة | تم اختباره: [`solution/typescript`](solution/typescript/README.md), 30 `node --test` حالات، بما فيها خطأ أذونات لا يؤدي مطلقًا إلى الرجوع، وخطأ `structuredContent` | تم اختباره: [`solution/csharp`](solution/csharp/README.md) `SelfTest.cs`، 7 عمليات تحقق؛ يعود SDK إلى stdio عند حدوث `-32010` خطأ في المسبار، لذا يرفضه غلاف المختبر | تم اختباره: [`solution/java`](solution/java/README.md)، 19 اختبار JUnit على API الحديث لـ SDK 2.2.0؛ لا يوجد رجوع تلقائي، لذا يتطلب الخفض موافقة صريحة ويفشل العميل الصارم بوضوح | تم اختباره: [`solution/rust`](solution/rust/README.md), 13 `cargo test` حالات؛ `Discover` يرفض `-32010`, `Auto` يعود إلى | للمرجع فقط |
| التوافق مع المواصفات، `0.2.0-alpha.12` عند `c37eec8` | تم اختباره: 32 سيناريو مطلوبًا لعميل SDK وعناصر تحكم سلبية لكلا الدورين في [`conformance.yml`](../../../../.github/workflows/conformance.yml). يجتاز المكوّن المرجعي 37/سيناريو خادم مطلوبًا دون خط أساس؛ وهذا لا يشهد بمطابقة خادم السلة الأساسي، الذي يحتفظ بـ 29 تحققًا موسومًا `not implemented in lesson scope`. [إحدى محاكيات أدوات اختبار العميل قديمة صراحةً](../../.github/conformance/README.md#sdk-client-and-negative-client) | لم يُبنَ: توجد لغة معيارية واحدة حسب التصميم | لم يُبنَ: توجد لغة معيارية واحدة حسب التصميم | لم يُبنَ: توجد لغة معيارية واحدة حسب التصميم | لم يُبنَ: توجد لغة معيارية واحدة حسب التصميم | للمرجع فقط |

## أنماط التفاعل

| السلوك | Python | TypeScript | C# | Java | Rust | Go (مرجع) |
| --- | --- | --- | --- | --- | --- | --- |
| MRTR `input_required`، ومعرّف طلب جديد، وحالة مبهمة مرتبطة (M7) | تم اختباره: [`18 test_protocol.py`](../../../../03-GettingStarted/18-multi-round-trip/test_protocol.py) | تم اختباره: `npm test` يعمل `18 test_protocol.py` | تم اختباره: `18 test_protocol.py` مقابل `solution/dotnet` | لم يُبنَ: عينة Java 3.18 عميل بوضع URL فقط | لم يُبنَ: لا توجد عينة Rust 3.18؛ [بطاقة Rust](cards/rust.md) تسمي أنواع الاستجابة المتوافقة مع MRTR | للمرجع فقط |
| مجهول `resultType` يُرفض؛ وغيابه يعني الاكتمال للأقران الأقدم فقط (M8) | تم اختباره: [`test_result_type.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | لم يُبنَ | لم يُبنَ | تم اختباره: [`parity_check.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/java/parity_check.py) يعيد كتابة عنصر واحد `resultType` | لم يُبنَ | للمرجع فقط |
| الاستدعاء بوضع URL: الوجهة المحددة، والموافقة، وعدم الجلب المسبق، وإعادة المحاولة لمعرفة النتيجة (m11) | تم اختباره: [`test_url_mode.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | لم يُبنَ | لم يُبنَ | تم اختباره (تكافؤ العميل): `UrlClientTest` و `parity_check.py` | لم يُبنَ | للمرجع فقط |
| `subscriptions/listen`: إقرار، وتصفية، وإعادة الاستماع، دون إعادة تشغيل؛ وتقدّم عبر تدفق الاستدعاء (M4, M9) | تم اختباره: [`test_subscriptions.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | لم يُبنَ: يطلب الموجز استخدام TS أو Python | لم يُبنَ | لم يُبنَ | لم يُبنَ | للمرجع فقط |
| ذاكرة تخزين مؤقت خاصة عبر سياقات التفويض؛ `listChanged` إبطال مرة واحدة (m5) | تم اختباره: [`test_caching.py`](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) | تم اختباره: [`cache.test.ts`](../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | لم يُبنَ | لم يُبنَ | لم يُبنَ | للمرجع فقط |

## الامتدادات

| السلوك | Python | TypeScript | C# | Java | Rust | Go (مرجع) |
| --- | --- | --- | --- | --- | --- | --- |
| تطبيقات MCP (مستقر) مع بديل نصي | لم يُبنَ | تم اختباره: [`server.test.mjs`](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) | لم يُبنَ | لم يُبنَ | لم يُبنَ | للمرجع فقط |
| المهام (تجريبي): تفعيل اختياري، واستطلاع، `tasks/update`، وإلغاء، وربط المتصل، وإعادة التشغيل (M6) | تم اختباره: [`test_tasks.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) | لم يُبنَ | تم اختباره: [`SelfTest.cs`](../../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) مع `ModelContextProtocol.Extensions.Tasks` | غير مدعوم كما هو متوقع: لا يتضمن API الحديث لـ Java SDK 2.2.0 دعمًا لـ Tasks | لم يُبنَ | للمرجع فقط |
| التفاوض على الامتداد، مع الامتداد وبدونه (m1) | تم اختباره: `test_tasks.py` `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task`; [`test_events.py`](../../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) `test_core_is_unchanged_when_the_extension_is_not_offered` | لم يُبنَ | تم اختباره: `SelfTest.cs` | غير مدعوم كما هو متوقع: لا يوجد امتداد Java يخضع للاختبار | لم يُبنَ | للمرجع فقط |
| الأحداث (تجريبي) اختياري | تم اختباره: `test_events.py` | لم يُبنَ | لم يُبنَ | لم يُبنَ | لم يُبنَ | للمرجع فقط |
| التفويض المُدار مؤسسيًا وبيانات اعتماد العميل (مستقر) | تم اختباره: [`test_enterprise_auth.py`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | تم اختباره: [`enterprise-auth.test.ts`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/test/enterprise-auth.test.ts)، عقد أساسي فقط | لم يُبنَ | لم يُبنَ | لم يُبنَ | للمرجع فقط |

## النقل، والبوابة، والتفويض

| السلوك | Python | TypeScript | C# | Java | Rust | Go (مرجع) |
| --- | --- | --- | --- | --- | --- | --- |
| `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*` يطابق المحتوى؛ `400` مع `-32020` (m4) | تم اختباره: [`test_gateway.py`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) | تم اختباره: [`gateway.test.ts`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | لم يُبنَ | لم يُبنَ | لم يُبنَ | للمرجع فقط |
| لا تمنح الترويسات المُسقطة صلاحية؛ رفض النطاق ورفع مستوى المصادقة | تم اختباره: `test_gateway.py` | تم اختباره: `gateway.test.ts` | لم يُبنَ | لم يُبنَ | لم يُبنَ | للمرجع فقط |
| تمرير سياق التتبّع W3C عبر القفزة (m2) | تم اختباره: `test_gateway.py`; [`test_two_replicas.py`](../../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | تم اختباره: `gateway.test.ts` | لم يُبنَ | لم يُبنَ | لم يُبنَ | للمرجع فقط |
| RFC 9207 `iss` التحقق قبل طلب الرمز (m7) | تم اختباره: `test_gateway.py` اختبارات رفع مستوى المصادقة؛ `test_enterprise_auth.py` | تم اختباره: [`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts); `enterprise-auth.test.ts` `rejects an iss mismatch before any token request` | لم يُبنَ | لم يُبنَ | لم يُبنَ | للمرجع فقط |
| CIMD أولًا، وDCR كخيار احتياطي للتوافق (D4, m8) | تم اختباره: `test_enterprise_auth.py` اختبارات التسجيل | تم اختباره: [`registration.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/registration.test.ts), [`dcr.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/dcr.test.ts) | لم يُبنَ | لم يُبنَ | لم يُبنَ | للمرجع فقط |

## ملاحظات عن بُعد

في **2026-12-05 الساعة 01:47 بالتوقيت العالمي UTC**, لاحظ Python `mcp==2.3.0` نقطة نهاية Microsoft العامة
Learn. تفصل [اللقطات المؤرخة وخطوات إعادة الإنتاج](remote-observations/README.md)
بين فشل المسبار الحديث والاتصال القديم المحدد صراحةً.

| السلوك عن بُعد | الأدلة والحالة |
| --- | --- |
| يوليو `server/discover` | غير مدعوم حسب الملاحظة: تضمّن HTTP 200 `-32601`. رفض العميل الصارم الخفض؛ ولم يثبت دعم يوليو. |
| التهيئة القديمة وسرد الفهرس | لوحظ: تفاوض اتصال منفصل على **2025-06-18** وسرد ثلاثة أدوات عامة. لم يُستدعَ أي منها. |
| التفويض، والاشتراكات، والامتدادات، وتنفيذ الأدوات | لم يتم التحقق: بيانات وصفية فقط؛ لم تُختبر الإمكانات المعلنة. |
| نقاط نهاية Foundry Toolbox المستضافة | لم يتم التحقق: لم تُستخدم نقطة نهاية مشروع أو بيانات اعتماد. [3.16](../16-foundry-toolbox/README.md) و [صندوق أدوات Foundry 5.x](../../05-AdvancedTopics/mcp-foundry-toolbox/README.md) يحتفظان بتحفظاتهما؛ وتستخدم عميلاتهما ملفات اختبار محلية في CI. |
| Inspector وVS Code والمضيفات التفاعلية الأخرى | لم يتم التحقق عبر هذه الملاحظة: فهي تستخدم عميل Python SDK، وليس تلك المضيفات. |

تتحقق الفحوصات المحلية `RemoteObservationTests` من هذه اللقطات دون الاتصال بـ
Microsoft Learn، بما في ذلك تأكيد بالنفي لا يثبت يوليو
الدعم. يمكن لنقطة نهاية مستضافة أن تتغير بشكل مستقل عن SDK أو هذه اللقطات؛ لا تحوّل ملاحظةً إلى ضمان للبروتوكول.
لا تحوّل ملاحظةً إلى ضمان للبروتوكول.

## كيفية تحديث هذه الصفحة

1. أضف خلية أو غيّرها فقط مع اختبار تشغّله CI للعينة، أو مع ذكر
   سبب UNVERIFIED.
2. سجّل التاريخ وإصدارات SDK التي تحققت منها.
3. إذا أضافت إحدى حِزم SDK ميزةً كان من **المتوقع عدم دعمها**, غيّر الخلية
   فقط بعد نجاح الاختبار.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->