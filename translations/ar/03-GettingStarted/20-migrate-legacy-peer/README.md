# رحّل نظيرًا من إصدار نوفمبر وأثبت البروتوكول الذي تم تشغيله

> يستهدف هذا الدرس [مواصفة MCP بتاريخ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

لا يخبرك تحديث SDK بالبروتوكول الذي يستخدمه اتصالك. فقد يظل
عميل مبني لإصدار 2026-07-28 يتحدث إلى خادم قديم باستخدام 2025-11-25،
ولا يحدث أي فشل. في هذا المختبر، تفحص النظائر القديمة والجديدة، وتتراجع
إلى إصدار نوفمبر فقط عندما تسمح بذلك، وتسجل تتبعًا على مستوى السلك
يثبت الإصدار الذي تم تشغيله.

تخيل الأمر كمكالمة هاتفية تبدأ فيها بسؤال: «هل تتحدث باللهجة الجديدة؟»
إذا أجابك بها، تتابع. وإذا قال: «نعم، ولكن هذه الإصدارات فقط»،
تختار واحدًا منها وتواصل باللهجة الجديدة. وإذا ارتبك أو لم يجب،
تنتقل إلى اللهجة القديمة، ولكن فقط إذا كان مسموحًا لك. أما إذا قال: «غير مسموح
لك الاتصال بهذا الرقم»، فلا تنتقل إلى لهجة أخرى. بل تذهب للحصول على الإذن.
وتحصل على الإذن.

## أهداف التعلّم

- قارن اتصالًا بإصدار 2025-11-25 باتصال بإصدار 2026-07-28 على مستوى السلك.
- استطلع باستخدام `server/discover` وتعامل مع كل نتيجة تحددها المواصفة.
- أنشئ عميلًا يشترط 2026-07-28 ليُظهر فشلًا واضحًا بدلًا من الرجوع إلى إصدار أقدم.
- أبقِ أخطاء الإذن خارج منطق الرجوع إلى إصدار أقدم.
- أبلغ عن ميزة غير مدعومة بطريقة مختلفة عن ميزة فاشلة.
- اعثر على فروق الترحيل في Python وTypeScript وC#وJava وRust، و
  تحقق من كل منها باستخدام سجل تتبع سلكي مشترك واحد.

## المتطلبات الأساسية

أكمل [الطلبات عديمة الحالة والمقابض الصريحة](../17-stateless-core/README.md)
أولًا. فهو يعرّف `server/discover`و، لكل طلب، `_meta`وسجل التتبع السلكي المشترك الذي يعيد هذا المختبر استخدامه.
سجل التتبع السلكي الذي يعيد هذا المختبر استخدامه.

| اللغة | بيئة التشغيل | إصدار SDK المثبت | التعليمات |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [حل Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [حل TypeScript](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [حل C# الحل](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [حل Rust](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2، Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [حل Java](solution/java/README.md) |

المختبر غير متصل بالإنترنت. كل نظير عملية محلية، ولا حاجة إلى موارد سحابية أو
بيانات اعتماد. المسار الرئيسي يستخدم Python، وتخدم النظائر المجمدة لـPython
في [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) كل اللغات. وتقود حلول TypeScript و
وC#وRust وJava النظائر نفسها باستخدام SDK الخاصة بها
وتسجل تتبعاتها الخاصة. لا يتضمن Java SDK 2.2.0 رجوعًا تلقائيًا، لذا يجعل حل Java
الرجوع إلى إصدار أقدم خيارًا صريحًا. وتحصل كل لغة أيضًا على بطاقة
[ترحيل](#language-deltas). أما Go فهي ملاحظة مرجعية فقط.

## ما الذي تغير بين الإصدارين

يزيل [سجل تغييرات 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
كلًا من `initialize` المصافحة والجلسات (SEP-2575 وSEP-2567). وهذه
الصفوف هي التغييرات التي يمكنك رؤيتها على السلك:

| | 2025-11-25 (قبل) | 2026-07-28 (بعد) |
| --- | --- | --- |
| الافتتاح | `initialize`ثم `notifications/initialized` | اختياري `server/discover` استطلاع |
| موضع الإصدار | في المصافحة، مرة واحدة لكل اتصال | في `_meta` مع كل طلب |
| هوية الخادم | `serverInfo` في `initialize` النتيجة | `io.modelcontextprotocol/serverInfo` في النتيجة `_meta` |
| الحالة | جلسة واحدة لكل اتصال (`Mcp-Session-Id` على HTTP) | لا شيء؛ كل طلب مستقل بذاته ([دورة الحياة](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| النتائج | كائنات نتائج عادية | تحمل `resultType`مثل `"complete"` (SEP-2322)؛ وتحمل نتائج القوائم أيضًا `ttlMs` و `cacheScope` (SEP-2549) |
| عدم تطابق الإصدار | يختار الخادم إصدارًا في رده | `-32022` `UnsupportedProtocolVersionError` مع `data.supported` ([إدارة الإصدارات](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

في Python، تغيير الخادم بسيط. `MCPServer` يستبدل `FastMCP`، وتظل
العملية نفسها تقبل مصافحة عميل قديم. لهذا السبب أنتج الخادم نفسه
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py)، كلا التتبعين، قبل
وبعد، أدناه:

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

تغيير العميل هو الموضع الذي تختبئ فيه عمليات الرجوع إلى إصدار أقدم. فالطبقات المنشأة يدويًا لا تزال تتحدث
بإصدار 2025-11-25 على SDK 2.3.0. `Client` يجري استطلاعًا افتراضيًا:

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

تتضمن [بطاقة Python](cards/python.md) النسختين قبل وبعد بالكامل، مع
جدول الأوضاع والتتبعات المسجلة.

## اقرأ ما على السلك: قبل وبعد والرجوع إلى إصدار أقدم

هذا هو سجل التتبع المشروح للمختبر. وهو مبني على التتبعات الثلاثة المعتمدة
في [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces). كل `→` أو `←`
سطر هو رسالة JSON-RPC واحدة، مضغوطة، مع `…` الحقول التي حُذفت.
`→` يشير إلى اتجاه العميل إلى الخادم، و `←` يشير إلى اتجاه الخادم إلى العميل.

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

تتضمن ملفات التتبع أيضًا `event` سجلات مثل `probe` و `negotiated`.
هذه ملاحظات العميل وليست رسائل على السلك. `prove_revision()` يتجاهل
هذه الملاحظات ويحدد الحقبة استنادًا إلى الرسائل وحدها.

> [!TIP]
> هذا السجل للقراءة. أما السجل الذي يجري التحقق منه آليًا فهو
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) في
> درس النواة عديمة الحالة. [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> يعيد تشغيله على خادم أي لغة، كما هو موضح في
> [تحقق من كل لغة باستخدام سجل تتبع واحد](#check-every-language-against-one-transcript).

## حدّد متى تتراجع إلى إصدار أقدم

تنص [قواعد التوافق مع الإصدارات السابقة في stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
على أن العميل الذي يدعم الحقبتين **ينبغي له** أن يستطلع باستخدام `server/discover`
قبل أي طلب آخر. والنتيجة هي التي تحدد الحقبة:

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

يجب ألا **يرتبط** الرجوع إلى إصدار أقدم برمز خطأ محدد بعينه، لأن الخوادم القديمة تجيب عن طلب
ما قبل`initialize` غير المعروف بأخطاء «تحددها جهة التنفيذ
— (وغالبًا ما تكون `-32601` أو `-32602`) أو لا تجيب إطلاقًا»
([في stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### نتائج stdio

| نتيجة الاستطلاع | حكم المواصفة | SDK هذا المختبر `negotiate()` | SDK 2.3.0 `mode="auto"` | الاختبار |
| --- | --- | --- | --- | --- |
| (أ) `DiscoverResult` | حديث. اختر إصدارًا من `supportedVersions`. | حديث | حديث | `test_discover_success_runs_modern` |
| (ب) `-32022` مع إصدار مشترك | حديث. استخدم إصدارًا مدرجًا؛ لا ترجع إلى إصدار أقدم. | يعيد المحاولة مرة واحدة بذلك الإصدار | يعيد المحاولة مرة واحدة | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`، دون إصدار مشترك | حديث. لا ترجع إلى إصدار أقدم. | `NoMutualVersionError` | يصدر خطأ إذا `supported` لم يدرج سوى إصدارات حديثة؛ وإلا يرجع إلى إصدار أقدم | `test_no_mutual_version_never_falls_back` |
| `-32020` أو `-32021` | الأخطاء الحديثة المعروفة تحدد أن الخادم حديث | `ModernPeerError` | يرجع إلى إصدار أقدم | `test_other_modern_errors_never_fall_back` |
| (ج) `-32601`, `-32602`، أو خطأ آخر، أو نتيجة ليست `DiscoverResult` | قديم. ارجع إلى إصدار أقدم. | لا يرجع إلى إصدار أقدم إلا إذا كان ذلك مسموحًا | يرجع إلى إصدار أقدم | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (د) لا يوجد رد خلال المهلة الزمنية | قديم. ارجع إلى إصدار أقدم. | لا يرجع إلى إصدار أقدم إلا إذا كان ذلك مسموحًا؛ ويمكن ضبط المهلة الزمنية | يرجع إلى إصدار أقدم بعد 10 ثوانٍ | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| خطأ إذن (`-32010`، وهو رمز تحدده جهة التنفيذ ويستخدمه هذا المختبر) | حرفيًا، «أي خطأ آخر»، وبالتالي يُعد قديمًا | `PermissionDeniedError`؛ ولا يرجع مطلقًا إلى إصدار أقدم | يرجع إلى إصدار أقدم | `test_permission_error_on_the_probe_never_falls_back` |

عمود SDK مستمد من `negotiate_auto` في
`mcp/client/_probe.py` (L52-114). تعيد SDK المحاولة عند وجود إصدار مشترك `-32022` (L72-77)
وترسل `initialize` مع كل أخطاء JSON-RPC الأخرى (L80-81). مهلة الاستطلاع
هي `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

يمثل صف الإذن مخالفة واحدة متعمدة في المختبر لنص
المواصفة. فصفحة
[إدارة الإصدارات](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
تقول إن أي شيء غير خطأ حديث معروف «يدل على خادم
قديم». أما المختبر فيعتبر خطأ الإذن دليلًا غير حاسم في أي من الاتجاهين،
ويتوقف. ويظل ذلك خيارًا متاحًا دائمًا للعميل: فالعميل الذي لا يدعم إلا الإصدارات الحديثة يفشل هنا
على أي حال، وإرسال `initialize` دون إذن لا يحل
مشكلة الإذن.

### نتائج Streamable HTTP

في HTTP، يمكن لعميل يدعم الحقبتين **أن** يجرب طلبًا حديثًا أولًا. وفي
`400 Bad Request`، **ينبغي له** فحص المتن: فالخطأ الحديث المعروف
يعني إعادة المحاولة أو تصحيح الطلب، أما المتن الفارغ أو غير المعروف فيعني
الرجوع إلى إصدار أقدم
([في Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| الاستجابة | هذا المختبر | الاختبار |
| --- | --- | --- |
| 400 مع متن فارغ | مرشح لإصدار قديم. لا يرجع إلى إصدار أقدم إلا إذا كان ذلك مسموحًا. | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 أو 403 | `PermissionDeniedError`، حتى عندما يكون الرجوع إلى إصدار أقدم مسموحًا | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx أو 405 أو 3xx أو انتهاء المهلة | `PeerUnavailableError`. انقطاع الخدمة ليس دليلًا على الحقبة. | مشمول في تعليمات السياسة؛ لا يوجد نظير مجمد |

تتعلق قاعدة HTTP بمتون `400` الاستجابات. أما `401` أو `403` فمصدره
[التفويض](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
وليس إدارة الإصدارات، لذلك لا يفسره المختبر على أنه مؤشر إلى الحقبة. وتتخذ
سياسة الاستطلاع في SDK الخاصة بـTypeScript القرار نفسه. أما `mode="auto"` في SDK 2.3.0 فلا تفعل ذلك: فعبر HTTP،
يتحول 401 مجرد إلى خطأ JSON-RPC ويُرجع العميل إلى إصدار أقدم.
`test_sdk_auto_mode_downgrades_on_a_bare_401` يسجل هذا
السلوك لتتبين سبب إحاطة المختبر به.

> [!IMPORTANT]
> إن الرجوع إلى إصدار أقدم بسبب رمز مفقود يخفي المشكلة الحقيقية. يتصل العميل
> باستخدام 2025-11-25، ثم يفشل لاحقًا، أو يعمل بميزات أقل، ولا
> يفحص أحد بيانات الاعتماد. أصدر خطأ الإذن قبل أن تنظر في
> الحقبة.

## اجعل الرجوع الصامت إلى إصدار أقدم يؤدي إلى الفشل

ينص جدول التوافق في المواصفة على أن العميل المخصص للإصدارات الحديثة فقط يفشل عند الاتصال بخادم قديم،
وينبغي للعميل أن **يستطلع** أولًا ليكون الفشل
حتميًا و«يعرض للمستخدم خطأً يمكن اتخاذ إجراء بشأنه»
([إدارة الإصدارات](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
يفرض المختبر ذلك بطريقتين:

1. **وقت الاتصال.** `negotiate(allow_legacy=False)` يصدر
   `DowngradeRefusedError` عندما يشير الاستطلاع إلى أن الخادم قديم.
2. **من التتبع.** `require_modern(records)` يصدر `SilentDowngradeError`
   ما لم يُظهر السلك نجاحًا في `server/discover` وأن كل
   طلب لاحق يحمل `2026-07-28` في `_meta`. استخدم ذلك كحارس في CI.

`test_client_requiring_modern_fails_loudly_on_old_peer` يغطي كليهما.
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` يوضح
سبب أهمية الحارس الثاني: `Client(mode="2026-07-28")` لا يرسل أي استطلاع، لذلك
يشغّل النظير القديم `tools/call` قبل أن ترفض SDK الرد. ويُظهر التتبع
أن الاستدعاء قد نُفذ، بينما `require_modern` يشير إليه.

## غير مدعوم لا يعني فاشلًا

عندما لا يعلن النظير عن قدرة، أو لا يسرد أداة، فإن المختبر
يُبلِغ `unsupported` ولا يرسل شيئًا. أما `failed` النتيجة فتعني أن الطلب
أُرسل وحدث خطأ ما: خطأ JSON-RPC، `isError`، أو نتيجة
تخالف `outputSchema`الخاصة بالأداة. ولكل منهما إصلاح مختلف. تعني «غير مدعوم»
اختيار مسار آخر. أما «فشل» فيعني ضرورة التحقيق.

تنص [مواصفات الأدوات](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
على أن الخوادم **يجب أن** تُعيد نتائج منظّمة تتوافق مع
المخطط، وعلى العملاء **يُستحسن أن** يتحققوا من صحتها. يتحقق SDK 2.3.0 منها عند
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) ويرفع الخطأ "Invalid structured content returned by tool" (L1154). ويعرض
المختبر ذلك على أنه `failed`، في كلا العصرين.

| الحالة | النتيجة | الاختبار |
| --- | --- | --- |
| `structuredContent` يطابق `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` يخالف `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| نظير قديم لا يدعم إمكانية الموارد | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## الاختلافات بين اللغات

يُبقي كل SDK الإصدار 2025-11-25 كإعداد افتراضي في موضع ما، لذا قد
يُبقيك التحديث وحده على الإصدار القديم. يوضح هذا الجدول ما ينبغي تغييره. تتضمن كل بطاقة
التفاصيل وأسطر المصدر.

| اللغة | قبل (على نمط 2025-11-25) | بعد (2026-07-28) | مأزق الرجوع إلى إصدار أقدم | المصدر | البطاقة |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` مع `mode="auto"` أو `mode="2026-07-28"` | عبر HTTP، `mode="auto"` يرجع إلى إصدار أقدم عند تلقي 401 مجردة؛ أما التثبيت فلا يرسل أي استعلام | [الترحيل إلى v2](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` الإصدار 1.x؛ `server.connect(new StdioServerTransport())`; `client.connect(transport)` | Client وserver وcore بالإصدار 2.4.0 بالإضافة إلى `@modelcontextprotocol/node` 2.1.2; `serveStdio()` أو `createMcpHandler()` مع `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | الإعداد الافتراضي `connect()` لا يزال يستخدم المصافحة لعام 2025 | [دعم 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | HTTP ذو الحالة؛ `ProtocolVersion` متروكًا عند إصدار أسبق | `ProtocolVersion = "2026-07-28"` في خيارات الخادم والعميل؛ `WithHttpTransport(o => o.Stateless = true)` | يرجع العميل غير المثبّت إلى إصدار أقدم بعد مهلة قدرها 5 ثوانٍ `DiscoverProbeTimeout`، وقد تفوته عند بدء التشغيل البارد | [إصدار v2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` و `.client`، بما في ذلك الخادم القديم عديم الحالة | `io.modelcontextprotocol.modern.server.McpServer` و `.modern.client.McpClient`؛ يظل Spring AI `protocol=MODERN` | الخادم القديم عديم الحالة غير متوافق مع 2026-07-28؛ ويظل Spring AI على الإصدار القديم ما لم يُضبط الخيار | [إصدار v2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` مع `ClientLifecycleMode::Discover` أو `Auto`; `with_legacy_session_mode(false)` | `serve()` لا يزال يعمل `initialize` | [إصدار rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

لا يشكّل Go وRuby مسارين في هذه الدورة. أما
[ملاحظات Go وRuby المرجعية](cards/reference-go-ruby.md) فتغطي
`StreamableHTTPOptions.Stateless` وناقل الاشتراكات في Ruby 1.13.0.

> [!NOTE]
> تستند صفوف الاختلافات إلى ملاحظات الإصدارات الموسومة ومصادر كل SDK. وقد
> شُغّل النص الحواري المشترك أدناه بكل لغة في 2026-12-04. وتذكر كل بطاقة
> أي المقاطع الأخرى التي شغّلها مؤلفها.

### تحقّق من كل لغة باستخدام نص حواري واحد

يعيد خادم core عديم الحالة في كل لغة تشغيل النص الحواري نفسه ذي الخطوات التسع
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) مع
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py). شغّل كل واحد منها من
`03-GettingStarted/17-stateless-core/solution/<language>`:

| اللغة | المجلد | البناء | اختبار النص الحواري | التشغيل هنا |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | نعم: `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` ثم `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | نعم، مع حل التفافي لـ stdio (انظر أدناه) |
| C# | `dotnet` | `dotnet restore` ثم `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | نعم: `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | نعم: `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | نعم: `Ran 1 test`, `OK` |

تستخدم الأوامر مسارات Windows. على macOS أو Linux، استخدم الشرطات المائلة للأمام.
تشغّل عينة CI النص الحواري نفسه للغات الخمس كلها.

كشف النص الحواري انحرافًا واحدًا في SDK. إذ يتوقف `serveStdio`
في TypeScript SDK 2.4.0 عن التحقق من إصدار البروتوكول بعد أول طلب حديث، لذا وصل إصدار غير مدعوم
إلى الخادم بدلًا من إرجاع `-32022`. ويضيف حل
TypeScript فحصًا موسومًا لكل طلب. وتشرح
[بطاقة TypeScript](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
ذلك.

تسرد [مصفوفة الإمكانات](capability-matrix.md) لكل ميزة وا
لغة، الاختبار الذي يثبتها، والحالات المتوقع أن تكون
غير مدعومة، وسبب تصنيف الخلية على أنها UNVERIFIED.

أما [الملاحظة الاختيارية عن الاتصال البعيد المؤرخة](remote-observations/README.md) فتوضح
أهمية هذا التمييز: ففي 5 ديسمبر، رفض Microsoft Learn الاستكشاف الحديث، بينما تفاوض اتصال قديم اختير على نحو منفصل على الإصدار 2025-06-18.
ولا تغيّر التسجيلات هدف الدورة لشهر يوليو. يبقى المختبر المعتاد دون اتصال.
ولا تغيّر التسجيلات هدف الدورة لشهر يوليو. يبقى المختبر المعتاد دون اتصال.

## تجيب المستويات والأدوات عن أسئلة مختلفة

- **مستويات SDK.** في [قائمة SDK](https://modelcontextprotocol.io/docs/sdk),
  تندرج Rust وRuby ضمن المستوى 1، وJava ضمن المستوى 2. ولا يضمن المستوى
  دعم الإضافات: إذ تقول صفحة [مستويات SDK](https://modelcontextprotocol.io/community/sdk-tiers)
  إن الإضافات مثل Tasks «غير مطلوبة لأي مستوى».
- **ثلاثة فحوص، وثلاثة أسئلة.** تجيب استعادة الحزمة عن السؤال: «هل تُحل
  الإصدارات المثبّتة؟» أما نجاح [Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  فيجيب عن السؤال: «هل استجاب هذا الخادم لهذا العميل بعينه؟» أما اجتياز
  [سيناريو المطابقة](https://github.com/modelcontextprotocol/conformance)
  فيجيب عن السؤال: «هل يتصرف الخادم كما يتوقع هذا السيناريو؟»
  نُشر Conformance v0.1.16 في 2026-03-27، قبل إصدار 2026-07-28،
  لذا تحقّق من أن السيناريو يغطي الإصدار الذي تستهدفه. ولا يخبرك أيٌّ من
  الاختبارات الثلاثة بالإصدار الذي استخدمه اتصال معيّن. هذا ما يوضحه التتبّع.
  هذا ما يوضحه التتبّع.

## شغّل المختبر

من [`solution/python`](solution/python/README.md)، ثبّت SDK المحدد
وجرّب نظيرًا حديثًا، ثم نظيرًا قديمًا:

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

يخرج الأمر الثاني بالرمز 1، عن قصد. أما
[حل Python](solution/python/README.md) فيعرض الأقران الآخرين: واحدًا صامتًا،
وآخر يرسل بيانات غير صالحة، وثالثًا يرفض الطلب بسبب خطأ في الأذونات.

## تحقّق

من `solution/python`، وشغّل:

```powershell
python -W error -m unittest -v test_migration
```

توقّع `Ran 25 tests` و `OK`. لا تحتاج المجموعة إلى شبكة، كما تجتاز الاختبارات
التي تنتظر نظيرًا صامتًا بعد مهلة قدرها 0.5 ثانية بدلًا من الانتظار. وهي
تتحقق أيضًا مما يلي:

- تثبت آثار التتبّع الملتزم بها قبل التغيير وبعده والرجوع الاحتياطي استخدام 2025-11-25،
  و2026-07-28، والرجوع الاحتياطي المقصود، كما تطابقها عملية التقاط جديدة
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- يرفض SDK 2.3.0 `x-mcp-header` تعليقًا توضيحيًا `float` على معلمة
  عند تسجيل الأداة (`test_x_mcp_header_is_validated_at_registration`).
  وتسمح [مواصفات الأدوات](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  بالتعليق التوضيحي على معلمات الأعداد الصحيحة والسلاسل النصية والقيم المنطقية فقط.

ويحدد [ملف README الخاص بحل Python](solution/python/README.md#verify) الاختبارات الـ25 جميعها
والأمر الذي يثبته كل منها.

## مصادر المعلومات

- المواصفات 2026-07-28:
  [التوافق العكسي لـ stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [التوافق العكسي لـ Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [إدارة الإصدارات](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [دورة الحياة](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [الأدوات](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  وسجل [التغييرات](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`، و
  `src/mcp/server/mcpserver/tools/base.py`تصف ملاحظات إصدار v2.3.0
  [ملاحظات إصدار v2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  التحقق عند التسجيل `x-mcp-header` التحقق (#3620).
- مصادر TypeScript وC#وJava وRust وGo وRuby مدرجة في كل
  [بطاقة](#language-deltas).
- تستخدم النظائر الثابتة في `solution/python` المكتبة القياسية فقط لإرسال
  بايتات البروتوكول الخاصة بها، لذا لا يمكن لترقية SDK أن تغيّر ما ترسله.

عُد إلى [مسار تعلّم الوحدة](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->