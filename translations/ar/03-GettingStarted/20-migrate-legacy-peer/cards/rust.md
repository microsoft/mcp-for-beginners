# بطاقة الترحيل إلى Rust

> يستهدف هذا الدرس [مواصفة MCP بتاريخ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

استخدم هذه البطاقة لنقل نظير MCP مكتوب بـ Rust من مراجعة 2025-11-25 إلى
2026-07-28 باستخدام حزمة SDK الرسمية، `rmcp` 3.12.1. وتتناول كيفية
اختيار العميل للمراجعة، وأنواع الاستجابات المتوافقة مع MRTR، ومكان
وجود حالة الخادم. ولا تتضمن تمارين إضافية.

تشير روابط المصدر إلى
[`rmcp-v3.12.1` الوسم](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
المسارات نسبةً إلى `crates/rmcp/src`.

## اختر نقطة الدخول

- **العميل.** `ServiceExt::serve` ما زال يشغّل `initialize`
  المصافحة القديمة (`service/client.rs`، السطر 746). للتحدث بإصدار 2026-07-28، استدعِ
  `ClientServiceExt::serve_with_lifecycle` (السطر 768) مع
  `ClientLifecycleMode` (الأسطر 749–762). وتذكر
  [ملاحظات إصدار rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  أن العملاء «يختارون هذه الدورة صراحةً باستخدام `serve_with_lifecycle` و
  `ClientLifecycleMode::Discover` أو `Auto`".
- **الخادم.** أعِد الإصدارات التي تدعمها من
  `ServerHandler::supported_protocol_versions`. إذا لم تتضمن القائمة إصدارًا
  يرفض rmcp المصافحة باستخدام `initialize` مع `-32022`
  (`service/server.rs`, `negotiate_protocol_version`، الأسطر 478–505). عبر
  HTTP، استخدم `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (المُعاد تسميته من `with_stateful_mode` في
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## كيفية اختيار Discover وAuto للمراجعة

يرسل كلا الوضعين `server/discover` أولًا، عبر `discover_startup`
(`service/client.rs`، الأسطر 1070–1190):

- يسمّي الطلب `_meta` كل عنصر من `preferred_versions` بالتتابع.
  لا يُستخدم الإصدار الوارد في `ClientConfig::with_protocol_version` هنا.
- في `DiscoverResult`، يختار rmcp أول إصدار مفضّل يورده
  الخادم (`select_protocol_version`، السطر 326). إذا لم يتطابق أي منها، فإنه
  يعيد `NoCompatibleProtocolVersion` (السطر 1126). أما
  `preferred_versions` الفارغ فيعيد `NoPreferredProtocolVersion` (السطر 1083).
- في `-32022`، يعيد rmcp المحاولة باستخدام الإصدار المفضّل التالي الذي
  `data.supported` تسرده الاستجابة، أو يعيد `NoCompatibleProtocolVersion`
  (السطر 1169).
- أما النجاح الذي ليس `DiscoverResult`، مثل `{}`، فيعيد
  `ExpectedInitResult` (السطر 1143). ولا ينتقل أي من الوضعين إلى خيار احتياطي.
- أي خطأ آخر مرتبط من JSON-RPC يعني أن النظير يستخدم الإصدار القديم (السطر 1187),
  باستثناء `-32021` و `-32020`، فهما رفضان حديثان
  (`is_modern_rejection_code`، السطر 973). تُعاد أخطاء النقل، ولا
  تُعامل على أنها إشارة إلى استخدام إصدار قديم.
- عبر Streamable HTTP، يتحول رد 4xx على `server/discover` إلى خطأ مرتبط من
  JSON-RPC. يحتفظ rmcp بخطأ الخادم نفسه، أو ينشئ خطأً `-32600`
  عند كون الجسم فارغًا أو نصًا عاديًا. ويظل الرمزان 401 و403 من أخطاء النقل
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  الأسطر 412–454).

يختلف الوضعان فقط في الخطوة التالية (`service/client.rs`,
الأسطر 886–964):

- **`Initialize`** لا يرسل أبدًا `server/discover`. بل ينفّذ `initialize`
  المصافحة باستخدام الإصدار `ClientConfig` .
- **`Discover { preferred_versions }`** يعيد خطأ النظير القديم:
  «وضع Discover لا ينتقل إلى خيار احتياطي» (السطر 902). وليس له مهلة انتظار مدمجة،
  لذا يواصل الانتظار إذا لم يرسل النظير أي رد.
- **`Auto { preferred_versions, legacy_version }`** ينفّذ `initialize` بعد ردّ قديم. وإذا فشل ذلك، فإنه يعيد
  مع كلا `LegacyFallbackFailed` الخطأين
  الأسطر 924–937 (. كما ينتقل إلى خيار احتياطي إذا لم يرد النظير خلال)10 ثوانٍ
  ، السطر 764 (`DEFAULT_AUTO_DISCOVER_TIMEOUT`، ثم يتجاهل)رد Discover المتأخر
  الأسطر 939–951 (. ويستخدم الخيار الاحتياطي)الإصدار `initialize` إذا كان
  `legacy_version` ؛ وإلا فيستخدم إصدار `Some`الأسطر 926–928 و941–943 `ClientConfig` الإصدار
  (لا).

الإصدار الافتراضي هو `ClientConfig` ، وهو `ProtocolVersion::LATEST`، الأسطر 156–159 و176
2026-07-28 (`model.rs`. لا تتضمن تلك المراجعة)مصافحة، لذا فإن الخيار الاحتياطي غير المثبّت يرسل
مع `Auto` . ثبّته باستخدام `initialize` ، السطر 201
`"protocolVersion": "2026-07-28"`. ولا يمكن ضبط مهلة العشر ثوانٍ عبر
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`السطر 862)الاختيار وفق القياسات
`serve_with_lifecycle` (شغّلنا كل وضع على النظائر المجمّدة الخاصة بالدرس، باستخدام).

### المثال الوارد في

حل النواة عديم الحالة لـ Rust `lifecycle`
تستخدم الصفوف الخمسة الأولى
[. أما صفوف HTTP فتستخدم](../../17-stateless-core/solution/rust/README.md).
. التاريخ هو المراجعة التي `legacy_peer.py --discover-error <reply>`أبلغ عنها؛ وما عدا ذلك فهو خطأ بدء التشغيل
أعطت النتيجة نفسها مع إصدار مثبت وغير مثبت `http_peer.py --discover-status <status>`ردّ النظير
لا نتيجة بعد 20 ثانية `peer_info().protocol_version` 2025-11-25 بعد 10 ثوانٍ
HTTP 400، جسم فارغ `Auto` HTTP 401
`legacy_version`.

| HTTP 403 | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | خادم Rust 17 | لا يؤثر التثبيت إلا على ما يُرسل عبر الشبكة، وليس على هذا الجدول. عند استخدام الخيار الاحتياطي، يرسل الإصدار غير المثبّت |
| مع | 2025-11-25 | `-32600` | 2025-11-25 |
| ، بينما يرسل الإصدار المثبّت | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| 2025-11-25. | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| ما يعنيه هذا لعميلك: | `-32022` | 2026-07-28 | 2026-07-28 |

يرسل `Auto`
مع `initialize` ، ويرسل الإصدار المثبّت `"protocolVersion": "2026-07-28"`2025-11-25. `Auto`
ثبّت الإصدار؛ فالأمر مهم على مستوى الشبكة، لا في هذا الجدول.

ما يعنيه هذا لعميلك:

- `Auto` يتراجع إلى إصدار أقدم عند أي خطأ يبدو متعلقًا بالنظام القديم، بما في ذلك `-32602` و
  `-32000`، وكذلك عند بطء النظير. بعد بدء التشغيل، تحقّق من
  `peer_info().protocol_version` وسجّل التراجع إلى إصدار أقدم أو ارفضه.
- `Auto` لا يتراجع إلى إصدار أقدم عند HTTP 401 أو 403، لذا لا تستطيع واجهة المصادقة الأمامية دفعه
  إلى المصافحة القديمة.
- `Discover` لا يتراجع أبدًا إلى إصدار أقدم، لكنه لا تنتهي مهلته عند صمت النظير.
  أحِطْ `serve_with_lifecycle` بـ `tokio::time::timeout`.
- لا يستطيع عميل `Initialize` الوصول إلى خادم لا يدعم إلا 2026-07-28.

## يستخدم عميل HTTP الحالي المكتوب بلغة Rust Discover

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
في الدرس 06 يستدعي `serve_with_lifecycle` مع
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
عبر `StreamableHttpClientTransport` (الأسطر 20–27). ويطبع الإصدار المحدد
من `peer_info()` (السطرين 32 و40). أما
`with_protocol_version(V_2026_07_28)` استدعاؤه (في الأسطر 14–18) فلا يؤثر في
اختيار Discover.

لأنه لا يملك آلية احتياطية، فإنه يفشل مع كل نظير قديم. وعند التعامل مع
`http_peer.py`، ينتهي بـ `-32600` عند استجابة 400 فارغة، و `AuthRequired` عند
401، و `InsufficientScope` 403. ويتحقق اختبار الدخان فيه من أن طلبات
هي `server/discover`, `tools/list`، ثم `tools/call`، مع
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`لكل طلب `_meta`، ومن دون
`Mcp-Session-Id`.

## أنواع الاستجابة الواعية بـ MRTR

- **الخادم.** `ServerHandler::call_tool` يعيد `CallToolResponse`، لا
  `CallToolResult` (`handler/server.rs`في السطر 639). `get_prompt` و
  `read_resource` يعيدان `GetPromptResponse` و `ReadResourceResponse`
  (في السطرين 511 و553). `CallToolResponse` هو `Complete`, `InputRequired`، أو
  `Task` (`model/mrtr.rs`في الأسطر 105–113)، و `CallToolResult` يحوّل باستخدام
  `.into()` (السطر 115). يرسل rmcp `input_required` إلى نظراء 2026-07-28 فقط
  (`handler/server.rs`في الأسطر 86–113).
- **العميل.** `RunningService::call_tool` يجيب `input_required` جولات
  من خلال `ClientHandler`، بحد أقصى `DEFAULT_MRTR_MAX_ROUNDS` (10)، و
  يعيد في النهاية `CallToolResult` (`service/client.rs`في السطر 2417؛
  `model/mrtr.rs`في السطر 53). `Peer::call_tool` يرسل جولة واحدة ويعامل
  رد MRTR أو المهمة على أنه غير متوقع (في السطر 1832). لفحص الرد الخام، استخدم
  `call_tool_once` (السطر 1583).

لا يعيد خادم الدرس 17 سوى `Complete` النتائج. ولا يختبر
`InputRequired` أو `Task`.

## احتفِظ بالحالة خارج معالج كل طلب

تقول ملاحظات إصدار rmcp-v3.0.0: «ينشئ RMCP معالجًا جديدًا لكل
طلب، لذا يجب أن تكون الحالة المستمرة خارج المعالج». وتضيف
`StreamableHttpServerConfig` الوثائق أن طلبات 2026-07-28 «تُخدَم دائمًا
بلا حالة»، أيًا كان إعداد الجلسة القديمة
(`transport/streamable_http_server/tower.rs`في الأسطر 227–230).

يحتفظ خادم الدرس 17 بسلاله في `Store` (كائن
`Arc<Mutex<HashMap>>`) ويستنسخه في كل معالج ضمن مصنع الخدمة
(`replica_app` في
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

كل مقبض مرتبط بالمتصل الذي أنشأه، لذا فإن العميل الذي ينتقل
بين النسخ المتماثلة يحتفظ بسلته، ولا يستطيع المتصلون الآخرون استخدامها.

## المستوى والامتدادات

Rust من المستوى 1 على [قائمة حزم SDK](https://modelcontextprotocol.io/docs/sdk).
وتقول [صفحة مستويات حزم SDK](https://modelcontextprotocol.io/community/sdk-tiers)
إن حزم SDK من المستوى 1 «تنفذ كل ميزة غير تجريبية»، وإن
«امتدادات البروتوكول (مثل Tasks وMCP Apps) ليست مطلوبة لأي
مستوى». لدى rmcp 3.12.1 أنواع لهذا `io.modelcontextprotocol/tasks`
الامتداد، لكن هذا الدرس لا يختبرها. لا تدّعِ أن Rust يدعم الامتدادات
استنادًا إلى هذه البطاقة.

## نفّذ اختبار النظير القديم

يشغّل [اختبار النظير القديم في Rust](../solution/rust/README.md) اختبارات الدرس على
النظير القديم/والنظير الحديث مقابل نظراء Python المجمّدة. من
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`شغّل
`cargo test --locked` وتوقّع نجاح 13 اختبارًا في أربعة ملفات تنفيذية.

تؤكد الاختبارات جدول الاختيار المقاس، وتضيف ما يلي:

- **`Discover`** يعيد خطأ النظير القديم بعد إرسال
  `server/discover`فقط، لذا لا يتراجع بصمت إلى إصدار أقدم.
- **`Auto`** يرسل `initialize` ويختار 2025-11-25 عند `-32601`,
  `-32602`, `-32000`استجابة HTTP 400 فارغة، وعند صمت يستمر 10 ثوانٍ. كما أنه
  يتراجع عند `-32010` من الفحص. وعند التعامل مع نظير حديث صارم، ينتهي ذلك
  بـ `LegacyFallbackFailed` مع كلا الخطأين.
- بعد `Auto` التراجع إلى إصدار أقدم، `initialize` لا توجد مهلة زمنية، لذا أحط بدء التشغيل بـ
  `tokio::time::timeout` في كلا الوضعين.
- لا يتحقق rmcp من `structuredContent` مقابل `outputSchema` على
  العميل، لذا فإن الاختبار `try_tool` يفعل ذلك.

## نفّذ اختبار التكافؤ

استخدم Rust 1.100.1 وPython 3.13.17 مع `mcp==2.3.0`. من
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

توقّع:

- **Cargo:** `4 passed` (اختبار وحدة) و `2 passed` (`tests/wire.rs`).
- **اختبار البروتوكول:** `Ran 5 tests` و `OK`.
- **اختبار النسخة النصية:** `Ran 1 test` و `OK`. يعيد الاختبار تشغيل الخطوات التسع كلها
  من سجلّ الاتصال المشترك.

لإعادة إنتاج صف من جدول الاختيار، شغّل `lifecycle` المثال مع
وضع (`initialize`, `discover`, `auto`، أو `auto-pinned`) ونظير:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

توقّع `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`مع
`discover`توقّع `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` ورمز خروج 1. تختلف المدد الزمنية.

لنظير HTTP، شغّل `http_peer.py` في طرفية واحدة. وسيطبع
`Serving http://127.0.0.1:<port>/mcp`. وفي طرفية ثانية، مرّر عنوان URL هذا:

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

لتشغيل اختبار الدخان لعميل الدرس 06، من
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

توقّع `1 passed` من `tests/smoke.rs`.

تغطي هذه الفحوصات الاكتشاف، وغلاف كل طلب وأخطاء الإصدارات،
وتلميحات التخزين المؤقت مع ترتيب أدوات ثابت، ومقبضًا مرتبطًا بالمتصل عبر نسختين
متماثلتين، واختيار دورة الحياة مقابل نظراء مجمّدة. لكنها لا تغطي
جولات MRTR `input_required` ، أو `subscriptions/listen`، أو أي
امتداد.


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->