# رحّل نظيرًا من إصدار نوفمبر وأثبت البروتوكول الذي استُخدم

> يستهدف هذا الدرس [مواصفة MCP بتاريخ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

لا تخبرك ترقية SDK بالبروتوكول الذي يستخدمه اتصالك. فقد
ينتهي الأمر بعميل مصمم لإصدار 2026-07-28 إلى التواصل بإصدار 2025-11-25 مع
خادم قديم دون حدوث أي إخفاق. في هذا المختبر، تستكشف النظراء القدامى والجدد، وتعود
إلى إصدار نوفمبر فقط عندما تكون قد سمحت بذلك، وتسجل تتبعًا للاتصالات
يثبت الإصدار الذي استُخدم.

تخيل الأمر كمكالمة هاتفية تبدأها بالسؤال: «هل تتحدث
اللهجة الجديدة؟» إذا أجابك بها، تتابع. وإذا قال: «نعم، ولكن
بهذه الإصدارات فقط»، تختار أحدها وتستمر باللهجة الجديدة. وإذا
ارتبك أو لم يجب، تنتقل إلى اللهجة القديمة، ولكن فقط إذا كان
مسموحًا لك بذلك. وإذا قال: «غير مسموح لك بالاتصال بهذا الرقم»،
فلا تغيّر اللهجة. بل تذهب للحصول على الإذن.

## أهداف التعلم

- مقارنة اتصال 2025-11-25 باتصال 2026-07-28 على مستوى الاتصالات.
- الاستكشاف باستخدام `server/discover` والتعامل مع كل نتيجة تحددها المواصفة.
- جعل العميل الذي يتطلب 2026-07-28 يفشل بصورة واضحة بدلًا من الرجوع إلى إصدار أقدم.
- إبقاء أخطاء الأذونات خارج منطق الرجوع إلى إصدار أقدم.
- الإبلاغ عن الميزة غير المدعومة بطريقة مختلفة عن الميزة التي فشلت.
- العثور على فروق الترحيل لكل من Python وTypeScript وC#وJava وRust،
  والتحقق من كل منها بمقارنتها بسجل اتصالات مشترك واحد.

## المتطلبات المسبقة

أكمل درس [الطلبات عديمة الحالة والمقابض الصريحة](../17-stateless-core/README.md)
أولًا. يقدّم هذا الدرس `server/discover`، و `_meta`لكل طلب، و
سجل الاتصالات المشترك الذي يعيد هذا المختبر استخدامه.

| اللغة | بيئة التشغيل | إصدار SDK المثبّت | التعليمات |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [حل Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [حل TypeScript](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [C# الحل](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [حل Rust](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [حل Java](solution/java/README.md) |

يُجرى المختبر دون اتصال بالإنترنت. كل نظير عملية محلية، ولا حاجة إلى موارد سحابية أو
بيانات اعتماد. Python هو المسار الرئيسي، ويخدم نظيرا Python المثبتان
في [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) جميع اللغات. أما حلول TypeScript و
C#وRust وJava فتشغّل النظيرين نفسيهما باستخدام SDK الخاص بكل منها،
وتسجل تتبعها الخاص. لا يدعم Java SDK 2.2.0 الرجوع التلقائي، لذا يجعل حل Java
الرجوع إلى إصدار أقدم خيارًا صريحًا. وتحصل كل لغة أيضًا على
[بطاقة ترحيل](#language-deltas). أما Go فهو ملاحظة مرجعية فقط.

## ما الذي تغير بين الإصدارين

يزيل [سجل تغييرات 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
المصافحة `initialize` والجلسات (SEP-2575, SEP-2567). وتعرض
هذه الصفوف التغييرات التي يمكن رؤيتها على مستوى الاتصالات:

| | 2025-11-25 (قبل) | 2026-07-28 (بعد) |
| --- | --- | --- |
| بدء الاتصال | `initialize`، ثم `notifications/initialized` | استكشاف `server/discover` اختياري |
| موضع الإصدار | في المصافحة، مرة واحدة لكل اتصال | في `_meta` مع كل طلب |
| هوية الخادم | `serverInfo` في نتيجة `initialize` الموجودة في | `io.modelcontextprotocol/serverInfo` في النتيجة `_meta` |
| الحالة | جلسة لكل اتصال (`Mcp-Session-Id` عبر HTTP) | لا توجد؛ كل طلب مستقل بذاته ([دورة الحياة](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| النتائج | كائنات نتائج عادية | تتضمن `resultType`، مثل `"complete"` (SEP-2322)؛ وتتضمن نتائج القوائم أيضًا `ttlMs` و `cacheScope` (SEP-2549) |
| عدم تطابق الإصدار | يختار الخادم إصدارًا في رده | `-32022` `UnsupportedProtocolVersionError` مع `data.supported` ([تحديد الإصدارات](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

في Python، تغيير الخادم بسيط. `MCPServer` يحل محل `FastMCP`، وتظل
العملية نفسها تقبل مصافحة عميل قديم. لهذا السبب أنتج خادم واحد،
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py)، تتبعي ما قبل
التغيير وما بعده أدناه:

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

أما تغيير العميل فهو موضع اختباء حالات الرجوع إلى إصدار أقدم. فالطبقات المبنية يدويًا لا تزال تتحدث
بإصدار 2025-11-25 على SDK 2.3.0. ويجري `Client` الاستكشاف افتراضيًا:

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

تتضمن [بطاقة Python](cards/python.md) الصورتين الكاملتين لما قبل التغيير وما بعده، مع
جدول الأوضاع والتتبعات المسجلة.

## قراءة الاتصالات: قبل التغيير وبعده والرجوع إلى إصدار أقدم

هذا هو سجل المختبر المشروح. وقد أُنشئ من التتبعات الثلاثة المعتمدة
في [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces). يمثل كل سطر `→` أو `←`
رسالة JSON-RPC واحدة مضغوطة، مع وضع `…` حيث حُذفت حقول.
`→` يعني من العميل إلى الخادم، و `←` يعني من الخادم إلى العميل.

```text
# BEFORE: 2025-11-25 (before-2025-11-25.jsonl)
# [1] A handshake opens the connection. The version appears once, in params.
→ {"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{"name":"migration-lab","version":"1.0.0"}}}
# [2] The server fixes the version for the whole connection.
← {"jsonrpc":"2.0","id":1,"result":{"capabilities":{…},"protocolVersion":"2025-11-25","serverInfo":{"name":"modern-weather","version":"2.0.0"}}}
# [3] The client confirms. The connection is now the session.
→ {"jsonrpc":"2.0","method":"notifications/initialized"}
# [4] Later requests carry no version, so this line alone can't prove the era.
→ {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_forecast","arguments":{"city":"Seattle"}}}
# [5] No resultType.
← {"jsonrpc":"2.0","id":3,"result":{"content":[…],"isError":false,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"}}}

# AFTER: 2026-07-28 (after-2026-07-28.jsonl), same server, Client(mode="auto")
# [6] No handshake. The probe carries its own _meta.
→ {"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientInfo":{…},"io.modelcontextprotocol/clientCapabilities":{}}}}
# [7] A DiscoverResult: supportedVersions, cache hints, and serverInfo in _meta.
← {"jsonrpc":"2.0","id":1,"result":{"cacheScope":"private","capabilities":{…},"resultType":"complete","supportedVersions":["2026-07-28"],"ttlMs":0,"_meta":{"io.modelcontextprotocol/serverInfo":{…}}}}
# [8] Every request repeats the version, so every line is evidence.
→ {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_forecast","arguments":{"city":"Seattle"},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",…}}}
# [9] The same structuredContent, now with resultType.
← {"jsonrpc":"2.0","id":3,"result":{"content":[…],"isError":false,"resultType":"complete","structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"_meta":{…}}}

# FALLBACK: a frozen 2025-11-25 peer, legacy allowed (fallback-legacy-peer.jsonl)
# [10] The same probe goes out.
→ {"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",…}}}
# [11] The old server doesn't know the method.
← {"jsonrpc":"2.0","id":1,"error":{"code":-32601,"message":"Method not found"}}
# [12] The recorder writes why it fell back, then the handshake runs.
{"event":"fallback","reason":"server/discover failed with -32601 (Method not found)"}
→ {"jsonrpc":"2.0","id":2,"method":"initialize","params":{"protocolVersion":"2025-11-25",…}}
```

تحتوي ملفات التتبع أيضًا على سجلات `event` مثل `probe` و `negotiated`.
هذه ملاحظات العميل، وليست رسائل اتصالات. يتجاهل `prove_revision()` هذه السجلات
ويحدد الحقبة من الرسائل وحدها.

> [!TIP]
> هذا السجل مخصص للقراءة. أما السجل الذي يتحقق منه آليًا فهو
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) في
> درس الأساس عديم الحالة. ويعيد [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> تشغيله مقابل خادم أي لغة، كما هو موضح في
> [التحقق من كل لغة باستخدام سجل واحد](#check-every-language-against-one-transcript).

## تحديد وقت الرجوع إلى إصدار أقدم

تنص [قواعد التوافق مع الإصدارات السابقة لـ stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
على أن العميل الذي يدعم الحقبتين **ينبغي له** الاستكشاف باستخدام `server/discover`
قبل أي طلب آخر. وتحدد النتيجة الحقبة:

```mermaid
flowchart TD
    P["Send server/discover with _meta version 2026-07-28"] --> Q{"What came back?"}
    Q -->|DiscoverResult with a mutual version| M["Modern: use 2026-07-28"]
    Q -->|"-32022 with a supported list"| R{"Mutual modern version?"}
    R -->|Yes, first attempt| P
    R -->|No| N["Fail: no mutual version"]
    Q -->|"-32020 or -32021"| E["Fail: the modern peer refused"]
    Q -->|Permission error, HTTP 401 or 403| A["Fail: fix credentials, never downgrade"]
    Q -->|Any other error, a non-discover result, or stdio silence| L{"Legacy allowed?"}
    L -->|Yes| I["initialize at 2025-11-25"]
    L -->|No| D["Fail loudly: DowngradeRefusedError"]
    M --> T["Trace proves the revision"]
    I --> T
```

يجب ألا **يعتمد** الرجوع إلى إصدار أقدم على رمز خطأ محدد، لأن
الخوادم القديمة ترد على طلب غير معروف يُرسل قبل`initialize` بـ«أخطاء تحددها
التنفيذات (عادةً `-32601` أو `-32602`) أو لا ترد إطلاقًا»
([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### نتائج stdio

| نتيجة الاستكشاف | حكم المواصفة | في هذا المختبر `negotiate()` | في SDK 2.3.0 `mode="auto"` | الاختبار |
| --- | --- | --- | --- | --- |
| (أ) `DiscoverResult` | حديث. اختر إصدارًا من `supportedVersions`. | حديث | حديث | `test_discover_success_runs_modern` |
| (ب) `-32022` مع إصدار مشترك | حديث. استخدم إصدارًا مدرجًا؛ ولا تنتقل إلى الإصدار القديم احتياطيًا. | يعيد المحاولة مرة واحدة بهذا الإصدار | يعيد المحاولة مرة واحدة | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`، دون إصدار مشترك | حديث. لا تنتقل إلى الإصدار القديم احتياطيًا. | `NoMutualVersionError` | يرفع خطأً إذا `supported` لم يسرد إلا إصدارات حديثة؛ وإلا فينتقل إلى الإصدار القديم احتياطيًا | `test_no_mutual_version_never_falls_back` |
| `-32020` أو `-32021` | تُشير الأخطاء الحديثة المعروفة إلى أن الخادم حديث | `ModernPeerError` | ينتقل إلى الإصدار القديم احتياطيًا | `test_other_modern_errors_never_fall_back` |
| (ج) `-32601`, `-32602`، أو خطأً آخر، أو نتيجةً ليست `DiscoverResult` | قديم. انتقل إلى الإصدار القديم احتياطيًا. | ينتقل إلى الإصدار القديم احتياطيًا فقط إذا كان ذلك مسموحًا | ينتقل إلى الإصدار القديم احتياطيًا | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (د) لا يرد خلال مهلة زمنية | قديم. انتقل إلى الإصدار القديم احتياطيًا. | ينتقل إلى الإصدار القديم احتياطيًا فقط إذا كان ذلك مسموحًا؛ ويمكن ضبط المهلة | ينتقل إلى الإصدار القديم احتياطيًا بعد 10 ثوانٍ | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| خطأ صلاحيات (`-32010`، وهو رمز تحدده آلية التنفيذ ويستخدمه هذا المختبر) | بحسب النص الحرفي، «أي خطأ آخر»، لذا يُعدّ الإصدار قديمًا | `PermissionDeniedError`؛ ولا ينتقل أبدًا إلى الإصدار القديم احتياطيًا | ينتقل إلى الإصدار القديم احتياطيًا | `test_permission_error_on_the_probe_never_falls_back` |

يأتي عمود حزمة تطوير البرمجيات (SDK) من `negotiate_auto` في
`mcp/client/_probe.py` (L52-114). تعيد حزمة تطوير البرمجيات (SDK) المحاولة عند وجود `-32022` (L72-77)
وترسل `initialize` لكل خطأ آخر في JSON-RPC (L80-81). أما فحصها
للمهلة الزمنية فهو `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

يمثل صف الصلاحيات مخالفةً واحدة متعمدة في المختبر للنص الحرفي للمواصفة، أي
لـ
[صفحة تعيين الإصدارات](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
التي تقول إن أي شيء بخلاف خطأ حديث معروف «يشير إلى خادم
قديم». أما المختبر فيتعامل مع خطأ الصلاحيات على أنه لا يقدم دليلًا في أي من الاتجاهين،
ويتوقف. وهذا خيار متاح دائمًا للعميل: فالعميل الذي لا يدعم إلا الإصدارات الحديثة سيفشل هنا
على أي حال، كما أن طلبًا `initialize` يُرسل دون صلاحية لا يحل
مشكلة الصلاحيات.

### نتائج Streamable HTTP

في HTTP، يجوز لعميل يدعم كلا الجيلين **MAY** أن يجرّب طلبًا حديثًا أولًا. وفي
`400 Bad Request`، ينبغي له أن **SHOULD** يفحص المتن: فالخطأ الحديث المعروف
يعني إعادة المحاولة أو تصحيح الطلب، أما المتن الفارغ أو غير المعروف فيعني
الانتقال إلى الإصدار القديم احتياطيًا
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| الاستجابة | هذا المختبر | الاختبار |
| --- | --- | --- |
| 400 مع متن فارغ | مرشح للإصدار القديم. ينتقل إلى الإصدار القديم احتياطيًا فقط إذا كان ذلك مسموحًا. | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 أو 403 | `PermissionDeniedError`، حتى عندما يكون الانتقال إلى الإصدار القديم مسموحًا | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx أو 405 أو 3xx أو انتهاء المهلة | `PeerUnavailableError`. الانقطاع ليس دليلًا على الجيل. | تغطيه شيفرة السياسة؛ لا يوجد نظير ثابت |

تتعلق قاعدة HTTP بمتون `400` الاستجابات. أما `401` أو `403` فمصدره
[التفويض](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
لا تعيين الإصدارات، لذا لا يتعامل معه المختبر أبدًا على أنه دليل على الجيل. وتتبع سياسة الفحص في حزمة تطوير البرمجيات (SDK) لـTypeScript النهج نفسه. أما الإصدار 2.3.0 من حزمة تطوير البرمجيات (SDK) فلا يفعل ذلك:
فسياسة الفحص `mode="auto"` مختلفة: عبر HTTP،
يتحول 401 مجرد إلى خطأ JSON-RPC، ويخفض العميل الإصدار.
`test_sdk_auto_mode_downgrades_on_a_bare_401` يسجل
هذا السلوك لتتضح لك أسباب تضمين المختبر غلافًا حوله.

> [!IMPORTANT]
> إن خفض الإصدار بسبب رمز مميز مفقود يخفي المشكلة الحقيقية. يتصل العميل بإصدار 2025-11-25، ثم يفشل لاحقًا، أو يعمل بميزات أقل،
> ولا أحد يتحقق من بيانات الاعتماد. ارفع أخطاء الصلاحيات قبل التفكير في
> الجيل.
> الجيل.

## اجعل خفض الإصدار الصامت يفشل

ينص جدول التوافق في المواصفة على أن العميل الذي لا يدعم إلا الإصدارات الحديثة يفشل عند اتصاله بخادم
قديم، وينبغي للعميل أن **SHOULD** يجري فحصًا أولًا كي يفشل
على نحو حتمي و«يعرض للمستخدم خطأً يمكنه التصرف بناءً عليه»
([تعيين الإصدارات](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
يفرض المختبر ذلك مرتين:

1. **وقت الاتصال.** `negotiate(allow_legacy=False)` يرفع خطأً
   `DowngradeRefusedError` عندما يشير الفحص إلى إصدار قديم.
2. **من التتبّع.** `require_modern(records)` يرفع خطأً `SilentDowngradeError`
   ما لم يُظهر الاتصال نجاح `server/discover` وكل طلب لاحق
   يحمل `2026-07-28` في `_meta`. استخدمه كحاجز في التكامل المستمر (CI).

`test_client_requiring_modern_fails_loudly_on_old_peer` يغطي الحالتين.
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` يوضح
سبب أهمية الحاجز الثاني: `Client(mode="2026-07-28")` لا يجري فحصًا، لذا
ينفذ النظير القديم `tools/call` قبل أن ترفض حزمة تطوير البرمجيات (SDK) الرد. ويُظهر التتبّع
أن الاستدعاء نُفذ، كما `require_modern` يشير إلى ذلك.

## غير مدعوم لا يعني فشلًا

عندما لا يعلن النظير عن قدرة، أو لا يسرد أداةً، يُبلغ المختبر
عن ذلك `unsupported` ولا يرسل شيئًا. أما النتيجة `failed` فتعني أن الطلب
أُرسل وأن شيئًا ما تعطل: خطأ JSON-RPC، أو `isError`، أو نتيجة
تخالف `outputSchema`الأداة. وهذان الأمران يتطلبان إصلاحين مختلفين. فغير المدعوم
يعني اختيار مسار آخر، أما الفشل فيعني التحقيق في السبب.

تنص [مواصفة الأدوات](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
على أن الخوادم **MUST** تعيد نتائج منظَّمة مطابقة لمخطط المخرجات، وأن على العملاء
أن **SHOULD** يتحققوا من صحتها. ويتحقق الإصدار 2.3.0 من حزمة تطوير البرمجيات (SDK) منها عند
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) ويرفع الخطأ «Invalid structured content returned by tool» (L1154). ويبلغ
المختبر عن ذلك بوصفه `failed`، في كلا الجيلين.

| الحالة | النتيجة | الاختبار |
| --- | --- | --- |
| `structuredContent` مطابق `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` مخالف `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| نظير قديم لا يدعم قدرة الموارد | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## الفروقات بين اللغات

تُبقي كل حزمة تطوير برمجيات (SDK) الإصدار 2025-11-25 كإعداد افتراضي في موضع ما، لذا قد لا يؤدي التحديث وحده إلى
نقلك من المراجعة القديمة. يوضح هذا الجدول ما ينبغي تغييره. وتحتوي كل بطاقة على
التفاصيل وأسطر المصدر.

| اللغة | قبل (نمط 2025-11-25) | بعد (2026-07-28) | فخ خفض الإصدار | المصدر | البطاقة |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` مع `mode="auto"` أو `mode="2026-07-28"` | عبر HTTP، `mode="auto"` يخفض الإصدار عند تلقي 401 مجرد؛ وتجاوز الإصدار المحدد لا يجري أي فحص | [الترحيل إلى الإصدار 2](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` الإصدار 1.x؛ `server.connect(new StdioServerTransport())`; `client.connect(transport)` | العميل والخادم والمكوّن الأساسي بالإصدار 2.4.0 أو `@modelcontextprotocol/node` 2.1.2; `serveStdio()` أو `createMcpHandler()` مع `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | إعداد افتراضي `connect()` ما زال يستخدم مصافحة 2025 | [دعم 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | HTTP ذو الحالة؛ `ProtocolVersion` متروك عند مراجعة سابقة | `ProtocolVersion = "2026-07-28"` في خيارات الخادم والعميل؛ `WithHttpTransport(o => o.Stateless = true)` | يلجأ العميل غير المثبّت إلى البديل بعد مرور 5 ثوانٍ `DiscoverProbeTimeout`، وهو ما قد يفوته عند البدء البارد | [إصدار v2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` و `.client`، بما في ذلك الخادم القديم عديم الحالة | `io.modelcontextprotocol.modern.server.McpServer` و `.modern.client.McpClient`؛ Spring AI `protocol=MODERN` | الخادم القديم عديم الحالة لا يستخدم مراجعة 2026-07-28؛ ويظل Spring AI على الوضع القديم دون هذا الإعداد | [إصدار v2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` مع `ClientLifecycleMode::Discover` أو `Auto`; `with_legacy_session_mode(false)` | `serve()` لا يزال يعمل `initialize` | [إصدار rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

لا تُعد Go وRuby مسارين في هذه الدورة. وتتناول
[الملاحظات المرجعية لـ Go وRuby](cards/reference-go-ruby.md) ما يخص Go 1.9.0، وهو
`StreamableHTTPOptions.Stateless` وحافلة الاشتراكات في Ruby 1.13.0.

> [!NOTE]
> تستند صفوف الفروق إلى ملاحظات الإصدارات الموسومة والشيفرة المصدرية لكل SDK.
> شُغّل نص التفاعل المشترك أدناه بكل لغة في 2026-12-04. وتوضح كل بطاقة
> أيّاً من مقتطفاتها الأخرى شغّله مؤلفها.

### تحقق من كل لغة باستخدام نص تفاعل واحد

يعيد الخادم الأساسي عديم الحالة لكل لغة تشغيل نص التفاعل نفسه ذي الخطوات التسع
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) باستخدام
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py). شغّل كلاً منها من
`03-GettingStarted/17-stateless-core/solution/<language>`:

| اللغة | المجلد | البناء | اختبار نص التفاعل | التشغيل هنا |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | نعم: `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` ثم `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | نعم، مع حل بديل لـ stdio (انظر أدناه) |
| C# | `dotnet` | `dotnet restore` ثم `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | نعم: `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | نعم: `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | نعم: `Ran 1 test`, `OK` |

تستخدم الأوامر مسارات Windows. في macOS أو Linux، استخدم الشرطات المائلة للأمام.
يشغّل التكامل المستمر للأمثلة نص التفاعل نفسه للغات الخمس جميعها.

كشف نص التفاعل عن اختلاف واحد في SDK. إذ يتوقف المكوّن التالي في TypeScript SDK 2.4.0 `serveStdio`
عن التحقق من إصدار البروتوكول بعد أول طلب حديث، مما أدى إلى وصول
إصدار غير مدعوم إلى الخادم بدلاً من إرجاع `-32022`. ويضيف
حل TypeScript فحصاً مسمّى لكل طلب. وتوضح
[بطاقة TypeScript](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
ذلك.

تسرد [مصفوفة القدرات](capability-matrix.md) لكل ميزة
ولغة، الاختبار الذي يثبت دعمها، والحالات المتوقع ألا تكون
مدعومة، وسبب تصنيف الخلية على أنها UNVERIFIED.

توضح [الملاحظة الاختيارية المؤرخة عن بُعد](remote-observations/README.md) سبب
أهمية هذا التمييز: ففي 5 ديسمبر، رفض Microsoft Learn الاكتشاف الحديث،
بينما تفاوض اتصال قديم اختير بشكل منفصل على الإصدار 2025-06-18.
لا تغير التسجيلات هدف الدورة المحدد لشهر يوليو. ويظل المختبر العادي دون اتصال.

## تجيب مستويات SDK والأدوات عن أسئلة مختلفة

- **مستويات SDK.** في [قائمة SDK](https://modelcontextprotocol.io/docs/sdk),
  تندرج Rust وRuby ضمن المستوى 1 وJava ضمن المستوى 2. ولا يضمن المستوى
  دعم الإضافات: إذ تنص [صفحة مستويات SDK](https://modelcontextprotocol.io/community/sdk-tiers)
  على أن الإضافات مثل Tasks «ليست مطلوبة لأي مستوى».
- **ثلاثة فحوص، ثلاثة أسئلة.** تجيب استعادة الحزم عن السؤال: «هل يمكن حل
  الإصدارات المثبّتة؟» ويجيب نجاح [Inspector 2.17.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0)
  عن السؤال: «هل استجاب هذا الخادم لهذا العميل بعينه؟» ويجيب اجتياز سيناريو
  [المطابقة في المشروع الأصلي](https://github.com/modelcontextprotocol/conformance)
  عن السؤال: «هل يتصرف الخادم كما يتوقع ذلك السيناريو؟»
  نُشر Conformance v0.1.16 في 2026-03-27، قبل مراجعة
  2026-07-28، لذا تحقق من أن السيناريو يغطي المراجعة التي تستهدفها. ولا يخبرك أي من
  الفحوص الثلاثة بالمراجعة التي استخدمها اتصال معين. أما سجل التتبع
  فيخبرك بذلك.

## تشغيل المختبر

من [`solution/python`](solution/python/README.md)، ثبّت SDK المحدد
وجرّب نظيراً حديثاً، ثم نظيراً قديماً:

```powershell
python -m pip install -r requirements.txt
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
```

المخرجات المتوقعة:

```text
Negotiated: modern 2026-07-28 (server/discover returned a DiscoverResult)
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: ok - 0 resources
Trace proves: modern 2026-07-28 (server/discover succeeded and every later request carried 2026-07-28)

DowngradeRefusedError: server/discover failed with -32601 (Method not found). The peer may be a 2025-11-25 server, but this client requires 2026-07-28 and won't fall back to initialize.
Trace proves: unproven (requests were answered, but no handshake or discovery succeeded)

Negotiated: legacy 2025-11-25 (server/discover failed with -32601 (Method not found))
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: unsupported - the peer doesn't advertise the resources capability
Trace proves: legacy 2025-11-25 (initialize negotiated 2025-11-25)
```

ينتهي الأمر الثاني برمز الخروج 1 عمداً. ويسرد
[حل Python](solution/python/README.md) النظراء الآخرين: نظيراً صامتاً،
وآخر يرسل بيانات غير صالحة، وثالثاً يرفض مع إرجاع خطأ أذونات.

## التحقق

من `solution/python`، شغّل:

```powershell
python -W error -m unittest -v test_migration
```

توقع ظهور `Ran 25 tests` و `OK`. لا تحتاج مجموعة الاختبارات إلى شبكة، كما تمرر الاختبارات
التي تنتظر نظيراً صامتاً مهلة قدرها 0.5 ثانية بدلاً من الانتظار. وهي
تتحقق أيضاً مما يلي:

- تثبت سجلات التتبع المحفوظة قبل التغيير وبعده وعند الرجوع للبديل استخدام 2025-11-25،
  و2026-07-28، والرجوع المتعمد إلى البديل، كما يطابقها تسجيل جديد
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- يرفض SDK 2.3.0 التعليق التوضيحي `x-mcp-header` على المعامل `float` عند
  تسجيل الأداة (`test_x_mcp_header_is_validated_at_registration`).
  ولا تسمح [مواصفات الأدوات](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  بالتعليق التوضيحي إلا على معاملات الأعداد الصحيحة والسلاسل النصية والقيم المنطقية.

يربط [ملف README الخاص بحل Python](solution/python/README.md#verify) الاختبارات الخمسة والعشرين جميعها
بما يثبته كل منها.

## مصادر المعلومات

- المواصفة 2026-07-28:
  [التوافق مع الإصدارات السابقة لـ stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [التوافق مع الإصدارات السابقة لـ Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [ترقيم الإصدارات](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [دورة الحياة](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [الأدوات](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  و [سجل التغييرات](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`، و
  `src/mcp/server/mcpserver/tools/base.py`. وتصف
  [ملاحظات إصدار v2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  عملية التحقق من `x-mcp-header` عند التسجيل (#3620).
- تُدرج مصادر TypeScript وC#وJava وRust وGo وRuby في كل
  [بطاقة](#language-deltas).
- تستخدم النظائر المجمّدة في `solution/python` المكتبة القياسية فقط لبايتات
  السلك الخاصة بها، لذا لا يمكن لترقية SDK تغيير ما ترسله.

عُد إلى [مسار تعلّم الوحدة](../README.md#your-learning-path).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->